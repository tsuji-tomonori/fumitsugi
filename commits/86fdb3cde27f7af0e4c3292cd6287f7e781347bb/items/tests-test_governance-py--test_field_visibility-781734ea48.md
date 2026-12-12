# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'a485e2a933a74f94a3907750aecaa76a' in {'515aae55c16345c5966d00f12ddd5ca6', 'a485e2a933a74f94a3907750aecaa76a'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → '50987a5454e24486903f770b5242ad6f' not in {'515aae55c16345c5966d00f12ddd5ca6', 'a485e2a933a74f94a3907750aecaa76a'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'a485e2a933a74f94a3907750aecaa76a' not in {'515aae55c16345c5966d00f12ddd5ca6', '56a57f9eb9df4cbe94d052d734914131'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → '50987a5454e24486903f770b5242ad6f' in {'50987a5454e24486903f770b5242ad6f', '515aae55c16345c5966d00f12ddd5ca6', '56a57f9eb9df4cbe94d052d734914131', 'a485e2a933a74f94a3907750aecaa76a'}
```
