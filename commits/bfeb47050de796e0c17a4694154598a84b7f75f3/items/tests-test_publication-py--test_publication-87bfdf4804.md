# 自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

検査項目 `tests/test_publication.py::test_publication`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L49 wiki.read(draft["id"])["id"] == old → 'd70d77a5e6ec...c8d9d563c9aa3' == 'd70d77a5e6ec...c8d9d563c9aa3'
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L58 wiki.read(draft["id"], workspace=True)["id"] == draft["draft"] → '9534ed0729c0...b1e39e673dfed' == '9534ed0729c0...b1e39e673dfed'
L59 wiki.vote(draft["id"], draft["draft"], True)["published"] == draft["draft"] → '9534ed0729c0...b1e39e673dfed' == '9534ed0729c0...b1e39e673dfed'
L60 wiki.read(draft["id"], attachment="手順.txt")["data"] == "YWJj" → 'YWJj' == 'YWJj'
```
