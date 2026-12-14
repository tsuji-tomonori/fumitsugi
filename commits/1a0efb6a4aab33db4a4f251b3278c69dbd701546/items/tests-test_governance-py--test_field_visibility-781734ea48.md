# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'cf311957c0ea4e4e9d13191705ca40af' in {'47014fdc7955443b95996a1cbcc2041d', 'cf311957c0ea4e4e9d13191705ca40af'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'f26f7a58265649efaff612f80aa82d12' not in {'47014fdc7955443b95996a1cbcc2041d', 'cf311957c0ea4e4e9d13191705ca40af'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'cf311957c0ea4e4e9d13191705ca40af' not in {'140ef5e2330e425a965d9645d6d10fd9', '47014fdc7955443b95996a1cbcc2041d'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'f26f7a58265649efaff612f80aa82d12' in {'140ef5e2330e425a965d9645d6d10fd9', '47014fdc7955443b95996a1cbcc2041d', 'cf311957c0ea4e4e9d13191705ca40af', 'f26f7a58265649efaff612f80aa82d12'}
```
