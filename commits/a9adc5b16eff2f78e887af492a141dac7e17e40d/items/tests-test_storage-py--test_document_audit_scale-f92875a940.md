# 旧形式と現形式の監査履歴を統合し、他文書の新しい履歴を索引で読み飛ばす。

検査項目 `tests/test_storage.py::test_document_audit_scale`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L334 result["returned"] == 2 and result["vm_steps_under"] <= 600 → (2 == 2 and 100 <= 600)
```
