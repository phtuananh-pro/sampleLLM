"""Retrieval v2 for the Frontier Models Guide.

The public API intentionally separates broad candidate retrieval from
structural reranking, compact evidence selection, and sufficiency checking.
The result object is consumed by both the CLI and runtime; console text is
never used as an API boundary.
"""

from __future__ import annotations

import hashlib
import json
import math
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INDEX_DIR = ROOT / "data/runtime/retrieval"
CHUNKER_VERSION = "heading-structure-v2"
INDEX_VERSION = "bm25-structure-v2"
WORD_RE = re.compile(r"[\w]+(?:[-'][\w]+)?", re.UNICODE)
DEFINITION_RE = re.compile(r"\b(?:what\s+is|what\s+are|define|explain)\b", re.I)
DEFINITION_CUES = ("what", "definition", "introduction", "overview", "architecture", "families", "checkpoint")
NARROWING_TERMS = {
    "block", "blocks", "architecture", "illustration", "diagram", "component", "components",
    "layer", "layers", "module", "modules", "implementation", "implementation-specific",
    "variant", "variants", "example", "examples", "mechanism", "mechanisms",
}

# Values are phrases rather than individual tokens so debug output teaches the
# reader exactly why a candidate was broadened.
QUERY_ALIASES: dict[str, tuple[str, ...]] = {
    "sft": ("supervised fine-tuning",),
    "supervised fine tuning": ("sft",),
    "dpo": ("direct preference optimization",),
    "direct preference optimization": ("dpo",),
    "kv cache": ("key-value cache", "attention cache"),
    "key value cache": ("kv cache", "attention cache"),
    "base checkpoint": ("base model", "pretrained checkpoint", "selected learned state"),
    "transformer": ("transformer architecture", "self-attention", "decoder-only transformer"),
    "checkpoint": ("learned parameters", "saved parameter state"),
    "deployment artifact": ("serving artifact", "quantized artifact", "compiled artifact"),
}


