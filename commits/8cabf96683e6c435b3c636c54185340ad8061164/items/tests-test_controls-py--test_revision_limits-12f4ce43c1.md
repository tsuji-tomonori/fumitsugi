# 添付名の重複と本文・添付のサイズ超過を公開前に弾く。

検査項目 `tests/test_controls.py::test_revision_limits`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 ValidationError → 1 validation error for Revision
L33 "添付名が重複" in error.value.errors()[0]["msg"] → '添付名が重複' in 'Value error, 添付名が重複しています。'
期待した例外 ValidationError → 1 validation error for Revision
L36 "添付の合計" in error.value.errors()[0]["msg"] → '添付の合計' in 'Value error, 添付の合計は1 MB以内にしてください。'
期待した例外 ValidationError → 1 validation error for Revision
L39 "本文は50 KB以内" in error.value.errors()[0]["msg"] → '本文は50 KB以内' in 'Value error, 本文は50 KB以内にしてください。'
```
