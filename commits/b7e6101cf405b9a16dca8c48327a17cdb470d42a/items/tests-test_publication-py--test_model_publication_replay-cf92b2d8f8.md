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
L247 stored["published"] == revisions[published] → '16bd68a60a60...2cc0d34a82774' == '16bd68a60a60...2cc0d34a82774'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16bd68a60a6...cc0d34a82774'} == {'16bd68a60a6...cc0d34a82774'}
L246 stored["draft"] == revisions[draft] → '1aa28ab50084...2e82d305bbe56' == '1aa28ab50084...2e82d305bbe56'
L247 stored["published"] == revisions[published] → '16bd68a60a60...2cc0d34a82774' == '16bd68a60a60...2cc0d34a82774'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16bd68a60a6...cc0d34a82774'} == {'16bd68a60a6...cc0d34a82774'}
L246 stored["draft"] == revisions[draft] → '1aa28ab50084...2e82d305bbe56' == '1aa28ab50084...2e82d305bbe56'
L247 stored["published"] == revisions[published] → '16bd68a60a60...2cc0d34a82774' == '16bd68a60a60...2cc0d34a82774'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16bd68a60a6...cc0d34a82774'} == {'16bd68a60a6...cc0d34a82774'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '1aa28ab50084...2e82d305bbe56' == '1aa28ab50084...2e82d305bbe56'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'16bd68a60a6...e82d305bbe56'} == {'16bd68a60a6...e82d305bbe56'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e7cd796b89f8...325efe0e06576' == 'e7cd796b89f8...325efe0e06576'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7cd796b89f...25efe0e06576'} == {'e7cd796b89f...25efe0e06576'}
L246 stored["draft"] == revisions[draft] → 'a48d9689dd0d...34ea7b4122ada' == 'a48d9689dd0d...34ea7b4122ada'
L247 stored["published"] == revisions[published] → 'e7cd796b89f8...325efe0e06576' == 'e7cd796b89f8...325efe0e06576'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7cd796b89f...25efe0e06576'} == {'e7cd796b89f...25efe0e06576'}
L246 stored["draft"] == revisions[draft] → 'a48d9689dd0d...34ea7b4122ada' == 'a48d9689dd0d...34ea7b4122ada'
L247 stored["published"] == revisions[published] → 'e7cd796b89f8...325efe0e06576' == 'e7cd796b89f8...325efe0e06576'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7cd796b89f...25efe0e06576'} == {'e7cd796b89f...25efe0e06576'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → 'e7cd796b89f8...325efe0e06576' == 'e7cd796b89f8...325efe0e06576'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7cd796b89f...25efe0e06576'} == {'e7cd796b89f...25efe0e06576'}
L246 stored["draft"] == revisions[draft] → '302fde333706...8abe429167134' == '302fde333706...8abe429167134'
L247 stored["published"] == revisions[published] → 'e7cd796b89f8...325efe0e06576' == 'e7cd796b89f8...325efe0e06576'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7cd796b89f...25efe0e06576'} == {'e7cd796b89f...25efe0e06576'}
L246 stored["draft"] == revisions[draft] → '302fde333706...8abe429167134' == '302fde333706...8abe429167134'
L247 stored["published"] == revisions[published] → 'e7cd796b89f8...325efe0e06576' == 'e7cd796b89f8...325efe0e06576'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'e7cd796b89f...25efe0e06576'} == {'e7cd796b89f...25efe0e06576'}
L246 stored["draft"] == revisions[draft] → None == None
L247 stored["published"] == revisions[published] → '302fde333706...8abe429167134' == '302fde333706...8abe429167134'
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → {'302fde33370...25efe0e06576'} == {'302fde33370...25efe0e06576'}
L246 stored["draft"] == revisions[draft] → 'b345001471e2...ae8159fa7d7c0' == 'b345001471e2...ae8159fa7d7c0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'b345001471e2...ae8159fa7d7c0' == 'b345001471e2...ae8159fa7d7c0'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fdd16e69e7a3...84bd48f599655' == 'fdd16e69e7a3...84bd48f599655'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 0 == 0
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
L246 stored["draft"] == revisions[draft] → 'fdd16e69e7a3...84bd48f599655' == 'fdd16e69e7a3...84bd48f599655'
L247 stored["published"] == revisions[published] → None == None
L248 (len(wiki.row("rev", stored["draft"])["votes"]) if stored["draft"] else 0) == votes → 1 == 1
L251 {e["id"] for e in wiki.db.rows("outbox") if e["document"] == document["id"]} == set(
                published_events
            ) → set() == set()
```
