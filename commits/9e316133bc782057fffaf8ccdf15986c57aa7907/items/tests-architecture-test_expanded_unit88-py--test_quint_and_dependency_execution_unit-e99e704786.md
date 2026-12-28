# 全形式シャード・実装観測の版固定、固定依存監査の入力と取得失敗の拒否を独立した実ファイルと実行境界で検査する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_quint_and_dependency_execution_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

````text
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/access.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/access.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/admin.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/admin.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph_layers.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph_layers.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/document_authorization.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/document_authorization.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/publication.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/publication.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_governance.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_governance.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_records.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_records.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/suspension.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/suspension.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/decision_race.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/decision_race.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7964 report["sha"] == source and len(calls) == 2 * len(models) and len(report["shards"]) == len(models) → ('9e316133bc78...5986c57aa7907' == '9e316133bc78...5986c57aa7907'
L7965 report["storage"]["verified"].keys() == FORMAL.keys() → dict_keys(['d...iew', 'rule']) == dict_keys(['d...iew', 'rule'])
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/access.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/admin.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph_layers.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/decision_race.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/document_authorization.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/publication.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_governance.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_records.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/suspension.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
期待した例外 ValueError → モデル検査が完走していません。tests/formal/access.qnt
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/access.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/access.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/admin.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/admin.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph_layers.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph_layers.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/decision_race.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/decision_race.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/document_authorization.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/document_authorization.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/publication.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/publication.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_governance.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_governance.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_records.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_records.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/suspension.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/suspension.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
期待した例外 ValueError → モデル検査が完走していません。tests/formal/access.qnt
L7933 args[:4] == [sys.executable, "-m", "pytest", "-q"] and kwargs["check"] → (['/home/runne...pytest', '-q'] == ['/home/runne...pytest', '-q']
L7935 args[5:] == quint_checks.implementation_nodes() → ['tests/test_...uptions', ...] == ['tests/test_...uptions', ...]
L7996 result["sha"] == source and set(result["tests"]) == set(quint_checks.implementation_nodes()) → ('9e316133bc78...5986c57aa7907' == '9e316133bc78...5986c57aa7907'
L7997 Path("build/model-storage-binding.json").is_file() → True
期待した例外 ValueError → 保存先の実装検査SHAが一致しません。
L7933 args[:4] == [sys.executable, "-m", "pytest", "-q"] and kwargs["check"] → (['/home/runne...pytest', '-q'] == ['/home/runne...pytest', '-q']
L7935 args[5:] == quint_checks.implementation_nodes() → ['tests/test_...uptions', ...] == ['tests/test_...uptions', ...]
期待した例外 SystemExit → 0
L8005 stopped.value.code == 0 → 0 == 0
期待した例外 SystemExit → 2
L8010 stopped.value.code == 2 → 2 == 2
期待した例外 SystemExit → 2
L8010 stopped.value.code == 2 → 2 == 2
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/access.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/access.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/admin.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/admin.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph_layers.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph_layers.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/decision_race.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/decision_race.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/document_authorization.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/document_authorization.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/publication.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/publication.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_governance.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_governance.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_records.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_records.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/suspension.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/suspension.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/access.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/access.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/admin.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/admin.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/decision_race.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/decision_race.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/document_authorization.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/document_authorization.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/publication.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/publication.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_governance.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_governance.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_records.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/storage_records.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/suspension.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/suspension.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph_layers.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7953 args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"] → ('test' == 'test'
L7946 args[0] == "quint-fixture" → 'quint-fixture' == 'quint-fixture'
L7948 name in expected → PosixPath('tests/formal/approval_graph_layers.qnt') in {PosixPath('tests/formal/access.qnt'): {'staleRevokeTest'}, PosixPath('tests/formal/admin.qnt'): {'staleTest'}, PosixPath('tests/formal/approval_graph.qnt'): set(), PosixPath('tests/formal/approval_graph_layers.qnt'): set(), ...}
L7951 args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"] → ['--invariant..., '--seed=42'] == ['--invariant..., '--seed=42']
L8015 "逐次" in (tmp_path / "summary").read_text() and "並列" in (tmp_path / "summary").read_text() → ('逐次' in '\n\n```json\n{\n  "逐次": {\n    "sha": "9e316133bc782057fffaf8ccdf15986c57aa7907",\n    "seconds": 0.007,\n    "shards...者と承認者の分離、評価条件"\n        }\n      },\n      "unregistered": [],\n      "unregistered_reasons": {}\n    }\n  }\n}\n```\n' and '並列' in '\n\n```json\n{\n  "逐次": {\n    "sha": "9e316133bc782057fffaf8ccdf15986c57aa7907",\n    "seconds": 0.007,\n    "shards...者と承認者の分離、評価条件"\n 
L8016 "並列" in capsys.readouterr().out → '並列' in 'ok staleRevokeTest passed 1 test(s)\n\nok staleTest passed 1 test(s)\n\n\nok twoStagesTest passed 1 test(s)\nok inter...組織の提案者と承認者の分離、評価条件"\n        }\n      },\n      "unregistered": [],\n      "unregistered_reasons": {}\n    }\n  }\n}\n'
L8019 dependencies.scope(lock, "# comment\n\nexample==1.0") == {"example": "1.0"} → {'example': '1.0'} == {'example': '1.0'}
期待した例外 AuditInputError → 監査対象は固定版でなければなりません。
期待した例外 AuditInputError → 監査対象は固定版でなければなりません。
期待した例外 AuditInputError → 固定ロックにない監査対象です。
期待した例外 AuditInputError → 監査対象の重複です。
期待した例外 AuditInputError → 監査対象が空です。
期待した例外 AuditInputError → 監査結果の形式が一致しません。
期待した例外 AuditInputError → 未監査の依存が含まれます。
期待した例外 AuditInputError → 監査結果の依存・該当版・脆弱性一覧の形式が一致しません。
期待した例外 AuditInputError → 脆弱性IDか修正版の形式が一致しません。
L8037 dependencies.findings(
        {"dependencies": [{"name": "example", "version": "1.0", "vulns": []}]}, {"example": "1.0"}
    ) == [{"name": "example", "version": "1.0", "vulns": []}] → [{'name': 'ex... 'vulns': []}] == [{'name': 'ex... 'vulns': []}]
L8055 browser_calls == [(sys.argv[1:], tmp_path / "browser.json"), (sys.argv[1:], None)] → [(['/fixture/...deps'], None)] == [(['/fixture/...deps'], None)]
````
