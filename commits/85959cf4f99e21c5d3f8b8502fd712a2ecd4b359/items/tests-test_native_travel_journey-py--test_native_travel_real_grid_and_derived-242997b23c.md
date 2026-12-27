# 実際の編集モデルで表変換・結合・罫線・式の複製・月別部署別集計・グラフの再計算が独立期待に一致する。

検査項目 `tests/test_native_travel_journey.py::test_native_travel_real_grid_and_derived`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L216 "|残す|値|" in text → '|残す|値|' in '## 旅費\n<!--表計算:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/2cbd9b1de4a94b6d95d1672059c63889-->\n## 既存\n|残す|値|\n|---|---|\n|元文|2|'
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 1500] == [2000, 3000, 1500]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 6500 == 6500
L243 observed == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L274 actual_calculation(book, before) == derived_expectations(before) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 1500}, ...}
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 2000] == [2000, 3000, 2000]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 7000 == 7000
L243 observed == values["departments"] → {'営業': 4000, '開発': 3000} == {'営業': 4000, '開発': 3000}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 4000, '開発': 3000} == {'営業': 4000, '開発': 3000}
L278 actual_calculation(updated, after) == derived_expectations(after) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 2000}, ...}
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 1500] == [2000, 3000, 1500]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 6500 == 6500
L243 observed == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L279 actual_calculation(old, before) == derived_expectations(before) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 1500}, ...}
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 1500] == [2000, 3000, 1500]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 6500 == 6500
L243 observed == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L281 actual_calculation({**book, "tables": [grid.table]}, before) == derived_expectations(before) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 1500}, ...}
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 2000] == [2000, 3000, 2000]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 7000 == 7000
L243 observed == values["departments"] → {'営業': 4000, '開発': 3000} == {'営業': 4000, '開発': 3000}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 4000, '開発': 3000} == {'営業': 4000, '開発': 3000}
L283 actual_calculation({**book, "tables": [grid.table]}, after) == derived_expectations(after) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 2000}, ...}
L216 "|残す|値|" in text → '|残す|値|' in '## 旅費\n<!--表計算:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/2fca79b0eb1342b898fb820871b3c5b4-->\n## 既存\n|残す|値|\n|---|---|\n|元文|2|'
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 2700] == [3000, 2400, 2700]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 8100 == 8100
L243 observed == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L274 actual_calculation(book, before) == derived_expectations(before) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 2700}, ...}
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 4500] == [3000, 2400, 4500]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 9900 == 9900
L243 observed == values["departments"] → {'営業': 7500, '開発': 2400} == {'営業': 7500, '開発': 2400}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 7500, '開発': 2400} == {'営業': 7500, '開発': 2400}
L278 actual_calculation(updated, after) == derived_expectations(after) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 4500}, ...}
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 2700] == [3000, 2400, 2700]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 8100 == 8100
L243 observed == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L279 actual_calculation(old, before) == derived_expectations(before) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 2700}, ...}
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 2700] == [3000, 2400, 2700]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 8100 == 8100
L243 observed == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L281 actual_calculation({**book, "tables": [grid.table]}, before) == derived_expectations(before) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 2700}, ...}
L234 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L235 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 4500] == [3000, 2400, 4500]
L237 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L238 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L239 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L241 pivot["matrix"][-1][-1]["value"] == values["total"] → 9900 == 9900
L243 observed == values["departments"] → {'営業': 7500, '開発': 2400} == {'営業': 7500, '開発': 2400}
L245 {x["label"].removeprefix("text:"): x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 7500, '開発': 2400} == {'営業': 7500, '開発': 2400}
L283 actual_calculation({**book, "tables": [grid.table]}, after) == derived_expectations(after) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 4500}, ...}
```
