# 運用担当者は旧版・新版の監査を文書別に取得でき、削除したレコードのキャッシュを再利用しない。

検査項目 `tests/test_storage.py::test_store_records`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L347 {row["id"] for row in db.document_audit("doc")} == {ids[0], ids[2]} → {'old-1', 'z/doc/3'} == {'old-1', 'z/doc/3'}
L349 db.get(kind, "one") is None → None is None
L352 db.get(kind, "one")["edited"] → True
L354 db.get(kind, "one") is None → None is None
L349 db.get(kind, "one") is None → None is None
L352 db.get(kind, "one")["edited"] → True
L354 db.get(kind, "one") is None → None is None
L357 objects.read("one") == {"title": "本文"} → {'title': '本文'} == {'title': '本文'}
```
