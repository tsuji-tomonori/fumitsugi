"""有限仕様の入力、境界、独立条件、遷移対と最短の再現例。"""

import ast
import json
from collections import defaultdict, deque
from itertools import combinations
from pathlib import Path

from packages.tools.ci import decision_examples as examples
from packages.tools.ci import decision_report
from packages.tools.ci import decision_space as space
from packages.tools.ci.obligation_scope import digest, unique
from packages.tools.design_docs import save

PATHS = "tests/test_spec_paths.py::test_transition_pairs"
GENERATED = "tests/test_spec_paths.py::test_generated_regressions"


def paths(edges=space.TRANSITIONS):
    pending = deque([("draft", ())])
    prefixes = {}
    successors = defaultdict(dict)
    for state, action, end in edges:
        if action in successors[state]:
            raise ValueError("遷移が重複または非決定的です。")
        successors[state][action] = end
    while pending:
        state, prefix = pending.popleft()
        if state in prefixes:
            continue
        prefixes[state] = prefix
        pending.extend((end, (*prefix, action)) for action, end in sorted(successors[state].items()))
    if successors.keys() - prefixes.keys():
        raise ValueError("到達不能な始点があります。")
    result = {}
    for state, op, mid in edges:
        for action, end in sorted(successors[mid].items()):
            steps = (*prefixes[state], op, action)
            trace = ["draft"]
            for step in steps:
                trace.append(successors[trace[-1]][step])
            result[steps] = trace
    return result


def independent(name, rows):
    pairs = {}
    for rule in space.RULES[name]:
        for key, values in rule.when:
            candidates = []
            for row in rows:
                if row["rule"] != rule.name:
                    continue
                point = row["input"]
                for value in space.BOUNDS[name][key]:
                    if value not in values:
                        candidates.append((point, point | {key: value}))
            if not candidates:
                raise ValueError("条件の独立した正負を構成できません。")
            pairs[f"{name}/{rule.name}/{key}"] = sorted([[digest(a), digest(b)] for a, b in candidates])
    return pairs


def units(tables):
    required = defaultdict(dict)
    for name, table in tables.items():
        rows = table["decisions"]
        for row in rows:
            point = row["input"]
            stamp = digest(point)
            required["inputs"][f"{name}/{stamp}"] = [[stamp]]
            required["decisions"].setdefault(f"{name}/{row['rule']}", []).append([stamp])
            for axis, values in space.BOUNDS[name].items():
                if values == space.DELTAS:
                    required["boundaries"].setdefault(f"{name}/{axis}/{point[axis]}", []).append([stamp])
            for rule in space.RULES[name]:
                for key, values in rule.when:
                    label = f"{name}/{rule.name}/{key}/{point[key] in values}"
                    required["conditions"].setdefault(label, []).append([stamp])
        required["independence"].update(independent(name, rows))
    return dict(required)


def shrink(values, reproduce, violation):
    """結果の分類まで変わらない最短の部分列を選ぶ。"""
    if violation is None:
        return {"status": "未決"}
    if violation == "mutant":
        return {"status": "意図的変異"}
    if reproduce(values) != violation:
        return {"status": "再現不能"}
    for width in range(len(values)):
        for choice in combinations(values, width):
            if reproduce(choice) == violation:
                return {"status": "再現", "sequence": list(choice)}
    return {"status": "再現", "sequence": list(values)}


def reduce_input(name, point, reproduce, violation):
    defaults = {k: 0 if values == space.DELTAS else values[0] for k, values in space.BOUNDS[name].items()}
    changes = tuple((k, point[k]) for k, v in defaults.items() if v != point[k])
    result = shrink(changes, lambda subset: reproduce(defaults | dict(subset)), violation)
    if "sequence" in result:
        result["input"] = defaults | dict(result.pop("sequence"))
    return result


def pair_witness(actions):
    destinations = {(src, op): dest for src, op, dest in space.TRANSITIONS}
    state = "draft"
    trace = []
    for op in actions:
        if (state, op) not in destinations:
            return None
        trace.append((state, op))
        state = destinations[state, op]
    return tuple(trace[-2:])


def observations(events, expressions, path_line):
    rows = {}
    for name in space.BOUNDS:
        event = events.get(f"tests/test_business_decisions.py::test_business_decisions[{name}]")
        if event and set(expressions.values()) <= set(event["checked"]["assertions"]):
            [raw] = event["decision_cases"]
            operation, results = json.loads(raw, object_pairs_hook=unique)
            if operation != name:
                raise ValueError("観測した操作が違います。")
            for point, status, actual in results:
                stamp = name, digest(point)
                if stamp in rows:
                    raise ValueError("実入力の重複です。")
                if examples.difference(name, point, examples.expected(name, point), status, actual):
                    raise ValueError("独立した期待値と実装が異なります。")
                rows[stamp] = point
    traces = {}
    if event := events.get(PATHS):
        if path_line in event["checked"]["assertions"]:
            [raw] = event["spec_paths"]
            for actions, states in json.loads(raw):
                if tuple(actions) in traces:
                    raise ValueError("遷移対の重複です。")
                traces[tuple(actions)] = states
    return rows, traces


