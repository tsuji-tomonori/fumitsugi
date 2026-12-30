# 閲覧権の取消が一覧・検索・添付・作業版に反映される。

検査項目 `tests/test_publication.py::test_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L130 wiki.listing()[0]["id"] == document["id"] → '03e40335f1bb...1a842e5cae459' == '03e40335f1bb...1a842e5cae459'
L132 len(list(wiki.evidence_sections())) == 1 → 1 == 1
L135 wiki.metrics(document["id"])["readers"] == 1 → 1 == 1
L137 wiki.listing() == wiki.listing(workspace=True) == [] → [] == []
L138 not list(wiki.evidence_sections()) → not []
期待した例外 Problem → 文書が見つかりません。
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L147 any(e["kind"] == "閲覧" for e in wiki.metrics(document["id"], True)) → True
```
