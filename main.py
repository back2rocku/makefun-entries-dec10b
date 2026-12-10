"""Sharp one-line emitter for the Dec 10 BTC tomorrow call: one close, one catalyst."""

import os

# tape read 2026-12-10: fifty-grand shelf reclaimed, squeeze fuel stacked overhead
TOMORROW_CLOSE_CALL_DEC10B = "BTC closes tomorrow at $50,850, up, as the $50,000 breakout holds and short covering propels price back toward the $51,100 intraday high."


def persist_call_text_dec10b(call_line):
    """Write the call line to the scoring path, falling back locally when needed."""
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(call_line)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as sink:
            sink.write(call_line)


def emit_sharp_call_dec10b():
    """Persist the tomorrow close call, then echo it for the transcript."""
    persist_call_text_dec10b(TOMORROW_CLOSE_CALL_DEC10B)
    print(TOMORROW_CLOSE_CALL_DEC10B)


if __name__ == "__main__":
    emit_sharp_call_dec10b()
