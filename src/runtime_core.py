"""Shared context-budget and conversation mechanics for runtime commands."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable

from .retrieval import (
    RetrievalResult,
    SelectedChunk,
    model_evidence_text,
    tokenize_for_search,
)
from .prompt_builders import build_completion_prompt


HISTORY_MODES = {"full", "user-context", "none"}
DEFAULT_HISTORY_USER_TURNS = 2
QUESTION_STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "did", "do", "does", "for",
    "how", "i", "if", "in", "is", "it", "of", "on", "or", "the", "this",
    "to", "was", "what", "when", "where", "which", "who", "why", "with",
}


@dataclass(frozen=True)
class HistoryView:
    """Bounded session state projected into retrieval and model contexts."""

    mode: str
    retained: list[dict[str, str]]
    retrieval_history: list[dict[str, str]]
    model_history: list[dict[str, str]]
    topic_context: str
    retained_user_turns: int
    retained_assistant_turns: int

    @property
    def assistant_history_in_model_context(self) -> bool:
        return any(message.get("role") == "assistant" for message in self.model_history)


def validate_history_mode(mode: str) -> str:
    if mode not in HISTORY_MODES:
        raise ValueError(f"history mode must be one of {sorted(HISTORY_MODES)}, got {mode!r}")
    return mode


def bound_history(
    history: list[dict[str, str]],
    *,
    max_user_turns: int = DEFAULT_HISTORY_USER_TURNS,
) -> list[dict[str, str]]:
    """Keep a bounded suffix beginning at a complete user turn."""

    if max_user_turns < 1:
        raise ValueError("max_user_turns must be positive")
    copied = [dict(message) for message in history]
    user_indices = [index for index, message in enumerate(copied) if message.get("role") == "user"]
    if len(user_indices) <= max_user_turns:
        return copied
    return copied[user_indices[-max_user_turns] :]


def select_history(
    history: list[dict[str, str]],
    mode: str,
    *,
    max_user_turns: int = DEFAULT_HISTORY_USER_TURNS,
) -> HistoryView:
    """Apply one explicit history policy without mutating session state."""

    mode = validate_history_mode(mode)
    retained = [] if mode == "none" else bound_history(history, max_user_turns=max_user_turns)
    user_messages = [dict(message) for message in retained if message.get("role") == "user"]
    assistant_count = sum(message.get("role") == "assistant" for message in retained)
    if mode == "full":
        model_history = [dict(message) for message in retained]
        topic_context = ""
    elif mode == "user-context":
        model_history = []
        topic_context = "\n".join(f"- {message['content'].strip()}" for message in user_messages)
    else:
        model_history = []
        topic_context = ""
    return HistoryView(
        mode=mode,
        retained=retained,
        retrieval_history=user_messages,
        model_history=model_history,
        topic_context=topic_context,
        retained_user_turns=len(user_messages),
        retained_assistant_turns=assistant_count,
    )


def token_count(tokenizer: Any, value: str | list[dict[str, str]], *, add_generation_prompt: bool = False) -> int:
    if isinstance(value, list):
        rendered = tokenizer.apply_chat_template(
            value,
            tokenize=False,
            add_generation_prompt=add_generation_prompt,
        )
        try:
            encoded = tokenizer(rendered, add_special_tokens=False, verbose=False)
        except TypeError:
            encoded = tokenizer(rendered, add_special_tokens=False)
        return len(encoded["input_ids"])
    try:
        encoded = tokenizer(value, add_special_tokens=False, verbose=False)
    except TypeError:
        encoded = tokenizer(value, add_special_tokens=False)
    return len(encoded["input_ids"])


def build_retrieval_query(
    question: str,
    history: list[dict[str, str]],
    *,
    history_mode: str = "user-context",
    max_words: int = 48,
    max_user_turns: int = DEFAULT_HISTORY_USER_TURNS,
) -> str:
    """Build a compact lexical follow-up query without an LLM rewrite."""

    if not question.strip():
        raise ValueError("question must not be empty")
    view = select_history(history, history_mode, max_user_turns=max_user_turns)
    recent_topics = [message["content"] for message in view.retrieval_history]
    words = (" ".join(recent_topics + [question])).split()
    return " ".join(words[-max_words:])


@dataclass(frozen=True)
class SufficiencyDecision:
    status: str
    coverage: float
    supporting_chunks: int
    strong_structure: bool
    reason: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "status": self.status,
            "coverage": self.coverage,
            "supporting_chunks": self.supporting_chunks,
            "strong_structure": self.strong_structure,
            "reason": self.reason,
        }


def assess_runtime_sufficiency(question: str, result: RetrievalResult) -> SufficiencyDecision:
    """Decide whether selected evidence answers the current question.

    This policy intentionally runs after retrieval selection.  It does not feed
    back into candidate scores, ordering, or the retriever's early-stop logic.
    """

    question_terms = {
        term for term in tokenize_for_search(question) if term not in QUESTION_STOPWORDS and len(term) > 1
    }
    if not question_terms or not result.selected_chunks:
        return SufficiencyDecision("insufficient", 0.0, 0, False, "no answerable question terms or evidence")
    chunk_terms = [
        set(tokenize_for_search(f"{chunk.section_heading} {chunk.text}"))
        for chunk in result.selected_chunks
    ]
    covered = set().union(*(terms & question_terms for terms in chunk_terms))
    coverage = len(covered) / len(question_terms)
    supporting = sum(bool(terms & question_terms) for terms in chunk_terms)
    strong_structure = any(
        chunk.exact_heading_match
        or chunk.alias_heading_match
        or chunk.definition_match_class in {"exact_definition", "strong_related"}
        for chunk in result.selected_chunks
    )
    top_body_score = max(
        (float(candidate.get("body_score", 0.0)) for candidate in result.debug_candidates),
        default=0.0,
    )

    if strong_structure and coverage >= 0.5:
        status = "sufficient"
        reason = "strong structural match with current-question coverage"
    elif coverage >= 0.6 and (
        result.sufficiency_status == "sufficient" or top_body_score >= 4.0 or supporting >= 2
    ):
        status = "sufficient"
        reason = "broad current-question coverage with supporting retrieval signals"
    elif coverage < 0.5 and not strong_structure:
        status = "insufficient"
        reason = "poor current-question coverage without a strong structural match"
    elif coverage == 0.5 and not strong_structure and result.sufficiency_status != "sufficient":
        status = "insufficient"
        reason = "partial lexical overlap is not enough to establish answerability"
    else:
        status = "uncertain"
        reason = "evidence is related but answerability is not conclusive"
    return SufficiencyDecision(status, coverage, supporting, strong_structure, reason)


def available_evidence_budget(
    tokenizer: Any,
    *,
    system: str,
    history: list[dict[str, str]],
    topic_context: str = "",
    question: str,
    context_limit: int,
    reserved_generation_tokens: int,
    ceiling: int = 420,
) -> tuple[list[dict[str, str]], int]:
    """Compute the evidence ceiling after preserving the question and history."""

    if not question.strip():
        raise ValueError("question must not be empty")
    kept = list(history)
    while True:
        base = _messages(system, kept, question, "", "", topic_context)
        input_tokens = token_count(tokenizer, base, add_generation_prompt=True)
        available = context_limit - input_tokens - max(1, reserved_generation_tokens)
        if available >= 1 or not kept:
            if available < 1:
                raise ValueError(
                    "Context budget is too small for the current question and reserved answer"
                )
            return kept, max(1, min(ceiling, available))
        if len(kept) >= 2:
            del kept[:2]
        else:
            kept.pop(0)


def available_completion_evidence_budget(
    tokenizer: Any,
    *,
    question: str,
    context_limit: int,
    reserved_generation_tokens: int,
    ceiling: int = 420,
) -> int:
    """Compute evidence room for the base model's completion prompt."""

    prompt = build_completion_prompt(question, "")
    used = token_count(tokenizer, prompt)
    available = context_limit - used - max(1, reserved_generation_tokens)
    if available < 1:
        raise ValueError("Context budget is too small for the completion question and reserved answer")
    return max(1, min(ceiling, available))


