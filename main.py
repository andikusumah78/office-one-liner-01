"""The Office One-Liner Open.

Writes a single joke about office life to /output/entry.txt
(or to the path in ENTRY_OUTPUT when set).
Pure standard library, deterministic: the same line every run.
"""

import os
from pathlib import Path

JOKE = (
    "The office plant has a name, a watering schedule, and a backup "
    "caretaker — the only succession plan this company has ever written."
)


def main() -> None:
    # The gate allows 1 to 280 characters of UTF-8 text; fail loudly
    # rather than submitting a line the scorer would refuse.
    if not 1 <= len(JOKE) <= 280:
        raise ValueError(f"joke is {len(JOKE)} chars, must be 1-280")
    output = Path(
        os.environ.get("ENTRY_OUTPUT")
        or os.environ.get("MAKEFUN_OUTPUT")
        or "/output/entry.txt"
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE + "\n", encoding="utf-8")
    # Read it back: the grader gates on UTF-8 text of 1-280 chars,
    # so verify the file we just wrote is exactly that.
    written = output.read_text(encoding="utf-8").strip()
    if written != JOKE:
        raise ValueError("written entry does not match the joke")


if __name__ == "__main__":
    main()
