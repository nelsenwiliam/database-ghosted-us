"""Print one three-word production outage alert.

The alert is exactly three words before the parenthesis. The
parenthetical reason carries the second half of the joke: the
database read every query, then left the team on read.
"""

import os

ALERT = "Database Ghosted Us (read our queries, left us on read)"


def main() -> None:
    assert len(ALERT) <= 140
    assert len(ALERT.split("(", 1)[0].split()) == 3
    print(ALERT)
    for directory in (os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "out"):
        if not directory:
            continue
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
                handle.write(ALERT + "\n")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
