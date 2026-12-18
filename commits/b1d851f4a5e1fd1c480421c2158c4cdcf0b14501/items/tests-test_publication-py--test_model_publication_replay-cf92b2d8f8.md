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
L247 stored["published"] == revisions[published] → '3e35d283b21e...b07d4763eacd2' == '3e35d283b21e...b07d4763eacd2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e35d283b21...07d4763eacd2'} == {'3e35d283b21...07d4763eacd2'}
L246 stored["draft"] == revisions[draft] → '2442462b9c00...78af6355b91d6' == '2442462b9c00...78af6355b91d6'
L247 stored["published"] == revisions[published] → '3e35d283b21e...b07d4763eacd2' == '3e35d283b21e...b07d4763eacd2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e35d283b21...07d4763eacd2'} == {'3e35d283b21...07d4763eacd2'}
L246 stored["draft"] == revisions[draft] → '2442462b9c00...78af6355b91d6' == '2442462b9c00...78af6355b91d6'
L247 stored["published"] == revisions[published] → '3e35d283b21e...b07d4763eacd2' == '3e35d283b21e...b07d4763eacd2'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e35d283b21...07d4763eacd2'} == {'3e35d283b21...07d4763eacd2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2442462b9c00...78af6355b91d6' == '2442462b9c00...78af6355b91d6'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2442462b9c0...07d4763eacd2'} == {'2442462b9c0...07d4763eacd2'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2ecaaec6f602...f7ae57cfeeef3' == '2ecaaec6f602...f7ae57cfeeef3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2ecaaec6f60...7ae57cfeeef3'} == {'2ecaaec6f60...7ae57cfeeef3'}
L246 stored["draft"] == revisions[draft] → 'ac2e3a63cea6...54ffaa930e833' == 'ac2e3a63cea6...54ffaa930e833'
L247 stored["published"] == revisions[published] → '2ecaaec6f602...f7ae57cfeeef3' == '2ecaaec6f602...f7ae57cfeeef3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2ecaaec6f60...7ae57cfeeef3'} == {'2ecaaec6f60...7ae57cfeeef3'}
L246 stored["draft"] == revisions[draft] → 'ac2e3a63cea6...54ffaa930e833' == 'ac2e3a63cea6...54ffaa930e833'
L247 stored["published"] == revisions[published] → '2ecaaec6f602...f7ae57cfeeef3' == '2ecaaec6f602...f7ae57cfeeef3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2ecaaec6f60...7ae57cfeeef3'} == {'2ecaaec6f60...7ae57cfeeef3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '2ecaaec6f602...f7ae57cfeeef3' == '2ecaaec6f602...f7ae57cfeeef3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2ecaaec6f60...7ae57cfeeef3'} == {'2ecaaec6f60...7ae57cfeeef3'}
L246 stored["draft"] == revisions[draft] → 'b48d0e97d64d...43317e3107835' == 'b48d0e97d64d...43317e3107835'
L247 stored["published"] == revisions[published] → '2ecaaec6f602...f7ae57cfeeef3' == '2ecaaec6f602...f7ae57cfeeef3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2ecaaec6f60...7ae57cfeeef3'} == {'2ecaaec6f60...7ae57cfeeef3'}
L246 stored["draft"] == revisions[draft] → 'b48d0e97d64d...43317e3107835' == 'b48d0e97d64d...43317e3107835'
L247 stored["published"] == revisions[published] → '2ecaaec6f602...f7ae57cfeeef3' == '2ecaaec6f602...f7ae57cfeeef3'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2ecaaec6f60...7ae57cfeeef3'} == {'2ecaaec6f60...7ae57cfeeef3'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b48d0e97d64d...43317e3107835' == 'b48d0e97d64d...43317e3107835'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'2ecaaec6f60...3317e3107835'} == {'2ecaaec6f60...3317e3107835'}
L246 stored["draft"] == revisions[draft] → '88f4aac84020...7e6403f56dbf7' == '88f4aac84020...7e6403f56dbf7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '88f4aac84020...7e6403f56dbf7' == '88f4aac84020...7e6403f56dbf7'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'dd36dacd5950...cd10cdf32d916' == 'dd36dacd5950...cd10cdf32d916'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'dd36dacd5950...cd10cdf32d916' == 'dd36dacd5950...cd10cdf32d916'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
