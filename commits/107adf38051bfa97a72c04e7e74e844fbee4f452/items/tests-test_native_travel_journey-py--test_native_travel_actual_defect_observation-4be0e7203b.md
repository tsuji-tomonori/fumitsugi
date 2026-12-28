# 実表の式参照・古い確定計算値・罫線を壊した場合、製品と独立した検査はその欠陥を検出する。

検査項目 `tests/test_native_travel_journey.py::test_native_travel_actual_defect_observation`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L222 "|残す|値|" in text → '|残す|値|' in '## 旅費\n<!--表計算:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/3447e5ed4a8a4a42923fdbf9e24f159e-->\n## 既存\n|残す|値|\n|---|---|\n|元文|2|'
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 1500] == [2000, 3000, 1500]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 6500 == 6500
L249 observed == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
期待した例外 AssertionError → assert ['=C2*D2', '=C3*D3', '=C3*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
期待した例外 AssertionError → assert [2000, 3000, 1500] == [2000, 3000, 2000]
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 1500] == [2000, 3000, 1500]
期待した例外 AssertionError → assert 'solid' == 'double'
```
