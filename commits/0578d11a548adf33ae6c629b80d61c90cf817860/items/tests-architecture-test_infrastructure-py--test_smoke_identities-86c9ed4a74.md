# 環境に閉じた専用利用者を通知なしで作成し、この実行が作った本人だけを削除する。

検査項目 `tests/architecture/test_infrastructure.py::test_smoke_identities`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L476 args["MessageAction"] == "SUPPRESS" and args["UserPoolId"] == "test-pool" → ('SUPPRESS' == 'SUPPRESS'
L477 args["Username"] == result["username"] and args["Username"].endswith("@example.invalid") → ('fumitsugi-e2...ample.invalid' == 'fumitsugi-e2...ample.invalid'
期待した例外 ValueError → 検証利用者が一致しません。
期待した例外 ValueError → 検証実行IDが不正です。
L483 index.handler({**event, "action": "remove", "id": result["id"]}, None) == {"removed": True} → {'removed': True} == {'removed': True}
```
