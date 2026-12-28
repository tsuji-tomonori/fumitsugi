# 入力を分割し推論失敗・欠落を検出する。

検査項目 `tests/test_embeddings.py::test_encoder`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L21 len(embeddings.vectors(["本文"] * 25, "検索文書: ")) == 25 → 25 == 25
L22 calls == [24, 1] → [24, 1] == [24, 1]
期待した例外 RuntimeError → 埋め込みモデルの推論に失敗しました。
期待した例外 ValueError → 推論の形式が一致しません。
期待した例外 ValueError → 推論の形式が一致しません。
期待した例外 ValueError → 推論の形式が一致しません。
期待した例外 ValueError → 推論の件数が一致しません。
```
