# 全変更種別・不明なパスでも同じ版の必須検査が選ばれ、集約条件は実設定と一致する。

検査項目 `tests/architecture/test_quality_gates.py::test_gate_layout[packages/infra/app.py]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L172 set(gates.selection([path])["required"]) == set(jobs["test"]["needs"]) → {'G1', 'G2', 'G3', 'G4', 'G5'} == {'G1', 'G2', 'G3', 'G4', 'G5'}
L174 jobs[gate]["needs"] == list(needs) → ['references'] == ['references']
L175 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L177 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 1' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
L174 jobs[gate]["needs"] == list(needs) → ['architecture'] == ['architecture']
L175 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L177 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 1' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
L174 jobs[gate]["needs"] == list(needs) → ['quint', 'lean', 'replay'] == ['quint', 'lean', 'replay']
L175 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L177 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 3' in 'jq -e \'length == 3 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 3 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
L174 jobs[gate]["needs"] == list(needs) → ['quality', '...browser', ...] == ['quality', '...browser', ...]
L175 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L177 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 8' in 'jq -e \'length == 8 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 8 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
L174 jobs[gate]["needs"] == list(needs) → ['reports', '...ive-coverage'] == ['reports', '...ive-coverage']
L175 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L177 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 6' in 'jq -e \'length == 6 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 6 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
```
