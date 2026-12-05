# 運用担当者は旧版・新版の監査を文書別に取得でき、削除したレコードのキャッシュを再利用しない。

検査項目 `tests/test_storage.py::test_store_records`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L142 {row["id"] for row in db.document_audit("doc")} == {ids[0], ids[2]} → {'old-1', 'z/doc/3'} == {'old-1', 'z/doc/3'}
L144 db.get(kind, "one") is None → None is None
L147 db.get(kind, "one")["edited"] → True
L149 db.get(kind, "one") is None → None is None
L144 db.get(kind, "one") is None → None is None
L147 db.get(kind, "one")["edited"] → True
L149 db.get(kind, "one") is None → None is None
L152 objects.read("one") == {"title": "本文"} → {'title': '本文'} == {'title': '本文'}
```
