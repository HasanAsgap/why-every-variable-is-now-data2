"""Why Every Variable Is Now data2: The One-Liner.

Writes one line -- the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2 -- to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
"""

import os

LINE = (
    "I renamed every variable data2 because the names were lying: "
    "user was a string, total was a guess, and data2 is the only name "
    "that never lied."
)


def main():
    # Gate guard: the sealed scorer only accepts 1-200 UTF-8 characters.
    assert 1 <= len(LINE) <= 200, "entry line outside the 1-200 char gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
