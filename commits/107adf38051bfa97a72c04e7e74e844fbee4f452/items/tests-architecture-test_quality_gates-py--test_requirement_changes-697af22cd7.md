# 運用担当者はIDの再利用、公開操作の未対応、理由のない受入変更を検出できる。

検査項目 `tests/architecture/test_quality_gates.py::test_requirement_changes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValueError → 公開操作の要件対応: ['GET /api/alias']
期待した例外 ValueError → 条件IDの削除・再利用: PUB-001
期待した例外 ValueError → 条件廃止の理由・代替確認がありません: PUB-001
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
期待した例外 ValueError → PR本文に「受入変更理由：」と変更内容の根拠を記載してください。
期待した例外 ValueError → 受入変更に対応するモデル・実装観測の変更がありません: QA-139
```
