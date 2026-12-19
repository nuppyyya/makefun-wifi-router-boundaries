"""Entry for make.fun bounty: One Line: Your Wi-Fi Router Finally Confesses.

Title: "Boundaries". The router explains why it dies at the worst moment
of movie night. Writes the one-line confession to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "I don't crash during the finale by accident — I crash because you've "
    "said 'one more episode' four times, and somebody in this house has "
    "to have boundaries."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
