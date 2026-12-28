# ブラウザーの日本語PDF・式・秘密行/列・画像原本が純fixtureと同じ構造・値であることを確認する。

検査項目 `tests/test_spreadsheet_export.py::test_spreadsheet_export_browser_fixture_exact`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L389 canonical_fixture(recorded) == canonical_fixture(browser_fixture()) → {'chart_place...sion': 1, ...} == {'chart_place...sion': 1, ...}
```
