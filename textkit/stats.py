"""Basic text statistics: characters, words, lines, sentences and reading time."""

import math
import re

_SENTENCE_END = re.compile(r"[.!?]+")


def count_chars(text: str) -> int:
    """Count characters in ``text``.

    Args:
        text: Input text.

    Returns:
        Number of Unicode code points, newlines included.
    """
    return len(text)


def count_words(text: str) -> int:
    """Count whitespace-separated words in ``text``.

    Args:
        text: Input text.

    Returns:
        Number of words as split by ``str.split()``; 0 for empty or blank text.
    """
    return len(text.split())


def count_lines(text: str) -> int:
    """Count lines in ``text``, treating only ``'\\n'`` as a line break.

    Args:
        text: Input text.

    Returns:
        0 for an empty string; otherwise the number of newlines, plus one
        when the text does not end with a newline.
    """
    if not text:
        return 0
    return text.count("\n") + (0 if text.endswith("\n") else 1)


def count_sentences(text: str) -> int:
    """Count sentences in ``text``.

    Text is split on runs of consecutive ``.``, ``!`` or ``?``; pieces that
    are empty or whitespace-only are ignored.

    Args:
        text: Input text.

    Returns:
        Number of non-empty sentences; 0 for empty text.
    """
    return sum(1 for part in _SENTENCE_END.split(text) if part.strip())


def reading_time(text: str, wpm: int = 200) -> int:
    """Estimate the reading time of ``text`` in seconds.

    Args:
        text: Input text.
        wpm: Reading speed in words per minute.

    Returns:
        ``ceil(words * 60 / wpm)`` with words counted as in
        :func:`count_words`; 0 for empty text.
    """
    return math.ceil(count_words(text) * 60 / wpm)
