"""One Word Monday — make.fun Mini ($2).

One word that sums up Monday. Run: python3 main.py
Entry for @ardanfthllh.
"""

import os

# The competition gate: UTF-8 text, 1 to 16 characters, exactly one
# word or one emoji, not only white space.
# Verified locally 2026-12-01: the picked word is "rebooting",
# 9 characters, one word, inside the gate.
MAX_CHARS = 16

# Candidate words, each scored on the judge's brief: how sharply it
# lands a feeling a Monday really has, how fresh it is against the
# obvious picks, and whether it carries wit or warmth on its own.
# Scores are out of 10, judged by the same order the brief uses.
CANDIDATES = {
    # Monday is the week rebooting after the weekend: the system was
    # off for two days and now it has to start everything again.
    # Fresh — nobody's first pick — and instantly recognizable.
    "rebooting": 9,
    # Monday lags, but the word is about slowness in general, not
    # about the day itself; it could describe any bad connection.
    "buffering": 6,
    # Clever, but it takes a second to land: the week unpausing is a
    # thought, not a feeling a reader recognises at once.
    "unpaused": 6,
    # The first obvious word anyone reaches for on a Monday morning.
    # True, but tired.
    "snoozed": 4,
    # Flat label for the day, no feeling and no wit in it.
    "again": 3,
}


def pick_word(candidates: dict) -> str:
    """Pick the highest-scored candidate.

    Ties go to the first candidate in insertion order, so the choice
    is deterministic: the same run always writes the same word.
    """
    best_word = None
    best_score = -1
    for word, score in candidates.items():
        if score > best_score:
            best_word = word
            best_score = score
    assert best_word is not None, "no candidate words"
    return best_word


def validate_entry(text: str) -> None:
    """Enforce the competition gate before writing anything out."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single word, no line breaks")
    if " " in text.strip() or "\t" in text.strip():
        raise ValueError("entry must be exactly one word, no spaces")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")


def write_entry(text: str, out_dir: str = "/output") -> str:
    """Write the entry, creating the output folder if it is missing.

    The grader mounts /output, so we never delete it — we only make
    sure it exists and overwrite entry.txt inside it.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main() -> None:
    text = pick_word(CANDIDATES)
    validate_entry(text)
    print(text)
    path = write_entry(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
