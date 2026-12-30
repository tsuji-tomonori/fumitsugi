# 全ての通常入力検査が本来のブラウザー工程から一意に到達可能で表計算と混在しない。

検査項目 `tests/architecture/test_input_observations.py::test_input_inventory_reachable`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L139 sum(name in files for files in expected["files"].values()) == 1 → 1 == 1
L140 "tests/e2e/flows/approval_preview_input115.cjs" in expected["files"]["portal"] → 'tests/e2e/flows/approval_preview_input115.cjs' in {'tests/e2e/portal.cjs': 'd26d19ec39a5e4f035bc9631e06070ded0f2d8db78d0e49529e5919ca7d36c61', 'tests/e2e/flows/share_ta...94eb7d', 'tests/e2e/flows/publication145.cjs': '73bd206c89ae443640835e232bf98b1a118c83c4a7a3a7f7d80d306acb37d7ec', ...}
L141 inputs.NATIVE_SCRIPT in native and "tests/e2e/native_grid189.cjs" in native → ('tests/e2e/native_tables.cjs' in {'tests/e2e/native_batch193.cjs': 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert...eckpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n', ...} and 'tests/e2e/native_grid189.cjs' in {'tests/e2e/native_batch193.cjs': 'const coverage=require("./native_coverage.cjs");\nco
L158 {f"tests/e2e/{script}.cjs#[{marker}]" for marker in markers} <= set(entry["evidence"]) → {'tests/e2e/native_review199.cjs#[named-table-archive-readonly]', 'tests/e2e/native_review199.cjs#[named-table-current-controls]'} <= {'tests/e2e/native_data196.cjs#[named-table-cancel-no-write]', 'tests/e2e/native_data196.cjs#[named-table-name-200-sav...e2e/native_data196.cjs#[named-table-name-reopened]', 'tests/e2e/native_data196.cjs#[named-table-required-marker]', ...}
L158 {f"tests/e2e/{script}.cjs#[{marker}]" for marker in markers} <= set(entry["evidence"]) → {'tests/e2e/native_merge191.cjs#[merge191-merge-row-column-modes]', 'tests/e2e/native_merge191.cjs#[merge191-mode-chan...sts/e2e/native_merge191.cjs#[merge191-row-column-draft]', 'tests/e2e/native_merge191.cjs#[merge191-row-column-reopen]'} <= {'tests/e2e/native_merge191.cjs#[merge191-managed-undo-restores]', 'tests/e2e/native_merge191.cjs#[merge191-merge-row-..., 'tests/e2e/native_merge191.cjs#[m
L158 {f"tests/e2e/{script}.cjs#[{marker}]" for marker in markers} <= set(entry["evidence"]) → {'tests/e2e/native_pivot197.cjs#[pivot-source-reselect-no-write]'} <= {'tests/architecture/test_input_inventory.py#test_native_conditional_action_inputs', 'tests/e2e/native_pivot197.cjs#[p...native_pivot197.cjs#p("named").selectOption', 'tests/test_native_spreadsheets.py#test_native_pivot_revision_http', ...}
L158 {f"tests/e2e/{script}.cjs#[{marker}]" for marker in markers} <= set(entry["evidence"]) → {'tests/e2e/native_sheets202.cjs#[pivot-foreign-source-reselect-no-write]'} <= {'tests/architecture/test_input_inventory.py#test_native_conditional_action_inputs', 'tests/e2e/native_sheets202.cjs#[...eets202.cjs#p("source-range").fill("A1:B3")', 'tests/e2e/native_sheets202.cjs#p("source-range").fill("Z99:Z100")', ...}
```
