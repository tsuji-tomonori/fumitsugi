# 仕様の成功応答・未認証・入力エラーがそろったときだけ、各テストへ移動できる。

検査項目 `tests/architecture/test_http_evidence.py::test_contract_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
L42 "(apis/demo.md)" in report → '(apis/demo.md)' in '# HTTP契約の検証結果\n\n必須の応答はOpenAPIの成功応答、全操作の401、更新競合のある操作の409、リクエスト本文を受け付ける操作の422。\n表には受入テストで実際に観測したその他の応答も掲載する。\n必須の401・...422 | ○ | [test_invalid_body](items/tests-test_http_contracts-py--test_invalid_body-POST--api-demo--77e8d2cee3.md) |\n'
L43 all(f"[{name}](items/" in report for name in names.values()) → True
期待した例外 ValueError → HTTP契約の観測結果が不足しています。
期待した例外 ValueError → 操作別に実行した検査式が不足または重複しています。
```
