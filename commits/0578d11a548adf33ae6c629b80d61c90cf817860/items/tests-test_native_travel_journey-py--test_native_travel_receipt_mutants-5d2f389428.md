# 式参照のずれ、古い集計、失われた罫線、誤った版と総計の参照ずれを、それぞれ証跡検査で拒否する。

検査項目 `tests/test_native_travel_journey.py::test_native_travel_receipt_mutants`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L107 check_measurements(honest) is None → None is None
期待した例外 ValueError → 旅費業務証跡: 式の参照・金額・範囲・結合が一致しません。
L124 check_measurements(honest) is None → None is None
期待した例外 ValueError → 旅費業務証跡: 古い集計、誤った月・部署集計または総計です。
L124 check_measurements(honest) is None → None is None
期待した例外 ValueError → 旅費業務証跡: 罫線が失われています。
L124 check_measurements(honest) is None → None is None
期待した例外 ValueError → 旅費業務証跡: 引用の版またはセル参照がずれています。
L124 check_measurements(honest) is None → None is None
期待した例外 ValueError → 旅費業務証跡: 検索・AI引用から開いた総計セルの版・位置・金額が一致しません。
L124 check_measurements(honest) is None → None is None
期待した例外 ValueError → 旅費業務証跡: 検索・AI引用から開いた総計セルの版・位置・金額が一致しません。
L124 check_measurements(honest) is None → None is None
期待した例外 ValueError → 旅費業務証跡: 検索・AI引用から開いた総計セルの版・位置・金額が一致しません。
L124 check_measurements(honest) is None → None is None
```
