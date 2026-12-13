# 管理者が項目ごとに値の表示範囲を選び、上長は所属員のプロジェクトを確認できる。

検査項目 `tests/test_governance.py::test_field_visibility`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L22 project["id"] in {g["id"] for g in wiki.groups()} → 'fa98ababda28422eb5e5ea8ae3c3c752' in {'de8a59e742934b5bb7b43e36ccb84671', 'fa98ababda28422eb5e5ea8ae3c3c752'}
L23 tag["id"] not in {g["id"] for g in wiki.groups()} → 'e911a18af7834d5ea5e09511fa8eba88' not in {'de8a59e742934b5bb7b43e36ccb84671', 'fa98ababda28422eb5e5ea8ae3c3c752'}
L26 project["id"] not in {g["id"] for g in wiki.groups()} → 'fa98ababda28422eb5e5ea8ae3c3c752' not in {'61ae850b6a0d4889842ecabd175a6adb', 'de8a59e742934b5bb7b43e36ccb84671'}
L28 tag["id"] in {g["id"] for g in wiki.groups()} → 'e911a18af7834d5ea5e09511fa8eba88' in {'61ae850b6a0d4889842ecabd175a6adb', 'de8a59e742934b5bb7b43e36ccb84671', 'e911a18af7834d5ea5e09511fa8eba88', 'fa98ababda28422eb5e5ea8ae3c3c752'}
```
