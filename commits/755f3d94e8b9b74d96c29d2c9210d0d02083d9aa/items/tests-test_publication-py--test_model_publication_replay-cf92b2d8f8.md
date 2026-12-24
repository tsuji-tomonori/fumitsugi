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
L247 stored["published"] == revisions[published] → '6d07f837d5a4...3a11def334329' == '6d07f837d5a4...3a11def334329'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6d07f837d5a...a11def334329'} == {'6d07f837d5a...a11def334329'}
L246 stored["draft"] == revisions[draft] → '09d474a52b0e...ec60e3ec5a10f' == '09d474a52b0e...ec60e3ec5a10f'
L247 stored["published"] == revisions[published] → '6d07f837d5a4...3a11def334329' == '6d07f837d5a4...3a11def334329'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6d07f837d5a...a11def334329'} == {'6d07f837d5a...a11def334329'}
L246 stored["draft"] == revisions[draft] → '09d474a52b0e...ec60e3ec5a10f' == '09d474a52b0e...ec60e3ec5a10f'
L247 stored["published"] == revisions[published] → '6d07f837d5a4...3a11def334329' == '6d07f837d5a4...3a11def334329'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'6d07f837d5a...a11def334329'} == {'6d07f837d5a...a11def334329'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '09d474a52b0e...ec60e3ec5a10f' == '09d474a52b0e...ec60e3ec5a10f'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'09d474a52b0...a11def334329'} == {'09d474a52b0...a11def334329'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f067301aafeb...5c69c33d6930b' == 'f067301aafeb...5c69c33d6930b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f067301aafe...c69c33d6930b'} == {'f067301aafe...c69c33d6930b'}
L246 stored["draft"] == revisions[draft] → '898fbd4e4313...c54dc287a9a2b' == '898fbd4e4313...c54dc287a9a2b'
L247 stored["published"] == revisions[published] → 'f067301aafeb...5c69c33d6930b' == 'f067301aafeb...5c69c33d6930b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f067301aafe...c69c33d6930b'} == {'f067301aafe...c69c33d6930b'}
L246 stored["draft"] == revisions[draft] → '898fbd4e4313...c54dc287a9a2b' == '898fbd4e4313...c54dc287a9a2b'
L247 stored["published"] == revisions[published] → 'f067301aafeb...5c69c33d6930b' == 'f067301aafeb...5c69c33d6930b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f067301aafe...c69c33d6930b'} == {'f067301aafe...c69c33d6930b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f067301aafeb...5c69c33d6930b' == 'f067301aafeb...5c69c33d6930b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f067301aafe...c69c33d6930b'} == {'f067301aafe...c69c33d6930b'}
L246 stored["draft"] == revisions[draft] → '001362332707...c059706cf4b27' == '001362332707...c059706cf4b27'
L247 stored["published"] == revisions[published] → 'f067301aafeb...5c69c33d6930b' == 'f067301aafeb...5c69c33d6930b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f067301aafe...c69c33d6930b'} == {'f067301aafe...c69c33d6930b'}
L246 stored["draft"] == revisions[draft] → '001362332707...c059706cf4b27' == '001362332707...c059706cf4b27'
L247 stored["published"] == revisions[published] → 'f067301aafeb...5c69c33d6930b' == 'f067301aafeb...5c69c33d6930b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f067301aafe...c69c33d6930b'} == {'f067301aafe...c69c33d6930b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '001362332707...c059706cf4b27' == '001362332707...c059706cf4b27'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'00136233270...c69c33d6930b'} == {'00136233270...c69c33d6930b'}
L246 stored["draft"] == revisions[draft] → '1cf83cc022bc...71bf24dd5c384' == '1cf83cc022bc...71bf24dd5c384'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '1cf83cc022bc...71bf24dd5c384' == '1cf83cc022bc...71bf24dd5c384'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '28b044f6280d...25a142d28333c' == '28b044f6280d...25a142d28333c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '28b044f6280d...25a142d28333c' == '28b044f6280d...25a142d28333c'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
