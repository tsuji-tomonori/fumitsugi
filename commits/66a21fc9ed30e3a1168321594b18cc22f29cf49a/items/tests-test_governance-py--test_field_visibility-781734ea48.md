# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → '586b1157e3be46dab9bf5935da89fc71' in {'586b1157e3be46dab9bf5935da89fc71', '5c5a2f18367a43e29f70634e88009f03'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '95474e2688b541f0ab94a82353f606cb' not in {'586b1157e3be46dab9bf5935da89fc71', '5c5a2f18367a43e29f70634e88009f03'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → '586b1157e3be46dab9bf5935da89fc71' not in {'5c5a2f18367a43e29f70634e88009f03', 'cdd4ea01a3a148b481648e4b8ea963b6'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '95474e2688b541f0ab94a82353f606cb' in {'586b1157e3be46dab9bf5935da89fc71', '5c5a2f18367a43e29f70634e88009f03', '95474e2688b541f0ab94a82353f606cb', 'cdd4ea01a3a148b481648e4b8ea963b6'}
```
