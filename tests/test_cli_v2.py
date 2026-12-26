import csv
import io
import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
TEXT = "The cat sat. The dog ran!\n"
METRICS = ["chars", "words", "lines", "sentences", "reading_time_s"]


def run(*args, stdin=TEXT):
    return subprocess.run(
        [sys.executable, "-m", "textkit", *args],
        input=stdin.encode("utf-8"),
        capture_output=True,
        cwd=REPO,
    )


def test_json_keys():
    r = run("-", "--format", "json")
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert list(data) == ["chars", "words", "lines", "top", "sentences", "reading_time_s"]
    assert data == {
        "chars": 26,
        "words": 6,
        "lines": 1,
        "sentences": 2,
        "reading_time_s": 2,
        "top": [["the", 2], ["cat", 1], ["dog", 1], ["ran", 1], ["sat", 1]],
    }


def test_json_alias_identical():
    a = run("-", "--json", "--top", "2")
    b = run("-", "--format", "json", "--top", "2")
    assert a.returncode == b.returncode == 0
    assert a.stdout == b.stdout


def test_csv_output():
    r = run("-", "--format", "csv", "--top", "2")
    assert r.returncode == 0
    out = r.stdout.decode("utf-8")
    lines = out.splitlines()
    assert lines[0] == "metric,value"
    rows = list(csv.reader(io.StringIO(out)))
    assert rows[1:6] == [[m, v] for m, v in zip(METRICS, ["26", "6", "1", "2", "2"])]
    assert rows[6:] == [["top:the", "2"], ["top:cat", "1"]]


def test_text_shows_all_fields():
    r = run("-", "--format", "text", "--top", "1")
    assert r.returncode == 0
    assert r.stdout.decode("utf-8") == (
        "chars: 26\nwords: 6\nlines: 1\ntop:\n  the 2\nsentences: 2\nreading_time_s: 2\n"
    )
    assert run("-", "--top", "1").stdout == r.stdout


def test_stopwords_removes_words(tmp_path):
    sw = tmp_path / "stop.txt"
    sw.write_text("# comment\nTHE\n\ncat\n", encoding="utf-8")
    r = run("-", "--json", "--stopwords", str(sw))
    assert r.returncode == 0
    top = [w for w, _ in json.loads(r.stdout)["top"]]
    assert top == ["dog", "ran", "sat"]


def test_missing_stopwords_file_errors(tmp_path):
    r = run("-", "--stopwords", str(tmp_path / "nope.txt"))
    assert r.returncode == 2
    assert r.stdout == b""
    assert r.stderr.decode("utf-8").startswith("error: ")
