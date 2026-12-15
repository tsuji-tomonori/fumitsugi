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
L247 stored["published"] == revisions[published] → 'a84b5a95b65f...422e6c783d13b' == 'a84b5a95b65f...422e6c783d13b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a84b5a95b65...22e6c783d13b'} == {'a84b5a95b65...22e6c783d13b'}
L246 stored["draft"] == revisions[draft] → '8256828124f5...85bade276bdce' == '8256828124f5...85bade276bdce'
L247 stored["published"] == revisions[published] → 'a84b5a95b65f...422e6c783d13b' == 'a84b5a95b65f...422e6c783d13b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a84b5a95b65...22e6c783d13b'} == {'a84b5a95b65...22e6c783d13b'}
L246 stored["draft"] == revisions[draft] → '8256828124f5...85bade276bdce' == '8256828124f5...85bade276bdce'
L247 stored["published"] == revisions[published] → 'a84b5a95b65f...422e6c783d13b' == 'a84b5a95b65f...422e6c783d13b'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'a84b5a95b65...22e6c783d13b'} == {'a84b5a95b65...22e6c783d13b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '8256828124f5...85bade276bdce' == '8256828124f5...85bade276bdce'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'8256828124f...22e6c783d13b'} == {'8256828124f...22e6c783d13b'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0a72a193923b...6be588dcdc905' == '0a72a193923b...6be588dcdc905'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a72a193923...be588dcdc905'} == {'0a72a193923...be588dcdc905'}
L246 stored["draft"] == revisions[draft] → '6b7b65c6e711...3f27ce1e8dfd5' == '6b7b65c6e711...3f27ce1e8dfd5'
L247 stored["published"] == revisions[published] → '0a72a193923b...6be588dcdc905' == '0a72a193923b...6be588dcdc905'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a72a193923...be588dcdc905'} == {'0a72a193923...be588dcdc905'}
L246 stored["draft"] == revisions[draft] → '6b7b65c6e711...3f27ce1e8dfd5' == '6b7b65c6e711...3f27ce1e8dfd5'
L247 stored["published"] == revisions[published] → '0a72a193923b...6be588dcdc905' == '0a72a193923b...6be588dcdc905'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a72a193923...be588dcdc905'} == {'0a72a193923...be588dcdc905'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '0a72a193923b...6be588dcdc905' == '0a72a193923b...6be588dcdc905'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a72a193923...be588dcdc905'} == {'0a72a193923...be588dcdc905'}
L246 stored["draft"] == revisions[draft] → 'b393242b2427...69eec885f6c54' == 'b393242b2427...69eec885f6c54'
L247 stored["published"] == revisions[published] → '0a72a193923b...6be588dcdc905' == '0a72a193923b...6be588dcdc905'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a72a193923...be588dcdc905'} == {'0a72a193923...be588dcdc905'}
L246 stored["draft"] == revisions[draft] → 'b393242b2427...69eec885f6c54' == 'b393242b2427...69eec885f6c54'
L247 stored["published"] == revisions[published] → '0a72a193923b...6be588dcdc905' == '0a72a193923b...6be588dcdc905'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a72a193923...be588dcdc905'} == {'0a72a193923...be588dcdc905'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'b393242b2427...69eec885f6c54' == 'b393242b2427...69eec885f6c54'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'0a72a193923...9eec885f6c54'} == {'0a72a193923...9eec885f6c54'}
L246 stored["draft"] == revisions[draft] → 'bd08f6e9302e...5f34adca81ab6' == 'bd08f6e9302e...5f34adca81ab6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bd08f6e9302e...5f34adca81ab6' == 'bd08f6e9302e...5f34adca81ab6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bdaf1a10be69...654be447b267f' == 'bdaf1a10be69...654be447b267f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'bdaf1a10be69...654be447b267f' == 'bdaf1a10be69...654be447b267f'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
