import os
from pathlib import Path

# Three cheap ingredients (cabbage, salted butter, lemon), one technique:
# leave the wedges untouched in foaming butter until they turn mahogany.
TEXT = "Char thick wedges from 1/2 cabbage in 40g foaming salted butter, untouched till mahogany; baste, squeeze over 1/2 lemon—silky, smoky-sweet, steakhouse-bright."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
