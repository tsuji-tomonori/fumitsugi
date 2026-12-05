# 文書とサイトのバケットを非公開かつ世代管理付きに保ち、削除時もデータを保持する。

検査項目 `tests/architecture/test_infrastructure.py::test_durable_storage`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L93 len(buckets) >= 2 → 3 >= 2
L96 bucket["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L97 props["VersioningConfiguration"]["Status"] == "Enabled" → 'Enabled' == 'Enabled'
L98 props["PublicAccessBlockConfiguration"] == dict.fromkeys(
            ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"), True
        ) → {'BlockPublic...uckets': True} == {'BlockPublic...uckets': True}
L96 bucket["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L97 props["VersioningConfiguration"]["Status"] == "Enabled" → 'Enabled' == 'Enabled'
L98 props["PublicAccessBlockConfiguration"] == dict.fromkeys(
            ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"), True
        ) → {'BlockPublic...uckets': True} == {'BlockPublic...uckets': True}
L96 bucket["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L97 props["VersioningConfiguration"]["Status"] == "Enabled" → 'Enabled' == 'Enabled'
L98 props["PublicAccessBlockConfiguration"] == dict.fromkeys(
            ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"), True
        ) → {'BlockPublic...uckets': True} == {'BlockPublic...uckets': True}
L102 cluster["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L103 cluster["Properties"]["DeletionProtectionEnabled"] is True → True is True
```
