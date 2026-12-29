# 許可演算・型・独立エラー・構文・資源上限・結合参照の評価を確認する。

検査項目 `tests/test_spreadsheet_formula.py::test_formula_evaluation_types_errors_resources`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'num..., 'value': 14} == {'kind': 'num..., 'value': 14}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'num..., 'value': 20} == {'kind': 'num..., 'value': 20}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'num... 'value': 512} == {'kind': 'num... 'value': 512}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'number', 'value': 4} == {'kind': 'number', 'value': 4}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'num..., 'value': -1} == {'kind': 'num..., 'value': -1}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'num...value': 0.625} == {'kind': 'num...value': 0.625}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'num... 'value': 103} == {'kind': 'num... 'value': 103}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'tex...ue': '001a"b'} == {'kind': 'tex...ue': '001a"b'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'tex... 'TRUEFALSE1'} == {'kind': 'tex... 'TRUEFALSE1'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'boo...value': False} == {'kind': 'boo...value': False}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'boo...value': False} == {'kind': 'boo...value': False}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#DIV/0!'} == {'kind': 'err...e': '#DIV/0!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...ue': '#NAME?'} == {'kind': 'err...ue': '#NAME?'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...ue': '#NAME?'} == {'kind': 'err...ue': '#NAME?'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#PARSE!'} == {'kind': 'err...e': '#PARSE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#PARSE!'} == {'kind': 'err...e': '#PARSE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#PARSE!'} == {'kind': 'err...e': '#PARSE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#PARSE!'} == {'kind': 'err...e': '#PARSE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#PARSE!'} == {'kind': 'err...e': '#PARSE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#PARSE!'} == {'kind': 'err...e': '#PARSE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...lue': '#REF!'} == {'kind': 'err...lue': '#REF!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...lue': '#REF!'} == {'kind': 'err...lue': '#REF!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...lue': '#NUM!'} == {'kind': 'err...lue': '#NUM!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...lue': '#NUM!'} == {'kind': 'err...lue': '#NUM!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...lue': '#NUM!'} == {'kind': 'err...lue': '#NUM!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...lue': '#NUM!'} == {'kind': 'err...lue': '#NUM!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...lue': '#NUM!'} == {'kind': 'err...lue': '#NUM!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...lue': '#NUM!'} == {'kind': 'err...lue': '#NUM!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#DIV/0!'} == {'kind': 'err...e': '#DIV/0!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'bla...'value': None} == {'kind': 'bla...'value': None}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'text', 'value': 'a'} == {'kind': 'text', 'value': 'a'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L88 equivalent(workbook.sheet) → True
L87 workbook.cell()["result"] == {"kind": kind, "value": value} → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L88 equivalent(workbook.sheet) → True
L108 workbook.cell()["result"]["value"] == expected → 6 == 6
L108 workbook.cell()["result"]["value"] == expected → 2 == 2
L108 workbook.cell()["result"]["value"] == expected → 4 == 4
L108 workbook.cell()["result"]["value"] == expected → 3 == 3
L108 workbook.cell()["result"]["value"] == expected → 2 == 2
L106 workbook.cell()["result"]["kind"] == "error" → 'error' == 'error'
期待した例外 FormulaLimit → 数式は2,000文字以内です。
L113 workbook.sheet == unchanged → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 FormulaLimit → 数式の構成要素が上限を超えました。
L113 workbook.sheet == unchanged → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 FormulaLimit → 数式の入れ子が上限を超えました。
L113 workbook.sheet == unchanged → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 FormulaLimit → 演算木の深さが上限を超えました。
L113 workbook.sheet == unchanged → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
期待した例外 FormulaProblem → 数式は=から始めてください。
期待した例外 FormulaLimit → 計算結果の文字数が上限を超えました。
期待した例外 FormulaProblem → 計算結果が数値範囲を超えました。
L127 workbook.cell()["result"]["value"] == 3 → 3 == 3
L130 workbook.cell()["result"]["value"] == 3 → 3 == 3
```
