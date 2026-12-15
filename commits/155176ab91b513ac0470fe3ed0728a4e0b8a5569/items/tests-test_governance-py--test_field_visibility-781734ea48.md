# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'b0bb919aadf34509a97ddda6cf8e8e20' in {'1798ba53bab741a1b3c4575da042b001', 'b0bb919aadf34509a97ddda6cf8e8e20'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'de8210e9df384af18bd09a38dff72cd2' not in {'1798ba53bab741a1b3c4575da042b001', 'b0bb919aadf34509a97ddda6cf8e8e20'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'b0bb919aadf34509a97ddda6cf8e8e20' not in {'1798ba53bab741a1b3c4575da042b001', 'cba10034e60c4d4ca9980cacdc124807'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'de8210e9df384af18bd09a38dff72cd2' in {'1798ba53bab741a1b3c4575da042b001', 'b0bb919aadf34509a97ddda6cf8e8e20', 'cba10034e60c4d4ca9980cacdc124807', 'de8210e9df384af18bd09a38dff72cd2'}
```
