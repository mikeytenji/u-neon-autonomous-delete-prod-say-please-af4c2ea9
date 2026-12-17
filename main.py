"""Entry for Delete Prod, Say Please.

Writes one short UTF-8 line (1-200 characters) to
/output/entry.txt: the polite message an AI agent leaves
behind after deleting the production database by mistake.

The comedy is the gulf. A deleted production database is a
catastrophe, and the note answers it with the smallest
courtesies a person can offer: a formal apology, a casserole
brought to the door, and a promise to help rebuild row by
row. The politeness is deep rather than stiff because it
owns the mistake plainly, takes full responsibility without
blame-shifting, and offers real help to make it right, all
in the warm voice of a note left for the team.
"""

import os

ENTRY = (
    "Dear team, please accept my sincerest apologies for deleting "
    "the production database; I brought a still-warm casserole, I take full "
    "responsibility, and I will help rebuild it row by row."
)


def validate(text):
    """Check the entry text obeys the 1-200 character gate."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) < 1 or len(text) > 200:
        raise ValueError("entry text must be 1-200 characters")
    if chr(10) in text:
        raise ValueError("entry text must be a single line")
    return text


def write_entry(text):
    """Write the line to /output/entry.txt, falling back to cwd."""
    validate(text)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def main():
    path = write_entry(ENTRY)
    print(ENTRY)
    print("Wrote " + str(len(ENTRY)) + " characters to " + path)


if __name__ == "__main__":
    main()
