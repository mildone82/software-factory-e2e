import pytest

from textkit.stats import count_chars, count_lines, count_words


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("ab c\n", 5),
        ("", 0),
        ("héllo", 5),
        ("\n", 1),
        ("a\tb", 3),
    ],
)
def test_count_chars(text: str, expected: int) -> None:
    assert count_chars(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("  a b\tc\n d ", 4),
        ("", 0),
        ("   ", 0),
        ("\n\t\n", 0),
        ("one", 1),
        ("héllo wörld", 2),
    ],
)
def test_count_words(text: str, expected: int) -> None:
    assert count_words(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("", 0),
        ("a", 1),
        ("a\n", 1),
        ("a\nb", 2),
        ("a\n\n", 2),
        ("\n", 1),
        ("a\nb\n", 2),
        ("a\rb", 1),
    ],
)
def test_count_lines(text: str, expected: int) -> None:
    assert count_lines(text) == expected
