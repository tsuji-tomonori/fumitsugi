# 実際の編集モデルで表変換・結合・罫線・式の複製・月別部署別集計・グラフの再計算が独立期待に一致する。

検査項目 `tests/test_native_travel_journey.py::test_native_travel_real_grid_and_derived`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L222 "|残す|値|" in text → '|残す|値|' in '## 旅費\n<!--表計算:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/9701fae57993452e94282da0e707fcde-->\n## 既存\n|残す|値|\n|---|---|\n|元文|2|'
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 1500] == [2000, 3000, 1500]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 6500 == 6500
L249 observed == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L280 actual_calculation(book, before) == derived_expectations(before) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 1500}, ...}
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 2000] == [2000, 3000, 2000]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 7000 == 7000
L249 observed == values["departments"] → {'営業': 4000, '開発': 3000} == {'営業': 4000, '開発': 3000}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 4000, '開発': 3000} == {'営業': 4000, '開発': 3000}
L284 actual_calculation(updated, after) == derived_expectations(after) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 2000}, ...}
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 1500] == [2000, 3000, 1500]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 6500 == 6500
L249 observed == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L285 actual_calculation(old, before) == derived_expectations(before) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 1500}, ...}
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 1500] == [2000, 3000, 1500]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 6500 == 6500
L249 observed == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L287 actual_calculation({**book, "tables": [grid.table]}, before) == derived_expectations(before) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 1500}, ...}
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [2000, 3000, 2000] == [2000, 3000, 2000]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 7000 == 7000
L249 observed == values["departments"] → {'営業': 4000, '開発': 3000} == {'営業': 4000, '開発': 3000}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 4000, '開発': 3000} == {'営業': 4000, '開発': 3000}
L289 actual_calculation({**book, "tables": [grid.table]}, after) == derived_expectations(after) → {'amounts': [...': 3000}, ...} == {'amounts': [...': 2000}, ...}
L222 "|残す|値|" in text → '|残す|値|' in '## 旅費\n<!--表計算:aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/d21172f498284a6fa343848498042d60-->\n## 既存\n|残す|値|\n|---|---|\n|元文|2|'
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 2700] == [3000, 2400, 2700]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 8100 == 8100
L249 observed == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L280 actual_calculation(book, before) == derived_expectations(before) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 2700}, ...}
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 4500] == [3000, 2400, 4500]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 9900 == 9900
L249 observed == values["departments"] → {'営業': 7500, '開発': 2400} == {'営業': 7500, '開発': 2400}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 7500, '開発': 2400} == {'営業': 7500, '開発': 2400}
L284 actual_calculation(updated, after) == derived_expectations(after) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 4500}, ...}
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 2700] == [3000, 2400, 2700]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 8100 == 8100
L249 observed == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L285 actual_calculation(old, before) == derived_expectations(before) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 2700}, ...}
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 2700] == [3000, 2400, 2700]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 8100 == 8100
L249 observed == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 5700, '開発': 2400} == {'営業': 5700, '開発': 2400}
L287 actual_calculation({**book, "tables": [grid.table]}, before) == derived_expectations(before) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 2700}, ...}
L240 [cells[(r, 4)]["formula"] for r in (1, 2, 3)] == ["=C2*D2", "=C3*D3", "=C4*D4"] → ['=C2*D2', '=C3*D3', '=C4*D4'] == ['=C2*D2', '=C3*D3', '=C4*D4']
L241 [cells[(r, 4)]["result"]["value"] for r in (1, 2, 3)] == values["amounts"] → [3000, 2400, 4500] == [3000, 2400, 4500]
L243 edges.line(0, 0, "top")["line"] == "double" → 'double' == 'double'
L244 edges.line(1, 0, "right")["line"] == "dotted" → 'dotted' == 'dotted'
L245 edges.line(10, 0, "bottom")["color"] == "#223366" → '#223366' == '#223366'
L247 pivot["matrix"][-1][-1]["value"] == values["total"] → 9900 == 9900
L249 observed == values["departments"] → {'営業': 7500, '開発': 2400} == {'営業': 7500, '開発': 2400}
L251 {x["label"]: x["values"][0] for x in chart["items"]} == values["departments"] → {'営業': 7500, '開発': 2400} == {'営業': 7500, '開発': 2400}
L289 actual_calculation({**book, "tables": [grid.table]}, after) == derived_expectations(after) → {'amounts': [...': 2400}, ...} == {'amounts': [...': 4500}, ...}
```
