# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'f5d5a85ba4b648938546553d2613e441' in {'6218601b68ff4fb893a0abbea19d752a', 'f5d5a85ba4b648938546553d2613e441'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'b7eca76a4b0841368e7b494694fc06ec' not in {'6218601b68ff4fb893a0abbea19d752a', 'f5d5a85ba4b648938546553d2613e441'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'f5d5a85ba4b648938546553d2613e441' not in {'6218601b68ff4fb893a0abbea19d752a', 'c2861bffc9564f358a253ea066d9797a'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'b7eca76a4b0841368e7b494694fc06ec' in {'6218601b68ff4fb893a0abbea19d752a', 'b7eca76a4b0841368e7b494694fc06ec', 'c2861bffc9564f358a253ea066d9797a', 'f5d5a85ba4b648938546553d2613e441'}
```
