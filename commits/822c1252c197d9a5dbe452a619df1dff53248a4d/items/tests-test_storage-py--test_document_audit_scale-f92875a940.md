# 旧形式と現形式の監査履歴を統合し、他文書の新しい履歴を索引で読み飛ばす。

検査項目 `tests/test_storage.py::test_document_audit_scale`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L129 result["returned"] == 2 and result["vm_steps_under"] <= 600 → (2 == 2 and 100 <= 600)
```
