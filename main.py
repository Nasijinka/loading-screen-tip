"""Write one loading-screen tip for adult life to the grader output file."""

import os
from pathlib import Path

# Revised: tighter setup, second person, and the loop closes on "again."
LINE = "Tip: Your laundry chair isn't storage—it's where clean clothes wait to become laundry again."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
