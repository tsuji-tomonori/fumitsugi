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
L247 stored["published"] == revisions[published] → '35ca4a15330f...43cf2efc4f196' == '35ca4a15330f...43cf2efc4f196'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35ca4a15330...3cf2efc4f196'} == {'35ca4a15330...3cf2efc4f196'}
L246 stored["draft"] == revisions[draft] → 'f8044fc37748...d82c8116d00e7' == 'f8044fc37748...d82c8116d00e7'
L247 stored["published"] == revisions[published] → '35ca4a15330f...43cf2efc4f196' == '35ca4a15330f...43cf2efc4f196'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35ca4a15330...3cf2efc4f196'} == {'35ca4a15330...3cf2efc4f196'}
L246 stored["draft"] == revisions[draft] → 'f8044fc37748...d82c8116d00e7' == 'f8044fc37748...d82c8116d00e7'
L247 stored["published"] == revisions[published] → '35ca4a15330f...43cf2efc4f196' == '35ca4a15330f...43cf2efc4f196'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35ca4a15330...3cf2efc4f196'} == {'35ca4a15330...3cf2efc4f196'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f8044fc37748...d82c8116d00e7' == 'f8044fc37748...d82c8116d00e7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'35ca4a15330...82c8116d00e7'} == {'35ca4a15330...82c8116d00e7'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b79b893791fe...3c088c0cef308' == 'b79b893791fe...3c088c0cef308'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b79b893791f...c088c0cef308'} == {'b79b893791f...c088c0cef308'}
L246 stored["draft"] == revisions[draft] → 'b5e951412f45...feb819ec113dc' == 'b5e951412f45...feb819ec113dc'
L247 stored["published"] == revisions[published] → 'b79b893791fe...3c088c0cef308' == 'b79b893791fe...3c088c0cef308'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b79b893791f...c088c0cef308'} == {'b79b893791f...c088c0cef308'}
L246 stored["draft"] == revisions[draft] → 'b5e951412f45...feb819ec113dc' == 'b5e951412f45...feb819ec113dc'
L247 stored["published"] == revisions[published] → 'b79b893791fe...3c088c0cef308' == 'b79b893791fe...3c088c0cef308'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b79b893791f...c088c0cef308'} == {'b79b893791f...c088c0cef308'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b79b893791fe...3c088c0cef308' == 'b79b893791fe...3c088c0cef308'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b79b893791f...c088c0cef308'} == {'b79b893791f...c088c0cef308'}
L246 stored["draft"] == revisions[draft] → '63c2441b2546...ec0ec4aaa573d' == '63c2441b2546...ec0ec4aaa573d'
L247 stored["published"] == revisions[published] → 'b79b893791fe...3c088c0cef308' == 'b79b893791fe...3c088c0cef308'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b79b893791f...c088c0cef308'} == {'b79b893791f...c088c0cef308'}
L246 stored["draft"] == revisions[draft] → '63c2441b2546...ec0ec4aaa573d' == '63c2441b2546...ec0ec4aaa573d'
L247 stored["published"] == revisions[published] → 'b79b893791fe...3c088c0cef308' == 'b79b893791fe...3c088c0cef308'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'b79b893791f...c088c0cef308'} == {'b79b893791f...c088c0cef308'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '63c2441b2546...ec0ec4aaa573d' == '63c2441b2546...ec0ec4aaa573d'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'63c2441b254...c088c0cef308'} == {'63c2441b254...c088c0cef308'}
L246 stored["draft"] == revisions[draft] → 'c1e2b2f1108e...e856720f1a518' == 'c1e2b2f1108e...e856720f1a518'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'c1e2b2f1108e...e856720f1a518' == 'c1e2b2f1108e...e856720f1a518'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8297b8b2ccf6...0d342220770a2' == '8297b8b2ccf6...0d342220770a2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '8297b8b2ccf6...0d342220770a2' == '8297b8b2ccf6...0d342220770a2'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
