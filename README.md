# textkit

Software factory end-to-end test repo.

## 用法

textkit 只依赖 Python 3.12 标准库，无需安装，在仓库根目录直接运行：

```
python -m textkit FILE [--top N] [--json]
```

- `FILE`：输入文件（UTF-8）；写 `-` 表示从 stdin 读取。
- `--top N`：输出前 N 个高频词，默认 10。
- `--json`：输出单行 JSON：`{"chars": N, "words": N, "lines": N, "top": [[词, 次数], ...]}`。
- 文件不存在或不可读时，stderr 输出 `error: <原因>`，退出码 2，stdout 为空。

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
top:
  the 3
  and 1
  cat 1
```

JSON 输出：

```
$ python -m textkit sample.txt --top 2 --json
{"chars": 28, "words": 7, "lines": 2, "top": [["the", 3], ["and", 1]]}
```

从 stdin 读取：

```
$ printf 'a b a\n' | python -m textkit -
chars: 6
words: 3
lines: 1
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
