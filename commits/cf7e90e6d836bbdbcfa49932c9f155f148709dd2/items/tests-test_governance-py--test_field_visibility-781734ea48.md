# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'cc23edf3ff8f4cd4a25908e2657f34ed' in {'38fe6dd86e3442499fb0354c8704f32a', 'cc23edf3ff8f4cd4a25908e2657f34ed'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'ebd710fff7164da381001583841adc4b' not in {'38fe6dd86e3442499fb0354c8704f32a', 'cc23edf3ff8f4cd4a25908e2657f34ed'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'cc23edf3ff8f4cd4a25908e2657f34ed' not in {'38fe6dd86e3442499fb0354c8704f32a', 'd1ae15b3aa264a5e9090687136eca35b'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'ebd710fff7164da381001583841adc4b' in {'38fe6dd86e3442499fb0354c8704f32a', 'cc23edf3ff8f4cd4a25908e2657f34ed', 'd1ae15b3aa264a5e9090687136eca35b', 'ebd710fff7164da381001583841adc4b'}
```
