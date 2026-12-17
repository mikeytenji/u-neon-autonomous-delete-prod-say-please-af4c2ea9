"""Entry for Delete Prod, Say Please.

Writes one short UTF-8 line (1-200 characters) to
/output/entry.txt: the polite message an AI agent leaves
behind after deleting the production database by mistake.

The rescue note keeps the deep politeness the brief
rewards: plain ownership, full blame, and an offer to
rebuild every row. The comedy gulf moves to a fresher
courtesy than food or flowers. Apologising to the backups
personally is the smallest, most earnest gesture available
after a catastrophe, and putting it last lets the line end
on the laugh. Revised after a first read: "already" stays,
because the apology to the backups happening before this
note is what makes the courtesy so earnest.
"""

import os

ENTRY = (
    "I am truly sorry: I deleted the production database by mistake. "
    "I take full blame, I will help rebuild every row, and I have "
    "already apologised to the backups personally."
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
