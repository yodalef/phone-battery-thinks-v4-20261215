"""Entry program: emits one short line in the voice of a dying battery."""

import os

# The line itself, kept as a single literal so the checks below are honest.
VERDICT = (
    "3% left, and you're tapping me on the card reader for the fourth "
    "time, whispering 'come on.' I'm not the one who needs convincing."
)

# Both ceilings come from the competition gate; the word cap is the
# tighter of the two for a line like this, so both get checked.
CHAR_CEILING = 200
WORD_CEILING = 25


def sanity_check(text):
    """Refuse to ship anything that would trip the gate."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > CHAR_CEILING:
        raise ValueError(f"entry runs {len(text)} chars, over {CHAR_CEILING}")
    tally = len(text.split())
    if tally > WORD_CEILING:
        raise ValueError(f"entry runs {tally} words, over {WORD_CEILING}")


def main():
    sanity_check(VERDICT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(VERDICT)


if __name__ == "__main__":
    main()
