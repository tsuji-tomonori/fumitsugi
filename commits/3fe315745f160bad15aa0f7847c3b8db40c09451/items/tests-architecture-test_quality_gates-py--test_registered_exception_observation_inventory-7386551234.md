# 受入条件の直接検査は正本と実観測位置へ接続し、例外観測を迂回した条件や直接検査なしを拒否する。

検査項目 `tests/architecture/test_quality_gates.py::test_registered_exception_observation_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L4203 set(key.split("::")[-1] for key in actual) == registered → {'test_accept..._access', ...} == {'test_accept..._access', ...}
L4204 len(registered) == len(actual) → 657 == 657
L4207 all(any(record.values()) for record in inventories.values()) → True
L4208 (
        len(
            inventories["tests/test_native_travel_journey.py::test_native_travel_real_grid_and_derived"][
                "assertions"
            ]
        )
        == 5
    ) → 5 == 5
期待した例外 ValueError → 期待例外の実観測にexpected_errorを使用してください: test_raw:3
期待した例外 ValueError → 期待例外の実観測にexpected_errorを使用してください: test_raw:3
期待した例外 ValueError → 期待例外の実観測にexpected_errorを使用してください: test_raw:3
期待した例外 ValueError → 期待例外の実観測にexpected_errorを使用してください: test_raw:3
期待した例外 ValueError → 期待例外の実観測にexpected_errorを使用してください: test_raw:3
期待した例外 ValueError → 期待例外の実観測にexpected_errorを使用してください: test_raw:2
期待した例外 ValueError → 期待例外の観測fixtureがありません: test_raw:2
期待した例外 ValueError → 直接検査の実観測点がありません: helper_only.py::test_raw
L4263 check_inventory("recorded.py::test_raw", {}) == {"assertions": {6}, "expected_errors": {4}} → {'assertions'..._errors': {4}} == {'assertions'..._errors': {4}}
```
