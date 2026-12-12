# 世代を省略する旧クライアントの再送で同一担当者の二段目を確定させず、最新世代でだけ続行できる。

検査項目 `tests/test_publication.py::test_legacy_vote_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 Problem → 同じ担当者の次の段階は再読込してください。
L222 wiki.row("rev", draft["draft"])["votes"] == ["lead"] → ['lead'] == ['lead']
L224 result["published"] == draft["draft"] → 'dd9158fb49e0...32c373271a6a2' == 'dd9158fb49e0...32c373271a6a2'
```
