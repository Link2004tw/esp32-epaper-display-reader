"""Clean a text file for the e-reader: strip HTML tags, collapse blank
lines, optionally normalize inner spaces and drop pure-English lines.

Usage: python main.py input.txt [output.txt] [--no-inner-spaces] [--keep-english]
"""
import re
import sys
from pathlib import Path


def clean_html_tags(text: str) -> str:
    return re.sub(r"<[^>]+>", "", text)


def is_all_ascii(text: str) -> bool:
    return all(c.isascii() for c in text)


def clean_file(input_path: str, output_path: str,
               remove_inner_spaces: bool = False,
               remove_english: bool = False) -> None:
    with open(input_path, "r", encoding="utf-8") as infile:
        text = infile.read()

    text = clean_html_tags(text)
    lines = text.split("\n")
    cleaned_lines: list[str] = []
    last_blank = False

    for line in lines:
        stripped = line.strip()

        if not stripped:
            if not last_blank:
                cleaned_lines.append("")
                last_blank = True
            continue

        last_blank = False

        if remove_inner_spaces:
            stripped = " ".join(stripped.split())

        if remove_english and is_all_ascii(stripped):
            continue

        cleaned_lines.append(stripped)

    while cleaned_lines and not cleaned_lines[0]:
        cleaned_lines.pop(0)
    while cleaned_lines and not cleaned_lines[-1]:
        cleaned_lines.pop()

    with open(output_path, "w", encoding="utf-8") as outfile:
        outfile.write("\n".join(cleaned_lines))


def main() -> None:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = {a for a in sys.argv[1:] if a.startswith("--")}

    if len(args) < 1:
        print(__doc__)
        sys.exit(1)

    src = Path(args[0])
    dst = Path(args[1]) if len(args) > 1 else src.with_name(src.stem + "_cleaned.txt")

    clean_file(str(src), str(dst),
               remove_inner_spaces="--no-inner-spaces" not in flags,
               remove_english="--keep-english" not in flags)
    print(f"Done: {dst}")


if __name__ == "__main__":
    main()
