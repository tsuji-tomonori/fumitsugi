# 本文・版キー・TLS接続・移行用と実行用の資格情報を確認する。

検査項目 `tests/test_storage.py::test_aws_adapters`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L42 (saved["Key"], saved["IfNoneMatch"]) == ("revisions/version", "*") → ('revisions/version', '*') == ('revisions/version', '*')
L45 repo.read("version") == {"body": "本文"} → {'body': '本文'} == {'body': '本文'}
L46 data.closed → True
L49 store.connect()["user"] == "fumitsugi_app" → 'fumitsugi_app' == 'fumitsugi_app'
L50 store.connect(True)["sslmode"] == "verify-full" → 'verify-full' == 'verify-full'
```
