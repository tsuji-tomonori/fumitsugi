# 作成確定後の取得失敗で新たな作成要求を出さず、同条件だけで作成済み文書を開く。

検査項目 `tests/architecture/test_portal.py::test_document_create_recovery_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1500 len(functions) == len(names) → 4 == 4
L1512 path == "documents" and method == "POST" → ('documents' == 'documents'
L1539 pending == {"uncertain": True} and len(sent) == 1 → ({'uncertain': True} == {'uncertain': True}
L1543 len(sent) == 1 → 1 == 1
L1512 path == "documents" and method == "POST" → ('documents' == 'documents'
L1519 workspace and recover_created → (True and True)
L1546 pending["document"] == obj and len(sent) == 2 → ({'id': 'created'} == {'id': 'created'}
L1550 len(sent) == 2 and opened == ["created"] → (2 == 2 and ['created'] == ['created']
L1555 len(sent) == 2 → 2 == 2
L1519 workspace and recover_created → (True and True)
L1559 len(sent) == 2 and opened == ["created", "created"] → (2 == 2 and ['created', 'created'] == ['created', 'created']
L1560 state["view"]["intake"] == {"title": "合成"} → {'title': '合成'} == {'title': '合成'}
L1512 path == "documents" and method == "POST" → ('documents' == 'documents'
L1519 workspace and recover_created → (True and True)
L1563 len(sent) == 3 → 3 == 3
```
