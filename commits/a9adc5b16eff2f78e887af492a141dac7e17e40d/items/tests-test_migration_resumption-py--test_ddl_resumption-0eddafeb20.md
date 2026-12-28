# 管理担当者は現行のDDLと権限文の前後で停止しても別接続で再開し、元の全行と権限を保持できる。

検査項目 `tests/test_migration_resumption.py::test_ddl_resumption`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [] == []
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → [] == []
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 2, 3, 4, 5] == [0, 1, 2, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0] == [0]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → [] == []
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 2, 3, 4, 5] == [0, 1, 2, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0] == [0]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → [] == []
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 2, 3, 4, 5] == [0, 1, 2, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0, 1] == [0, 1]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → [] == []
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 2, 3, 4, 5] == [0, 1, 2, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0, 1] == [0, 1]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → [] == []
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 2, 3, 4, 5] == [0, 1, 2, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0, 1, 2] == [0, 1, 2]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → ['CREATE ROLE...p WITH LOGIN'] == ['CREATE ROLE...p WITH LOGIN']
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0, 1, 2] == [0, 1, 2]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → ['CREATE ROLE...p WITH LOGIN'] == ['CREATE ROLE...p WITH LOGIN']
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0, 1, 2, 3] == [0, 1, 2, 3]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → ["AWS IAM GRA...p WITH LOGIN'] == ["AWS IAM GRA...p WITH LOGIN']
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0, 1, 2, 3] == [0, 1, 2, 3]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → ["AWS IAM GRA...p WITH LOGIN'] == ["AWS IAM GRA...p WITH LOGIN']
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0, 1, 2, 3, 4] == [0, 1, 2, 3, 4]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → ["AWS IAM GRA...p WITH LOGIN'] == ["AWS IAM GRA...p WITH LOGIN']
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0, 1, 2, 3, 4] == [0, 1, 2, 3, 4]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → ["AWS IAM GRA...p WITH LOGIN'] == ["AWS IAM GRA...p WITH LOGIN']
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
期待した例外 Stop → 
L35 role.calls == list(range(completed)) → [0, 1, 2, 3, 4, 5] == [0, 1, 2, 3, 4, 5]
L36 role.rights == sorted(experiment.STATEMENTS[2:completed]) → ["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L37 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L43 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L45 sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5]) → [0, 1, 3, 4, 5] == [0, 1, 3, 4, 5]
L46 role.rights == grants and experiment.snapshot(path) == before → (["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L49 len(proofs) == 12 → 12 == 12
```
