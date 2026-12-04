# 自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

検査項目 `tests/test_publication.py::test_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L49 wiki.read(draft["id"])["id"] == old → '365921955059...35d12eac3ffb2' == '365921955059...35d12eac3ffb2'
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L58 wiki.read(draft["id"], workspace=True)["id"] == draft["draft"] → '93e97791a2ec...05cfc586af1f4' == '93e97791a2ec...05cfc586af1f4'
L59 wiki.vote(draft["id"], draft["draft"], True)["published"] == draft["draft"] → '93e97791a2ec...05cfc586af1f4' == '93e97791a2ec...05cfc586af1f4'
L60 wiki.read(draft["id"], attachment="手順.txt")["data"] == "YWJj" → 'YWJj' == 'YWJj'
```
