# 実CPythonのパッケージimportと実行環境固有の分岐を同一正本で計測し、Wasmとは合算しない。

検査項目 `tests/architecture/test_pyodide_runner_unit.py::test_native_data_model_package_import_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L413 len(tree.body) == 3 and isinstance(condition, ast.If) and isinstance(exports, ast.Assign) → (3 == 3 and True and True)
L414 isinstance(condition.test, ast.Name) and condition.test.id == "__package__" → (True and '__package__' == '__package__'
L415 len(condition.body) == len(condition.orelse) == len(expected) → 7 == 7
L416 all(isinstance(node, ast.ImportFrom) and node.module == "packages.model.src" for node in condition.body) → True
L417 all(isinstance(node, ast.Import) for node in condition.orelse) → True
L418 all(len(node.names) == 1 for node in condition.body + condition.orelse) → True
L420 {node.names[0].asname: node.names[0].name for node in body} == expected → {'chart_engin..._limits', ...} == {'chart_engin..._limits', ...}
L420 {node.names[0].asname: node.names[0].name for node in body} == expected → {'chart_engin..._limits', ...} == {'chart_engin..._limits', ...}
L421 [item.id for item in exports.targets if isinstance(item, ast.Name)] == ["__all__"] → ['__all__'] == ['__all__']
L422 isinstance(exports.value, ast.List) → True
L423 {item.value for item in exports.value.elts if isinstance(item, ast.Constant)} == set(expected) → {'chart_engin..._engine', ...} == {'chart_engin..._engine', ...}
L487 result.returncode == 0 → 0 == 0
L489 identity["runtime"] == "cpython" and identity["version"].startswith("3.") → ('cpython' == 'cpython'
L490 identity["package"] == "packages.frontend.src.web_app" and identity["sha256"] == checksum → ('packages.fro...d.src.web_app' == 'packages.fro...d.src.web_app'
L491 identity["imports"] == {alias: "packages.model.src." + name for alias, name in expected.items()} → {'chart_engin...t_rules', ...} == {'chart_engin..._limits', ...}
L492 identity["business_fixture"] == "test_native_data_model_business_routes" → 'test_native_...siness_routes' == 'test_native_...siness_routes'
L493 identity["business_rejections"] == [
        "packages.model.src.spreadsheet_rules.EditViolation",
        "builtins.ValueError",
    ] → ['packages.mo...s.ValueError'] == ['packages.mo...s.ValueError']
L497 identity["rejection_type_negatives"] == 5 → 5 == 5
L499 len(report["files"]) == 1 → 1 == 1
L501 Path(path).resolve() == source → PosixPath('/home/runner/work/fumitsugi/fumitsugi/packages/frontend/src/web_app/native_data_model.py') == PosixPath('/home/runner/work/fumitsugi/fumitsugi/packages/frontend/src/web_app/native_data_model.py')
L504 set(measured["executed_lines"]) == executed → {3, 4, 5, 6, 7, 8, ...} == {3, 4, 5, 6, 7, 8, ...}
L505 set(measured["missing_lines"]) == missing and not measured["excluded_lines"] → ({12, 13, 14, 15, 16, 17, ...} == {12, 13, 14, 15, 16, 17, ...}
L506 measured["executed_branches"] == [[condition.lineno, condition.body[0].lineno]] → [[3, 4]] == [[3, 4]]
L507 measured["missing_branches"] == [[condition.lineno, condition.orelse[0].lineno]] → [[3, 12]] == [[3, 12]]
L511 (
        (counts["covered_lines"], counts["num_statements"]) == (len(executed), len(executed | missing)) == (9, 16)
    ) → (9, 16) == (9, 16)
L514 (counts["covered_branches"], counts["num_branches"]) == (1, 2) → (1, 2) == (1, 2)
```
