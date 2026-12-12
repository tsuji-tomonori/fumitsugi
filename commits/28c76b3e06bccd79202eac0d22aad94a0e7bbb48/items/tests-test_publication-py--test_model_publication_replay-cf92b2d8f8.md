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
L240 stored["published"] == revisions[published] → '4e826be630b6...e3a82491ed101' == '4e826be630b6...e3a82491ed101'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e826be630b...3a82491ed101'} == {'4e826be630b...3a82491ed101'}
L239 stored["draft"] == revisions[draft] → 'e3e9bdda7acd...d95ba561e6902' == 'e3e9bdda7acd...d95ba561e6902'
L240 stored["published"] == revisions[published] → '4e826be630b6...e3a82491ed101' == '4e826be630b6...e3a82491ed101'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e826be630b...3a82491ed101'} == {'4e826be630b...3a82491ed101'}
L239 stored["draft"] == revisions[draft] → 'e3e9bdda7acd...d95ba561e6902' == 'e3e9bdda7acd...d95ba561e6902'
L240 stored["published"] == revisions[published] → '4e826be630b6...e3a82491ed101' == '4e826be630b6...e3a82491ed101'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e826be630b...3a82491ed101'} == {'4e826be630b...3a82491ed101'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'e3e9bdda7acd...d95ba561e6902' == 'e3e9bdda7acd...d95ba561e6902'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'4e826be630b...95ba561e6902'} == {'4e826be630b...95ba561e6902'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '282eed5ed23a...270b81cc5db36' == '282eed5ed23a...270b81cc5db36'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'282eed5ed23...70b81cc5db36'} == {'282eed5ed23...70b81cc5db36'}
L239 stored["draft"] == revisions[draft] → 'b4226cd1dee5...3acfa5d6cbf02' == 'b4226cd1dee5...3acfa5d6cbf02'
L240 stored["published"] == revisions[published] → '282eed5ed23a...270b81cc5db36' == '282eed5ed23a...270b81cc5db36'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'282eed5ed23...70b81cc5db36'} == {'282eed5ed23...70b81cc5db36'}
L239 stored["draft"] == revisions[draft] → 'b4226cd1dee5...3acfa5d6cbf02' == 'b4226cd1dee5...3acfa5d6cbf02'
L240 stored["published"] == revisions[published] → '282eed5ed23a...270b81cc5db36' == '282eed5ed23a...270b81cc5db36'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'282eed5ed23...70b81cc5db36'} == {'282eed5ed23...70b81cc5db36'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '282eed5ed23a...270b81cc5db36' == '282eed5ed23a...270b81cc5db36'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'282eed5ed23...70b81cc5db36'} == {'282eed5ed23...70b81cc5db36'}
L239 stored["draft"] == revisions[draft] → '7d7cf9cc432b...0bc4c101e1266' == '7d7cf9cc432b...0bc4c101e1266'
L240 stored["published"] == revisions[published] → '282eed5ed23a...270b81cc5db36' == '282eed5ed23a...270b81cc5db36'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'282eed5ed23...70b81cc5db36'} == {'282eed5ed23...70b81cc5db36'}
L239 stored["draft"] == revisions[draft] → '7d7cf9cc432b...0bc4c101e1266' == '7d7cf9cc432b...0bc4c101e1266'
L240 stored["published"] == revisions[published] → '282eed5ed23a...270b81cc5db36' == '282eed5ed23a...270b81cc5db36'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'282eed5ed23...70b81cc5db36'} == {'282eed5ed23...70b81cc5db36'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '7d7cf9cc432b...0bc4c101e1266' == '7d7cf9cc432b...0bc4c101e1266'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'282eed5ed23...bc4c101e1266'} == {'282eed5ed23...bc4c101e1266'}
L239 stored["draft"] == revisions[draft] → '79070fda0237...2cdb46f422130' == '79070fda0237...2cdb46f422130'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '79070fda0237...2cdb46f422130' == '79070fda0237...2cdb46f422130'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '6c95b0c5f480...f562a0ae64099' == '6c95b0c5f480...f562a0ae64099'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '6c95b0c5f480...f562a0ae64099' == '6c95b0c5f480...f562a0ae64099'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
