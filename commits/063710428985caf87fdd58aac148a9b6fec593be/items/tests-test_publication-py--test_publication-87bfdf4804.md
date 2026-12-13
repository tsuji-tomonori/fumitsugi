# 自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

検査項目 `tests/test_publication.py::test_publication`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L49 wiki.read(draft["id"])["id"] == old → 'b9f5fbf53d7d...992dbcd1e4cad' == 'b9f5fbf53d7d...992dbcd1e4cad'
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L58 wiki.read(draft["id"], workspace=True)["id"] == draft["draft"] → '8d6dd7175d0a...056403e1b5b3d' == '8d6dd7175d0a...056403e1b5b3d'
L59 wiki.vote(draft["id"], draft["draft"], True)["published"] == draft["draft"] → '8d6dd7175d0a...056403e1b5b3d' == '8d6dd7175d0a...056403e1b5b3d'
L60 wiki.read(draft["id"], attachment="手順.txt")["data"] == "YWJj" → 'YWJj' == 'YWJj'
```
