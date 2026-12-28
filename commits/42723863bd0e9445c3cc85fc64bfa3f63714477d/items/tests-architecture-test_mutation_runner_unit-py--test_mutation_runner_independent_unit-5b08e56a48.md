# 変異実行器は新しい隔離コピーの正常→指定assert失敗を実pytestで観測し、別失敗・欠測を拒否する。

検査項目 `tests/architecture/test_mutation_runner_unit.py::test_mutation_runner_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L39 original.read_text() == "VALUE = 2\n" → 'VALUE = 2\n' == 'VALUE = 2\n'
L40 shared.read_text() == "EXPECTED = 2\n" → 'EXPECTED = 2\n' == 'EXPECTED = 2\n'
L43 receipt["condition"] == "QA-114" and receipt["node"] == node → ('QA-114' == 'QA-114'
L44 receipt["baseline"] == "成功" and receipt["mutation"] == "検出" → ('\u6210\u529f' == '\u6210\u529f'
L45 receipt["comparison"] == {"issue": 97, "case": node, "observation": "値は2", "preserved": 0} → {'issue': 97,...preserved': 0} == {'issue': 97,...preserved': 0}
L46 receipt["fixture_scores"]["観測点照合"]["false_accept"] == 0 → 0 == 0
L47 "検出 QA-114" in capsys.readouterr().out → '検出 QA-114' in '検出 QA-114 test_counter 値は2\n'
期待した例外 RuntimeError → tests/test_demo.py::test_counter 値は3: 生存・期待した検査式の失敗ではない
期待した例外 RuntimeError → tests/test_demo.py::test_counter : 変更前の検査に失敗
期待した例外 RuntimeError → tests/test_demo.py::missing : 実行件数
期待した例外 ValueError → 変異対象が一意ではありません。
L60 json.loads(report.read_text()) == [receipt] → [{'condition'...': '成功', ...}] == [{'condition'...': '成功', ...}]
L61 Path("packages/tools/source.py").read_text() == "X = 1\n" → 'X = 1\n' == 'X = 1\n'
期待した例外 FileNotFoundError → [Errno 2] No such file or directory: 'packages/frontend/src'
L71 json.loads(report.read_text()) == [receipt] → [{'condition'...': '成功', ...}] == [{'condition'...': '成功', ...}]
L72 shared.read_text() == "EXPECTED = 2\n" → 'EXPECTED = 2\n' == 'EXPECTED = 2\n'
```
