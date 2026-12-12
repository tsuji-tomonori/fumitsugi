# 執筆者と承認者の操作列を再生し、公開版・下書き・署名数・公開通知を各段階で照合する。

検査項目 `tests/test_publication.py::test_model_publication_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'e699a430a6d6...4698f23cbbbb1' == 'e699a430a6d6...4698f23cbbbb1'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e699a430a6d...698f23cbbbb1'} == {'e699a430a6d...698f23cbbbb1'}
L204 stored["draft"] == revisions[draft] → '9f22c423dc02...679ed7dac4865' == '9f22c423dc02...679ed7dac4865'
L205 stored["published"] == revisions[published] → 'e699a430a6d6...4698f23cbbbb1' == 'e699a430a6d6...4698f23cbbbb1'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e699a430a6d...698f23cbbbb1'} == {'e699a430a6d...698f23cbbbb1'}
L204 stored["draft"] == revisions[draft] → '9f22c423dc02...679ed7dac4865' == '9f22c423dc02...679ed7dac4865'
L205 stored["published"] == revisions[published] → 'e699a430a6d6...4698f23cbbbb1' == 'e699a430a6d6...4698f23cbbbb1'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e699a430a6d...698f23cbbbb1'} == {'e699a430a6d...698f23cbbbb1'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '9f22c423dc02...679ed7dac4865' == '9f22c423dc02...679ed7dac4865'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'9f22c423dc0...698f23cbbbb1'} == {'9f22c423dc0...698f23cbbbb1'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'ef59d411d6f7...b0be7aba6ab79' == 'ef59d411d6f7...b0be7aba6ab79'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ef59d411d6f...0be7aba6ab79'} == {'ef59d411d6f...0be7aba6ab79'}
L204 stored["draft"] == revisions[draft] → 'a6a694a59217...bbfdc92d839cd' == 'a6a694a59217...bbfdc92d839cd'
L205 stored["published"] == revisions[published] → 'ef59d411d6f7...b0be7aba6ab79' == 'ef59d411d6f7...b0be7aba6ab79'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ef59d411d6f...0be7aba6ab79'} == {'ef59d411d6f...0be7aba6ab79'}
L204 stored["draft"] == revisions[draft] → 'a6a694a59217...bbfdc92d839cd' == 'a6a694a59217...bbfdc92d839cd'
L205 stored["published"] == revisions[published] → 'ef59d411d6f7...b0be7aba6ab79' == 'ef59d411d6f7...b0be7aba6ab79'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ef59d411d6f...0be7aba6ab79'} == {'ef59d411d6f...0be7aba6ab79'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → 'ef59d411d6f7...b0be7aba6ab79' == 'ef59d411d6f7...b0be7aba6ab79'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ef59d411d6f...0be7aba6ab79'} == {'ef59d411d6f...0be7aba6ab79'}
L204 stored["draft"] == revisions[draft] → '61a662762500...7281d1bcc89ca' == '61a662762500...7281d1bcc89ca'
L205 stored["published"] == revisions[published] → 'ef59d411d6f7...b0be7aba6ab79' == 'ef59d411d6f7...b0be7aba6ab79'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ef59d411d6f...0be7aba6ab79'} == {'ef59d411d6f...0be7aba6ab79'}
L204 stored["draft"] == revisions[draft] → '61a662762500...7281d1bcc89ca' == '61a662762500...7281d1bcc89ca'
L205 stored["published"] == revisions[published] → 'ef59d411d6f7...b0be7aba6ab79' == 'ef59d411d6f7...b0be7aba6ab79'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'ef59d411d6f...0be7aba6ab79'} == {'ef59d411d6f...0be7aba6ab79'}
L204 stored["draft"] == revisions[draft] → None == None
L205 stored["published"] == revisions[published] → '61a662762500...7281d1bcc89ca' == '61a662762500...7281d1bcc89ca'
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'61a66276250...0be7aba6ab79'} == {'61a66276250...0be7aba6ab79'}
L204 stored["draft"] == revisions[draft] → '12bf46d2dcfb...200155c88adcc' == '12bf46d2dcfb...200155c88adcc'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '12bf46d2dcfb...200155c88adcc' == '12bf46d2dcfb...200155c88adcc'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '53c084d1cec4...130814c093d7f' == '53c084d1cec4...130814c093d7f'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L204 stored["draft"] == revisions[draft] → '53c084d1cec4...130814c093d7f' == '53c084d1cec4...130814c093d7f'
L205 stored["published"] == revisions[published] → None == None
L206 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L209 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
