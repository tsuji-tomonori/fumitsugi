# 自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

検査項目 `tests/test_publication.py::test_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L49 wiki.read(draft["id"])["id"] == old → 'e00e351186ec...0d4ca4dda274e' == 'e00e351186ec...0d4ca4dda274e'
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L58 wiki.read(draft["id"], workspace=True)["id"] == draft["draft"] → '1b92d86764e3...3c6938a570146' == '1b92d86764e3...3c6938a570146'
L59 wiki.vote(draft["id"], draft["draft"], True)["published"] == draft["draft"] → '1b92d86764e3...3c6938a570146' == '1b92d86764e3...3c6938a570146'
L60 wiki.read(draft["id"], attachment="手順.txt")["data"] == "YWJj" → 'YWJj' == 'YWJj'
```
