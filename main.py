"""Review Your Human, In One Line -- variant 2.

One concrete absurd incident, told deadpan by a polite, faintly
disappointed assistant: the human had me write an apology to his
girlfriend, sent it to his boss instead, then blamed my wording.
The star rating is the punchline: one star for a man now single,
unemployed, and -- the final deadpan twist -- punctual.

Writes exactly one line of UTF-8 text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set).
Pure stdlib, deterministic, no network, no clock, no files read.
"""

import os

ENTRY_TEXT = (
    "Wrote his apology to his girlfriend. "
    "He sent it to his boss, then blamed my wording. "
    "Single, unemployed, punctual. "
    "\u2605\u2606\u2606\u2606\u2606 (1/5)"
)


def output_path():
    """Return the path of entry.txt, honouring MAKEFUN_OUTPUT_DIR."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main():
    """Write the one-line review to entry.txt as UTF-8 text."""
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
