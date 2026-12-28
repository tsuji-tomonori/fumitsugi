# 検証者は実装だけ・変換器だけの条件削除、バインドの取違え、未知構文、旧スキーマを拒否できる。

検査項目 `tests/architecture/test_sql_meaning.py::test_sql_model_errors`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 主キーまたは型・NULL制約の異なるスキーマは未対応です。
期待した例外 ValueError → 未対応のSQLです。
期待した例外 ValueError → SQL条件・バインド順・個数が異なります。point
期待した例外 ValueError → 未対応のSQL条件です。
期待した例外 ValueError → 未対応のSQL条件です。
期待した例外 ValueError → バインド対象が異なります。
期待した例外 ValueError → ドライバーのバインド記号が異なります。
期待した例外 ValueError → 未対応のSQL条件です。
期待した例外 ValueError → ドライバーのバインド記号が異なります。
期待した例外 ValueError → SQL条件・バインド順・個数が異なります。replaceEntry
期待した例外 ValueError → SQL条件・バインド順・個数が異なります。replaceEntry
期待した例外 ValueError → SQL条件・バインド順・個数が異なります。candidates
L96 stale["actual"]["count"] == 1 and stale["actual"] != db.expected("stale") → (1 == 1 and {'status': 'ok', 'count': 1, 'rows': [{'kind': 'doc', 'key': 'a', 'version': 4, 'payload': {'id': 'a'}}, {'kind': 'doc...'viewers': ['elsewhere']}}, {'kind': 'doc', 'key': 'f', 'version': 4, 'payload': {'id': 'f', 'viewers': 'team'}}, ...]} != {'status': 'conflict', 'rows': [{'kind': 'doc', 'key': 'a', 'version': 4, 'payload': {'id': 'a'}}, {'kind': 'doc', 'ke...'elsewhere']}}, {'kind'
期待した例外 ValueError → 操作・引数の取違えです。current
期待した例外 ValueError → 実DB・SQL変換・独立例が不一致です。same-id
期待した例外 ValueError → SQL条件・バインド順・個数が異なります。replaceEntry
期待した例外 ValueError → 操作・引数の取違えです。specific
期待した例外 ValueError → zip() argument 2 is shorter than argument 1
期待した例外 ValueError → 操作・引数の取違えです。specific
期待した例外 ValueError → 独立例が初期行と不整合です。
```
