"""The one explicit conversation serialization used throughout sampleLLM.

SFT, DPO, comparison, and inference all turn structured messages into this
same token-visible form.  Keeping the template here prevents a common failure:
training with one role syntax and serving with another.
"""

from collections.abc import Sequence
from typing import Any

from .constants import ASSISTANT_TOKEN, BOS_TOKEN, EOS_TOKEN, ROLE_TOKENS


# Hugging Face tokenizers use Jinja chat templates.  Each message is terminated
# by EOS so the model sees a crisp turn boundary.  During generation, the final
# assistant marker asks the fixed checkpoint to continue as the assistant.
CHAT_TEMPLATE = """{{ bos_token }}{% for message in messages %}{{ '<|' + message['role'] + '|>\n' + message['content'] + eos_token + '\n' }}{% endfor %}{% if add_generation_prompt %}{{ '<|assistant|>\n' }}{% endif %}"""


def validate_messages(messages: Any, *, allowed_roles: set[str] | None = None) -> None:
    """Reject malformed conversations before they reach a trainer.

    Dataset preparation and model training are intentionally separate.  This
    validation gives a short data-layer error instead of a cryptic tensor error
    later in the lifecycle.
    """

    if not isinstance(messages, list) or not messages:
        raise ValueError("messages must be a non-empty list")
    roles = allowed_roles or set(ROLE_TOKENS)
    for index, message in enumerate(messages):
        if not isinstance(message, dict):
            raise ValueError(f"message {index} must be an object")
        if message.get("role") not in roles:
            raise ValueError(f"message {index} has unsupported role {message.get('role')!r}")
        if not isinstance(message.get("content"), str) or not message["content"].strip():
            raise ValueError(f"message {index} must have non-empty string content")


def render_messages(messages: Sequence[dict[str, str]], *, add_generation_prompt: bool = False) -> str:
    """Render messages without relying on a library's undocumented default.

    The tokenizer also stores the equivalent Jinja template.  This small Python
    form is convenient for tests and makes the exact serialized training signal
    readable to a learner.
    """

    materialized = list(messages)
    validate_messages(materialized)
    pieces = [BOS_TOKEN]
    for message in materialized:
        pieces.append(f"{ROLE_TOKENS[message['role']]}\n{message['content']}{EOS_TOKEN}\n")
    if add_generation_prompt:
        pieces.append(f"{ASSISTANT_TOKEN}\n")
    return "".join(pieces)
