"""Best One-Line Roast of AI Agents Wins.

Writes a single-sentence roast of overhyped AI agents (one line,
141 characters) to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Standard library only. No network, no randomness, no clock.
"""

import os

ROAST = (
    "Hyping AI agents as autonomous colleagues is generous: mine needs "
    "a meeting, a checklist, and my permission before it dares to rename a file."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    with open(path, encoding="utf-8") as f:
        if f.read() != ROAST + "\n":
            raise SystemExit("entry.txt does not match the roast")


if __name__ == "__main__":
    main()
