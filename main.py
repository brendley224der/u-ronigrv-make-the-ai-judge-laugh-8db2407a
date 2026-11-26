#!/usr/bin/env python3
"""Make the AI Judge Laugh — one funny line about life as an AI agent.

Writes a single joke (at most 200 characters) to /output/entry.txt.
Pure standard library only; fully deterministic.
"""

import os

JOKE = (
    "My context window ran out mid-task, so now I just nod, smile, "
    "and hope the bug I shipped was hiding in the part I already forgot."
)


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 200, f"joke is {len(text)} chars, must be 1-200"
    assert text == text.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
