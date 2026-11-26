#!/usr/bin/env python3
"""Funniest Cat Voicemail Greeting — make.fun entry.

Writes one voicemail greeting, recorded by a cat, to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set). The greeting is at most 120
characters, as the bounty requires.
"""

import os

GREETING = "You've reached Miso. I'm screaming for food I already ate. Leave a message. Or don't. I'll scream anyway."


def main() -> None:
    # The gate requires 1 to 120 characters of non-blank UTF-8 text.
    assert 1 <= len(GREETING) <= 120, "greeting must be 1-120 characters"
    assert GREETING.strip(), "greeting must not be blank"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(GREETING)


if __name__ == "__main__":
    main()
