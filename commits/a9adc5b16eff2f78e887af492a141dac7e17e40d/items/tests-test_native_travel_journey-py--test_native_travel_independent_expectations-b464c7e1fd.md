# 親の旅費明細6,500→7,000と別明細8,100→9,900を製品コードなしで独立算出する。

検査項目 `tests/test_native_travel_journey.py::test_native_travel_independent_expectations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L93 expected(first)["amounts"] == [2000, 3000, 1500] → [2000, 3000, 1500] == [2000, 3000, 1500]
L94 expected(first)["departments"] == {"営業": 3500, "開発": 3000} → {'営業': 3500, '開発': 3000} == {'営業': 3500, '開発': 3000}
L95 expected(first)["months"] == {"4月": 5000, "5月": 1500} → {'4月': 5000, '5月': 1500} == {'4月': 5000, '5月': 1500}
L96 expected(first)["total"] == 6500 → 6500 == 6500
L97 expected(first, True)["total"] == 7000 → 7000 == 7000
L98 expected(second)["amounts"] == [3000, 2400, 2700] → [3000, 2400, 2700] == [3000, 2400, 2700]
L99 expected(second)["total"] == 8100 → 8100 == 8100
L100 expected(second, True)["departments"] == {"営業": 7500, "開発": 2400} → {'営業': 7500, '開発': 2400} == {'営業': 7500, '開発': 2400}
L101 expected(second, True)["total"] == 9900 → 9900 == 9900
```