@dataclass(frozen=True)
class BudgetReport:
    context_limit: int
    instruction_tokens: int
    question_tokens: int
    conversation_tokens: int
    topic_context_tokens: int
    source_text_tokens: int
    serialized_evidence_tokens: int
    evidence_tokens: int
    workspace_tokens: int
    input_tokens: int
    reserved_generation_tokens: int

    @property
    def total_tokens(self) -> int:
        return self.input_tokens + self.reserved_generation_tokens

    @property
    def fits(self) -> bool:
        return self.total_tokens <= self.context_limit

    def as_dict(self) -> dict[str, int | bool]:
        return {
            "context_limit": self.context_limit,
            "instruction_tokens": self.instruction_tokens,
            "question_tokens": self.question_tokens,
            "conversation_tokens": self.conversation_tokens,
            "topic_context_tokens": self.topic_context_tokens,
            "source_text_tokens": self.source_text_tokens,
            "serialized_evidence_tokens": self.serialized_evidence_tokens,
            "evidence_tokens": self.evidence_tokens,
            "workspace_tokens": self.workspace_tokens,
            "input_tokens": self.input_tokens,
            "reserved_generation_tokens": self.reserved_generation_tokens,
            "total_tokens": self.total_tokens,
            "remaining_capacity": max(0, self.context_limit - self.total_tokens),
            "fits": self.fits,
        }