def file_sha256(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def tokenize_for_search(text: str) -> list[str]:
    return [token.casefold() for token in WORD_RE.findall(text)]


def approximate_token_count(text: str) -> int:
    return len(tokenize_for_search(text))


def _heading_phrase(text: str) -> str:
    """Normalize a heading for concept matching while ignoring numbering."""

    cleaned = re.sub(r"^\s*\d+(?:\.\d+)*[.)]?\s*", "", text.strip())
    return " ".join(tokenize_for_search(cleaned))


@dataclass(frozen=True)
class NormalizedQuery:
    original_query: str
    normalized_query: str
    expanded_terms: tuple[str, ...]
    intent: str
    concept: str


def definition_target(query: NormalizedQuery | str) -> str:
    """Return the concept being defined, without the question wording."""

    normalized = query if isinstance(query, NormalizedQuery) else normalize_query(query)
    return normalized.concept.strip(" ?.!:").casefold()


def normalize_query(query: str) -> NormalizedQuery:
    if not isinstance(query, str) or not query.strip():
        raise ValueError("retrieval query must not be empty")
    normalized = re.sub(r"\s+", " ", query.strip().casefold())
    expanded: list[str] = []
    for alias, values in sorted(QUERY_ALIASES.items(), key=lambda item: (-len(item[0]), item[0])):
        if re.search(rf"(?<!\w){re.escape(alias)}(?!\w)", normalized):
            expanded.extend(values)
    expanded = list(dict.fromkeys(expanded))
    intent = "definition" if DEFINITION_RE.search(normalized) else "general"
    concept = normalized
    match = re.search(r"\b(?:what\s+is|what\s+are|define|explain)\s+(?:a|an|the)?\s*(.+?)(?:\?|$)", normalized)
    if match:
        concept = match.group(1).strip()
    return NormalizedQuery(
        original_query=query,
        normalized_query=normalized,
        expanded_terms=tuple(expanded),
        intent=intent,
        concept=concept,
    )


def _term_counts(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for term in tokenize_for_search(text):
        counts[term] = counts.get(term, 0) + 1
    return counts


def _heading_path_from_stack(stack: list[tuple[int, str]]) -> list[str]:
    return [title for _, title in stack]


def _split_long_text(text: str, max_chars: int, overlap_chars: int) -> list[str]:
    if len(text) <= max_chars:
        return [text.strip()] if text.strip() else []
    words = text.split()
    result: list[str] = []
    current: list[str] = []
    current_length = 0
    for word in words:
        extra = len(word) + (1 if current else 0)
        if current and current_length + extra > max_chars:
            result.append(" ".join(current).strip())
            overlap: list[str] = []
            overlap_length = 0
            for previous in reversed(current):
                extra_previous = len(previous) + (1 if overlap else 0)
                if overlap_length + extra_previous > overlap_chars:
                    break
                overlap.insert(0, previous)
                overlap_length += extra_previous
            current = overlap
            current_length = len(" ".join(current))
        current.append(word)
        current_length += extra
    if current:
        result.append(" ".join(current).strip())
    return [piece for piece in result if piece]


def _parse_sections(lines: list[str]) -> list[dict[str, Any]]:
    sections: list[dict[str, Any]] = []
    stack: list[tuple[int, str]] = []
    current: dict[str, Any] | None = None
    for line in lines:
        match = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if match:
            if current and "\n".join(current["lines"]).strip():
                sections.append(current)
            level = len(match.group(1))
            title = match.group(2).strip()
            stack = [(depth, value) for depth, value in stack if depth < level]
            stack.append((level, title))
            path = _heading_path_from_stack(stack)
            part = next((value for depth, value in stack if depth == 1 and value.casefold().startswith("part ")), "")
            chapter = next((value for depth, value in stack if depth == 2 and value.casefold().startswith("chapter ")), "")
            current = {
                "heading_path": path,
                "part_title": part,
                "chapter_title": chapter,
                "section_heading": title,
                "section_depth": level,
                "lines": [line],
            }
        elif current is not None:
            current["lines"].append(line)
        elif line.strip():
            current = {
                "heading_path": [],
                "part_title": "",
                "chapter_title": "",
                "section_heading": "Guide",
                "section_depth": 0,
                "lines": [line],
            }
    if current and "\n".join(current["lines"]).strip():
        sections.append(current)
    return sections


def chunk_guide(
    guide_path: str | Path,
    *,
    max_chars: int = 1800,
    overlap_chars: int = 180,
) -> list[dict[str, Any]]:
    """Build deterministic semantic chunks with Part/Chapter/Section metadata."""

    source = Path(guide_path)
    if not source.is_file():
        raise FileNotFoundError(f"Missing guide: {source}")
    if max_chars < 200:
        raise ValueError("max_chars must be at least 200")
    if overlap_chars < 0 or overlap_chars >= max_chars:
        raise ValueError("overlap_chars must be non-negative and smaller than max_chars")
    source_hash = file_sha256(source)
    sections = _parse_sections(source.read_text(encoding="utf-8").splitlines())
    chunks: list[dict[str, Any]] = []
    for section_index, section in enumerate(sections):
        body = "\n".join(section["lines"]).strip()
        if not body:
            continue
        pieces = _split_long_text(body, max_chars, overlap_chars)
        previous_heading = sections[section_index - 1]["section_heading"] if section_index else ""
        next_heading = sections[section_index + 1]["section_heading"] if section_index + 1 < len(sections) else ""
        for part_index, text in enumerate(pieces):
            chunk_id = hashlib.sha256(
                f"{source_hash}|{section_index}|{part_index}|{text}".encode("utf-8")
            ).hexdigest()[:16]
            chunks.append(
                {
                    "chunk_id": f"guide-{chunk_id}",
                    "part_title": section["part_title"],
                    "chapter_title": section["chapter_title"],
                    "section_heading": section["section_heading"],
                    "heading_path": section["heading_path"],
                    "text": text,
                    "token_count": approximate_token_count(text),
                    "source_hash": source_hash,
                    "section_depth": section["section_depth"],
                    "previous_heading": previous_heading,
                    "next_heading": next_heading,
                    "chunk_index_within_section": part_index,
                    "term_counts": _term_counts(text),
                    "heading_term_counts": _term_counts(" ".join(section["heading_path"])),
                }
            )
    if not chunks:
        raise ValueError(f"Guide produced no retrieval chunks: {source}")
    return chunks


def _index_payload(chunks: list[dict[str, Any]]) -> dict[str, Any]:
    document_frequency: dict[str, int] = {}
    lengths: list[int] = []
    for chunk in chunks:
        counts = chunk["term_counts"]
        lengths.append(sum(counts.values()))
        for term in counts:
            document_frequency[term] = document_frequency.get(term, 0) + 1
    return {
        "index_version": INDEX_VERSION,
        "document_count": len(chunks),
        "average_document_length": sum(lengths) / max(1, len(lengths)),
        "document_frequency": document_frequency,
    }


def _manifest(guide: Path, *, max_chars: int, overlap_chars: int, chunk_count: int) -> dict[str, Any]:
    return {
        "guide_hash": file_sha256(guide),
        "guide_sha256": file_sha256(guide),
        "chunker_version": CHUNKER_VERSION,
        "index_version": INDEX_VERSION,
        "max_chars": max_chars,
        "overlap_chars": overlap_chars,
        "chunk_count": chunk_count,
        "index_format": "chunks.jsonl + index.json",
    }


def build_index(
    guide_path: str | Path,
    output_dir: str | Path = DEFAULT_INDEX_DIR,
    *,
    max_chars: int = 1800,
    overlap_chars: int = 180,
) -> dict[str, Any]:
    guide = Path(guide_path)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)
    chunks = chunk_guide(guide, max_chars=max_chars, overlap_chars=overlap_chars)
    index = _index_payload(chunks)
    manifest = _manifest(guide, max_chars=max_chars, overlap_chars=overlap_chars, chunk_count=len(chunks))
    with (destination / "chunks.jsonl").open("w", encoding="utf-8", newline="\n") as handle:
        for chunk in chunks:
            handle.write(json.dumps(chunk, ensure_ascii=False, sort_keys=True) + "\n")
    (destination / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    (destination / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def ensure_index(
    guide_path: str | Path,
    output_dir: str | Path = DEFAULT_INDEX_DIR,
    *,
    max_chars: int = 1800,
    overlap_chars: int = 180,
    force: bool = False,
) -> tuple[Path, dict[str, Any]]:
    guide = Path(guide_path)
    destination = Path(output_dir)
    manifest_path = destination / "manifest.json"
    if not force and manifest_path.is_file() and (destination / "chunks.jsonl").is_file() and (destination / "index.json").is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            expected = _manifest(guide, max_chars=max_chars, overlap_chars=overlap_chars, chunk_count=manifest.get("chunk_count", 0))
            if all(manifest.get(key) == value for key, value in expected.items()):
                return destination, manifest
        except (OSError, json.JSONDecodeError):
            pass
    return destination, build_index(guide, destination, max_chars=max_chars, overlap_chars=overlap_chars)


@dataclass(frozen=True)
class Candidate:
    chunk: dict[str, Any]
    body_score: float
    structural_score: float
    score: float
    exact_heading_match: bool
    definition_match: bool = False
    alias_heading_match: bool = False
    definition_heading_match: bool = False
    definition_match_class: str = "none"
    narrower_heading_match: bool = False


@dataclass(frozen=True)
class SelectedChunk:
    rank: int
    chunk_id: str
    part_title: str
    chapter_title: str
    section_heading: str
    heading_path: tuple[str, ...]
    score: float
    token_count: int
    text: str
    source_hash: str
    reason: str
    exact_heading_match: bool = False
    alias_heading_match: bool = False
    definition_match_class: str = "none"
    narrower_heading_match: bool = False

    @property
    def heading(self) -> str:
        return " > ".join(self.heading_path) if self.heading_path else "Guide"

    @property
    def metadata(self) -> dict[str, Any]:
        return {
            "part_title": self.part_title,
            "chapter_title": self.chapter_title,
            "section_heading": self.section_heading,
            "heading_path": list(self.heading_path),
            "source_hash": self.source_hash,
            "reason": self.reason,
        }


@dataclass(frozen=True)
class RetrievalResult:
    original_query: str
    normalized_query: str
    expanded_terms: tuple[str, ...]
    candidate_count: int
    selected_chunks: tuple[SelectedChunk, ...]
    selected_token_count: int
    evidence_budget: int
    remaining_evidence_budget: int
    sufficiency_status: str
    retrieval_attempts: int
    guide_hash: str
    index_version: str
    debug_candidates: tuple[dict[str, Any], ...] = field(default_factory=tuple)
    selection_reasons: tuple[str, ...] = field(default_factory=tuple)

    @property
    def chunks(self) -> tuple[SelectedChunk, ...]:
        return self.selected_chunks

    def as_dict(self) -> dict[str, Any]:
        return {
            "original_query": self.original_query,
            "normalized_query": self.normalized_query,
            "expanded_terms": list(self.expanded_terms),
            "candidate_count": self.candidate_count,
            "selected_chunks": [
                {
                    "rank": chunk.rank,
                    "chunk_id": chunk.chunk_id,
                    "heading_path": list(chunk.heading_path),
                    "score": chunk.score,
                    "token_count": chunk.token_count,
                    "text": chunk.text,
                    "part_title": chunk.part_title,
                    "chapter_title": chunk.chapter_title,
                    "section_heading": chunk.section_heading,
                    "source_hash": chunk.source_hash,
                    "reason": chunk.reason,
                    "exact_heading_match": chunk.exact_heading_match,
                    "alias_heading_match": chunk.alias_heading_match,
                    "definition_match_class": chunk.definition_match_class,
                    "narrower_heading_match": chunk.narrower_heading_match,
                }
                for chunk in self.selected_chunks
            ],
            "selected_token_count": self.selected_token_count,
            "evidence_budget": self.evidence_budget,
            "remaining_evidence_budget": self.remaining_evidence_budget,
            "sufficiency_status": self.sufficiency_status,
            "retrieval_attempts": self.retrieval_attempts,
            "guide_hash": self.guide_hash,
            "index_version": self.index_version,
            "debug_candidates": list(self.debug_candidates),
            "selection_reasons": list(self.selection_reasons),
        }


class Retriever:
    """Broad BM25 candidate retrieval plus structure-aware evidence selection."""

    def __init__(self, index_dir: str | Path):
        self.index_dir = Path(index_dir)
        chunks_path = self.index_dir / "chunks.jsonl"
        index_path = self.index_dir / "index.json"
        manifest_path = self.index_dir / "manifest.json"
        if not chunks_path.is_file() or not index_path.is_file() or not manifest_path.is_file():
            raise FileNotFoundError(f"Retrieval v2 index is incomplete at {self.index_dir}")
        self.index = json.loads(index_path.read_text(encoding="utf-8"))
        self.manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.chunks: list[dict[str, Any]] = []
        with chunks_path.open(encoding="utf-8") as handle:
            for line in handle:
                if line.strip():
                    self.chunks.append(json.loads(line))
        if not self.chunks or len(self.chunks) != self.index.get("document_count"):
            raise ValueError(f"Retrieval v2 index count mismatch: {self.index_dir}")

    @staticmethod
    def _bm25(query_terms: list[str], chunk: dict[str, Any], index: dict[str, Any]) -> float:
        counts = chunk.get("term_counts", {})
        length = max(1, sum(counts.values()))
        average = float(index.get("average_document_length") or 1.0)
        document_count = int(index.get("document_count") or 1)
        frequencies = index.get("document_frequency", {})
        score = 0.0
        for term in query_terms:
            frequency = counts.get(term, 0)
            if not frequency:
                continue
            document_frequency = frequencies.get(term, 0)
            idf = math.log(1 + (document_count - document_frequency + 0.5) / (document_frequency + 0.5))
            denominator = frequency + 1.5 * (1 - 0.75 + 0.75 * length / average)
            score += idf * frequency * 2.5 / denominator
        return score

    @staticmethod
    def _heading_matches(query: NormalizedQuery, chunk: dict[str, Any]) -> dict[str, Any]:
        """Classify heading matches explicitly for ranking and learner-facing debug."""

        chapter = chunk.get("chapter_title", "")
        section = chunk.get("section_heading", "")
        heading = " ".join(part for part in (chapter, section) if part)
        heading_norm = re.sub(r"\s+", " ", heading.casefold()).strip()
        heading_terms = set(tokenize_for_search(heading))
        heading_variants = {
            _heading_phrase(value)
            for value in (chapter, section, heading)
            if value.strip()
        }
        heading_variant_phrases = heading_variants
        target = definition_target(query)
        target_terms = set(tokenize_for_search(target))
        target_phrase = " ".join(tokenize_for_search(target))
        aliases = tuple(query.expanded_terms)
        alias_exact = any(" ".join(tokenize_for_search(alias)) in heading_variant_phrases for alias in aliases)
        alias_subset = any(set(tokenize_for_search(alias)) <= heading_terms for alias in aliases)
        target_subset = bool(target_terms) and target_terms <= heading_terms
        exact_heading = bool(target_phrase) and target_phrase in heading_variant_phrases
        alias_heading = alias_exact or alias_subset
        extra_terms = heading_terms - target_terms
        narrower = target_subset and bool(extra_terms & NARROWING_TERMS)
        if query.intent != "definition":
            match_class = "none"
        elif exact_heading or alias_exact:
            match_class = "exact_definition"
        elif target_subset or alias_subset:
            match_class = "strong_related"
        else:
            match_class = "weak_related"
        definition_heading = (
            query.intent == "definition"
            and (match_class != "none" or any(cue in heading_norm for cue in DEFINITION_CUES))
        )
        return {
            "exact_heading_match": exact_heading,
            "alias_heading_match": alias_heading,
            "definition_heading_match": definition_heading,
            "definition_match_class": match_class,
            "narrower_heading_match": narrower,
            "heading_terms": heading_terms,
        }

    @classmethod
    def _structural_score(cls, query: NormalizedQuery, chunk: dict[str, Any], query_terms: set[str]) -> tuple[float, dict[str, Any]]:
        chapter = chunk.get("chapter_title", "")
        section = chunk.get("section_heading", "")
        heading = " ".join(part for part in (chapter, section) if part)
        matches = cls._heading_matches(query, chunk)
        overlap = len(matches["heading_terms"] & query_terms)
        score = overlap * 2.0
        target = definition_target(query)
        chapter_norm = chapter.casefold()
        section_norm = section.casefold()
        if target and target in chapter_norm:
            score += 4.0
        if target and target in section_norm:
            score += 6.0
        if matches["exact_heading_match"]:
            score += 4.0
        if matches["alias_heading_match"]:
            score += 4.0
        if query.intent == "definition" and matches["definition_heading_match"]:
            score += 3.0
        if matches["definition_match_class"] == "exact_definition":
            score += 2.5
        elif matches["narrower_heading_match"]:
            score -= 1.5
        # Part IV is foundational for a Transformer definition; Part V runtime
        # mentions should remain useful but do not win on a heading tie.
        if "transformer" in query_terms and chunk.get("part_title", "").casefold().startswith("part iv"):
            score += 2.5
        return score, matches

    def candidates(self, query: str | NormalizedQuery, *, candidate_k: int = 10) -> tuple[NormalizedQuery, list[Candidate]]:
        if candidate_k < 1:
            raise ValueError("candidate_k must be at least 1")
        normalized = query if isinstance(query, NormalizedQuery) else normalize_query(query)
        query_text = normalized.normalized_query + " " + " ".join(normalized.expanded_terms)
        terms = set(tokenize_for_search(query_text))
        scored: list[Candidate] = []
        for chunk in self.chunks:
            body_score = self._bm25(list(terms), chunk, self.index)
            structural, matches = self._structural_score(normalized, chunk, terms)
            score = body_score + structural
            if score > 0:
                scored.append(
                    Candidate(
                        chunk,
                        body_score,
                        structural,
                        score,
                        matches["exact_heading_match"],
                        matches["definition_heading_match"],
                        matches["alias_heading_match"],
                        matches["definition_heading_match"],
                        matches["definition_match_class"],
                        matches["narrower_heading_match"],
                    )
                )
        scored.sort(key=lambda item: (-item.score, item.chunk["chunk_id"]))
        return normalized, scored[:candidate_k]

    @staticmethod
    def _redundant(selected: list[SelectedChunk], candidate: Candidate) -> bool:
        terms = set(candidate.chunk.get("term_counts", {}))
        heading = tuple(candidate.chunk.get("heading_path", []))
        for existing in selected:
            existing_terms = set(tokenize_for_search(existing.text))
            overlap = len(terms & existing_terms) / max(1, len(terms | existing_terms))
            heading_terms = set(tokenize_for_search(" ".join(heading)))
            existing_heading_terms = set(tokenize_for_search(" ".join(existing.heading_path)))
            heading_overlap = len(heading_terms & existing_heading_terms) / max(1, len(heading_terms | existing_heading_terms))
            if overlap >= 0.68 and (heading == existing.heading_path or heading_overlap >= 0.8):
                return True
        return False

    @staticmethod
    def _candidate_marginal_value(
        query: NormalizedQuery,
        selected: list[SelectedChunk],
        candidate: Candidate,
    ) -> float:
        """Estimate deterministic new information from a next candidate."""

        if not selected:
            return 1.0
        selected_terms = set(tokenize_for_search(" ".join(chunk.text for chunk in selected)))
        candidate_terms = set(candidate.chunk.get("term_counts", {}))
        lexical_overlap = len(candidate_terms & selected_terms) / max(1, len(candidate_terms | selected_terms))
        query_terms = set(tokenize_for_search(query.concept)) | set(tokenize_for_search(" ".join(query.expanded_terms)))
        alias_terms = set(tokenize_for_search(" ".join(query.expanded_terms)))
        target_terms = query_terms | alias_terms
        new_target_terms = (candidate_terms & target_terms) - selected_terms
        score_floor = max(chunk.score for chunk in selected)
        score_ratio = candidate.score / max(score_floor, 1e-6)
        if query.intent == "definition" and any(chunk.definition_match_class == "exact_definition" for chunk in selected):
            if candidate.definition_match_class == "weak_related":
                return 0.05
            if not new_target_terms:
                return 0.12
        if score_ratio < 0.92:
            # Once all query/alias terms are covered, a much weaker broad
            # takeaway is rarely worth spending context on.
            heading = " ".join(candidate.chunk.get("heading_path", [])).casefold()
            if any(marker in heading for marker in ("takeaway", "summary", "conclusion", "frontier model")):
                return 0.05
        value = 0.45 * (1.0 - lexical_overlap) + 0.35 * min(1.0, len(new_target_terms) / max(1, len(target_terms)))
        value += 0.20 * min(1.0, score_ratio)
        if candidate.definition_match_class == "exact_definition":
            value += 0.25
        if candidate.narrower_heading_match:
            value -= 0.08
        return value

    @classmethod
    def _evidence_status(
        cls,
        query: NormalizedQuery,
        selected: list[SelectedChunk],
        candidates: list[Candidate],
    ) -> str:
        if not selected or not candidates:
            return "insufficient"
        query_terms = set(tokenize_for_search(query.concept)) | set(tokenize_for_search(" ".join(query.expanded_terms)))
        selected_terms = set(tokenize_for_search(" ".join(chunk.text for chunk in selected)))
        coverage = len(query_terms & selected_terms) / max(1, len(query_terms))
        if query.intent == "definition":
            classes = {chunk.definition_match_class for chunk in selected}
            exact = "exact_definition" in classes
            related = "strong_related" in classes
            # A block/component heading can rank first for Transformer but does
            # not close a broad definition on its own.
            if exact and coverage >= 0.35:
                return "sufficient"
            if related and len(selected) >= 2 and coverage >= 0.5:
                return "sufficient"
            return "uncertain" if (exact or related or coverage > 0) else "insufficient"
        top = candidates[0]
        if top.score >= 5 and (
            top.exact_heading_match
            or top.alias_heading_match
            or (len(selected) >= 2 and coverage >= 0.35)
        ):
            return "sufficient"
        if top.score >= 2 or coverage > 0:
            return "uncertain"
        return "insufficient"

    def _select(
        self,
        query: NormalizedQuery,
        candidates: list[Candidate],
        *,
        top_k: int,
        max_tokens: int,
    ) -> tuple[list[SelectedChunk], list[str]]:
        selected: list[SelectedChunk] = []
        reasons: list[str] = []
        used = 0
        for candidate in candidates:
            chunk = candidate.chunk
            if self._redundant(selected, candidate):
                reasons.append(f"skipped {chunk['chunk_id']}: redundant with selected evidence")
                continue
            if selected:
                marginal = self._candidate_marginal_value(query, selected, candidate)
                if marginal < 0.27:
                    status = self._evidence_status(query, selected, candidates)
                    if status == "sufficient":
                        reasons.append("stopped early: sufficient evidence; next candidate has low marginal evidence value")
                        break
                    reasons.append(f"skipped {chunk['chunk_id']}: low marginal evidence value")
                    continue
            token_count = int(chunk.get("token_count") or approximate_token_count(chunk["text"]))
            if used and used + token_count > max_tokens:
                reasons.append(f"stopped before {chunk['chunk_id']}: evidence budget")
                break
            text = chunk["text"]
            if not used and token_count > max_tokens:
                words = text.split()[:max_tokens]
                text = " ".join(words)
                token_count = approximate_token_count(text)
            reason = "structural heading match" if candidate.exact_heading_match else "body and structure relevance"
            if candidate.alias_heading_match and not candidate.exact_heading_match:
                reason = "alias-aware heading match"
            if query.intent == "definition" and candidate.definition_match:
                reason += "; definition intent"
            selected.append(
                SelectedChunk(
                    rank=len(selected) + 1,
                    chunk_id=chunk["chunk_id"],
                    part_title=chunk.get("part_title", ""),
                    chapter_title=chunk.get("chapter_title", ""),
                    section_heading=chunk.get("section_heading", ""),
                    heading_path=tuple(chunk.get("heading_path", [])),
                    score=candidate.score,
                    token_count=token_count,
                    text=text,
                    source_hash=chunk.get("source_hash", ""),
                    reason=reason,
                    exact_heading_match=candidate.exact_heading_match,
                    alias_heading_match=candidate.alias_heading_match,
                    definition_match_class=candidate.definition_match_class,
                    narrower_heading_match=candidate.narrower_heading_match,
                )
            )
            used += token_count
            if len(selected) >= top_k:
                break
            status = self._evidence_status(query, selected, candidates)
            next_candidate = next(
                (
                    possible
                    for possible in candidates[candidates.index(candidate) + 1 :]
                    if not self._redundant(selected, possible)
                ),
                None,
            )
            if status == "sufficient" and next_candidate is not None:
                marginal = self._candidate_marginal_value(query, selected, next_candidate)
                if marginal < 0.27:
                    reasons.append("stopped early: sufficient evidence; next candidate has low marginal evidence value")
                    break
            elif status == "sufficient" and next_candidate is None:
                reasons.append("stopped early: sufficient evidence")
                break
        if selected and self._evidence_status(query, selected, candidates) == "sufficient" and not any(
            reason.startswith("stopped") for reason in reasons
        ):
            reasons.append("stopped early: sufficient evidence")
        return selected, reasons

    @staticmethod
    def _sufficiency(query: NormalizedQuery, selected: list[SelectedChunk], candidates: list[Candidate]) -> str:
        return Retriever._evidence_status(query, selected, candidates)

    def retrieve(
        self,
        query: str,
        *,
        candidate_k: int = 10,
        top_k: int = 3,
        max_tokens: int = 420,
        max_attempts: int = 2,
    ) -> RetrievalResult:
        if top_k < 1 or max_tokens < 1:
            raise ValueError("top_k and max_tokens must be positive")
        if max_attempts < 1 or max_attempts > 2:
            raise ValueError("max_attempts must be 1 or 2")
        normalized = normalize_query(query)
        attempts = 0
        all_candidates: list[Candidate] = []
        selected: list[SelectedChunk] = []
        reasons: list[str] = []
        status = "insufficient"
        for attempt in range(max_attempts):
            attempts += 1
            broad_query = normalized
            if attempt == 1 and normalized.expanded_terms:
                broad_query = NormalizedQuery(
                    original_query=normalized.original_query,
                    normalized_query=normalized.normalized_query + " " + " ".join(normalized.expanded_terms),
                    expanded_terms=normalized.expanded_terms,
                    intent=normalized.intent,
                    concept=normalized.concept,
                )
            _, candidates = self.candidates(broad_query, candidate_k=candidate_k)
            all_candidates = candidates
            selected, selection_reasons = self._select(
                normalized,
                candidates,
                top_k=top_k,
                max_tokens=max_tokens,
            )
            reasons.extend(selection_reasons)
            status = self._sufficiency(normalized, selected, candidates)
            if status == "sufficient":
                break
        debug = tuple(
            {
                "rank": rank,
                "chunk_id": candidate.chunk["chunk_id"],
                "heading_path": candidate.chunk.get("heading_path", []),
                "score": round(candidate.score, 6),
                "body_score": round(candidate.body_score, 6),
                "structural_score": round(candidate.structural_score, 6),
                "exact_heading_match": candidate.exact_heading_match,
                "alias_heading_match": candidate.alias_heading_match,
                "definition_heading_match": candidate.definition_heading_match,
                "definition_match": candidate.definition_match,
                "definition_match_class": candidate.definition_match_class,
                "narrower_heading_match": candidate.narrower_heading_match,
                "token_count": candidate.chunk.get("token_count", 0),
            }
            for rank, candidate in enumerate(all_candidates, start=1)
        )
        selected_tokens = sum(chunk.token_count for chunk in selected)
        return RetrievalResult(
            original_query=query,
            normalized_query=normalized.normalized_query,
            expanded_terms=normalized.expanded_terms,
            candidate_count=len(all_candidates),
            selected_chunks=tuple(selected),
            selected_token_count=selected_tokens,
            evidence_budget=max_tokens,
            remaining_evidence_budget=max(0, max_tokens - selected_tokens),
            sufficiency_status=status,
            retrieval_attempts=attempts,
            guide_hash=self.manifest.get("guide_hash", self.manifest.get("guide_sha256", "")),
            index_version=self.manifest.get("index_version", INDEX_VERSION),
            debug_candidates=debug,
            selection_reasons=tuple(reasons),
        )

    def search(self, query: str, *, top_k: int = 4, max_tokens: int | None = None) -> list[SelectedChunk]:
        """Compatibility helper returning selected chunks for older callers."""

        return list(self.retrieve(query, candidate_k=max(10, top_k * 3), top_k=top_k, max_tokens=max_tokens or 420).selected_chunks)


def evidence_text(results: Iterable[SelectedChunk]) -> str:
    """Render rich human-facing evidence with full heading provenance."""

    return "\n\n".join(f"[{result.heading}]\n{result.text}" for result in results)


def model_evidence_text(results: Iterable[SelectedChunk]) -> str:
    """Render compact, stable source markers for the model context."""

    chunks = list(results)
    return "\n\n".join(
        f"[Source {index}: {chunk.section_heading or 'Guide'}]\n{chunk.text}"
        for index, chunk in enumerate(chunks, start=1)
    )


def evidence_source_map(results: Iterable[SelectedChunk]) -> list[dict[str, Any]]:
    """Map compact model markers back to complete retrieval provenance."""

    return [
        {
            "source": f"Source {index}",
            "chunk_id": chunk.chunk_id,
            "heading_path": list(chunk.heading_path),
            "score": chunk.score,
            "reason": chunk.reason,
        }
        for index, chunk in enumerate(results, start=1)
    ]
