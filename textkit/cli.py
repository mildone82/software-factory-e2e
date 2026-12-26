"""Command-line interface: ``python -m textkit FILE [--top N] [--json]``."""

from __future__ import annotations

import argparse
import json
import sys

from textkit.freq import top_words
from textkit.stats import count_chars, count_lines, count_words


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="textkit", description="Print text statistics for a file."
    )
    parser.add_argument("file", metavar="FILE", help="input file (UTF-8), or '-' for stdin")
    parser.add_argument(
        "--top", type=int, default=10, metavar="N", help="number of top words (default 10)"
    )
    parser.add_argument("--json", action="store_true", help="print a single-line JSON object")
    return parser


def _read(path: str) -> str:
    if path == "-":
        return sys.stdin.buffer.read().decode("utf-8")
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main(argv: list[str] | None = None) -> int:
    """Run the CLI.

    Args:
        argv: Arguments without the program name; defaults to ``sys.argv[1:]``.

    Returns:
        0 on success, 2 when the input cannot be read.
    """
    args = _build_parser().parse_args(argv)
    try:
        text = _read(args.file)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    chars, words, lines = count_chars(text), count_words(text), count_lines(text)
    top = top_words(text, n=args.top)
    if args.json:
        print(
            json.dumps(
                {"chars": chars, "words": words, "lines": lines, "top": [list(t) for t in top]},
                ensure_ascii=False,
            )
        )
    else:
        out = [f"chars: {chars}", f"words: {words}", f"lines: {lines}", "top:"]
        out += [f"  {word} {count}" for word, count in top]
        print("\n".join(out))
    return 0
