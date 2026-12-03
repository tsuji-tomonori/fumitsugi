# 文書とサイトのバケットを非公開かつ世代管理付きに保ち、削除時もデータを保持する。

検査項目 `tests/architecture/test_infrastructure.py::test_durable_storage`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L92 len(buckets) >= 2 → 2 >= 2
L95 bucket["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L96 props["VersioningConfiguration"]["Status"] == "Enabled" → 'Enabled' == 'Enabled'
L97 props["PublicAccessBlockConfiguration"] == dict.fromkeys(
            ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"), True
        ) → {'BlockPublic...uckets': True} == {'BlockPublic...uckets': True}
L95 bucket["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L96 props["VersioningConfiguration"]["Status"] == "Enabled" → 'Enabled' == 'Enabled'
L97 props["PublicAccessBlockConfiguration"] == dict.fromkeys(
            ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"), True
        ) → {'BlockPublic...uckets': True} == {'BlockPublic...uckets': True}
L101 cluster["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L102 cluster["Properties"]["DeletionProtectionEnabled"] is True → True is True
```
