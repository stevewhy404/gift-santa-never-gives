"""The Gift Santa Never Gives.

Writes a single twelve-word line naming the gift Santa never
gives and why, to /output/entry.txt. Set MAKEFUN_OUTPUT_DIR to
write somewhere else instead.
"""

import os
from pathlib import Path

ENTRY = (
    "Santa never gives receipts: proof would ruin every "
    "parent's December credit-card alibi."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
