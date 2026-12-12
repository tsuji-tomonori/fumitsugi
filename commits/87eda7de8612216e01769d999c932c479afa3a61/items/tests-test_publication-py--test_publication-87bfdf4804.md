# 自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

検査項目 `tests/test_publication.py::test_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L49 wiki.read(draft["id"])["id"] == old → 'f046418bd2ae...4dc8587126043' == 'f046418bd2ae...4dc8587126043'
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L58 wiki.read(draft["id"], workspace=True)["id"] == draft["draft"] → 'ae090a0bca2c...3b9f6f4980e8e' == 'ae090a0bca2c...3b9f6f4980e8e'
L59 wiki.vote(draft["id"], draft["draft"], True)["published"] == draft["draft"] → 'ae090a0bca2c...3b9f6f4980e8e' == 'ae090a0bca2c...3b9f6f4980e8e'
L60 wiki.read(draft["id"], attachment="手順.txt")["data"] == "YWJj" → 'YWJj' == 'YWJj'
```
