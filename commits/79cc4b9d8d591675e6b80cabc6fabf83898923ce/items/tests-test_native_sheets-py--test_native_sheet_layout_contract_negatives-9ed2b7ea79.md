# 配置形式・初期可視ID・重複ID・削除履歴・旧クライアントの喪失を拒否する。

検査項目 `tests/test_native_sheets.py::test_native_sheet_layout_contract_negatives`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L378 old.get("layout_version") is None → None is None
L400 layout.move(many, identifier, -1) == many → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
L401 layout.move(many, "s8", 1) == many → {'id': 'aaaaa...sion': 1, ...} == {'id': 'aaaaa...sion': 1, ...}
```
