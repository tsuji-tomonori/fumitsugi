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
L247 stored["published"] == revisions[published] → '3cc3b797efca...96b961b9ff5b7' == '3cc3b797efca...96b961b9ff5b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3cc3b797efc...6b961b9ff5b7'} == {'3cc3b797efc...6b961b9ff5b7'}
L246 stored["draft"] == revisions[draft] → '379fe21ec582...0d7f7b52bc3ba' == '379fe21ec582...0d7f7b52bc3ba'
L247 stored["published"] == revisions[published] → '3cc3b797efca...96b961b9ff5b7' == '3cc3b797efca...96b961b9ff5b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3cc3b797efc...6b961b9ff5b7'} == {'3cc3b797efc...6b961b9ff5b7'}
L246 stored["draft"] == revisions[draft] → '379fe21ec582...0d7f7b52bc3ba' == '379fe21ec582...0d7f7b52bc3ba'
L247 stored["published"] == revisions[published] → '3cc3b797efca...96b961b9ff5b7' == '3cc3b797efca...96b961b9ff5b7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3cc3b797efc...6b961b9ff5b7'} == {'3cc3b797efc...6b961b9ff5b7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '379fe21ec582...0d7f7b52bc3ba' == '379fe21ec582...0d7f7b52bc3ba'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'379fe21ec58...6b961b9ff5b7'} == {'379fe21ec58...6b961b9ff5b7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'af0779d5933f...546058a386dfb' == 'af0779d5933f...546058a386dfb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af0779d5933...46058a386dfb'} == {'af0779d5933...46058a386dfb'}
L246 stored["draft"] == revisions[draft] → 'afd31c7da0da...299c2c3355aee' == 'afd31c7da0da...299c2c3355aee'
L247 stored["published"] == revisions[published] → 'af0779d5933f...546058a386dfb' == 'af0779d5933f...546058a386dfb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af0779d5933...46058a386dfb'} == {'af0779d5933...46058a386dfb'}
L246 stored["draft"] == revisions[draft] → 'afd31c7da0da...299c2c3355aee' == 'afd31c7da0da...299c2c3355aee'
L247 stored["published"] == revisions[published] → 'af0779d5933f...546058a386dfb' == 'af0779d5933f...546058a386dfb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af0779d5933...46058a386dfb'} == {'af0779d5933...46058a386dfb'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'af0779d5933f...546058a386dfb' == 'af0779d5933f...546058a386dfb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af0779d5933...46058a386dfb'} == {'af0779d5933...46058a386dfb'}
L246 stored["draft"] == revisions[draft] → 'f869e32d7e4e...2a3fc85d195e5' == 'f869e32d7e4e...2a3fc85d195e5'
L247 stored["published"] == revisions[published] → 'af0779d5933f...546058a386dfb' == 'af0779d5933f...546058a386dfb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af0779d5933...46058a386dfb'} == {'af0779d5933...46058a386dfb'}
L246 stored["draft"] == revisions[draft] → 'f869e32d7e4e...2a3fc85d195e5' == 'f869e32d7e4e...2a3fc85d195e5'
L247 stored["published"] == revisions[published] → 'af0779d5933f...546058a386dfb' == 'af0779d5933f...546058a386dfb'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af0779d5933...46058a386dfb'} == {'af0779d5933...46058a386dfb'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f869e32d7e4e...2a3fc85d195e5' == 'f869e32d7e4e...2a3fc85d195e5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'af0779d5933...a3fc85d195e5'} == {'af0779d5933...a3fc85d195e5'}
L246 stored["draft"] == revisions[draft] → '2a1ef4f75d2b...3ad470c564d78' == '2a1ef4f75d2b...3ad470c564d78'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '2a1ef4f75d2b...3ad470c564d78' == '2a1ef4f75d2b...3ad470c564d78'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'de714744a16f...45c368ec55ee2' == 'de714744a16f...45c368ec55ee2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'de714744a16f...45c368ec55ee2' == 'de714744a16f...45c368ec55ee2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
