"""Command-line interface.

``python -m textkit FILE [--top N] [--stopwords FILE] [--format {text,json,csv}] [--json]``
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys

from textkit.freq import load_stopwords, top_words
from textkit.stats import count_chars, count_lines, count_sentences, count_words, reading_time


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="textkit", description="Print text statistics for a file."
    )
    parser.add_argument("file", metavar="FILE", help="input file (UTF-8), or '-' for stdin")
    parser.add_argument(
        "--top", type=int, default=10, metavar="N", help="number of top words (default 10)"
    )
    parser.add_argument(
        "--stopwords",
        metavar="FILE",
        help="file with one stopword per line to exclude from top words",
    )
    parser.add_argument(
        "--format",
        choices=("text", "json", "csv"),
        default="text",
        help="output format (default text)",
    )
    parser.add_argument(
        "--json",
        dest="format",
        action="store_const",
        const="json",
        help="alias for --format json",
    )
    return parser


def _read(path: str) -> str:
    if path == "-":
        return sys.stdin.buffer.read().decode("utf-8")
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def _render(stats: dict, fmt: str) -> str:
    metrics = [(k, v) for k, v in stats.items() if k != "top"]
    if fmt == "json":
        return json.dumps(
            {**stats, "top": [list(t) for t in stats["top"]]}, ensure_ascii=False
        )
    if fmt == "csv":
        buf = io.StringIO()
        writer = csv.writer(buf, lineterminator="\n")
        writer.writerow(["metric", "value"])
        writer.writerows(metrics)
        writer.writerows([f"top:{word}", count] for word, count in stats["top"])
        return buf.getvalue().rstrip("\n")
    # Old fields keep their order; sentences/reading_time_s are appended after top.
    out = [f"{k}: {stats[k]}" for k in ("chars", "words", "lines")] + ["top:"]
    out += [f"  {word} {count}" for word, count in stats["top"]]
    out += [f"{k}: {stats[k]}" for k in ("sentences", "reading_time_s")]
    return "\n".join(out)


def main(argv: list[str] | None = None) -> int:
    """Run the CLI.

    Args:
        argv: Arguments without the program name; defaults to ``sys.argv[1:]``.

    Returns:
        0 on success, 2 when the input or stopwords file cannot be read.
    """
    args = _build_parser().parse_args(argv)
    try:
        text = _read(args.file)
        stopwords = load_stopwords(args.stopwords) if args.stopwords else None
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    stats = {
        "chars": count_chars(text),
        "words": count_words(text),
        "lines": count_lines(text),
        "top": top_words(text, n=args.top, stopwords=stopwords),
        "sentences": count_sentences(text),
        "reading_time_s": reading_time(text),
    }
    print(_render(stats, args.format))
    return 0