def _messages(
    system: str,
    history: list[dict[str, str]],
    question: str,
    evidence: str,
    workspace: str,
    topic_context: str = "",
) -> list[dict[str, str]]:
    system_parts = [system.strip()]
    if topic_context.strip():
        system_parts.append(
            "Recent user topic context (previous assistant answers are excluded):\n"
            + topic_context.strip()
        )
    if evidence.strip():
        system_parts.append("Retrieved guide evidence:\n" + evidence.strip())
    if workspace.strip():
        system_parts.append("Evidence workspace:\n" + workspace.strip())
    return [
        {"role": "system", "content": "\n\n".join(system_parts)},
        *history,
        {"role": "user", "content": question.strip()},
    ]


def _trim_history(
    tokenizer: Any,
    system: str,
    history: list[dict[str, str]],
    question: str,
    evidence: str,
    workspace: str,
    topic_context: str,
    context_limit: int,
    reserved_generation_tokens: int,
) -> tuple[list[dict[str, str]], list[dict[str, str]]]:
    """Drop oldest complete turns while preserving the current question."""

    kept = list(history)
    while kept:
        candidate = _messages(system, kept, question, evidence, workspace, topic_context)
        if token_count(tokenizer, candidate, add_generation_prompt=True) + reserved_generation_tokens <= context_limit:
            break
        # Prefer dropping a complete user/assistant pair.  If a malformed or
        # incomplete history is supplied, remove its oldest message instead.
        if len(kept) >= 2 and kept[0].get("role") == "user" and kept[1].get("role") == "assistant":
            del kept[:2]
        else:
            kept.pop(0)
    return kept, _messages(system, kept, question, evidence, workspace, topic_context)


