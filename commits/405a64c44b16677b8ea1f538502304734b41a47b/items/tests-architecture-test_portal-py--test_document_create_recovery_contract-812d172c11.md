# 作成確定後の取得失敗で新たな作成要求を出さず、同条件だけで作成済み文書を開く。

検査項目 `tests/architecture/test_portal.py::test_document_create_recovery_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2181 len(functions) == len(names) → 4 == 4
L15 path.is_relative_to(FRONT.resolve()) and path.is_file() → (True and True)
L2193 path == "documents" and method == "POST" → ('documents' == 'documents'
期待した例外 ValueError → 文書作成の結果を確認できませんでした。作業版一覧をご確認ください。
L2222 pending == {"uncertain": True} and len(sent) == 1 → ({'uncertain': True} == {'uncertain': True}
期待した例外 ValueError → 文書作成の再実行を中止しました。入力内容を保持しています。
L2226 len(sent) == 1 → 1 == 1
L2193 path == "documents" and method == "POST" → ('documents' == 'documents'
L2200 workspace and recover_created → (True and True)
期待した例外 ValueError → 文書は作成済みです。同じ条件で文書を開き直してください。
L2229 pending["document"] == obj and len(sent) == 2 → ({'id': 'created'} == {'id': 'created'}
期待した例外 ValueError → 文書は作成済みです。元の条件で文書を開いてから設定を変更してください。
L2233 len(sent) == 2 and opened == ["created"] → (2 == 2 and ['created'] == ['created']
期待した例外 ValueError → 文書は作成済みです。元の条件で文書を開いてから設定を変更してください。
L2238 len(sent) == 2 → 2 == 2
L2200 workspace and recover_created → (True and True)
L2242 len(sent) == 2 and opened == ["created", "created"] → (2 == 2 and ['created', 'created'] == ['created', 'created']
L2243 state["view"]["intake"] == {"title": "合成"} → {'title': '合成'} == {'title': '合成'}
L2193 path == "documents" and method == "POST" → ('documents' == 'documents'
L2200 workspace and recover_created → (True and True)
L2246 len(sent) == 3 → 3 == 3
```
