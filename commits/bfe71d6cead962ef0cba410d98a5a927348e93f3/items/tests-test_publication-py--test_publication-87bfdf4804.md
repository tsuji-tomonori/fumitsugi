# 自由編集は即時公開し、上位と文書の承認が揃うまで旧版を維持する。

検査項目 `tests/test_publication.py::test_publication`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L49 wiki.read(draft["id"])["id"] == old → '988d1699cc31...3bfe2296ccd06' == '988d1699cc31...3bfe2296ccd06'
期待した例外 Problem → この操作を行う権限がありません。
期待した例外 Problem → この操作を行う権限がありません。
L58 wiki.read(draft["id"], workspace=True)["id"] == draft["draft"] → '0e44df7ecbc9...96825f804dd62' == '0e44df7ecbc9...96825f804dd62'
L59 wiki.vote(draft["id"], draft["draft"], True)["published"] == draft["draft"] → '0e44df7ecbc9...96825f804dd62' == '0e44df7ecbc9...96825f804dd62'
L60 wiki.read(draft["id"], attachment="手順.txt")["data"] == "YWJj" → 'YWJj' == 'YWJj'
```
