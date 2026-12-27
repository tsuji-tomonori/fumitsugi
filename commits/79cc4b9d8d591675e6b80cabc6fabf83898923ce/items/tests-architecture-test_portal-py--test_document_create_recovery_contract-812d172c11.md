# 作成確定後の取得失敗で新たな作成要求を出さず、同条件だけで作成済み文書を開く。

検査項目 `tests/architecture/test_portal.py::test_document_create_recovery_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2082 len(functions) == len(names) → 4 == 4
L2094 path == "documents" and method == "POST" → ('documents' == 'documents'
L2121 pending == {"uncertain": True} and len(sent) == 1 → ({'uncertain': True} == {'uncertain': True}
L2125 len(sent) == 1 → 1 == 1
L2094 path == "documents" and method == "POST" → ('documents' == 'documents'
L2101 workspace and recover_created → (True and True)
L2128 pending["document"] == obj and len(sent) == 2 → ({'id': 'created'} == {'id': 'created'}
L2132 len(sent) == 2 and opened == ["created"] → (2 == 2 and ['created'] == ['created']
L2137 len(sent) == 2 → 2 == 2
L2101 workspace and recover_created → (True and True)
L2141 len(sent) == 2 and opened == ["created", "created"] → (2 == 2 and ['created', 'created'] == ['created', 'created']
L2142 state["view"]["intake"] == {"title": "合成"} → {'title': '合成'} == {'title': '合成'}
L2094 path == "documents" and method == "POST" → ('documents' == 'documents'
L2101 workspace and recover_created → (True and True)
L2145 len(sent) == 3 → 3 == 3
```
