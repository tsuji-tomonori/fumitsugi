# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'fb67ad511cb64251ba2255bb950d0c48' in {'ba9c338f535640c394e5b601da19575f', 'fb67ad511cb64251ba2255bb950d0c48'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'a74dcacc15a34d6b9a212d36383de5e7' not in {'ba9c338f535640c394e5b601da19575f', 'fb67ad511cb64251ba2255bb950d0c48'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'fb67ad511cb64251ba2255bb950d0c48' not in {'36ea17751b80409db935dccbd2b33a7c', 'ba9c338f535640c394e5b601da19575f'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'a74dcacc15a34d6b9a212d36383de5e7' in {'36ea17751b80409db935dccbd2b33a7c', 'a74dcacc15a34d6b9a212d36383de5e7', 'ba9c338f535640c394e5b601da19575f', 'fb67ad511cb64251ba2255bb950d0c48'}
```
