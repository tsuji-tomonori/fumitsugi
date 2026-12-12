# 同時更新や重複登録を拒否し途中の変更をロールバックする。

検査項目 `tests/test_storage.py::test_store_concurrency`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
期待した例外 Conflict → 
期待した例外 Conflict → 
期待した例外 ValueError → 
L23 db.rows("g") == [{"id": "one"}] → [{'id': 'one'}] == [{'id': 'one'}]
L25 not db.versions and not db.lookup → (not {} and not {})
L26 db.get("g", "one") == {"id": "one"} → {'id': 'one'} == {'id': 'one'}
```
