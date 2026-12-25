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
L247 stored["published"] == revisions[published] → '49bed4839de0...20ba3648919e2' == '49bed4839de0...20ba3648919e2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'49bed4839de...0ba3648919e2'} == {'49bed4839de...0ba3648919e2'}
L246 stored["draft"] == revisions[draft] → '5e445c264645...7877d9e55691e' == '5e445c264645...7877d9e55691e'
L247 stored["published"] == revisions[published] → '49bed4839de0...20ba3648919e2' == '49bed4839de0...20ba3648919e2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'49bed4839de...0ba3648919e2'} == {'49bed4839de...0ba3648919e2'}
L246 stored["draft"] == revisions[draft] → '5e445c264645...7877d9e55691e' == '5e445c264645...7877d9e55691e'
L247 stored["published"] == revisions[published] → '49bed4839de0...20ba3648919e2' == '49bed4839de0...20ba3648919e2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'49bed4839de...0ba3648919e2'} == {'49bed4839de...0ba3648919e2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '5e445c264645...7877d9e55691e' == '5e445c264645...7877d9e55691e'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'49bed4839de...877d9e55691e'} == {'49bed4839de...877d9e55691e'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cf8ce7a7b9d1...3d704b1c61d8f' == 'cf8ce7a7b9d1...3d704b1c61d8f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf8ce7a7b9d...d704b1c61d8f'} == {'cf8ce7a7b9d...d704b1c61d8f'}
L246 stored["draft"] == revisions[draft] → 'd943bd083049...d4979018d598e' == 'd943bd083049...d4979018d598e'
L247 stored["published"] == revisions[published] → 'cf8ce7a7b9d1...3d704b1c61d8f' == 'cf8ce7a7b9d1...3d704b1c61d8f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf8ce7a7b9d...d704b1c61d8f'} == {'cf8ce7a7b9d...d704b1c61d8f'}
L246 stored["draft"] == revisions[draft] → 'd943bd083049...d4979018d598e' == 'd943bd083049...d4979018d598e'
L247 stored["published"] == revisions[published] → 'cf8ce7a7b9d1...3d704b1c61d8f' == 'cf8ce7a7b9d1...3d704b1c61d8f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf8ce7a7b9d...d704b1c61d8f'} == {'cf8ce7a7b9d...d704b1c61d8f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'cf8ce7a7b9d1...3d704b1c61d8f' == 'cf8ce7a7b9d1...3d704b1c61d8f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf8ce7a7b9d...d704b1c61d8f'} == {'cf8ce7a7b9d...d704b1c61d8f'}
L246 stored["draft"] == revisions[draft] → 'd216ddf03818...dfa7d73b7907b' == 'd216ddf03818...dfa7d73b7907b'
L247 stored["published"] == revisions[published] → 'cf8ce7a7b9d1...3d704b1c61d8f' == 'cf8ce7a7b9d1...3d704b1c61d8f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf8ce7a7b9d...d704b1c61d8f'} == {'cf8ce7a7b9d...d704b1c61d8f'}
L246 stored["draft"] == revisions[draft] → 'd216ddf03818...dfa7d73b7907b' == 'd216ddf03818...dfa7d73b7907b'
L247 stored["published"] == revisions[published] → 'cf8ce7a7b9d1...3d704b1c61d8f' == 'cf8ce7a7b9d1...3d704b1c61d8f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf8ce7a7b9d...d704b1c61d8f'} == {'cf8ce7a7b9d...d704b1c61d8f'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'd216ddf03818...dfa7d73b7907b' == 'd216ddf03818...dfa7d73b7907b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'cf8ce7a7b9d...fa7d73b7907b'} == {'cf8ce7a7b9d...fa7d73b7907b'}
L246 stored["draft"] == revisions[draft] → '374619d4a9b9...b5d3c7c4e2b4c' == '374619d4a9b9...b5d3c7c4e2b4c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '374619d4a9b9...b5d3c7c4e2b4c' == '374619d4a9b9...b5d3c7c4e2b4c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fd7138a27fe2...b6a72ae35834a' == 'fd7138a27fe2...b6a72ae35834a'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fd7138a27fe2...b6a72ae35834a' == 'fd7138a27fe2...b6a72ae35834a'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
