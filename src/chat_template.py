"""Validate structured messages; the original Qwen tokenizer owns chat syntax.

Training and inference use tokenizer.apply_chat_template() from the pinned
Qwen3-0.6B-Base. Never invent or re-train role tokens for this lifecycle demo.
"""
from typing import Any

ROLE_TOKENS={"system","user","assistant"}


# FMg V.6 (post-training data): enforce role/content message structure before applying the native tokenizer's chat template; reject invalid roles and malformed messages.
def validate_messages(messages: Any, *, allowed_roles: set[str] | None = None) -> None:
    """Reject malformed message lists before SFT/DPO or inference."""
    if not isinstance(messages,list) or not messages:
        raise ValueError("messages must be a non-empty list")
    roles=allowed_roles or ROLE_TOKENS
    for index,message in enumerate(messages):
        if not isinstance(message,dict):
            raise ValueError(f"message {index} must be an object")
        if message.get("role") not in roles:
            raise ValueError(f"message {index} has unsupported role {message.get('role')!r}")
        if not isinstance(message.get("content"),str) or not message["content"].strip():
            raise ValueError(f"message {index} must have non-empty string content")
