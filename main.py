"""Entry for make.fun's "Late Line, Big Laugh" bounty.

The harness runs this program and reads /output/entry.txt as the entry: the
funnier the line, the better the judge rates it. The gate wants 1 to 140
characters of UTF-8 that is not only white space, so the program checks that
before it writes and fails loudly rather than shipping a silent blank.
"""

import pathlib

OUTPUT = pathlib.Path("/output/entry.txt")
LINE = "My bus arrived early, which threw me, so I let it go and waited for one that felt right."
MIN_CHARS, MAX_CHARS = 1, 140


def check(line):
    """Return the line ready to write, or raise if the gate would reject it."""
    text = line.strip()
    if not text:
        raise ValueError("the entry is only white space")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"the entry is {len(text)} characters, the gate takes {MIN_CHARS} to {MAX_CHARS}")
    return text


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes((check(LINE) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
