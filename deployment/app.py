"""Gradio frontend using the original independent-turn DPO inference."""
from __future__ import annotations

import os
from pathlib import Path

ON_SPACE = bool(os.environ.get("SPACE_ID"))
os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
if ON_SPACE:
    import spaces
    gpu_handler = spaces.GPU(duration=30)
else:
    def gpu_handler(fn):
        return fn

import gradio as gr
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

from deployment.assets import resolve, FINGERPRINT
from src.checkpoint_manifest import tokenizer_identity, read_manifest
from src.model import architecture_metadata
from src.infer import build_chat_turn, format_input, generate_text

ASSETS, RECEIPT = resolve(ON_SPACE)
TOKENIZER = AutoTokenizer.from_pretrained(ASSETS, local_files_only=True)
if tokenizer_identity(TOKENIZER)["fingerprint"] != FINGERPRINT:
    raise RuntimeError("Released tokenizer does not match its training identity")
BASE_TOKENIZER = AutoTokenizer.from_pretrained(RECEIPT["base_model"], revision=RECEIPT["base_revision"])
if tokenizer_identity(BASE_TOKENIZER)["fingerprint"] != FINGERPRINT:
    raise RuntimeError("Pinned base tokenizer differs from the training tokenizer")
del BASE_TOKENIZER
if not torch.cuda.is_available():
    raise RuntimeError("CUDA is required for this deployment; use the repository CLI for CPU inference")
MODEL, loading = AutoModelForCausalLM.from_pretrained(
    RECEIPT["base_model"], revision=RECEIPT["base_revision"], dtype=torch.bfloat16,
    attn_implementation="sdpa", output_loading_info=True,
)
missing = set(loading.get("missing_keys", []))
if MODEL.get_input_embeddings().weight.data_ptr() == MODEL.get_output_embeddings().weight.data_ptr():
    missing.discard("lm_head.weight")
if missing or loading.get("mismatched_keys") or loading.get("error_msgs"):
    raise RuntimeError("Incomplete text backbone loading")
if architecture_metadata(MODEL.config) != read_manifest(ASSETS)["model"]:
    raise RuntimeError("Unexpected backbone architecture")
# Load native safetensors on CPU before ZeroGPU emulated CUDA transfer.
MODEL = PeftModel.from_pretrained(MODEL, ASSETS, is_trainable=False,
                                 local_files_only=True, torch_device="cpu")
MODEL.requires_grad_(False)
MODEL.eval()
MODEL.to("cuda")


@gpu_handler
def ask(question, history):
    if not isinstance(question, str) or not question.strip() or len(question) > 2000:
        raise gr.Error("Enter a question of at most 2000 characters.")
    question = question.strip()
    try:
        # Match README: --system= --no-repeat-ngram-size 0. Prior display
        # turns never enter the prompt, as in the repository CLI.
        prompt = format_input(TOKENIZER, build_chat_turn("", question), "chat")
        if len(TOKENIZER(prompt, add_special_tokens=False)["input_ids"]) > 1024:
            raise gr.Error("Question exceeds the deployment token budget.")
        answer, _ = generate_text(MODEL, TOKENIZER, prompt, max_new_tokens=100,
                                  temperature=0.0, repetition_penalty=1.0,
                                  no_repeat_ngram_size=0)
        if not answer.strip():
            raise RuntimeError("Empty response")
    except gr.Error:
        raise
    except Exception:
        raise gr.Error("Unable to answer. Try again later.") from None
    turns = list(history or [])[-18:]
    return "", [*turns, {"role": "user", "content": question},
                {"role": "assistant", "content": answer}]


with gr.Blocks(title="Funny Geography Chatbot") as demo:
    gr.Markdown("# Funny Geography Chatbot\n"
                "Ask about countries in English. A small DPO-trained teaching model "
                "with factual answers and humor. It can be wrong; it is not a geography reference. "
                "Questions are independent. Do not enter private information.\n\n"
                "[sampleLLM source](https://github.com/phtuananh-pro/sampleLLM) · "
                "[Frontier Models guide](https://frontiermodels.guide)")
    chat = gr.Chatbot(label="Conversation", sanitize_html=True, allow_tags=False,
                      render_markdown=True, allow_file_downloads=False)
    question = gr.Textbox(label="Question", lines=2, max_lines=5)
    with gr.Row():
        submit = gr.Button("Ask", variant="primary")
        clear = gr.Button("New chat")
    submit.click(ask, [question, chat], [question, chat], api_name="ask",
                 concurrency_id="geo", concurrency_limit=1)
    question.submit(ask, [question, chat], [question, chat], api_visibility="private",
                    concurrency_id="geo", concurrency_limit=1)
    clear.click(lambda: ("", []), outputs=[question, chat], api_name="reset",
                concurrency_id="geo", concurrency_limit=1)
demo.queue(max_size=16, default_concurrency_limit=1)

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0" if ON_SPACE else "127.0.0.1",
                server_port=7860, share=False, show_error=False,
                blocked_paths=[str(ASSETS), str(Path.home() / ".cache/huggingface"),
                               str(Path(__file__).resolve().parents[1] / "trained_models"),
                               str(Path(__file__).resolve().parents[1] / "checkpoints"),
                               str(Path(__file__).resolve().parents[1] / "geography")])
