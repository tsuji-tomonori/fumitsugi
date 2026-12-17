# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '62d4c6c17a1740cfb73a7ccd972b638c' in {'62d4c6c17a1740cfb73a7ccd972b638c', 'cf7c7c8be0be4694a6ba3c4ef8904163'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'eef7944ad7084d97827fef19c0944457' not in {'62d4c6c17a1740cfb73a7ccd972b638c', 'cf7c7c8be0be4694a6ba3c4ef8904163'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '62d4c6c17a1740cfb73a7ccd972b638c' not in {'9d936e4db6cd43d8bbfc772334b2d873', 'cf7c7c8be0be4694a6ba3c4ef8904163'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'eef7944ad7084d97827fef19c0944457' in {'62d4c6c17a1740cfb73a7ccd972b638c', '9d936e4db6cd43d8bbfc772334b2d873', 'cf7c7c8be0be4694a6ba3c4ef8904163', 'eef7944ad7084d97827fef19c0944457'}
```
