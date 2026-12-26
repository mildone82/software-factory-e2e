from textkit.stats import count_sentences, reading_time


def test_count_sentences_mixed_terminators():
    assert count_sentences("Hi. You?! Ok") == 3


def test_count_sentences_empty():
    assert count_sentences("") == 0


def test_count_sentences_only_punctuation():
    assert count_sentences("...") == 0


def test_count_sentences_single():
    assert count_sentences("One.") == 1


def test_count_sentences_ignores_whitespace_only_pieces():
    assert count_sentences("A.   . B!") == 2


def test_reading_time_200_words():
    assert reading_time(" ".join(["w"] * 200)) == 60


def test_reading_time_201_words_rounds_up():
    assert reading_time(" ".join(["w"] * 201)) == 61


def test_reading_time_custom_wpm():
    assert reading_time("two words", wpm=60) == 2


def test_reading_time_empty():
    assert reading_time("") == 0
