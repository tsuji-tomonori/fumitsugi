# 文書とサイトのバケットを非公開かつ世代管理付きに保ち、削除時もデータを保持する。

検査項目 `tests/architecture/test_infrastructure.py::test_durable_storage`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L196 len(buckets) >= 2 → 3 >= 2
L199 bucket["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L200 props["VersioningConfiguration"]["Status"] == "Enabled" → 'Enabled' == 'Enabled'
L201 props["PublicAccessBlockConfiguration"] == dict.fromkeys(
            ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"), True
        ) → {'BlockPublic...uckets': True} == {'BlockPublic...uckets': True}
L199 bucket["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L200 props["VersioningConfiguration"]["Status"] == "Enabled" → 'Enabled' == 'Enabled'
L201 props["PublicAccessBlockConfiguration"] == dict.fromkeys(
            ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"), True
        ) → {'BlockPublic...uckets': True} == {'BlockPublic...uckets': True}
L199 bucket["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L200 props["VersioningConfiguration"]["Status"] == "Enabled" → 'Enabled' == 'Enabled'
L201 props["PublicAccessBlockConfiguration"] == dict.fromkeys(
            ("BlockPublicAcls", "BlockPublicPolicy", "IgnorePublicAcls", "RestrictPublicBuckets"), True
        ) → {'BlockPublic...uckets': True} == {'BlockPublic...uckets': True}
L205 cluster["DeletionPolicy"] == "Retain" → 'Retain' == 'Retain'
L206 cluster["Properties"]["DeletionProtectionEnabled"] is True → True is True
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in []) == False
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in []) == False
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in [{'Ref': 'DatabaseDependencies5004E53B'}]) == True
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in [{'Ref': 'DatabaseDependencies5004E53B'}]) == True
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in [{'Ref': 'DatabaseDependencies5004E53B'}]) == True
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in []) == False
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in []) == False
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in [{'Ref': 'DatabaseDependencies5004E53B'}]) == True
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in []) == False
L216 ({"Ref": layer} in props.get("Layers", [])) == connects → ({'Ref': 'DatabaseDependencies5004E53B'} in [{'Ref': 'PublishSiteAwsCliLayerD4FFE3DF'}]) == False
```
