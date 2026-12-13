# 全変更種別・不明なパスでも同じ版の必須検査が選ばれ、集約条件は実設定と一致する。

検査項目 `tests/architecture/test_quality_gates.py::test_gate_layout[packages/infra/app.py]`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L152 set(gates.selection([path])["required"]) == set(jobs["test"]["needs"]) → {'G1', 'G2', 'G3', 'G4', 'G5'} == {'G1', 'G2', 'G3', 'G4', 'G5'}
L154 jobs[gate]["needs"] == list(needs) → ['references'] == ['references']
L155 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L157 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 1' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
L154 jobs[gate]["needs"] == list(needs) → ['architecture'] == ['architecture']
L155 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L157 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 1' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
L154 jobs[gate]["needs"] == list(needs) → ['quint', 'lean', 'replay'] == ['quint', 'lean', 'replay']
L155 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L157 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 3' in 'jq -e \'length == 3 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 3 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
L154 jobs[gate]["needs"] == list(needs) → ['quality', '...ion', 'scale'] == ['quality', '...ion', 'scale']
L155 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L157 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 4' in 'jq -e \'length == 4 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 4 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
L154 jobs[gate]["needs"] == list(needs) → ['reports'] == ['reports']
L155 jobs[gate]["if"] == "always()" → 'always()' == 'always()'
L157 f"length == {len(needs)}" in step["run"] and '.result == "success"' in step["run"] → ('length == 1' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n' and '.result == "success"' in 'jq -e \'length == 1 and all(.[]; .result == "success")\' <<< "$RESULTS"\n')
```
