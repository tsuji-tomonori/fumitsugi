# 実pytestで未到達の直接検査を拒み、補助関数の同じ行や期待例外を混同しない。

検査項目 `tests/architecture/test_quality_gates.py::test_assertion_execution[numbers1-missing1]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L240 len(cases) == 3 and all(case.find("failure") is None for case in cases) → (3 == 3 and True)
L242 all(
        any(prop.get("value", "").startswith("L10 number > 0") for prop in c.findall(helper)) for c in cases[:2]
    ) → True
L245 any("期待した例外" in prop.get("value", "") for prop in cases[2].findall(helper)) → True
L250 rows["branch"]["status"] == ("検査式未実行" if missing else "合格") → '\u691c\u67fb...a\u5b9f\u884c' == '\u691c\u67fb...a\u5b9f\u884c'
L251 rows["branch"]["assertions"] == [
        {"test": "test_fixture.py::test_branch", "expected": [8, 10], "missing": missing}
    ] → [{'test': 'te...ssing': [10]}] == [{'test': 'te...ssing': [10]}]
L254 rows["expected"]["status"] == "合格" and not rows["expected"]["assertions"][0]["expected"] → ('\u5408\u683c' == '\u5408\u683c'
```
