# 作成確定後の取得失敗で新たな作成要求を出さず、同条件だけで作成済み文書を開く。

検査項目 `tests/architecture/test_portal.py::test_document_create_recovery_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2157 len(functions) == len(names) → 4 == 4
L15 path.is_relative_to(FRONT.resolve()) and path.is_file() → (True and True)
L2169 path == "documents" and method == "POST" → ('documents' == 'documents'
期待した例外 ValueError → 文書作成の結果を確認できませんでした。作業版一覧をご確認ください。
L2198 pending == {"uncertain": True} and len(sent) == 1 → ({'uncertain': True} == {'uncertain': True}
期待した例外 ValueError → 文書作成の再実行を中止しました。入力内容を保持しています。
L2202 len(sent) == 1 → 1 == 1
L2169 path == "documents" and method == "POST" → ('documents' == 'documents'
L2176 workspace and recover_created → (True and True)
期待した例外 ValueError → 文書は作成済みです。同じ条件で文書を開き直してください。
L2205 pending["document"] == obj and len(sent) == 2 → ({'id': 'created'} == {'id': 'created'}
期待した例外 ValueError → 文書は作成済みです。元の条件で文書を開いてから設定を変更してください。
L2209 len(sent) == 2 and opened == ["created"] → (2 == 2 and ['created'] == ['created']
期待した例外 ValueError → 文書は作成済みです。元の条件で文書を開いてから設定を変更してください。
L2214 len(sent) == 2 → 2 == 2
L2176 workspace and recover_created → (True and True)
L2218 len(sent) == 2 and opened == ["created", "created"] → (2 == 2 and ['created', 'created'] == ['created', 'created']
L2219 state["view"]["intake"] == {"title": "合成"} → {'title': '合成'} == {'title': '合成'}
L2169 path == "documents" and method == "POST" → ('documents' == 'documents'
L2176 workspace and recover_created → (True and True)
L2222 len(sent) == 3 → 3 == 3
```
