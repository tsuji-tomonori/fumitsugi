# 世代を省略する旧クライアントの再送で同一担当者の二段目を確定させず、最新世代でだけ続行できる。

検査項目 `tests/test_publication.py::test_legacy_vote_replay`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 同じ担当者の次の段階は再読込してください。
L222 wiki.row("rev", draft["draft"])["votes"] == ["lead"] → ['lead'] == ['lead']
L224 result["published"] == draft["draft"] → 'a39d3ca9b9df...b1ce8c63b024b' == 'a39d3ca9b9df...b1ce8c63b024b'
```
