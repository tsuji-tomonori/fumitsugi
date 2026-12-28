# 二重起動で先発と後発が利用ロール未作成を観測しても、重複を失敗として再実行し、補填も一度に保つ。

検査項目 `tests/test_migration_resumption.py::test_double_migration`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 IntegrityError → UNIQUE constraint failed: grants.statement
L68 inner == [{"migrated": True}] → [{'migrated': True}] == [{'migrated': True}]
L69 worker.migrate({}, None) == {"migrated": True} → {'migrated': True} == {'migrated': True}
L70 role.calls == [0, 1, 0, 1, 2, 3, 4, 5, 0, 1, 3, 4, 5] → [0, 1, 0, 1, 2, 3, ...] == [0, 1, 0, 1, 2, 3, ...]
L71 experiment.snapshot(path) == before → (0, [('access... 1, None, 0)]) == (0, [('access... 1, None, 0)])
L72 role.rights == sorted([experiment.ROLE, *experiment.BINDINGS, experiment.TABLE]) → ["AWS IAM GRA...umitsugi_app'] == ["AWS IAM GRA...umitsugi_app']
L76 floor == 1 and schema == before[2] → (1 == 1 and [(0, 'kind', ..., 1, None, 0)] == [(0, 'kind', ..., 1, None, 0)]
L77 rows == [experiment.BASE[0], ("doc", "a", 8, '{"id":"a","access_epoch":0}'), experiment.BASE[2]] → [('access', '...s_epoch":6}')] == [('access', '...s_epoch":6}')]
```
