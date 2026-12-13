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
L240 stored["published"] == revisions[published] → '0c4878322818...71d7dce71fcc0' == '0c4878322818...71d7dce71fcc0'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c487832281...1d7dce71fcc0'} == {'0c487832281...1d7dce71fcc0'}
L239 stored["draft"] == revisions[draft] → '250b5b9b292a...cdb6dd144ab71' == '250b5b9b292a...cdb6dd144ab71'
L240 stored["published"] == revisions[published] → '0c4878322818...71d7dce71fcc0' == '0c4878322818...71d7dce71fcc0'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c487832281...1d7dce71fcc0'} == {'0c487832281...1d7dce71fcc0'}
L239 stored["draft"] == revisions[draft] → '250b5b9b292a...cdb6dd144ab71' == '250b5b9b292a...cdb6dd144ab71'
L240 stored["published"] == revisions[published] → '0c4878322818...71d7dce71fcc0' == '0c4878322818...71d7dce71fcc0'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c487832281...1d7dce71fcc0'} == {'0c487832281...1d7dce71fcc0'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '250b5b9b292a...cdb6dd144ab71' == '250b5b9b292a...cdb6dd144ab71'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0c487832281...db6dd144ab71'} == {'0c487832281...db6dd144ab71'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'efa9e502b212...8fb84ed2dc53d' == 'efa9e502b212...8fb84ed2dc53d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa9e502b21...fb84ed2dc53d'} == {'efa9e502b21...fb84ed2dc53d'}
L239 stored["draft"] == revisions[draft] → '6b3424e72cfa...2c46adc9e00b0' == '6b3424e72cfa...2c46adc9e00b0'
L240 stored["published"] == revisions[published] → 'efa9e502b212...8fb84ed2dc53d' == 'efa9e502b212...8fb84ed2dc53d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa9e502b21...fb84ed2dc53d'} == {'efa9e502b21...fb84ed2dc53d'}
L239 stored["draft"] == revisions[draft] → '6b3424e72cfa...2c46adc9e00b0' == '6b3424e72cfa...2c46adc9e00b0'
L240 stored["published"] == revisions[published] → 'efa9e502b212...8fb84ed2dc53d' == 'efa9e502b212...8fb84ed2dc53d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa9e502b21...fb84ed2dc53d'} == {'efa9e502b21...fb84ed2dc53d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'efa9e502b212...8fb84ed2dc53d' == 'efa9e502b212...8fb84ed2dc53d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa9e502b21...fb84ed2dc53d'} == {'efa9e502b21...fb84ed2dc53d'}
L239 stored["draft"] == revisions[draft] → 'e47bf7f44a5c...aa791dc483343' == 'e47bf7f44a5c...aa791dc483343'
L240 stored["published"] == revisions[published] → 'efa9e502b212...8fb84ed2dc53d' == 'efa9e502b212...8fb84ed2dc53d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa9e502b21...fb84ed2dc53d'} == {'efa9e502b21...fb84ed2dc53d'}
L239 stored["draft"] == revisions[draft] → 'e47bf7f44a5c...aa791dc483343' == 'e47bf7f44a5c...aa791dc483343'
L240 stored["published"] == revisions[published] → 'efa9e502b212...8fb84ed2dc53d' == 'efa9e502b212...8fb84ed2dc53d'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'efa9e502b21...fb84ed2dc53d'} == {'efa9e502b21...fb84ed2dc53d'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e47bf7f44a5c...aa791dc483343' == 'e47bf7f44a5c...aa791dc483343'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e47bf7f44a5...fb84ed2dc53d'} == {'e47bf7f44a5...fb84ed2dc53d'}
L239 stored["draft"] == revisions[draft] → '00663d9e0321...3b0e5e00ac7d9' == '00663d9e0321...3b0e5e00ac7d9'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '00663d9e0321...3b0e5e00ac7d9' == '00663d9e0321...3b0e5e00ac7d9'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '1dafd7c2b962...e358564777a4f' == '1dafd7c2b962...e358564777a4f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '1dafd7c2b962...e358564777a4f' == '1dafd7c2b962...e358564777a4f'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
