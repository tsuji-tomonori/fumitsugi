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
L247 stored["published"] == revisions[published] → '36847c5e101c...015eb543572b5' == '36847c5e101c...015eb543572b5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'36847c5e101...15eb543572b5'} == {'36847c5e101...15eb543572b5'}
L246 stored["draft"] == revisions[draft] → '66a1187f6a23...cf17a107b29cc' == '66a1187f6a23...cf17a107b29cc'
L247 stored["published"] == revisions[published] → '36847c5e101c...015eb543572b5' == '36847c5e101c...015eb543572b5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'36847c5e101...15eb543572b5'} == {'36847c5e101...15eb543572b5'}
L246 stored["draft"] == revisions[draft] → '66a1187f6a23...cf17a107b29cc' == '66a1187f6a23...cf17a107b29cc'
L247 stored["published"] == revisions[published] → '36847c5e101c...015eb543572b5' == '36847c5e101c...015eb543572b5'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'36847c5e101...15eb543572b5'} == {'36847c5e101...15eb543572b5'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '66a1187f6a23...cf17a107b29cc' == '66a1187f6a23...cf17a107b29cc'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'36847c5e101...f17a107b29cc'} == {'36847c5e101...f17a107b29cc'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f574d9ccb59e...31385e650fb8a' == 'f574d9ccb59e...31385e650fb8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f574d9ccb59...1385e650fb8a'} == {'f574d9ccb59...1385e650fb8a'}
L246 stored["draft"] == revisions[draft] → '36a85d8c7c4f...033731acb192c' == '36a85d8c7c4f...033731acb192c'
L247 stored["published"] == revisions[published] → 'f574d9ccb59e...31385e650fb8a' == 'f574d9ccb59e...31385e650fb8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f574d9ccb59...1385e650fb8a'} == {'f574d9ccb59...1385e650fb8a'}
L246 stored["draft"] == revisions[draft] → '36a85d8c7c4f...033731acb192c' == '36a85d8c7c4f...033731acb192c'
L247 stored["published"] == revisions[published] → 'f574d9ccb59e...31385e650fb8a' == 'f574d9ccb59e...31385e650fb8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f574d9ccb59...1385e650fb8a'} == {'f574d9ccb59...1385e650fb8a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'f574d9ccb59e...31385e650fb8a' == 'f574d9ccb59e...31385e650fb8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f574d9ccb59...1385e650fb8a'} == {'f574d9ccb59...1385e650fb8a'}
L246 stored["draft"] == revisions[draft] → '93e11bc50476...f27fa044a10f7' == '93e11bc50476...f27fa044a10f7'
L247 stored["published"] == revisions[published] → 'f574d9ccb59e...31385e650fb8a' == 'f574d9ccb59e...31385e650fb8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f574d9ccb59...1385e650fb8a'} == {'f574d9ccb59...1385e650fb8a'}
L246 stored["draft"] == revisions[draft] → '93e11bc50476...f27fa044a10f7' == '93e11bc50476...f27fa044a10f7'
L247 stored["published"] == revisions[published] → 'f574d9ccb59e...31385e650fb8a' == 'f574d9ccb59e...31385e650fb8a'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'f574d9ccb59...1385e650fb8a'} == {'f574d9ccb59...1385e650fb8a'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '93e11bc50476...f27fa044a10f7' == '93e11bc50476...f27fa044a10f7'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'93e11bc5047...1385e650fb8a'} == {'93e11bc5047...1385e650fb8a'}
L246 stored["draft"] == revisions[draft] → 'ebb828cca5d4...62e0314f31abe' == 'ebb828cca5d4...62e0314f31abe'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'ebb828cca5d4...62e0314f31abe' == 'ebb828cca5d4...62e0314f31abe'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '198aa0b985db...b9a334bb53dc6' == '198aa0b985db...b9a334bb53dc6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → '198aa0b985db...b9a334bb53dc6' == '198aa0b985db...b9a334bb53dc6'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
