# textkit

Software factory end-to-end test repo.

## 用法

textkit 只依赖 Python 3.12 标准库，无需安装，在仓库根目录直接运行：

```
python -m textkit FILE [--top N] [--stopwords FILE] [--format {text,json,csv}] [--json]
```

- `FILE`：输入文件（UTF-8）；写 `-` 表示从 stdin 读取。
- `--top N`：输出前 N 个高频词，默认 10。
- `--stopwords FILE`：停用词文件，每行一个词；空行和以 `#` 开头的行忽略，不区分大小写。文件中的词不会出现在 top 中。
- `--format {text,json,csv}`：输出格式，默认 `text`。三种格式都包含 `chars`、`words`、`lines`、`sentences`、`reading_time_s`（按每分钟 200 词估算的阅读秒数）和 `top`。
  - `text`：人类可读，每行一个字段，`top:` 下每行一个词。
  - `json`：单行 JSON：`{"chars": N, "words": N, "lines": N, "sentences": N, "reading_time_s": N, "top": [[词, 次数], ...]}`。
  - `csv`：首行 `metric,value`，随后每个指标一行，再每个高频词一行 `top:<词>,<次数>`。
- `--json`：`--format json` 的别名，输出完全相同。
- 输入文件或停用词文件不存在或不可读时，stderr 输出 `error: <原因>`，退出码 2，stdout 为空。

### 示例

假设 `sample.txt` 内容为：

```
the cat and the hat
the end
```

默认人类可读输出：

```
$ python -m textkit sample.txt --top 3
chars: 28
words: 7
lines: 2
sentences: 1
reading_time_s: 3
top:
  the 3
  and 1
  cat 1
```

JSON 输出（`--json` 与 `--format json` 等价）：

```
$ python -m textkit sample.txt --top 2 --format json
{"chars": 28, "words": 7, "lines": 2, "sentences": 1, "reading_time_s": 3, "top": [["the", 3], ["and", 1]]}
```

CSV 输出：

```
$ python -m textkit sample.txt --top 2 --format csv
metric,value
chars,28
words,7
lines,2
sentences,1
reading_time_s,3
top:the,3
top:and,1
```

使用停用词，假设 `stop.txt` 内容为：

```
# 停用词
the
and
```

```
$ python -m textkit sample.txt --top 3 --stopwords stop.txt
chars: 28
words: 7
lines: 2
sentences: 1
reading_time_s: 3
top:
  cat 1
  end 1
  hat 1
```

从 stdin 读取：

```
$ printf 'a b a\n' | python -m textkit -
chars: 6
words: 3
lines: 1
sentences: 1
reading_time_s: 1
top:
  a 2
  b 1
```

文件不存在：

```
$ python -m textkit missing.txt
error: [Errno 2] No such file or directory: 'missing.txt'
$ echo $?
2
```

### 运行测试

```
pip install pytest
python -m pytest -q
```
