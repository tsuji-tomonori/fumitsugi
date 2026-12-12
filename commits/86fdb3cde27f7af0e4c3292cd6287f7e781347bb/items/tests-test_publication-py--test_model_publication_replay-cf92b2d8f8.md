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
L240 stored["published"] == revisions[published] → '7387b11a4a73...fa12fff0e0808' == '7387b11a4a73...fa12fff0e0808'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7387b11a4a7...a12fff0e0808'} == {'7387b11a4a7...a12fff0e0808'}
L239 stored["draft"] == revisions[draft] → 'a6e286a22a17...a386aaf922e7d' == 'a6e286a22a17...a386aaf922e7d'
L240 stored["published"] == revisions[published] → '7387b11a4a73...fa12fff0e0808' == '7387b11a4a73...fa12fff0e0808'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7387b11a4a7...a12fff0e0808'} == {'7387b11a4a7...a12fff0e0808'}
L239 stored["draft"] == revisions[draft] → 'a6e286a22a17...a386aaf922e7d' == 'a6e286a22a17...a386aaf922e7d'
L240 stored["published"] == revisions[published] → '7387b11a4a73...fa12fff0e0808' == '7387b11a4a73...fa12fff0e0808'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7387b11a4a7...a12fff0e0808'} == {'7387b11a4a7...a12fff0e0808'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a6e286a22a17...a386aaf922e7d' == 'a6e286a22a17...a386aaf922e7d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7387b11a4a7...386aaf922e7d'} == {'7387b11a4a7...386aaf922e7d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7cdf79165485...8691f9d40f98b' == '7cdf79165485...8691f9d40f98b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7cdf7916548...691f9d40f98b'} == {'7cdf7916548...691f9d40f98b'}
L239 stored["draft"] == revisions[draft] → '823d127fd1f5...dea806a5ed302' == '823d127fd1f5...dea806a5ed302'
L240 stored["published"] == revisions[published] → '7cdf79165485...8691f9d40f98b' == '7cdf79165485...8691f9d40f98b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7cdf7916548...691f9d40f98b'} == {'7cdf7916548...691f9d40f98b'}
L239 stored["draft"] == revisions[draft] → '823d127fd1f5...dea806a5ed302' == '823d127fd1f5...dea806a5ed302'
L240 stored["published"] == revisions[published] → '7cdf79165485...8691f9d40f98b' == '7cdf79165485...8691f9d40f98b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7cdf7916548...691f9d40f98b'} == {'7cdf7916548...691f9d40f98b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7cdf79165485...8691f9d40f98b' == '7cdf79165485...8691f9d40f98b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7cdf7916548...691f9d40f98b'} == {'7cdf7916548...691f9d40f98b'}
L239 stored["draft"] == revisions[draft] → 'f8f43ed7f433...3a5f8a9d514cf' == 'f8f43ed7f433...3a5f8a9d514cf'
L240 stored["published"] == revisions[published] → '7cdf79165485...8691f9d40f98b' == '7cdf79165485...8691f9d40f98b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7cdf7916548...691f9d40f98b'} == {'7cdf7916548...691f9d40f98b'}
L239 stored["draft"] == revisions[draft] → 'f8f43ed7f433...3a5f8a9d514cf' == 'f8f43ed7f433...3a5f8a9d514cf'
L240 stored["published"] == revisions[published] → '7cdf79165485...8691f9d40f98b' == '7cdf79165485...8691f9d40f98b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7cdf7916548...691f9d40f98b'} == {'7cdf7916548...691f9d40f98b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'f8f43ed7f433...3a5f8a9d514cf' == 'f8f43ed7f433...3a5f8a9d514cf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'7cdf7916548...a5f8a9d514cf'} == {'7cdf7916548...a5f8a9d514cf'}
L239 stored["draft"] == revisions[draft] → '511bd830da19...a694294b48237' == '511bd830da19...a694294b48237'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '511bd830da19...a694294b48237' == '511bd830da19...a694294b48237'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'a71468a27254...b5ac520044dc7' == 'a71468a27254...b5ac520044dc7'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'a71468a27254...b5ac520044dc7' == 'a71468a27254...b5ac520044dc7'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
