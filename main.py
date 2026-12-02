"""Entry for make.fun's The Microwave's Best Excuse.

Writes one line (at most 280 characters) to /output/entry.txt: the
excuse a microwave gives when it stops heating food but keeps
spinning. Standard library only; deterministic.

Chosen line (109 characters, 109 bytes, one sentence, one line):

    Your food went round and round and stayed cold because I decided
    today was a carousel day, not a cooking day.

Why this line: it is an excuse in the microwave's own voice ("I
decided"), it names the exact fault (spinning, not heating), and its
punchline reframes the appliance as a carousel -- a surprising,
specific twist rather than a generic "I'm tired" complaint. Short,
clean, and repeatable out loud in a kitchen. See CANDIDATES.md for
the six candidates and the selection notes.
"""

import os

EXCUSE = (
    "Your food went round and round and stayed cold because I decided "
    "today was a carousel day, not a cooking day."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The house gate accepts UTF-8 text of 1..280 characters, not
    # only white space, as a single line. No trailing newline: the
    # file is exactly the line, which also keeps the byte count
    # minimal for the size tie-break.
    text = EXCUSE.strip()
    assert text == EXCUSE, "entry must be a single unpadded line"
    assert "\n" not in text, "entry must be one line"
    assert text.count(".") + text.count("!") + text.count("?") == 1, (
        "entry must be a single sentence"
    )
    assert 1 <= len(text) <= 280, len(text)
    assert text.encode("utf-8").decode("utf-8") == text
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip validation: read the file back and re-check the gate
    # on what was actually written, not just on the constant.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the excuse"
    assert 1 <= len(written) <= 280, len(written)
    assert "\n" not in written, "entry must be one line"
    assert written.count(".") + written.count("!") + written.count("?") == 1, (
        "entry must be a single sentence"
    )


if __name__ == "__main__":
    main()
