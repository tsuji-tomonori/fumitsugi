# 認証値を除いた実測値を証跡に残し、標準出力の原文は公開しない。

検査項目 `tests/architecture/test_item_evidence.py::test_sanitized_observations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L183 (
        "HTTP 200" in result
        and "secret-" not in result
        and "system-out" not in result
        and "[非表示]" not in result
    ) → ('HTTP 200' in '<?xml version=\'1.0\' encoding=\'utf-8\'?>\n<testcase><properties><property name="observation" value="HTTP 200 Bearer [非表示] access_token=[非表示] X-Api-Key: [非表示] [非表示]" /></properties></testcase>' and 'secret-' not in '<?xml versi...></testcase>'
```
