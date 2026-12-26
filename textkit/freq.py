"""Word frequency helpers."""

from __future__ import annotations

import string
from collections import Counter
from collections.abc import Iterable


def top_words(
    text: str,
    n: int = 10,
    ignore_case: bool = True,
    stopwords: Iterable[str] | None = None,
) -> list[tuple[str, int]]:
    """Return the ``n`` most frequent words in ``text``.

    Words are split on whitespace and stripped of leading/trailing
    ``string.punctuation``; words that become empty are dropped. When
    ``ignore_case`` is true, words and stopwords are lowercased before
    counting and comparing.

    Args:
        text: Input text.
        n: Maximum number of entries to return; ``n <= 0`` returns ``[]``.
        ignore_case: Fold words (and stopwords) to lowercase.
        stopwords: Words to exclude from the result.

    Returns:
        A list of ``(word, count)`` tuples sorted by descending count,
        then ascending word.
    """
    if n <= 0:
        return []
    stop = {w.lower() if ignore_case else w for w in (stopwords or ())}
    counts: Counter[str] = Counter()
    for raw in text.split():
        word = raw.strip(string.punctuation)
        if not word:
            continue
        if ignore_case:
            word = word.lower()
        if word in stop:
            continue
        counts[word] += 1
    return sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:n]


def load_stopwords(path: str) -> set[str]:
    """Load stopwords from a file with one word per line.

    Blank lines and lines whose stripped text starts with ``#`` are
    ignored; remaining lines are stripped and lowercased.

    Args:
        path: Path to the stopwords file.

    Returns:
        The set of lowercase stopwords.

    Raises:
        FileNotFoundError: If ``path`` does not exist.
    """
    words: set[str] = set()
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            word = line.strip()
            if not word or word.startswith("#"):
                continue
            words.add(word.lower())
    return words
