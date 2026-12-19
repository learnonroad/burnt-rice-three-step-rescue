"""Write the three-step burnt rice rescue entry to entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "1) Off the heat now: lift the unburnt top rice into a clean bowl, "
    "leaving the scorched layer behind. 2) Lay a slice of white bread on the "
    "saved rice, cover 5 minutes to absorb smoke. 3) Fluff with 1 tsp butter "
    "and a pinch of salt; serve at once."
)


def write_entry(text: str) -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def entry_text() -> str:
    return ENTRY_TEXT


def main() -> None:
    write_entry(entry_text())


if __name__ == "__main__":
    main()
