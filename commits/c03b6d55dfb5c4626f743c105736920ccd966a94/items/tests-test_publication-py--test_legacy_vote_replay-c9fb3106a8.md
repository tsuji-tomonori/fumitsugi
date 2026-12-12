# 世代を省略する旧クライアントの再送で同一担当者の二段目を確定させず、最新世代でだけ続行できる。

検査項目 `tests/test_publication.py::test_legacy_vote_replay`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 同じ担当者の次の段階は再読込してください。
L231 wiki.row("rev", draft["draft"])["votes"] == ["lead"] → ['lead'] == ['lead']
L233 result["published"] == draft["draft"] → '14f714774c6e...b1cb4f7a24b4e' == '14f714774c6e...b1cb4f7a24b4e'
```
