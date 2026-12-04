# 本文・版キー・TLS接続・移行用と実行用の資格情報を確認する。

検査項目 `tests/test_storage.py::test_aws_adapters`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L37 (saved["Key"], saved["IfNoneMatch"]) == ("revisions/version", "*") → ('revisions/version', '*') == ('revisions/version', '*')
L40 repo.read("version") == {"body": "本文"} → {'body': '本文'} == {'body': '本文'}
L41 data.closed → True
L44 store.connect()["user"] == "fumitsugi_app" → 'fumitsugi_app' == 'fumitsugi_app'
L45 store.connect(True)["sslmode"] == "verify-full" → 'verify-full' == 'verify-full'
```
