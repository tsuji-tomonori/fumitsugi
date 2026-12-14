# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b678f76c1054...25c049fe1357b' == 'b678f76c1054...25c049fe1357b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b678f76c105...5c049fe1357b'} == {'b678f76c105...5c049fe1357b'}
L246 stored["draft"] == revisions[draft] → '2f2ded29054c...b5220e026be8f' == '2f2ded29054c...b5220e026be8f'
L247 stored["published"] == revisions[published] → 'b678f76c1054...25c049fe1357b' == 'b678f76c1054...25c049fe1357b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b678f76c105...5c049fe1357b'} == {'b678f76c105...5c049fe1357b'}
L246 stored["draft"] == revisions[draft] → '2f2ded29054c...b5220e026be8f' == '2f2ded29054c...b5220e026be8f'
L247 stored["published"] == revisions[published] → 'b678f76c1054...25c049fe1357b' == 'b678f76c1054...25c049fe1357b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b678f76c105...5c049fe1357b'} == {'b678f76c105...5c049fe1357b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2f2ded29054c...b5220e026be8f' == '2f2ded29054c...b5220e026be8f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2f2ded29054...5c049fe1357b'} == {'2f2ded29054...5c049fe1357b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0431b87558b5...89dbacea8862b' == '0431b87558b5...89dbacea8862b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0431b87558b...9dbacea8862b'} == {'0431b87558b...9dbacea8862b'}
L246 stored["draft"] == revisions[draft] → 'e1d377d582b8...758e17f98a896' == 'e1d377d582b8...758e17f98a896'
L247 stored["published"] == revisions[published] → '0431b87558b5...89dbacea8862b' == '0431b87558b5...89dbacea8862b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0431b87558b...9dbacea8862b'} == {'0431b87558b...9dbacea8862b'}
L246 stored["draft"] == revisions[draft] → 'e1d377d582b8...758e17f98a896' == 'e1d377d582b8...758e17f98a896'
L247 stored["published"] == revisions[published] → '0431b87558b5...89dbacea8862b' == '0431b87558b5...89dbacea8862b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0431b87558b...9dbacea8862b'} == {'0431b87558b...9dbacea8862b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0431b87558b5...89dbacea8862b' == '0431b87558b5...89dbacea8862b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0431b87558b...9dbacea8862b'} == {'0431b87558b...9dbacea8862b'}
L246 stored["draft"] == revisions[draft] → 'faff4b99ce28...fef37e4f8e43a' == 'faff4b99ce28...fef37e4f8e43a'
L247 stored["published"] == revisions[published] → '0431b87558b5...89dbacea8862b' == '0431b87558b5...89dbacea8862b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0431b87558b...9dbacea8862b'} == {'0431b87558b...9dbacea8862b'}
L246 stored["draft"] == revisions[draft] → 'faff4b99ce28...fef37e4f8e43a' == 'faff4b99ce28...fef37e4f8e43a'
L247 stored["published"] == revisions[published] → '0431b87558b5...89dbacea8862b' == '0431b87558b5...89dbacea8862b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0431b87558b...9dbacea8862b'} == {'0431b87558b...9dbacea8862b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'faff4b99ce28...fef37e4f8e43a' == 'faff4b99ce28...fef37e4f8e43a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0431b87558b...ef37e4f8e43a'} == {'0431b87558b...ef37e4f8e43a'}
L246 stored["draft"] == revisions[draft] → '99aa4b6170e4...89b9a6e662e68' == '99aa4b6170e4...89b9a6e662e68'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '99aa4b6170e4...89b9a6e662e68' == '99aa4b6170e4...89b9a6e662e68'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e61a3eede135...c5337e2bac8a4' == 'e61a3eede135...c5337e2bac8a4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'e61a3eede135...c5337e2bac8a4' == 'e61a3eede135...c5337e2bac8a4'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
