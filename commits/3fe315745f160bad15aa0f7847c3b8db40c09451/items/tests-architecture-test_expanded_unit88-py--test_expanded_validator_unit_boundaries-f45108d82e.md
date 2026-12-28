# 検査元と実行された直接検査を照合し、不正な元・重複・未実行を拒否して、URL入力の制約欠落を検出する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_expanded_validator_unit_boundaries`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L444 expected["GET", "/api/groups/{key}/members", 422] >= {
        "GET-/api/groups/{key}/members-limit-0",
        "GET-/api/groups/{key}/members-offset-0",
    } → {'GET-/api/groups/{key}/members-limit-0', 'GET-/api/groups/{key}/members-limit-1', 'GET-/api/groups/{key}/members-limit-2', 'GET-/api/groups/{key}/members-offset-0'} >= {'GET-/api/groups/{key}/members-limit-0', 'GET-/api/groups/{key}/members-offset-0'}
L448 not constrained({"type": "string"}, True, "path") → not False
L449 constrained({"type": "string"}, True, "query") → True
L450 not constrained({"anyOf": [{"type": "string"}, {"type": "null"}]}, False, "query") → not False
L451 constrained({"anyOf": [{"type": "integer"}, {"type": "null"}]}, False, "query") → True
L452 constrained({"type": "string", "pattern": "^[0-9]+$"}, True, "path") → True
L455 refs.location_for(0) == ["query", "references", 0] → ['query', 'references', 0] == ['query', 'references', 0]
L456 refs.location_for(1) == ["query", "references"] → ['query', 'references'] == ['query', 'references']
L457 limits.location_for(0) == ["query", "limit"] → ['query', 'limit'] == ['query', 'limit']
期待した例外 ValueError → OpenAPIのURL入力制約と境界検査の差分があります。
期待した例外 ValueError → OpenAPIのURL入力制約と境界検査の差分があります。
L490 conditions.check_inventory(key, sources) == {"assertions": {3}, "expected_errors": {4}} → {'assertions'..._errors': {4}} == {'assertions'..._errors': {4}}
L491 conditions.check_inventory("fixture.py::test_async", sources) == {
        "assertions": {12},
        "expected_errors": set(),
    } → {'assertions'...rrors': set()} == {'assertions'...rrors': set()}
期待した例外 ValueError → 検査式の参照元が不正です: ../fixture.py::test_case
期待した例外 ValueError → 検査式の参照元が不正です: /tmp/fixture.py::test_case
期待した例外 ValueError → 検査式の参照元が不正です: fixture.txt::test_case
期待した例外 ValueError → 検査式の参照元がありません: fixture.py::test_missing
期待した例外 ValueError → 一行に複数の検査式があります: fixture.py::test_duplicate
期待した例外 ValueError → テスト収集失敗
期待した例外 ValueError → テスト識別子がありません。
期待した例外 ValueError → 実行計画と不一致: fixture.py::test_case[one]
期待した例外 ValueError → 実行計画と不一致: fixture.py::unknown
期待した例外 ValueError → 検査元と実行行が一致しません: fixture.py::test_case assertions [7]
L541 good["QA-001"]["status"] == "合格" and good["QA-002"]["status"] == "対象外" → ('\u5408\u683c' == '\u5408\u683c'
L542 good["QA-001"]["assertions"] == [{"test": key, "expected": [3], "missing": []}] → [{'test': 'fi...missing': []}] == [{'test': 'fi...missing': []}]
L543 good["QA-001"]["expected_errors"] == [{"test": key, "expected": [4], "missing": []}] → [{'test': 'fi...missing': []}] == [{'test': 'fi...missing': []}]
L546 conditions.summarize(records, plan, report)["QA-001"]["status"] == desired → '\u4e0d\u5408\u683c' == '\u4e0d\u5408\u683c'
L546 conditions.summarize(records, plan, report)["QA-001"]["status"] == desired → '\u672a\u5b9f\u884c' == '\u672a\u5b9f\u884c'
期待した例外 SystemExit → 受入条件に未達があります。
L556 failed["source"] == source and failed["attempt"] == 2 → ({'sha': 'ffff...ffffffffffff'} == {'sha': 'ffff...ffffffffffff'}
L557 failed["conditions"]["QA-001"]["status"] == "検査式未実行" → '\u691c\u67fb...a\u5b9f\u884c' == '\u691c\u67fb...a\u5b9f\u884c'
L559 "検査式未実行 [3]" in printed and "例外検査未実行 [4]" in printed → ('検査式未実行 [3]' in 'QA-001 fixture.py::test_case: 検査式未実行 [3]\nQA-001 fixture.py::test_case: 例外検査未実行 [4]\n' and '例外検査未実行 [4]' in 'QA-001 fixture.py::test_case: 検査式未実行 [3]\nQA-001 fixture.py::test_case: 例外検査未実行 [4]\n')
L563 actual == {"source": source, "attempt": 2, "conditions": good} → {'source': {'...s': [], ...}}} == {'source': {'...s': [], ...}}}
```
