# 自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

検査項目 `tests/test_publication.py::test_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L49 wiki.read(draft["id"])["id"] == old → '5124125dfb05...b28adfc005c39' == '5124125dfb05...b28adfc005c39'
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L58 wiki.read(draft["id"], workspace=True)["id"] == draft["draft"] → 'eb0d84c996b9...0f190cbd8bd35' == 'eb0d84c996b9...0f190cbd8bd35'
L59 wiki.vote(draft["id"], draft["draft"], True)["published"] == draft["draft"] → 'eb0d84c996b9...0f190cbd8bd35' == 'eb0d84c996b9...0f190cbd8bd35'
L60 wiki.read(draft["id"], attachment="手順.txt")["data"] == "YWJj" → 'YWJj' == 'YWJj'
```
