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
L247 stored["published"] == revisions[published] → 'f4f30d08dab3...732ac5505fa0b' == 'f4f30d08dab3...732ac5505fa0b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f4f30d08dab...32ac5505fa0b'} == {'f4f30d08dab...32ac5505fa0b'}
L246 stored["draft"] == revisions[draft] → '7720dbad9f2a...8ed00ea96ac19' == '7720dbad9f2a...8ed00ea96ac19'
L247 stored["published"] == revisions[published] → 'f4f30d08dab3...732ac5505fa0b' == 'f4f30d08dab3...732ac5505fa0b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f4f30d08dab...32ac5505fa0b'} == {'f4f30d08dab...32ac5505fa0b'}
L246 stored["draft"] == revisions[draft] → '7720dbad9f2a...8ed00ea96ac19' == '7720dbad9f2a...8ed00ea96ac19'
L247 stored["published"] == revisions[published] → 'f4f30d08dab3...732ac5505fa0b' == 'f4f30d08dab3...732ac5505fa0b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f4f30d08dab...32ac5505fa0b'} == {'f4f30d08dab...32ac5505fa0b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '7720dbad9f2a...8ed00ea96ac19' == '7720dbad9f2a...8ed00ea96ac19'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7720dbad9f2...32ac5505fa0b'} == {'7720dbad9f2...32ac5505fa0b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '011fad713968...c57f5057c601f' == '011fad713968...c57f5057c601f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'011fad71396...57f5057c601f'} == {'011fad71396...57f5057c601f'}
L246 stored["draft"] == revisions[draft] → 'e488dab16a61...9815060401be0' == 'e488dab16a61...9815060401be0'
L247 stored["published"] == revisions[published] → '011fad713968...c57f5057c601f' == '011fad713968...c57f5057c601f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'011fad71396...57f5057c601f'} == {'011fad71396...57f5057c601f'}
L246 stored["draft"] == revisions[draft] → 'e488dab16a61...9815060401be0' == 'e488dab16a61...9815060401be0'
L247 stored["published"] == revisions[published] → '011fad713968...c57f5057c601f' == '011fad713968...c57f5057c601f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'011fad71396...57f5057c601f'} == {'011fad71396...57f5057c601f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '011fad713968...c57f5057c601f' == '011fad713968...c57f5057c601f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'011fad71396...57f5057c601f'} == {'011fad71396...57f5057c601f'}
L246 stored["draft"] == revisions[draft] → 'c0ac633ddb0d...006235002d829' == 'c0ac633ddb0d...006235002d829'
L247 stored["published"] == revisions[published] → '011fad713968...c57f5057c601f' == '011fad713968...c57f5057c601f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'011fad71396...57f5057c601f'} == {'011fad71396...57f5057c601f'}
L246 stored["draft"] == revisions[draft] → 'c0ac633ddb0d...006235002d829' == 'c0ac633ddb0d...006235002d829'
L247 stored["published"] == revisions[published] → '011fad713968...c57f5057c601f' == '011fad713968...c57f5057c601f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'011fad71396...57f5057c601f'} == {'011fad71396...57f5057c601f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c0ac633ddb0d...006235002d829' == 'c0ac633ddb0d...006235002d829'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'011fad71396...06235002d829'} == {'011fad71396...06235002d829'}
L246 stored["draft"] == revisions[draft] → 'f8a6a7f3d510...2ea2c61873552' == 'f8a6a7f3d510...2ea2c61873552'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'f8a6a7f3d510...2ea2c61873552' == 'f8a6a7f3d510...2ea2c61873552'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '908934ebc50c...98bd857b27c41' == '908934ebc50c...98bd857b27c41'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '908934ebc50c...98bd857b27c41' == '908934ebc50c...98bd857b27c41'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
