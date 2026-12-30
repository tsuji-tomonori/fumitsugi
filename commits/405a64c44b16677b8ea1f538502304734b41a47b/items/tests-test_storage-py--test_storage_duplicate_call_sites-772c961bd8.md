# 同一行の二重更新と同じSQL文の追加実行を、既存登録への重複吸収として見逃さない。

検査項目 `tests/test_storage.py::test_storage_duplicate_call_sites`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L4645 sources(tmp_path) == baseline and check_writers(tmp_path) == writes → ([('access', '...efetch'), ...] == [('access', '...efetch'), ...]
L4646 static_summary(tmp_path) == summary → {'kinds': 31,...ows': 88, ...} == {'kinds': 31,...ows': 88, ...}
L4650 original.count(write) == 1 → 1 == 1
期待した例外 ValueError → 保存先呼出しの登録が重複しています。
L4661 original.count(statement) == 1 → 1 == 1
期待した例外 ValueError → SQL呼出しの登録が重複しています。store.py:255: ('store.py', 'connect', 'SCHEMA')
L4661 original.count(statement) == 1 → 1 == 1
期待した例外 ValueError → SQL呼出しの登録が重複しています。store.py:563: ('remove', 'DELETE FROM entries WHERE kind=? AND id=?')
L4666 sources(tmp_path) == baseline and check_writers(tmp_path) == writes → ([('access', '...efetch'), ...] == [('access', '...efetch'), ...]
L4667 static_summary(tmp_path) == summary → {'kinds': 31,...ows': 88, ...} == {'kinds': 31,...ows': 88, ...}
```
