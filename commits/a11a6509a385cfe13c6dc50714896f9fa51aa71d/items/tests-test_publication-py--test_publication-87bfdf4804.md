# 自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

検査項目 `tests/test_publication.py::test_publication`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L49 wiki.read(draft["id"])["id"] == old → 'c0c05f713653...40e8abb0de557' == 'c0c05f713653...40e8abb0de557'
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L58 wiki.read(draft["id"], workspace=True)["id"] == draft["draft"] → 'f2a9ae19014f...bbf0494d18144' == 'f2a9ae19014f...bbf0494d18144'
L59 wiki.vote(draft["id"], draft["draft"], True)["published"] == draft["draft"] → 'f2a9ae19014f...bbf0494d18144' == 'f2a9ae19014f...bbf0494d18144'
L60 wiki.read(draft["id"], attachment="手順.txt")["data"] == "YWJj" → 'YWJj' == 'YWJj'
```
