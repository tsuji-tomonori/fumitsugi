# 非表示・範囲外・他表を除外し、内参照式だけ再配置、外参照は既表示値に固定する。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_visible_projection_and_formula_scope`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L89 p["rows"] == [0, 1, 3, 4, 5, 6] and p["columns"] == [0, 1, 3] → ([0, 1, 3, 4, 5, 6] == [0, 1, 3, 4, 5, 6]
L90 p["cells"][(3, 1)]["formula"] == "=SUM(B2,B3)" → '=SUM(B2,B3)' == '=SUM(B2,B3)'
L91 p["cells"][(3, 1)]["input"]["value"] == 9 → 9 == 9
L93 p["cells"][loc]["input"]["value"] == expected and "formula" not in p["cells"][loc] → (777 == 777 and 'formula' not in {'input': {'kind': 'number', 'value': 777}})
L93 p["cells"][loc]["input"]["value"] == expected and "formula" not in p["cells"][loc] → (99 == 99 and 'formula' not in {'input': {'kind': 'number', 'value': 99}})
L93 p["cells"][loc]["input"]["value"] == expected and "formula" not in p["cells"][loc] → (50 == 50 and 'formula' not in {'input': {'kind': 'number', 'value': 50}})
L94 "秘密行" not in str(p) and "秘密列" not in str(p) → ('秘密行' not in "{'table': '...。表示済み値に固定']}"
L95 p["merges"] == [(4, 4, 0, 1)] → [(4, 4, 0, 1)] == [(4, 4, 0, 1)]
L96 exp.projection(b, tid, sid, "A1:D7", preserve_formulas=False)["cells"][(3, 1)].get("formula") is None → None is None
L97 b == prior → {'format_vers...f5ca3c7932'}]} == {'format_vers...f5ca3c7932'}]}
L110 exp.formula_for_range("=SUM(A1:B2)", {0: 0, 1: 1}, {0: 0, 1: 1}) == "=SUM(A1:B2)" → '=SUM(A1:B2)' == '=SUM(A1:B2)'
```
