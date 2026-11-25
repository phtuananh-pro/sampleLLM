import io

from src.compare_stages import configure_stdout_utf8


def test_compare_stdout_supports_unicode_emoji():
    buffer = io.BytesIO()
    stream = io.TextIOWrapper(buffer, encoding="cp1252")

    configure_stdout_utf8(stream)
    print("France 🇫🇷 — bon appétit 🥐", file=stream)
    stream.flush()

    assert buffer.getvalue().decode("utf-8").strip() == "France 🇫🇷 — bon appétit 🥐"
