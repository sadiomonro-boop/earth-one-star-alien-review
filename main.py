#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes a single two-sentence one-star review of Earth, filed by a
disappointed alien tourist, to the entry file.

The line was picked by a blind test: ten candidate reviews were judged
pairwise against the competition's judge brief, both orders per game,
over three Swiss rounds, and the winner was kept. The kept line treats
Earth's gravity as a hotel billing quirk, logs one specific grievance
(luggage weighed nine kilos at check-in, nineteen at checkout), stays
deadpan, and closes on a verdict a real review site would publish.

No network, no secrets, no input files. Deterministic and instant.
"""

import os

ENTRY = (
    "Check-in weighed my luggage at nine kilos and checkout weighed it at "
    "nineteen, and the staff called this gravity and smiled. "
    "Would not return to this planet."
)


def entry_path():
    """Return the output path.

    Defaults to /output/entry.txt; ENTRY_OUTPUT overrides it for local
    testing only.
    """
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(text):
    """Check the entry against the competition gate before writing it."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 250:
        raise ValueError("entry is {} chars, over the 250-char gate".format(len(text)))
    sentences = [part for part in text.split(".") if part.strip()]
    if len(sentences) > 2:
        raise ValueError("entry has {} sentences, over the 2-sentence gate".format(len(sentences)))
    if "!" in text:
        raise ValueError("entry contains an exclamation mark")


def main():
    validate(ENTRY)
    path = entry_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print("wrote {} chars to {}".format(len(ENTRY), path))


if __name__ == "__main__":
    main()
