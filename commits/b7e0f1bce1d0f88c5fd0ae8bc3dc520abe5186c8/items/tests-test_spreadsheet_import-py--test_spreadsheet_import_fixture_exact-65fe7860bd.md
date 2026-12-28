# ブラウザーのxlsx/CSV原本が単体検査で使う同じ合成バイトであることを確認する。

検査項目 `tests/test_spreadsheet_import.py::test_spreadsheet_import_fixture_exact`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L419 base64.b64decode(data["xlsx"]) == package() → b'PK\x03\x04\...0\x00\x00\x00' == b'PK\x03\x04\...0\x00\x00\x00'
L420 {key: base64.b64decode(raw) for key, raw in data["security"].items()} == security_packages() → {'external': ...x00\x00', ...} == {'external': ...x00\x00', ...}
L422 imp.csv_rows(base64.b64decode(data["cp932"]), "cp932", ",") == csv → [['識別子', '金額'...', '式に見える文字']] == [['識別子', '金額'...', '式に見える文字']]
L423 csv[1][0] == "001" and csv[2][1] == "=1+2" → ('001' == '001'
```
