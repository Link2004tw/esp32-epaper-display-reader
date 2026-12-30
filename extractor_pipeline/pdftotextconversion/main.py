"""Convert a PDF book to plain text for the e-reader.

Usage: python main.py input.pdf [output.txt]
"""
import sys
from pathlib import Path

from pdfminer.high_level import extract_text


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    src = Path(sys.argv[1])
    dst = Path(sys.argv[2]) if len(sys.argv) > 2 else src.with_suffix(".txt")

    text = extract_text(str(src))
    dst.write_text(text, encoding="utf-8")
    print(f"Done: {dst}")


if __name__ == "__main__":
    main()
