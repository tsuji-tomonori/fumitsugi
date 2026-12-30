# 全変異の原本位置は実ソースで一意とし、複数の欠測や重複を全件報告して実行前に拒否する。

検査項目 `tests/architecture/test_mutation_runner_unit.py::test_mutation_anchor_preflight`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 変異対象が一意ではありません。
L118 "QA-1 one.py second: 原本の一致数 2" in message → 'QA-1 one.py second: 原本の一致数 2' in '変異対象が一意ではありません。\nQA-1 one.py second: 原本の一致数 2 (期待1・空文字不可)\nQA-2 one.py missing anchor: 原本の一致数 0 (期待1・空文字不可)\nQA-3 abs...ndError)\nQA-4 bad.py invalid encoding: 原本を読めません (UnicodeDecodeError)\nQA-5 one.py empty anchor: 原本の一致数 19 (期待1・空文字不可)'
L119 "QA-2 one.py missing anchor: 原本の一致数 0" in message → 'QA-2 one.py missing anchor: 原本の一致数 0' in '変異対象が一意ではありません。\nQA-1 one.py second: 原本の一致数 2 (期待1・空文字不可)\nQA-2 one.py missing anchor: 原本の一致数 0 (期待1・空文字不可)\nQA-3 abs...ndError)\nQA-4 bad.py invalid encoding: 原本を読めません (UnicodeDecodeError)\nQA-5 one.py empty anchor: 原本の一致数 19 (期待1・空文字不可)'
L120 "QA-3 absent.py missing source: 原本を読めません (FileNotFoundError)" in message → 'QA-3 absent.py missing source: 原本を読めません (FileNotFoundError)' in '変異対象が一意ではありません。\nQA-1 one.py second: 原本の一致数 2 (期待1・空文字不可)\nQA-2 one.py missing anchor: 原本の一致数 0 (期待1・空文字不可)\nQA-3 abs...ndError)\nQA-4 bad.py invalid encoding: 原本を読めません (UnicodeDecodeError)\nQA-5 one.py empty anchor: 原本の一致数 19 (期待1・空文字不可)'
L121 "QA-4 bad.py invalid encoding: 原本を読めません (UnicodeDecodeError)" in message → 'QA-4 bad.py invalid encoding: 原本を読めません (UnicodeDecodeError)' in '変異対象が一意ではありません。\nQA-1 one.py second: 原本の一致数 2 (期待1・空文字不可)\nQA-2 one.py missing anchor: 原本の一致数 0 (期待1・空文字不可)\nQA-3 abs...ndError)\nQA-4 bad.py invalid encoding: 原本を読めません (UnicodeDecodeError)\nQA-5 one.py empty anchor: 原本の一致数 19 (期待1・空文字不可)'
L122 "QA-5 one.py empty anchor:" in message → 'QA-5 one.py empty anchor:' in '変異対象が一意ではありません。\nQA-1 one.py second: 原本の一致数 2 (期待1・空文字不可)\nQA-2 one.py missing anchor: 原本の一致数 0 (期待1・空文字不可)\nQA-3 abs...ndError)\nQA-4 bad.py invalid encoding: 原本を読めません (UnicodeDecodeError)\nQA-5 one.py empty anchor: 原本の一致数 19 (期待1・空文字不可)'
L123 len(message.splitlines()) == len(cases) → 6 == 6
L124 "QA-1 one.py valid:" not in message → 'QA-1 one.py valid:' not in '変異対象が一意ではあり... (期待1・空文字不可)'
L125 source.read_bytes() == b"A = 1\nB = 2\nB = 2\n" → b'A = 1\nB = 2\nB = 2\n' == b'A = 1\nB = 2\nB = 2\n'
L126 unreadable.read_bytes() == b"\xff" → b'\xff' == b'\xff'
L127 report.read_bytes() == b"previous evidence" → b'previous evidence' == b'previous evidence'
```
