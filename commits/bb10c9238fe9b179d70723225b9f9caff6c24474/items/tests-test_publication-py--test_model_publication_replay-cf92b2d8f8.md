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
L240 stored["published"] == revisions[published] → '4eaca71030fd...db8767e72babf' == '4eaca71030fd...db8767e72babf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaca71030f...b8767e72babf'} == {'4eaca71030f...b8767e72babf'}
L239 stored["draft"] == revisions[draft] → '5ba69e2e3e59...82c8715068a27' == '5ba69e2e3e59...82c8715068a27'
L240 stored["published"] == revisions[published] → '4eaca71030fd...db8767e72babf' == '4eaca71030fd...db8767e72babf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaca71030f...b8767e72babf'} == {'4eaca71030f...b8767e72babf'}
L239 stored["draft"] == revisions[draft] → '5ba69e2e3e59...82c8715068a27' == '5ba69e2e3e59...82c8715068a27'
L240 stored["published"] == revisions[published] → '4eaca71030fd...db8767e72babf' == '4eaca71030fd...db8767e72babf'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaca71030f...b8767e72babf'} == {'4eaca71030f...b8767e72babf'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '5ba69e2e3e59...82c8715068a27' == '5ba69e2e3e59...82c8715068a27'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4eaca71030f...2c8715068a27'} == {'4eaca71030f...2c8715068a27'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3e4506672caa...96c5ea0a2ac14' == '3e4506672caa...96c5ea0a2ac14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e4506672ca...6c5ea0a2ac14'} == {'3e4506672ca...6c5ea0a2ac14'}
L239 stored["draft"] == revisions[draft] → '3ef7291e99c9...ea19f25f2cc40' == '3ef7291e99c9...ea19f25f2cc40'
L240 stored["published"] == revisions[published] → '3e4506672caa...96c5ea0a2ac14' == '3e4506672caa...96c5ea0a2ac14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e4506672ca...6c5ea0a2ac14'} == {'3e4506672ca...6c5ea0a2ac14'}
L239 stored["draft"] == revisions[draft] → '3ef7291e99c9...ea19f25f2cc40' == '3ef7291e99c9...ea19f25f2cc40'
L240 stored["published"] == revisions[published] → '3e4506672caa...96c5ea0a2ac14' == '3e4506672caa...96c5ea0a2ac14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e4506672ca...6c5ea0a2ac14'} == {'3e4506672ca...6c5ea0a2ac14'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3e4506672caa...96c5ea0a2ac14' == '3e4506672caa...96c5ea0a2ac14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e4506672ca...6c5ea0a2ac14'} == {'3e4506672ca...6c5ea0a2ac14'}
L239 stored["draft"] == revisions[draft] → 'f009843f34ef...7d25a2139c1e7' == 'f009843f34ef...7d25a2139c1e7'
L240 stored["published"] == revisions[published] → '3e4506672caa...96c5ea0a2ac14' == '3e4506672caa...96c5ea0a2ac14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e4506672ca...6c5ea0a2ac14'} == {'3e4506672ca...6c5ea0a2ac14'}
L239 stored["draft"] == revisions[draft] → 'f009843f34ef...7d25a2139c1e7' == 'f009843f34ef...7d25a2139c1e7'
L240 stored["published"] == revisions[published] → '3e4506672caa...96c5ea0a2ac14' == '3e4506672caa...96c5ea0a2ac14'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e4506672ca...6c5ea0a2ac14'} == {'3e4506672ca...6c5ea0a2ac14'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'f009843f34ef...7d25a2139c1e7' == 'f009843f34ef...7d25a2139c1e7'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3e4506672ca...d25a2139c1e7'} == {'3e4506672ca...d25a2139c1e7'}
L239 stored["draft"] == revisions[draft] → '68c2ba4e7e33...a11db8029a967' == '68c2ba4e7e33...a11db8029a967'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '68c2ba4e7e33...a11db8029a967' == '68c2ba4e7e33...a11db8029a967'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'df32c8dcd259...bd4dd62a698f3' == 'df32c8dcd259...bd4dd62a698f3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → 'df32c8dcd259...bd4dd62a698f3' == 'df32c8dcd259...bd4dd62a698f3'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
