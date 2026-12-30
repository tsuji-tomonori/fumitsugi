# 添付名の重複と本文・添付のサイズ超過を公開前に弾く。

検査項目 `tests/test_controls.py::test_revision_limits`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 ValidationError → 1 validation error for Revision
L47 "添付名が重複" in error.value.errors()[0]["msg"] → '添付名が重複' in 'Value error, 添付名が重複しています。'
期待した例外 ValidationError → 1 validation error for Revision
L50 "添付の合計" in error.value.errors()[0]["msg"] → '添付の合計' in 'Value error, 添付の合計は1 MB以内にしてください。'
期待した例外 ValidationError → 1 validation error for Revision
L53 "本文は50 KB以内" in error.value.errors()[0]["msg"] → '本文は50 KB以内' in 'Value error, 本文は50 KB以内にしてください。'
```
