"""The Funniest Deadline Excuse — make.fun entry.

Writes one line of text, a human excuse for missing a deadline, to
entry.txt. Standard library only, deterministic, no network.
"""

import os

LINE = "I spilled coffee on my keyboard, the space bar died, and now the whole report is one very long word."


def main() -> None:
    """Print the line and write it (plus one newline) to entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
