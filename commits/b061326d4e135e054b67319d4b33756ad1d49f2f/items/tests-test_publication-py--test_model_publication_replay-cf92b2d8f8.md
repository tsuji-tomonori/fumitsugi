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
L240 stored["published"] == revisions[published] → '64b03d374e46...f0404c823fc2b' == '64b03d374e46...f0404c823fc2b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64b03d374e4...0404c823fc2b'} == {'64b03d374e4...0404c823fc2b'}
L239 stored["draft"] == revisions[draft] → 'a864166203b4...1c530c203fbc0' == 'a864166203b4...1c530c203fbc0'
L240 stored["published"] == revisions[published] → '64b03d374e46...f0404c823fc2b' == '64b03d374e46...f0404c823fc2b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64b03d374e4...0404c823fc2b'} == {'64b03d374e4...0404c823fc2b'}
L239 stored["draft"] == revisions[draft] → 'a864166203b4...1c530c203fbc0' == 'a864166203b4...1c530c203fbc0'
L240 stored["published"] == revisions[published] → '64b03d374e46...f0404c823fc2b' == '64b03d374e46...f0404c823fc2b'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64b03d374e4...0404c823fc2b'} == {'64b03d374e4...0404c823fc2b'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → 'a864166203b4...1c530c203fbc0' == 'a864166203b4...1c530c203fbc0'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'64b03d374e4...c530c203fbc0'} == {'64b03d374e4...c530c203fbc0'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6c8f8765c696...3bfec6739c99f' == '6c8f8765c696...3bfec6739c99f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c8f8765c69...bfec6739c99f'} == {'6c8f8765c69...bfec6739c99f'}
L239 stored["draft"] == revisions[draft] → '63c07c771704...b4f199cc89dd8' == '63c07c771704...b4f199cc89dd8'
L240 stored["published"] == revisions[published] → '6c8f8765c696...3bfec6739c99f' == '6c8f8765c696...3bfec6739c99f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c8f8765c69...bfec6739c99f'} == {'6c8f8765c69...bfec6739c99f'}
L239 stored["draft"] == revisions[draft] → '63c07c771704...b4f199cc89dd8' == '63c07c771704...b4f199cc89dd8'
L240 stored["published"] == revisions[published] → '6c8f8765c696...3bfec6739c99f' == '6c8f8765c696...3bfec6739c99f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c8f8765c69...bfec6739c99f'} == {'6c8f8765c69...bfec6739c99f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '6c8f8765c696...3bfec6739c99f' == '6c8f8765c696...3bfec6739c99f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c8f8765c69...bfec6739c99f'} == {'6c8f8765c69...bfec6739c99f'}
L239 stored["draft"] == revisions[draft] → '3286ab6f308a...3ebb9e69cc5e4' == '3286ab6f308a...3ebb9e69cc5e4'
L240 stored["published"] == revisions[published] → '6c8f8765c696...3bfec6739c99f' == '6c8f8765c696...3bfec6739c99f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c8f8765c69...bfec6739c99f'} == {'6c8f8765c69...bfec6739c99f'}
L239 stored["draft"] == revisions[draft] → '3286ab6f308a...3ebb9e69cc5e4' == '3286ab6f308a...3ebb9e69cc5e4'
L240 stored["published"] == revisions[published] → '6c8f8765c696...3bfec6739c99f' == '6c8f8765c696...3bfec6739c99f'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6c8f8765c69...bfec6739c99f'} == {'6c8f8765c69...bfec6739c99f'}
L239 stored["draft"] == revisions[draft] → None == None
L240 stored["published"] == revisions[published] → '3286ab6f308a...3ebb9e69cc5e4' == '3286ab6f308a...3ebb9e69cc5e4'
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'3286ab6f308...bfec6739c99f'} == {'3286ab6f308...bfec6739c99f'}
L239 stored["draft"] == revisions[draft] → '8f03e46a063d...19f2fdd7d4457' == '8f03e46a063d...19f2fdd7d4457'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '8f03e46a063d...19f2fdd7d4457' == '8f03e46a063d...19f2fdd7d4457'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '56ba766e3428...cd91506c1d224' == '56ba766e3428...cd91506c1d224'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L239 stored["draft"] == revisions[draft] → '56ba766e3428...cd91506c1d224' == '56ba766e3428...cd91506c1d224'
L240 stored["published"] == revisions[published] → None == None
L241 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L244 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
