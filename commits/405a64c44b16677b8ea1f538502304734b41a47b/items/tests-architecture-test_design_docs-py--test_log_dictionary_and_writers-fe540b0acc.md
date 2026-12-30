# 業務ログの全項目と列挙値を型から生成し、本番コードのログ出力を共通ロガーに限定する。

検査項目 `tests/architecture/test_design_docs.py::test_log_dictionary_and_writers`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L280 all(
        f"`{name}` | {field.title} | {field.description}" in report for name, field in Event.model_fields.items()
    ) → True
L283 all(value in report for value in Operation) → True
L302 all(
        forbidden(s)
        for s in ("import logging as log", "from logging import info", "print('値')", "sys.stderr.write('値')")
    ) → True
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
L309 not forbidden(path.read_text()) → not False
```
