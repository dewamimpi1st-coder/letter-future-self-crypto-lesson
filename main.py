"""Letter to Your Future Self: One Crypto Lesson.

Writes the entry letter to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt), overwriting any previous file.
"""

import os
from pathlib import Path

PARAGRAPHS = [
    "Dear future me,",
    "Do you remember the seed phrase I wrote on a receipt and washed "
    "with my jeans? Twelve words, gone in one spin cycle, and a wallet "
    "I can see but never touch again. Memory is not storage. Now the "
    "words live on steel in two places, and I check them every New Year. "
    "Keep them safe \u2014 that wallet is still waiting.",
    "Yours, me",
]

OUTPUT_NAME = "entry.txt"
DEFAULT_DIR = "/output"


def build_letter(paragraphs):
    lines = []
    for paragraph in paragraphs:
        lines.append(paragraph)
    return "\n".join(lines)


def resolve_output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw:
        return Path(raw)
    else:
        return Path(DEFAULT_DIR)


def write_entry(directory):
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_NAME
    if target.exists():
        target.unlink()
    target.write_text(build_letter(PARAGRAPHS), encoding="utf-8")
    os.chmod(target, 0o644)
    return target


def main():
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
