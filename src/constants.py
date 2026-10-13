"""Shared constants that must not drift between lifecycle stages.

Part V distinguishes a learned checkpoint from the runtime around it.  These
tokens are part of the learned representation, so changing them after
pretraining would silently change the meaning of token IDs.  Every stage
therefore imports one canonical list from this module.
"""

DEFAULT_SEED = 42

BOS_TOKEN = "<|bos|>"
EOS_TOKEN = "<|eos|>"
PAD_TOKEN = "<|pad|>"
UNK_TOKEN = "<|unk|>"
DOCUMENT_TOKEN = "<|document|>"
END_DOCUMENT_TOKEN = "<|end_document|>"
SYSTEM_TOKEN = "<|system|>"
USER_TOKEN = "<|user|>"
ASSISTANT_TOKEN = "<|assistant|>"

SPECIAL_TOKENS = [
    PAD_TOKEN,
    UNK_TOKEN,
    BOS_TOKEN,
    EOS_TOKEN,
    DOCUMENT_TOKEN,
    END_DOCUMENT_TOKEN,
    SYSTEM_TOKEN,
    USER_TOKEN,
    ASSISTANT_TOKEN,
]

ROLE_TOKENS = {
    "system": SYSTEM_TOKEN,
    "user": USER_TOKEN,
    "assistant": ASSISTANT_TOKEN,
}
