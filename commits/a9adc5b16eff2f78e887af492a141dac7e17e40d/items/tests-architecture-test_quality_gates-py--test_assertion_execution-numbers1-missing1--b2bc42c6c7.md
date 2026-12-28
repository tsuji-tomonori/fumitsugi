# 実pytestで未到達の直接検査を拒み、補助関数の同じ行や期待例外を混同しない。

検査項目 `tests/architecture/test_quality_gates.py::test_assertion_execution[numbers1-missing1]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L305 len(cases) == 4 and all(case.find("failure") is None for case in cases) → (4 == 4 and True)
L307 all(
        any(prop.get("value", "").startswith("L10 number > 0") for prop in c.findall(helper)) for c in cases[:2]
    ) → True
L310 any("期待した例外" in prop.get("value", "") for prop in cases[2].findall(helper)) → True
L315 rows["branch"]["status"] == ("検査式未実行" if missing else "合格") → '\u691c\u67fb...a\u5b9f\u884c' == '\u691c\u67fb...a\u5b9f\u884c'
L316 rows["branch"]["assertions"] == [
        {"test": "test_fixture.py::test_branch", "expected": [8, 10], "missing": missing}
    ] → [{'test': 'te...ssing': [10]}] == [{'test': 'te...ssing': [10]}]
L319 rows["expected"]["status"] == ("検査式未実行" if missing else "合格") → '\u691c\u67fb...a\u5b9f\u884c' == '\u691c\u67fb...a\u5b9f\u884c'
L320 not rows["expected"]["assertions"][0]["expected"] → not []
L321 rows["expected"]["expected_errors"] == [
        {"test": "test_fixture.py::test_expected", "expected": [14, 17], "missing": [17] if missing else []}
    ] → [{'test': 'te...ssing': [17]}] == [{'test': 'te...ssing': [17]}]
L324 [
        prop.get("value") for prop in cases[2].findall('./properties/property[@name="expected_error_line"]')
    ] == ["14", "14"] → ['14', '14'] == ['14', '14']
```
