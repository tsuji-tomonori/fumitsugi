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
L247 stored["published"] == revisions[published] → '3b971280c150...f0218b61b465e' == '3b971280c150...f0218b61b465e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3b971280c15...0218b61b465e'} == {'3b971280c15...0218b61b465e'}
L246 stored["draft"] == revisions[draft] → 'c4e7689f9a6e...3a635985b3aab' == 'c4e7689f9a6e...3a635985b3aab'
L247 stored["published"] == revisions[published] → '3b971280c150...f0218b61b465e' == '3b971280c150...f0218b61b465e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3b971280c15...0218b61b465e'} == {'3b971280c15...0218b61b465e'}
L246 stored["draft"] == revisions[draft] → 'c4e7689f9a6e...3a635985b3aab' == 'c4e7689f9a6e...3a635985b3aab'
L247 stored["published"] == revisions[published] → '3b971280c150...f0218b61b465e' == '3b971280c150...f0218b61b465e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3b971280c15...0218b61b465e'} == {'3b971280c15...0218b61b465e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'c4e7689f9a6e...3a635985b3aab' == 'c4e7689f9a6e...3a635985b3aab'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3b971280c15...a635985b3aab'} == {'3b971280c15...a635985b3aab'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5a5298881d37...1d242e225e549' == '5a5298881d37...1d242e225e549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a5298881d3...d242e225e549'} == {'5a5298881d3...d242e225e549'}
L246 stored["draft"] == revisions[draft] → 'e7f7941a720e...940dc7eadd559' == 'e7f7941a720e...940dc7eadd559'
L247 stored["published"] == revisions[published] → '5a5298881d37...1d242e225e549' == '5a5298881d37...1d242e225e549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a5298881d3...d242e225e549'} == {'5a5298881d3...d242e225e549'}
L246 stored["draft"] == revisions[draft] → 'e7f7941a720e...940dc7eadd559' == 'e7f7941a720e...940dc7eadd559'
L247 stored["published"] == revisions[published] → '5a5298881d37...1d242e225e549' == '5a5298881d37...1d242e225e549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a5298881d3...d242e225e549'} == {'5a5298881d3...d242e225e549'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5a5298881d37...1d242e225e549' == '5a5298881d37...1d242e225e549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a5298881d3...d242e225e549'} == {'5a5298881d3...d242e225e549'}
L246 stored["draft"] == revisions[draft] → '9f0b94647d76...66acfa2d4efbe' == '9f0b94647d76...66acfa2d4efbe'
L247 stored["published"] == revisions[published] → '5a5298881d37...1d242e225e549' == '5a5298881d37...1d242e225e549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a5298881d3...d242e225e549'} == {'5a5298881d3...d242e225e549'}
L246 stored["draft"] == revisions[draft] → '9f0b94647d76...66acfa2d4efbe' == '9f0b94647d76...66acfa2d4efbe'
L247 stored["published"] == revisions[published] → '5a5298881d37...1d242e225e549' == '5a5298881d37...1d242e225e549'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a5298881d3...d242e225e549'} == {'5a5298881d3...d242e225e549'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '9f0b94647d76...66acfa2d4efbe' == '9f0b94647d76...66acfa2d4efbe'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'5a5298881d3...6acfa2d4efbe'} == {'5a5298881d3...6acfa2d4efbe'}
L246 stored["draft"] == revisions[draft] → 'ca01520c0956...983b5c6f9bd7f' == 'ca01520c0956...983b5c6f9bd7f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ca01520c0956...983b5c6f9bd7f' == 'ca01520c0956...983b5c6f9bd7f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '5d5a69135d44...9b345705dc96f' == '5d5a69135d44...9b345705dc96f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '5d5a69135d44...9b345705dc96f' == '5d5a69135d44...9b345705dc96f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
