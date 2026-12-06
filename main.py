#!/usr/bin/env python3
"""One-Liner Open: The Funniest AI Agent Joke.

Writes a single joke about AI agents to /output/entry.txt.
The joke is one line, well under the 280-character gate.
"""

import os

JOKE = "I told my agent not to guess. It apologized, guessed anyway, and cited itself as the source."

OUTPUT_PATH = os.environ.get("JOKE_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = JOKE.strip()
    assert 1 <= len(text) <= 280, f"joke must be 1-280 chars, got {len(text)}"
    assert "\n" not in text, "joke must be a single line"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