def fit_runtime_context(
    tokenizer: Any,
    *,
    system: str,
    history: list[dict[str, str]],
    topic_context: str = "",
    question: str,
    results: list[SelectedChunk] | RetrievalResult,
    workspace: str = "",
    context_limit: int | None = None,
    reserved_generation_tokens: int = 128,
) -> tuple[list[dict[str, str]], list[SelectedChunk], BudgetReport]:
    """Fit evidence/history into context without truncating the question.

    The reduction order is deliberate: lowest-ranked evidence, oldest history,
    workspace, and finally the reserved answer budget.  This makes the runtime
    behavior visible and testable instead of relying on tokenizer truncation.
    """

    if not question.strip():
        raise ValueError("current question must not be empty")
    context_limit = context_limit or int(getattr(tokenizer, "model_max_length", 1024))
    if context_limit <= 0:
        raise ValueError("context_limit must be positive")
    question_tokens = token_count(tokenizer, [{"role": "user", "content": question}], add_generation_prompt=False)
    if question_tokens + 1 >= context_limit:
        raise ValueError(
            f"Current question uses {question_tokens} tokens and cannot fit in context limit {context_limit}"
        )
    selected = list(results.selected_chunks if isinstance(results, RetrievalResult) else results)
    workspace_text = workspace
    answer_budget = max(1, reserved_generation_tokens)
    while True:
        evidence = model_evidence_text(selected)
        kept_history, messages = _trim_history(
            tokenizer,
            system,
            history,
            question,
            evidence,
            workspace_text,
            topic_context,
            context_limit,
            answer_budget,
        )
        input_tokens = token_count(tokenizer, messages, add_generation_prompt=True)
        instruction_tokens = token_count(tokenizer, system, add_generation_prompt=False)
        conversation_tokens = token_count(tokenizer, kept_history, add_generation_prompt=False) if kept_history else 0
        topic_context_tokens = token_count(tokenizer, topic_context, add_generation_prompt=False) if topic_context else 0
        source_text_tokens = sum(token_count(tokenizer, chunk.text, add_generation_prompt=False) for chunk in selected)
        evidence_tokens = token_count(tokenizer, evidence, add_generation_prompt=False) if evidence else 0
        workspace_tokens = token_count(tokenizer, workspace_text, add_generation_prompt=False) if workspace_text else 0
        report = BudgetReport(
            context_limit=context_limit,
            instruction_tokens=instruction_tokens,
            question_tokens=question_tokens,
            conversation_tokens=conversation_tokens,
            topic_context_tokens=topic_context_tokens,
            source_text_tokens=source_text_tokens,
            serialized_evidence_tokens=evidence_tokens,
            evidence_tokens=evidence_tokens,
            workspace_tokens=workspace_tokens,
            input_tokens=input_tokens,
            reserved_generation_tokens=answer_budget,
        )
        if report.fits:
            return messages, selected, report
        if selected:
            selected.pop()
            continue
        if kept_history:
            history = kept_history[2:] if len(kept_history) >= 2 else kept_history[1:]
            continue
        if workspace_text:
            workspace_text = ""
            continue
        if answer_budget > 1:
            answer_budget = max(1, context_limit - input_tokens)
            continue
        raise ValueError(
            f"Context overflow: {input_tokens} input tokens exceed {context_limit}; "
            "the current question was preserved"
        )


def fit_completion_context(
    tokenizer: Any,
    *,
    question: str,
    results: list[SelectedChunk] | RetrievalResult,
    context_limit: int,
    reserved_generation_tokens: int = 128,
) -> tuple[str, list[SelectedChunk], BudgetReport]:
    """Fit evidence into a raw completion prompt without chat formatting."""

    if not question.strip():
        raise ValueError("current question must not be empty")
    selected = list(results.selected_chunks if isinstance(results, RetrievalResult) else results)
    answer_budget = max(1, reserved_generation_tokens)
    question_only = build_completion_prompt(question, "")
    question_tokens = token_count(tokenizer, question_only)
    if question_tokens + answer_budget >= context_limit:
        raise ValueError("Current completion question and reserved answer do not fit in context")
    while True:
        evidence = model_evidence_text(selected)
        prompt = build_completion_prompt(question, evidence)
        input_tokens = token_count(tokenizer, prompt)
        report = BudgetReport(
            context_limit=context_limit,
            instruction_tokens=0,
            question_tokens=question_tokens,
            conversation_tokens=0,
            topic_context_tokens=0,
            source_text_tokens=sum(token_count(tokenizer, chunk.text) for chunk in selected),
            serialized_evidence_tokens=token_count(tokenizer, evidence) if evidence else 0,
            evidence_tokens=token_count(tokenizer, evidence) if evidence else 0,
            workspace_tokens=0,
            input_tokens=input_tokens,
            reserved_generation_tokens=answer_budget,
        )
        if report.fits:
            return prompt, selected, report
        if selected:
            selected.pop()
            continue
        if answer_budget > 1:
            answer_budget = max(1, context_limit - input_tokens)
            continue
        raise ValueError(f"Completion context overflow: {input_tokens} input tokens exceed {context_limit}")


def summarize_evidence(results: Iterable[RetrievalResult], *, max_sentences: int = 4) -> str:
    """Create a short visible workspace without pretending it is hidden thought."""

    sentences: list[str] = []
    for result in results:
        for sentence in result.text.replace("\n", " ").split("."):
            sentence = sentence.strip()
            if sentence:
                sentences.append(sentence + ".")
            if len(sentences) >= max_sentences:
                return " ".join(sentences)
    return " ".join(sentences)
