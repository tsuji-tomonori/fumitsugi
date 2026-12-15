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
L247 stored["published"] == revisions[published] → 'd7fab9408569...35011c3cd2fe6' == 'd7fab9408569...35011c3cd2fe6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fab940856...5011c3cd2fe6'} == {'d7fab940856...5011c3cd2fe6'}
L246 stored["draft"] == revisions[draft] → 'ee7c65425253...46d89089de594' == 'ee7c65425253...46d89089de594'
L247 stored["published"] == revisions[published] → 'd7fab9408569...35011c3cd2fe6' == 'd7fab9408569...35011c3cd2fe6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fab940856...5011c3cd2fe6'} == {'d7fab940856...5011c3cd2fe6'}
L246 stored["draft"] == revisions[draft] → 'ee7c65425253...46d89089de594' == 'ee7c65425253...46d89089de594'
L247 stored["published"] == revisions[published] → 'd7fab9408569...35011c3cd2fe6' == 'd7fab9408569...35011c3cd2fe6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fab940856...5011c3cd2fe6'} == {'d7fab940856...5011c3cd2fe6'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'ee7c65425253...46d89089de594' == 'ee7c65425253...46d89089de594'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'d7fab940856...6d89089de594'} == {'d7fab940856...6d89089de594'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b67881fb0b15...19d358851c8c0' == 'b67881fb0b15...19d358851c8c0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b67881fb0b1...9d358851c8c0'} == {'b67881fb0b1...9d358851c8c0'}
L246 stored["draft"] == revisions[draft] → '16a0111bf2c7...7405defa40b0a' == '16a0111bf2c7...7405defa40b0a'
L247 stored["published"] == revisions[published] → 'b67881fb0b15...19d358851c8c0' == 'b67881fb0b15...19d358851c8c0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b67881fb0b1...9d358851c8c0'} == {'b67881fb0b1...9d358851c8c0'}
L246 stored["draft"] == revisions[draft] → '16a0111bf2c7...7405defa40b0a' == '16a0111bf2c7...7405defa40b0a'
L247 stored["published"] == revisions[published] → 'b67881fb0b15...19d358851c8c0' == 'b67881fb0b15...19d358851c8c0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b67881fb0b1...9d358851c8c0'} == {'b67881fb0b1...9d358851c8c0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b67881fb0b15...19d358851c8c0' == 'b67881fb0b15...19d358851c8c0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b67881fb0b1...9d358851c8c0'} == {'b67881fb0b1...9d358851c8c0'}
L246 stored["draft"] == revisions[draft] → '1d2480643f19...c1fff66b0a4bd' == '1d2480643f19...c1fff66b0a4bd'
L247 stored["published"] == revisions[published] → 'b67881fb0b15...19d358851c8c0' == 'b67881fb0b15...19d358851c8c0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b67881fb0b1...9d358851c8c0'} == {'b67881fb0b1...9d358851c8c0'}
L246 stored["draft"] == revisions[draft] → '1d2480643f19...c1fff66b0a4bd' == '1d2480643f19...c1fff66b0a4bd'
L247 stored["published"] == revisions[published] → 'b67881fb0b15...19d358851c8c0' == 'b67881fb0b15...19d358851c8c0'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b67881fb0b1...9d358851c8c0'} == {'b67881fb0b1...9d358851c8c0'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1d2480643f19...c1fff66b0a4bd' == '1d2480643f19...c1fff66b0a4bd'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'1d2480643f1...9d358851c8c0'} == {'1d2480643f1...9d358851c8c0'}
L246 stored["draft"] == revisions[draft] → '4d5fdf2d217d...da6b96f3b89c7' == '4d5fdf2d217d...da6b96f3b89c7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '4d5fdf2d217d...da6b96f3b89c7' == '4d5fdf2d217d...da6b96f3b89c7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2435bd4cf7c9...94ca66e746a84' == '2435bd4cf7c9...94ca66e746a84'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2435bd4cf7c9...94ca66e746a84' == '2435bd4cf7c9...94ca66e746a84'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
