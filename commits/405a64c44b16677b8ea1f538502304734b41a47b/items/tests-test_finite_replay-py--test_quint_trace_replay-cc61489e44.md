# 検証者は名前付きの閲覧、公開、競合操作を別DBで確定し、Quintの各段階と独立例に照合できる。

検査項目 `tests/test_finite_replay.py::test_quint_trace_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L105 traces == plan() → [{'model': 'a... 3, 0]]}, ...] == [{'model': 'a... 3, 0]]}, ...]
L112 actual == case["states"] → [['NoneYet', ...'Pending', 3]] == [['NoneYet', ...'Pending', 3]]
L112 actual == case["states"] → [['NoneYet', ...'Pending', 4]] == [['NoneYet', ...'Pending', 4]]
L112 actual == case["states"] → [['pending', ...roved', 1, 1]] == [['pending', ...roved', 1, 1]]
L112 actual == case["states"] → [['pending', ...urned', 1, 1]] == [['pending', ...urned', 1, 1]]
L112 actual == case["states"] → [[0, 0, 0], [...1], [2, 0, 0]] == [[0, 0, 0], [...1], [2, 0, 0]]
L112 actual == case["states"] → [[0, 0, 0], [...0], [1, 3, 0]] == [[0, 0, 0], [...0], [1, 3, 0]]
L112 actual == case["states"] → [[0, 0, 0], [...1], [0, 2, 0]] == [[0, 0, 0], [...1], [0, 2, 0]]
L114 observed == plan() → [{'model': 'a... 3, 0]]}, ...] == [{'model': 'a... 3, 0]]}, ...]
```
