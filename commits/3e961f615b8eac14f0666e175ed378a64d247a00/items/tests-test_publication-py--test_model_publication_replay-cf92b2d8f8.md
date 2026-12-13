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
L240 stored["published"] == revisions[published] → '939c06972bb8...dd3cdbd7d1f83' == '939c06972bb8...dd3cdbd7d1f83'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'939c06972bb...d3cdbd7d1f83'} == {'939c06972bb...d3cdbd7d1f83'}
L239 stored["draft"] == revisions[draft] → 'fb28c199055a...133e3dcc49e49' == 'fb28c199055a...133e3dcc49e49'
L240 stored["published"] == revisions[published] → '939c06972bb8...dd3cdbd7d1f83' == '939c06972bb8...dd3cdbd7d1f83'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'939c06972bb...d3cdbd7d1f83'} == {'939c06972bb...d3cdbd7d1f83'}
L239 stored["draft"] == revisions[draft] → 'fb28c199055a...133e3dcc49e49' == 'fb28c199055a...133e3dcc49e49'
L240 stored["published"] == revisions[published] → '939c06972bb8...dd3cdbd7d1f83' == '939c06972bb8...dd3cdbd7d1f83'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'939c06972bb...d3cdbd7d1f83'} == {'939c06972bb...d3cdbd7d1f83'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'fb28c199055a...133e3dcc49e49' == 'fb28c199055a...133e3dcc49e49'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'939c06972bb...33e3dcc49e49'} == {'939c06972bb...33e3dcc49e49'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '65294a4ead21...6c800f85963af' == '65294a4ead21...6c800f85963af'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65294a4ead2...c800f85963af'} == {'65294a4ead2...c800f85963af'}
L239 stored["draft"] == revisions[draft] → 'dca35b51fb9e...e03134b875322' == 'dca35b51fb9e...e03134b875322'
L240 stored["published"] == revisions[published] → '65294a4ead21...6c800f85963af' == '65294a4ead21...6c800f85963af'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65294a4ead2...c800f85963af'} == {'65294a4ead2...c800f85963af'}
L239 stored["draft"] == revisions[draft] → 'dca35b51fb9e...e03134b875322' == 'dca35b51fb9e...e03134b875322'
L240 stored["published"] == revisions[published] → '65294a4ead21...6c800f85963af' == '65294a4ead21...6c800f85963af'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65294a4ead2...c800f85963af'} == {'65294a4ead2...c800f85963af'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '65294a4ead21...6c800f85963af' == '65294a4ead21...6c800f85963af'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65294a4ead2...c800f85963af'} == {'65294a4ead2...c800f85963af'}
L239 stored["draft"] == revisions[draft] → 'd45ba96bfe38...dfe97ee9590ca' == 'd45ba96bfe38...dfe97ee9590ca'
L240 stored["published"] == revisions[published] → '65294a4ead21...6c800f85963af' == '65294a4ead21...6c800f85963af'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65294a4ead2...c800f85963af'} == {'65294a4ead2...c800f85963af'}
L239 stored["draft"] == revisions[draft] → 'd45ba96bfe38...dfe97ee9590ca' == 'd45ba96bfe38...dfe97ee9590ca'
L240 stored["published"] == revisions[published] → '65294a4ead21...6c800f85963af' == '65294a4ead21...6c800f85963af'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65294a4ead2...c800f85963af'} == {'65294a4ead2...c800f85963af'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'd45ba96bfe38...dfe97ee9590ca' == 'd45ba96bfe38...dfe97ee9590ca'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'65294a4ead2...fe97ee9590ca'} == {'65294a4ead2...fe97ee9590ca'}
L239 stored["draft"] == revisions[draft] → '27b3562b2954...de0bd920aa6ce' == '27b3562b2954...de0bd920aa6ce'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '27b3562b2954...de0bd920aa6ce' == '27b3562b2954...de0bd920aa6ce'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e515b90a7564...526be07621e9b' == 'e515b90a7564...526be07621e9b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'e515b90a7564...526be07621e9b' == 'e515b90a7564...526be07621e9b'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
