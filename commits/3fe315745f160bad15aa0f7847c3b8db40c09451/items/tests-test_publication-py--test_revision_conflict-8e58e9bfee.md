# 改訂・差戻し・承認者変更で以前の署名を再利用できない。

検査項目 `tests/test_publication.py::test_revision_conflict`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → 承認対象の版が更新されています。
期待した例外 Problem → 別の変更を読み込み直してください。
期待した例外 Problem → 承認者が変更されました。再提出してください。
L86 wiki.vote(newer["id"], newer["draft"], False)["draft"] is None → None is None
```
