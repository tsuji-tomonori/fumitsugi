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
L32 "(apis/demo.md)" in report → '(apis/demo.md)' in '# HTTP契約の検証結果\n\n必須の応答はOpenAPIの成功応答、全操作の401、更新競合のある操作の409、リクエスト本文を受け付ける操作の422。\n表には受入テストで実際に観測したその他の応答も掲載する。\n\n| API...md) |\n| [POST `/api/demo`](apis/demo.md) | 422 | ○ | [test_422](items/tests-test_demo-py--test_422-d18955dd40.md) |\n'
L33 all(f"[test_{status}](items/" in report for status in (201, 401, 422)) → True
```
