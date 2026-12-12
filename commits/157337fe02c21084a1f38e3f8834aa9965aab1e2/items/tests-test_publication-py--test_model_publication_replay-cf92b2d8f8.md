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
L240 stored["published"] == revisions[published] → '9b1773dc73d7...7ec7c9ffa57e8' == '9b1773dc73d7...7ec7c9ffa57e8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9b1773dc73d...ec7c9ffa57e8'} == {'9b1773dc73d...ec7c9ffa57e8'}
L239 stored["draft"] == revisions[draft] → '54369ef18338...6c41cc644f661' == '54369ef18338...6c41cc644f661'
L240 stored["published"] == revisions[published] → '9b1773dc73d7...7ec7c9ffa57e8' == '9b1773dc73d7...7ec7c9ffa57e8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9b1773dc73d...ec7c9ffa57e8'} == {'9b1773dc73d...ec7c9ffa57e8'}
L239 stored["draft"] == revisions[draft] → '54369ef18338...6c41cc644f661' == '54369ef18338...6c41cc644f661'
L240 stored["published"] == revisions[published] → '9b1773dc73d7...7ec7c9ffa57e8' == '9b1773dc73d7...7ec7c9ffa57e8'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9b1773dc73d...ec7c9ffa57e8'} == {'9b1773dc73d...ec7c9ffa57e8'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '54369ef18338...6c41cc644f661' == '54369ef18338...6c41cc644f661'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'54369ef1833...ec7c9ffa57e8'} == {'54369ef1833...ec7c9ffa57e8'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '65f2c7a4a349...442b1f9f94847' == '65f2c7a4a349...442b1f9f94847'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65f2c7a4a34...42b1f9f94847'} == {'65f2c7a4a34...42b1f9f94847'}
L239 stored["draft"] == revisions[draft] → '3977af0885f8...05a7314886f5d' == '3977af0885f8...05a7314886f5d'
L240 stored["published"] == revisions[published] → '65f2c7a4a349...442b1f9f94847' == '65f2c7a4a349...442b1f9f94847'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65f2c7a4a34...42b1f9f94847'} == {'65f2c7a4a34...42b1f9f94847'}
L239 stored["draft"] == revisions[draft] → '3977af0885f8...05a7314886f5d' == '3977af0885f8...05a7314886f5d'
L240 stored["published"] == revisions[published] → '65f2c7a4a349...442b1f9f94847' == '65f2c7a4a349...442b1f9f94847'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65f2c7a4a34...42b1f9f94847'} == {'65f2c7a4a34...42b1f9f94847'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '65f2c7a4a349...442b1f9f94847' == '65f2c7a4a349...442b1f9f94847'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65f2c7a4a34...42b1f9f94847'} == {'65f2c7a4a34...42b1f9f94847'}
L239 stored["draft"] == revisions[draft] → '5f5ab66922c5...455f10a99579a' == '5f5ab66922c5...455f10a99579a'
L240 stored["published"] == revisions[published] → '65f2c7a4a349...442b1f9f94847' == '65f2c7a4a349...442b1f9f94847'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65f2c7a4a34...42b1f9f94847'} == {'65f2c7a4a34...42b1f9f94847'}
L239 stored["draft"] == revisions[draft] → '5f5ab66922c5...455f10a99579a' == '5f5ab66922c5...455f10a99579a'
L240 stored["published"] == revisions[published] → '65f2c7a4a349...442b1f9f94847' == '65f2c7a4a349...442b1f9f94847'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65f2c7a4a34...42b1f9f94847'} == {'65f2c7a4a34...42b1f9f94847'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5f5ab66922c5...455f10a99579a' == '5f5ab66922c5...455f10a99579a'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5f5ab66922c...42b1f9f94847'} == {'5f5ab66922c...42b1f9f94847'}
L239 stored["draft"] == revisions[draft] → '0dc57cee0aac...1f1d4daad917f' == '0dc57cee0aac...1f1d4daad917f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '0dc57cee0aac...1f1d4daad917f' == '0dc57cee0aac...1f1d4daad917f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '2a0f60d76c67...27e2c4022bf16' == '2a0f60d76c67...27e2c4022bf16'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '2a0f60d76c67...27e2c4022bf16' == '2a0f60d76c67...27e2c4022bf16'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
