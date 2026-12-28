# 表計算専用計測のすべての分割・局面・幅・試行の配送と、別観測の取り違え拒否を照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_native_coverage_collection_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L8797 full == set(coverage.PHASES) → {'base', 'bat..., 'data', ...} == {'base', 'bat..., 'data', ...}
L8798 len(full) == 33 and sum(map(len, coverage.PHASES.values())) == 196 → (33 == 33 and 196 == 196)
L8799 set(coverage.PARTS) == {"a", "b", "c"} → {'a', 'b', 'c'} == {'a', 'b', 'c'}
L8801 [len(rows) for rows in partitions] == [12, 15, 6] → [12, 15, 6] == [12, 15, 6]
L8802 set.union(*partitions) == full and sum(map(len, partitions)) == len(full) → ({'base', 'bat..., 'data', ...} == {'base', 'bat..., 'data', ...}
L8803 set(coverage.TRAVEL_STAGES) == {
        "travel-parent-before",
        "travel-parent-after",
        "travel-independent-before",
        "travel-independent-after",
    } → {'travel-inde...arent-before'} == {'travel-inde...arent-before'}
L8752 env["FUMITSUGI_TEST_PORT"] == "8123" → '8123' == '8123'
L8753 env["FUMITSUGI_NATIVE_SPREADSHEETS"] == "1" and env["FUMITSUGI_NATIVE_GUIDE_ATOMIC"] == "1" → ('1' == '1'
L8754 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8755 env["AWS_EC2_METADATA_DISABLED"] == "true" → 'true' == 'true'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_travel_runner.cjs') == PosixPath('tests/e2e/native_travel_runner.cjs')
L8782 env["FUMITSUGI_NATIVE_TRAVEL_CASE"] == case.removeprefix("travel-") → 'parent' == 'parent'
L8783 env["FUMITSUGI_NATIVE_TRAVEL_SEGMENT"] == segment → 'before' == 'before'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('travel-parent-before.json' == 'travel-parent-before.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_travel_runner.cjs') == PosixPath('tests/e2e/native_travel_runner.cjs')
L8782 env["FUMITSUGI_NATIVE_TRAVEL_CASE"] == case.removeprefix("travel-") → 'parent' == 'parent'
L8783 env["FUMITSUGI_NATIVE_TRAVEL_SEGMENT"] == segment → 'after' == 'after'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('travel-parent-after.json' == 'travel-parent-after.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('base.json' == 'base.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('bounds.json' == 'bounds.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_export_runner.cjs') == PosixPath('tests/e2e/native_export_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '1280' == '1280'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('export-1280.json' == 'export-1280.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_import_runner.cjs') == PosixPath('tests/e2e/native_import_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '1280' == '1280'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('import-1280.json' == 'import-1280.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_sheets_runner.cjs') == PosixPath('tests/e2e/native_sheets_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '1280' == '1280'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('sheets-1280.json' == 'sheets-1280.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_rules_runner.cjs') == PosixPath('tests/e2e/native_rules_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '1280' == '1280'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('rules-1280.json' == 'rules-1280.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_evidence_runner.cjs') == PosixPath('tests/e2e/native_evidence_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '1280' == '1280'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('evidence-1280.json' == 'evidence-1280.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_review_runner.cjs') == PosixPath('tests/e2e/native_review_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '1280' == '1280'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('review-1280.json' == 'review-1280.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('chart.json' == 'chart.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('pivot.json' == 'pivot.json'
L8812 set(stages) == coverage.partition(part) == set(calls) and len(calls) == len(stages) → ({'base', 'bou...rt-1280', ...} == {'base', 'bou...rt-1280', ...}
L8814 all(row["observations"]["stage"] == stage for stage, row in stages.items()) → True
L8815 all(row["cache_hit"] for row in timings["wheels"].values()) → True
L8816 not roots[-1].exists() → not False
L8752 env["FUMITSUGI_TEST_PORT"] == "8123" → '8123' == '8123'
L8753 env["FUMITSUGI_NATIVE_SPREADSHEETS"] == "1" and env["FUMITSUGI_NATIVE_GUIDE_ATOMIC"] == "1" → ('1' == '1'
L8754 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8755 env["AWS_EC2_METADATA_DISABLED"] == "true" → 'true' == 'true'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_travel_runner.cjs') == PosixPath('tests/e2e/native_travel_runner.cjs')
L8782 env["FUMITSUGI_NATIVE_TRAVEL_CASE"] == case.removeprefix("travel-") → 'independent' == 'independent'
L8783 env["FUMITSUGI_NATIVE_TRAVEL_SEGMENT"] == segment → 'before' == 'before'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('travel-indep...t-before.json' == 'travel-indep...t-before.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_travel_runner.cjs') == PosixPath('tests/e2e/native_travel_runner.cjs')
L8782 env["FUMITSUGI_NATIVE_TRAVEL_CASE"] == case.removeprefix("travel-") → 'independent' == 'independent'
L8783 env["FUMITSUGI_NATIVE_TRAVEL_SEGMENT"] == segment → 'after' == 'after'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('travel-indep...nt-after.json' == 'travel-indep...nt-after.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('border.json' == 'border.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('merge.json' == 'merge.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('format.json' == 'format.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('batch.json' == 'batch.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('formula.json' == 'formula.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('functions.json' == 'functions.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_export_runner.cjs') == PosixPath('tests/e2e/native_export_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '320' == '320'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('export-320.json' == 'export-320.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_import_runner.cjs') == PosixPath('tests/e2e/native_import_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '320' == '320'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('import-320.json' == 'import-320.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_sheets_runner.cjs') == PosixPath('tests/e2e/native_sheets_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '320' == '320'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('sheets-320.json' == 'sheets-320.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_rules_runner.cjs') == PosixPath('tests/e2e/native_rules_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '320' == '320'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('rules-320.json' == 'rules-320.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_evidence_runner.cjs') == PosixPath('tests/e2e/native_evidence_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '320' == '320'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('evidence-320.json' == 'evidence-320.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_review_runner.cjs') == PosixPath('tests/e2e/native_review_runner.cjs')
L8785 env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1] → '320' == '320'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('review-320.json' == 'review-320.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('data.json' == 'data.json'
L8812 set(stages) == coverage.partition(part) == set(calls) and len(calls) == len(stages) → ({'batch', 'bo...'format', ...} == {'batch', 'bo...'format', ...}
L8814 all(row["observations"]["stage"] == stage for stage, row in stages.items()) → True
L8815 all(row["cache_hit"] for row in timings["wheels"].values()) → True
L8816 not roots[-1].exists() → not False
L8752 env["FUMITSUGI_TEST_PORT"] == "8123" → '8123' == '8123'
L8753 env["FUMITSUGI_NATIVE_SPREADSHEETS"] == "1" and env["FUMITSUGI_NATIVE_GUIDE_ATOMIC"] == "1" → ('1' == '1'
L8754 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8755 env["AWS_EC2_METADATA_DISABLED"] == "true" → 'true' == 'true'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_perf_runner.cjs') == PosixPath('tests/e2e/native_perf_runner.cjs')
L8779 env["FUMITSUGI_NATIVE_PERF_WIDTH"] == width and env["FUMITSUGI_NATIVE_PERF_PHASE"] == phase → ('1280' == '1280'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('perf-1280-input.json' == 'perf-1280-input.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_perf_runner.cjs') == PosixPath('tests/e2e/native_perf_runner.cjs')
L8779 env["FUMITSUGI_NATIVE_PERF_WIDTH"] == width and env["FUMITSUGI_NATIVE_PERF_PHASE"] == phase → ('1280' == '1280'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('perf-1280-derived.json' == 'perf-1280-derived.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_perf_runner.cjs') == PosixPath('tests/e2e/native_perf_runner.cjs')
L8779 env["FUMITSUGI_NATIVE_PERF_WIDTH"] == width and env["FUMITSUGI_NATIVE_PERF_PHASE"] == phase → ('1280' == '1280'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('perf-1280-recovery.json' == 'perf-1280-recovery.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_perf_runner.cjs') == PosixPath('tests/e2e/native_perf_runner.cjs')
L8779 env["FUMITSUGI_NATIVE_PERF_WIDTH"] == width and env["FUMITSUGI_NATIVE_PERF_PHASE"] == phase → ('768' == '768'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('perf-768-input.json' == 'perf-768-input.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_perf_runner.cjs') == PosixPath('tests/e2e/native_perf_runner.cjs')
L8779 env["FUMITSUGI_NATIVE_PERF_WIDTH"] == width and env["FUMITSUGI_NATIVE_PERF_PHASE"] == phase → ('768' == '768'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('perf-768-derived.json' == 'perf-768-derived.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_perf_runner.cjs') == PosixPath('tests/e2e/native_perf_runner.cjs')
L8779 env["FUMITSUGI_NATIVE_PERF_WIDTH"] == width and env["FUMITSUGI_NATIVE_PERF_PHASE"] == phase → ('768' == '768'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('perf-768-recovery.json' == 'perf-768-recovery.json'
L8812 set(stages) == coverage.partition(part) == set(calls) and len(calls) == len(stages) → ({'perf-1280-d...768-recovery'} == {'perf-1280-d...768-recovery'}
L8814 all(row["observations"]["stage"] == stage for stage, row in stages.items()) → True
L8815 all(row["cache_hit"] for row in timings["wheels"].values()) → True
L8816 not roots[-1].exists() → not False
L8752 env["FUMITSUGI_TEST_PORT"] == "8123" → '8123' == '8123'
L8753 env["FUMITSUGI_NATIVE_SPREADSHEETS"] == "1" and env["FUMITSUGI_NATIVE_GUIDE_ATOMIC"] == "1" → ('1' == '1'
L8754 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8755 env["AWS_EC2_METADATA_DISABLED"] == "true" → 'true' == 'true'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_travel_runner.cjs') == PosixPath('tests/e2e/native_travel_runner.cjs')
L8782 env["FUMITSUGI_NATIVE_TRAVEL_CASE"] == case.removeprefix("travel-") → 'parent' == 'parent'
L8783 env["FUMITSUGI_NATIVE_TRAVEL_SEGMENT"] == segment → 'before' == 'before'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('travel-parent-before.json' == 'travel-parent-before.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_travel_runner.cjs') == PosixPath('tests/e2e/native_travel_runner.cjs')
L8782 env["FUMITSUGI_NATIVE_TRAVEL_CASE"] == case.removeprefix("travel-") → 'parent' == 'parent'
L8783 env["FUMITSUGI_NATIVE_TRAVEL_SEGMENT"] == segment → 'after' == 'after'
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('travel-parent-after.json' == 'travel-parent-after.json'
L8763 env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve()) → '/tmp/pytest-...ectio0/wheels' == '/tmp/pytest-...ectio0/wheels'
L8764 "AWS_SECRET_ACCESS_KEY" not in env → 'AWS_SECRET_ACCESS_KEY' not in {'PATH': '/home/runner/work/fumitsugi/fumitsugi/.venv/bin:/home/runner/work/_temp/uv-python-dir:/opt/hostedtoolcache/u...:/usr/games:/usr/local/games:/snap/bin', 'HOME': '/home/runner', 'LANG': 'C.UTF-8', 'FUMITSUGI_TEST_PORT': '8123', ...}
L8776 script == expected_runners.get(family, native.SCRIPT) → PosixPath('tests/e2e/native_tables.cjs') == PosixPath('tests/e2e/native_tables.cjs')
L8787 output.name == stage + ".json" and output.parent == roots[-1] → ('base.json' == 'base.json'
期待した例外 ValueError → 表計算計測の操作結果が独立して保存した結果と不一致です。
L8820 not roots[-1].exists() → not False
期待した例外 ValueError → 表計算の分割工程に欠落・重複または不正な局面があります。
```
