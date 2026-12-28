"""コード実行率とは独立した仕様分母の欠測。"""

import json
from copy import deepcopy
from pathlib import Path

from packages.tools.ci import spec_coverage as spec
from tests.architecture.test_decision_space import synthetic_run


def test_spec_coverage(tmp_path, expected_error):
    """開発者は正常系の水増しや境界の一致、独立条件、連続二遷移、検査式の欠測を拒否できる。"""
    graph = synthetic_run()
    events = graph["observations"]
    pairs = spec.paths()
    tables = spec.space.check()["tables"]
    assert len(pairs) == 15
    assert pairs["publish", "request", "grant", "read", "read"] == [
        "draft",
        "released",
        "pending",
        "granted",
        "granted",
        "granted",
    ]
    assert len({tuple(steps[-2:]) for steps in pairs}) < len(pairs)
    source = Path(spec.PATHS.split("::")[0]).read_text()
    line = spec.final_check(source)
    with expected_error(ValueError, match="最後"):
        spec.final_check(source.replace("assert actual == expected", "pass"))
    with expected_error(ValueError, match="重複"):
        spec.paths(spec.space.TRANSITIONS * 2)
    with expected_error(ValueError, match="到達不能"):
        spec.paths([("orphan", "read", "orphan")])
    with expected_error(ValueError, match="独立"):
        spec.independent("publish", [])
    expressions = spec.decision_report.verify_expressions(
        spec.decision_report.TEST.read_text(), spec.decision_report.EXAMPLES.read_text()
    )
    events[spec.PATHS] = {"checked": {"assertions": [line]}, "spec_paths": [json.dumps(list(pairs.items()))]}
    points, traces = spec.observations(events, expressions, line)
    missing = spec.sample(tables, points, traces)
    assert len(missing) == 2
    events[spec.GENERATED] = {
        "regression_run": [json.dumps({"digest": spec.digest(spec.generate(missing)), "passed": 2})]
    }
    spec.write(tmp_path, graph)
    report = json.loads((tmp_path / "spec-coverage.json").read_text())
    assert report["counts"] == {
        key: dict(required=n, observed=n)
        for key, n in dict(
            inputs=930, decisions=35, conditions=114, boundaries=27, independence=57, pairs=15
        ).items()
    }
    assert not report["missing"] and report["attempt"] == 2
    assert "15|15" in (tmp_path / "spec-coverage.md").read_text()
    assert spec.observations({}, expressions, line) == ({}, {})
    assert spec.observations(events, expressions, 0)[1] == {}
    record = next(k for k in events if k.endswith("[publish]"))
    operation, rows = json.loads(events[record]["decision_cases"][0])
    for wrong, data, reason in (
        ("read", rows, "操作"),
        (operation, rows * 2, "重複"),
        (operation, [[rows[0][0], 200, {}]], "期待値"),
    ):
        event = events[record] | {"decision_cases": [json.dumps([wrong, data])]}
        with expected_error(ValueError, match=reason):
            spec.observations({record: event}, expressions, line)
    with expected_error(ValueError, match="重複"):
        spec.observations(
            {spec.PATHS: events[spec.PATHS] | {"spec_paths": [json.dumps(list(pairs.items()) * 2)]}},
            expressions,
            line,
        )
    with expected_error(ValueError, match="未定義"):
        spec.measure(tables, {("grant", "foreign"): {}}, traces)
    with expected_error(ValueError, match="各段階"):
        spec.measure(tables, points, {("publish", "read"): ["draft", "granted"]})
    gap = deepcopy(graph)
    part = gap["observations"]
    part[record]["decision_cases"] = [json.dumps([operation, [row for row in rows if row[0]["sequence"] != 0]])]
    part[spec.PATHS]["spec_paths"] = [json.dumps(list(pairs.items())[:-1])]
    with expected_error(ValueError, match="未観測"):
        spec.write(tmp_path, gap)
    omitted = spec.measure(tables, *spec.observations(part, expressions, line))
    assert not omitted["coverage"]["boundaries"]["publish/sequence/0"]
    assert omitted["counts"]["independence"]["observed"] < 57
    assert omitted["counts"]["pairs"]["observed"] == 14
    assert (tmp_path / "test_missing_spec.py").read_text() == spec.generate(omitted["missing"])
    events[spec.GENERATED] = {"regression_run": ["{}"]}
    with expected_error(ValueError, match="実行証跡"):
        spec.write(tmp_path, graph)


def test_counterexample_reduction():
    """検証者は違反の種類を保つ最小入力と最短の操作部分列を求め、再現不能・未決・変異を区別する。"""
    point = {"role": "reader", "state": "granted", "epoch": 1, "release": "paused", "revision": -1}

    def observe(p):
        if p["role"] == "reader" and p["epoch"] == 1:
            return "revoked"
        return "foreign" if p["revision"] else None

    assert spec.reduce_input("read", point, observe, "revoked") == {
        "status": "再現",
        "input": {"role": "reader", "epoch": 1, "release": "current", "revision": 0, "state": "pending"},
    }
    assert spec.reduce_input("read", point, observe, "missing") == {"status": "再現不能"}
    assert spec.reduce_input("read", point, observe, None) == {"status": "未決"}
    assert spec.reduce_input("read", point, observe, "mutant") == {"status": "意図的変異"}
    minimal = ("publish", "request", "grant", "revoke")
    violation = spec.pair_witness(minimal)
    assert spec.pair_witness(("publish", "revoke")) is None
    assert spec.shrink(minimal, spec.pair_witness, violation)["sequence"] == list(minimal)
    steps = (*minimal, "request", "grant", "revoke")
    assert spec.shrink(steps, spec.pair_witness, violation)["sequence"] == list(minimal)
    assert "def test_regression_" not in spec.generate([])
