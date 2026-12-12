# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a6154212db98...572a4ed90e76d' == 'a6154212db98...572a4ed90e76d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a6154212db9...72a4ed90e76d'} == {'a6154212db9...72a4ed90e76d'}
L239 stored["draft"] == revisions[draft] → '65e8d16b6ce1...1130d4a063c35' == '65e8d16b6ce1...1130d4a063c35'
L240 stored["published"] == revisions[published] → 'a6154212db98...572a4ed90e76d' == 'a6154212db98...572a4ed90e76d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a6154212db9...72a4ed90e76d'} == {'a6154212db9...72a4ed90e76d'}
L239 stored["draft"] == revisions[draft] → '65e8d16b6ce1...1130d4a063c35' == '65e8d16b6ce1...1130d4a063c35'
L240 stored["published"] == revisions[published] → 'a6154212db98...572a4ed90e76d' == 'a6154212db98...572a4ed90e76d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a6154212db9...72a4ed90e76d'} == {'a6154212db9...72a4ed90e76d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '65e8d16b6ce1...1130d4a063c35' == '65e8d16b6ce1...1130d4a063c35'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65e8d16b6ce...72a4ed90e76d'} == {'65e8d16b6ce...72a4ed90e76d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e068b122f0d3...dc959eb8ba90a' == 'e068b122f0d3...dc959eb8ba90a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e068b122f0d...c959eb8ba90a'} == {'e068b122f0d...c959eb8ba90a'}
L239 stored["draft"] == revisions[draft] → '513494bd93ce...e21795e8aa118' == '513494bd93ce...e21795e8aa118'
L240 stored["published"] == revisions[published] → 'e068b122f0d3...dc959eb8ba90a' == 'e068b122f0d3...dc959eb8ba90a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e068b122f0d...c959eb8ba90a'} == {'e068b122f0d...c959eb8ba90a'}
L239 stored["draft"] == revisions[draft] → '513494bd93ce...e21795e8aa118' == '513494bd93ce...e21795e8aa118'
L240 stored["published"] == revisions[published] → 'e068b122f0d3...dc959eb8ba90a' == 'e068b122f0d3...dc959eb8ba90a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e068b122f0d...c959eb8ba90a'} == {'e068b122f0d...c959eb8ba90a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e068b122f0d3...dc959eb8ba90a' == 'e068b122f0d3...dc959eb8ba90a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e068b122f0d...c959eb8ba90a'} == {'e068b122f0d...c959eb8ba90a'}
L239 stored["draft"] == revisions[draft] → '90112f1d2759...3e0f100db2b8f' == '90112f1d2759...3e0f100db2b8f'
L240 stored["published"] == revisions[published] → 'e068b122f0d3...dc959eb8ba90a' == 'e068b122f0d3...dc959eb8ba90a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e068b122f0d...c959eb8ba90a'} == {'e068b122f0d...c959eb8ba90a'}
L239 stored["draft"] == revisions[draft] → '90112f1d2759...3e0f100db2b8f' == '90112f1d2759...3e0f100db2b8f'
L240 stored["published"] == revisions[published] → 'e068b122f0d3...dc959eb8ba90a' == 'e068b122f0d3...dc959eb8ba90a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e068b122f0d...c959eb8ba90a'} == {'e068b122f0d...c959eb8ba90a'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '90112f1d2759...3e0f100db2b8f' == '90112f1d2759...3e0f100db2b8f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'90112f1d275...c959eb8ba90a'} == {'90112f1d275...c959eb8ba90a'}
L239 stored["draft"] == revisions[draft] → '626f6ec5b1d2...fb9dbcf0c70e4' == '626f6ec5b1d2...fb9dbcf0c70e4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '626f6ec5b1d2...fb9dbcf0c70e4' == '626f6ec5b1d2...fb9dbcf0c70e4'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '5c57b97e8609...3f9a7b5060fef' == '5c57b97e8609...3f9a7b5060fef'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '5c57b97e8609...3f9a7b5060fef' == '5c57b97e8609...3f9a7b5060fef'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
