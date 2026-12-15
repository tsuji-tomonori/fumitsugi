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
L247 stored["published"] == revisions[published] → 'c3e4f8536729...1ea800a2e2209' == 'c3e4f8536729...1ea800a2e2209'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3e4f853672...ea800a2e2209'} == {'c3e4f853672...ea800a2e2209'}
L246 stored["draft"] == revisions[draft] → 'bf7023723086...c991077ee6c50' == 'bf7023723086...c991077ee6c50'
L247 stored["published"] == revisions[published] → 'c3e4f8536729...1ea800a2e2209' == 'c3e4f8536729...1ea800a2e2209'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3e4f853672...ea800a2e2209'} == {'c3e4f853672...ea800a2e2209'}
L246 stored["draft"] == revisions[draft] → 'bf7023723086...c991077ee6c50' == 'bf7023723086...c991077ee6c50'
L247 stored["published"] == revisions[published] → 'c3e4f8536729...1ea800a2e2209' == 'c3e4f8536729...1ea800a2e2209'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'c3e4f853672...ea800a2e2209'} == {'c3e4f853672...ea800a2e2209'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'bf7023723086...c991077ee6c50' == 'bf7023723086...c991077ee6c50'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'bf702372308...ea800a2e2209'} == {'bf702372308...ea800a2e2209'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '3a6cb025247c...4468ae27dd322' == '3a6cb025247c...4468ae27dd322'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a6cb025247...468ae27dd322'} == {'3a6cb025247...468ae27dd322'}
L246 stored["draft"] == revisions[draft] → '105f947c06dd...2bf677111e5d3' == '105f947c06dd...2bf677111e5d3'
L247 stored["published"] == revisions[published] → '3a6cb025247c...4468ae27dd322' == '3a6cb025247c...4468ae27dd322'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a6cb025247...468ae27dd322'} == {'3a6cb025247...468ae27dd322'}
L246 stored["draft"] == revisions[draft] → '105f947c06dd...2bf677111e5d3' == '105f947c06dd...2bf677111e5d3'
L247 stored["published"] == revisions[published] → '3a6cb025247c...4468ae27dd322' == '3a6cb025247c...4468ae27dd322'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a6cb025247...468ae27dd322'} == {'3a6cb025247...468ae27dd322'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '3a6cb025247c...4468ae27dd322' == '3a6cb025247c...4468ae27dd322'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a6cb025247...468ae27dd322'} == {'3a6cb025247...468ae27dd322'}
L246 stored["draft"] == revisions[draft] → '8667e025015a...1ee9a8d61bbf2' == '8667e025015a...1ee9a8d61bbf2'
L247 stored["published"] == revisions[published] → '3a6cb025247c...4468ae27dd322' == '3a6cb025247c...4468ae27dd322'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a6cb025247...468ae27dd322'} == {'3a6cb025247...468ae27dd322'}
L246 stored["draft"] == revisions[draft] → '8667e025015a...1ee9a8d61bbf2' == '8667e025015a...1ee9a8d61bbf2'
L247 stored["published"] == revisions[published] → '3a6cb025247c...4468ae27dd322' == '3a6cb025247c...4468ae27dd322'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a6cb025247...468ae27dd322'} == {'3a6cb025247...468ae27dd322'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '8667e025015a...1ee9a8d61bbf2' == '8667e025015a...1ee9a8d61bbf2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3a6cb025247...ee9a8d61bbf2'} == {'3a6cb025247...ee9a8d61bbf2'}
L246 stored["draft"] == revisions[draft] → 'b1c61992a68f...c4b800ce45a17' == 'b1c61992a68f...c4b800ce45a17'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'b1c61992a68f...c4b800ce45a17' == 'b1c61992a68f...c4b800ce45a17'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'be2ab89d8b48...124a149dbfa43' == 'be2ab89d8b48...124a149dbfa43'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'be2ab89d8b48...124a149dbfa43' == 'be2ab89d8b48...124a149dbfa43'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
