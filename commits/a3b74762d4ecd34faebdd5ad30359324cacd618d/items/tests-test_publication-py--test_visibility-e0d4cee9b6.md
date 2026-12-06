# 閲覧権の取消が一覧・検索・添付・作業版に反映される。

検査項目 `tests/test_publication.py::test_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L95 wiki.listing()[0]["id"] == document["id"] → 'ab2bb69bffb1...f14cb9f6b8ed4' == 'ab2bb69bffb1...f14cb9f6b8ed4'
L97 len(list(wiki.evidence_sections())) == 1 → 1 == 1
L100 wiki.metrics(document["id"])["readers"] == 1 → 1 == 1
L102 wiki.listing() == wiki.listing(workspace=True) == [] → [] == []
L103 not list(wiki.evidence_sections()) → not []
期待した例外 Problem → 文書が見つかりません。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L112 any(e["kind"] == "閲覧" for e in wiki.metrics(document["id"], True)) → True
```
