from textkit.freq import top_words


def test_sorted_by_count_desc():
    assert top_words("a b b c c c") == [("c", 3), ("b", 2), ("a", 1)]


def test_ties_sorted_by_word_asc():
    assert top_words("b a b A c", n=2) == [("a", 2), ("b", 2)]
    assert top_words("z y x") == [("x", 1), ("y", 1), ("z", 1)]


def test_n_limits_result():
    assert top_words("a a b c", n=1) == [("a", 2)]


def test_punctuation_stripped():
    assert top_words("Hello, hello! (hello)") == [("hello", 3)]


def test_inner_punctuation_kept():
    assert top_words("don't don't") == [("don't", 2)]


def test_empty_words_dropped():
    assert top_words("... !!! a --") == [("a", 1)]
    assert top_words("") == []
    assert top_words("   ") == []


def test_stopwords_case_insensitive():
    assert top_words("Hello, hello! world. ...", stopwords={"World"}) == [("hello", 2)]
    assert top_words("The the cat", stopwords=["THE"]) == [("cat", 1)]


def test_stopwords_case_sensitive_when_not_ignoring_case():
    assert top_words("The the cat", ignore_case=False, stopwords={"the"}) == [
        ("The", 1),
        ("cat", 1),
    ]


def test_ignore_case_false():
    assert top_words("A a", ignore_case=False) == [("A", 1), ("a", 1)]


def test_n_zero_or_negative():
    assert top_words("x y", n=0) == []
    assert top_words("x y", n=-3) == []
