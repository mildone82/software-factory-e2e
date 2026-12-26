"""Basic text statistics: characters, words and lines."""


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
