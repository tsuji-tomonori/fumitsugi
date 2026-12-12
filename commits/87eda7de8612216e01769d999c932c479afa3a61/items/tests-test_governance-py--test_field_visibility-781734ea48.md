# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'c49a4524d4b64ed6b5aa85c057be7a2a' in {'15e16377f0334a11aa2156ed15a7ea5d', 'c49a4524d4b64ed6b5aa85c057be7a2a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '899383fcd3f443adac35bdf425f145b6' not in {'15e16377f0334a11aa2156ed15a7ea5d', 'c49a4524d4b64ed6b5aa85c057be7a2a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'c49a4524d4b64ed6b5aa85c057be7a2a' not in {'15e16377f0334a11aa2156ed15a7ea5d', '88da3840f94a4436aded8b0c4f58808a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '899383fcd3f443adac35bdf425f145b6' in {'15e16377f0334a11aa2156ed15a7ea5d', '88da3840f94a4436aded8b0c4f58808a', '899383fcd3f443adac35bdf425f145b6', 'c49a4524d4b64ed6b5aa85c057be7a2a'}
```
