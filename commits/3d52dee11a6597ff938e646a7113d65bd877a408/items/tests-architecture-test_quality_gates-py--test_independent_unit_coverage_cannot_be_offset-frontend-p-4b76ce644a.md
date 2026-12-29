# 同じパッケージが合格しても、規程判定・文書取込み・網羅率検査器の単体計測が下限未満・未取得なら拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_independent_unit_coverage_cannot_be_offset[frontend-packages/frontend/src/web_app/actions/markdown_import.py-branch-84]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2664 verify_measurements(report, limits, expected, is_unit=True)[package][metric] == (100 + covered, 200) → (184, 200) == (184, 200)
期待した例外 ValueError → packages/frontend/src/web_app/actions/markdown_import.py branch: 84/100 が 85％を下回っています。
L2668 verify_measurements(report, limits, expected, independent={target}, is_unit=True)[package][
        "branch"
    ] == (
        185,
        200,
    ) → (185, 200) == (185, 200)
期待した例外 ValueError → frontend branch: 168/200 が 85％を下回っています。
期待した例外 ValueError → 独立単体計測の対象がありません: packages/frontend/src/web_app/actions/markdown_import.py
期待した例外 ValueError → frontend: 測定値がありません。
期待した例外 ValueError → 単体パッケージの計測範囲外: packages/model/encoder/handler.py
期待した例外 ValueError → backend line: 179/200 が 90％を下回っています。
L2708 str(caught.value).splitlines() == [
        "backend line: 179/200 が 90％を下回っています。",
        "backend branch: 169/200 が 85％を下回っています。",
        f"{backend} line: 79/100 が 90％を下回っています。",
        f"{backend} branch: 69/100 が 85％を下回っています。",
        f"{frontend} line: 89/100 が 90％を下回っています。",
        f"{frontend} branch: 84/100 が 85％を下回っています。",
    ] → ['backend lin...85％を下回っています。'] == ['backend lin...85％を下回っています。']
期待した例外 ValueError → fixture line: 89/100 が 90％を下回っています。
L2719 str(single.value) == "fixture line: 89/100 が 90％を下回っています。" → 'fixture line...e\u3059\u3002' == 'fixture line...e\u3059\u3002'
期待した例外 ValueError → fixture line: 測定の分母がありません。
L2722 str(both.value).splitlines() == [
        "fixture line: 測定の分母がありません。",
        "fixture branch: 84/100 が 85％を下回っています。",
    ] → ['fixture lin...85％を下回っています。'] == ['fixture lin...85％を下回っています。']
```
