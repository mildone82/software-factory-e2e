import pytest

from textkit.freq import load_stopwords, top_words


def test_load_stopwords_example(tmp_path):
    p = tmp_path / "stop.txt"
    p.write_text("# c\n\nThe\nAND\n", encoding="utf-8")
    assert load_stopwords(str(p)) == {"the", "and"}


def test_load_stopwords_strips_whitespace_and_indented_comments(tmp_path):
    p = tmp_path / "stop.txt"
    p.write_text("  Foo  \n   # skip\n\t\nbar\n", encoding="utf-8")
    assert load_stopwords(str(p)) == {"foo", "bar"}


def test_load_stopwords_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_stopwords(str(tmp_path / "nope.txt"))


def test_top_words_with_loaded_stopwords(tmp_path):
    p = tmp_path / "stop.txt"
    p.write_text("THE\n", encoding="utf-8")
    assert top_words("the cat The dog cat", stopwords=load_stopwords(str(p))) == [
        ("cat", 2),
        ("dog", 1),
    ]
