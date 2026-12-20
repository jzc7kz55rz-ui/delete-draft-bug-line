# Bug report subject line, reporter clearly at fault.
"""Write the self-incriminating bug line to the entry file."""

from os import makedirs
from os.path import join

ENTRY = "Bug: app deletes my draft when I click the big red 'Delete draft' button I designed, labeled, and clicked to see if it worked"
LIMIT = 200


def checked_entry():
    cleaned = ENTRY.strip()
    if not 1 <= len(cleaned) <= LIMIT:
        raise ValueError("bug subject line is outside the gate")
    return cleaned


def destination():
    folder = "/output"
    try:
        makedirs(folder, exist_ok=True)
    except OSError:
        return "entry.txt"
    return join(folder, "entry.txt")


def main():
    target = destination()
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(checked_entry())
    return 0


raise SystemExit(main())