def measure(tables, points, traces):
    catalog = units(tables)
    seen = defaultdict(set)
    for (name, stamp), point in points.items():
        if stamp != digest(point) or f"{name}/{stamp}" not in catalog["inputs"]:
            raise ValueError("未定義の実入力です。")
        seen[name].add(stamp)
    coverage = {}
    for group, labels in catalog.items():
        hits = {}
        for label, choices in labels.items():
            measured = seen[label.partition("/")[0]]
            hits[label] = next((pair for pair in choices if set(pair) <= measured), None)
        coverage[group] = hits
    pairs = paths()
    if any(pairs.get(trace) != states for trace, states in traces.items()):
        raise ValueError("遷移の順序または各段階の状態が違います。")
    coverage["pairs"] = {"/".join(k): traces.get(k) for k in pairs}
    missing = []
    for name in sorted(tables):
        for point in space.domain(name):
            if digest(point) not in seen[name]:
                missing.append({"operation": name, "input": point, "expected": examples.expected(name, point)})
    for actions, states in sorted(pairs.items(), key=lambda item: (len(item[0]), item[0])):
        if actions not in traces:
            missing.append({"actions": list(actions), "expected": states})
    counts = {
        group: {"observed": sum(v is not None for v in hits.values()), "required": len(hits)}
        for group, hits in coverage.items()
    }
    return {"coverage": coverage, "counts": counts, "missing": missing}


def generate(missing):
    lines = [
        "import json",
        "from tests.test_business_decisions import run_case",
        "from tests.test_spec_paths import walk",
        "",
    ]
    for index, row in enumerate(missing):
        data = json.dumps(row, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
        lines.extend(
            [
                "",
                f"def test_regression_{index}(tmp_path, monkeypatch):",
                f"    case = json.loads({data!r})",
                "    actual = walk(tmp_path / 'trace', monkeypatch, case['actions'])"
                if "actions" in row
                else "    actual = run_case(tmp_path / 'input', monkeypatch, case['operation'], case['input'])",
                "    assert actual == case['expected']",
            ]
        )
    return "\n".join(lines) + "\n"


def final_check(source):
    [test] = [
        n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == PATHS.split("::")[1]
    ]
    [loop] = [n for n in test.body if isinstance(n, ast.For)]
    target = loop.body[-1]
    if not isinstance(target, ast.Assert) or ast.unparse(target.test) != "actual == expected":
        raise ValueError("各段階の最後の検査式がありません。")
    return target.lineno


def write(out, graph):
    model = space.check()
    model["assertions"] = decision_report.verify_expressions(
        decision_report.TEST.read_text(), decision_report.EXAMPLES.read_text()
    )
    line = final_check(Path(PATHS.split("::")[0]).read_text())
    points, traces = observations(graph["observations"], model["assertions"], line)
    report = measure(model["tables"], points, traces)
    if report["missing"] or any(c["required"] != c["observed"] for c in report["counts"].values()):
        (out / "test_missing_spec.py").write_text(generate(report["missing"]))
        raise ValueError("仕様上の未観測があります。test_missing_spec.py で再生できます。")
    [receipt] = graph["observations"][GENERATED]["regression_run"]
    regenerated = sample(model["tables"], points, traces)
    if json.loads(receipt) != {"digest": digest(generate(regenerated)), "passed": len(regenerated)}:
        raise ValueError("自動生成した回帰の実行証跡が異なります。")
    report.update(
        source=graph["source"],
        attempt=graph["attempt"],
        witness=PATHS,
        assertion=line,
        regression=json.loads(receipt),
    )
    (out / "spec-coverage.json").write_text(json.dumps(report, ensure_ascii=False, sort_keys=True) + "\n")
    rows = [
        "# 有限仕様の観測",
        "",
        f"対象版 `{graph['source']['sha']}`　実行 {graph['source']['run']}　試行 {graph['attempt']}",
        "",
        "決定表の各入力、優先規則、各述語の真偽、境界の前後と一致、他の入力を固定して一条件だけを変えた対、到達可能な連続二遷移を数える。",
        "行・分岐のコード網羅率とは独立に算出する。承認は一段の合成例。外部配信は含めない。",
        "",
        "|仕様|実測|分母|",
        "|---|---:|---:|",
    ]
    for key, count in report["counts"].items():
        rows.append(f"|{key}|{count['observed']}|{count['required']}|")
    rows.extend(
        [
            "",
            f"意図した欠落から再生成・実行した回帰 {len(regenerated)}件。",
            "[観測対と入力の指紋](spec-coverage.json) ・ [入力と実装](decision-space.json)",
        ]
    )
    save(out / "spec-coverage.md", rows)


def sample(tables, points, traces):
    points = dict(points)
    traces = dict(traces)
    del points["publish", digest({"role": "approver", "sequence": 0, "revision": 0, "route": "current"})]
    scenario = ("publish", "revise", "publish", "request", "grant", "revoke")
    witness = shrink(scenario, pair_witness, pair_witness(scenario))
    del traces[tuple(witness["sequence"])]
    return measure(tables, points, traces)["missing"]
