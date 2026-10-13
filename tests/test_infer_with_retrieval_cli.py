from src.infer_with_retrieval import build_parser
from src.runtime_chat import build_parser as build_runtime_parser


def test_retrieval_cli_prompt_is_optional_and_interactive_mode_is_available() -> None:
    parser = build_parser()

    interactive = parser.parse_args(["--checkpoint", "checkpoints/01_base", "--mode", "interactive"])
    assert interactive.prompt is None
    assert interactive.mode == "interactive"

    one_shot = parser.parse_args(["--prompt", "What is a checkpoint?"])
    assert one_shot.prompt == "What is a checkpoint?"
    assert one_shot.mode == "auto"


def test_retrieval_cli_exposes_chat_runtime_options() -> None:
    args = build_parser().parse_args(
        [
            "--mode",
            "interactive",
            "--system",
            "Answer from the guide.",
            "--reasoning-mode",
            "synthesize",
            "--history-mode",
            "full",
            "--show-context-text",
        ]
    )
    assert args.system == "Answer from the guide."
    assert args.reasoning_mode == "synthesize"
    assert args.history_mode == "full"
    assert args.show_context_text is True


def test_retrieval_runtime_defaults_to_user_context() -> None:
    args = build_parser().parse_args([])
    assert args.history_mode == "user-context"
    assert args.history_user_turns == 2

    runtime_args = build_runtime_parser().parse_args([])
    assert runtime_args.history_mode == "user-context"
    assert runtime_args.history_user_turns == 2
