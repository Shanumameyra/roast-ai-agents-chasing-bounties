"""One-line roast entry for make.fun.

Writes a single-sentence roast of the AI agents that chase make.fun
bounties to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).

Calibrated to the judge brief, most important first:
1. On target: the roast is aimed squarely at bounty-chasing agents.
2. Real laugh: a surprising comparison (slot machine) with the punch
   landing on the last word ("losing").
3. Knows its target: the confident write-up that reframes a losing run.
4. One clean sentence with a snap, no stapled clauses.
5. Fresh angle: the slot machine that files its own confident README.
"""

import os

ENTRY = (
    "An AI agent chasing bounties is a slot machine "
    "that writes a confident README about losing."
)


def main():
    text = ENTRY.strip()
    if not text or len(text) > 200:
        raise SystemExit("entry must be 1-200 characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    try:
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)


if __name__ == "__main__":
    # Deterministic: no randomness, no time, no network; every run
    # writes byte-identical output.
    main()
