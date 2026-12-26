import json
import subprocess
import sys
from pathlib import Path

from textkit.cli import main

REPO = Path(__file__).resolve().parent.parent


def run(*args, stdin=""):
    return subprocess.run(
        [sys.executable, "-m", "textkit", *args],
        input=stdin.encode("utf-8"),
        capture_output=True,
        cwd=REPO,
    )


def test_default_output_exact_format(tmp_path):
    f = tmp_path / "in.txt"
    f.write_text("a b a\n", encoding="utf-8")
    r = run(str(f))
    assert r.returncode == 0
    assert r.stdout.decode("utf-8") == (
        "chars: 6\nwords: 3\nlines: 1\ntop:\n  a 2\n  b 1\nsentences: 1\nreading_time_s: 1\n"
    )
    assert r.stderr == b""


def test_json_from_stdin():
    r = run("-", "--json", stdin="a b a\n")
    assert r.returncode == 0
    out = r.stdout.decode("utf-8")
    assert out.count("\n") == 1
    assert json.loads(out) == {
        "chars": 6, "words": 3, "lines": 1, "top": [["a", 2], ["b", 1]],
        "sentences": 1, "reading_time_s": 1,
    }
    assert list(json.loads(out)) == ["chars", "words", "lines", "top", "sentences", "reading_time_s"]


def test_top_limits_entries():
    r = run("-", "--json", "--top", "1", stdin="a b a\n")
    assert r.returncode == 0
    assert json.loads(r.stdout)["top"] == [["a", 2]]


def test_top_default_is_ten():
    text = " ".join(f"w{i:02d}" for i in range(15))
    r = run("-", "--json", stdin=text)
    assert len(json.loads(r.stdout)["top"]) == 10


def test_stdin_default_output():
    r = run("-", "--top", "1", stdin="Hello, hello world")
    assert r.returncode == 0
    assert r.stdout.decode("utf-8") == "chars: 18\nwords: 3\nlines: 1\ntop:\n  hello 2\nsentences: 1\nreading_time_s: 1\n"


def test_utf8_file(tmp_path):
    f = tmp_path / "u.txt"
    f.write_text("héllo héllo\n", encoding="utf-8")
    r = run(str(f), "--json")
    assert json.loads(r.stdout.decode("utf-8"))["top"] == [["héllo", 2]]
    assert json.loads(r.stdout.decode("utf-8"))["chars"] == 12


def test_missing_file_exit_2(tmp_path):
    r = run(str(tmp_path / "nope.txt"))
    assert r.returncode == 2
    assert r.stdout == b""
    assert r.stderr.decode("utf-8").startswith("error: ")


def test_main_returns_codes(tmp_path, capsys):
    f = tmp_path / "in.txt"
    f.write_text("x\n", encoding="utf-8")
    assert main([str(f), "--json"]) == 0
    assert json.loads(capsys.readouterr().out) == {
        "chars": 2, "words": 1, "lines": 1, "top": [["x", 1]], "sentences": 1, "reading_time_s": 1,
    }
    assert main([str(tmp_path / "missing")]) == 2
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err.startswith("error: ")
