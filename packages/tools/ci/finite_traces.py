"""Quintの名前付き操作と独立した期待列、ITF、実装の確定状態を照合する。"""

import re
from pathlib import Path

from packages.tools.ci.obligation_scope import digest

ROOT = Path("tests/formal")
NODE = "tests/test_finite_replay.py::test_quint_trace_replay"
# 公開は公開版・未決版・未決票数、競合は同一世代での状態・増分・監査件数を比較する。
CASES = {
    "access": {
        "withdrawTest": (
            ["apply", "withdraw", "apply"],
            [["NoneYet", 0], ["Pending", 1], ["Withdrawn", 2], ["Pending", 3]],
        ),
        "revokeAndReapplyTest": (
            ["apply", "grant", "revoke(2, true)", "apply"],
            [["NoneYet", 0], ["Pending", 1], ["Granted", 2], ["Revoked", 3], ["Pending", 4]],
        ),
    },
    "decision_race": {
        "approveFirstTest": (
            ["state' = decide(state,0,true)", "step"],
            [["pending", 0, 0], ["approved", 1, 1], ["approved", 1, 1]],
        ),
        "returnFirstTest": (
            ["state' = decide(state,0,false)", "step"],
            [["pending", 0, 0], ["returned", 1, 1], ["returned", 1, 1]],
        ),
    },
    "publication": {
        "twoStagesTest": (
            ["save(0)", "save(2)", "approve", "approve"],
            [[0, 0, 0], [1, 0, 0], [1, 2, 0], [1, 2, 1], [2, 0, 0]],
        ),
        "returnedRequestTest": (
            ["save(0)", "save(2)", "approve", "reject", "save(2)"],
            [[0, 0, 0], [1, 0, 0], [1, 2, 0], [1, 2, 1], [1, 0, 0], [1, 3, 0]],
        ),
        "replacesVotesTest": (
            ["save(2)", "approve", "save(2)"],
            [[0, 0, 0], [0, 1, 0], [0, 1, 1], [0, 2, 0]],
        ),
    },
}


def plan(root=ROOT):
    result = []
    for model, tests in CASES.items():
        file = root / (model + ".qnt")
        runs = re.findall(r"^  run (\w+) = (.*(?:\n    \..*)*)", file.read_text(), re.M)
        for name, (expected, states) in tests.items():
            [body] = [text for key, text in runs if key == name]
            steps = re.findall(r"\.then\(((?:[^()]|\([^()]*\))*)\)", body)
            if (
                not body.startswith("init.then(")
                or body.count(".then(") != len(steps)
                or steps != expected
                or len(states) != len(steps) + 1
            ):
                raise ValueError(f"名前付き操作の順序または件数が異なります。{name}")
            result.append(dict(model=model, name=name, steps=steps, states=states))
    return result


def number(value):
    raw = value["#bigint"]
    if not re.fullmatch("0|[1-9][0-9]*", raw):
        raise ValueError("ITF整数が不正です。")
    return int(raw)


def project(model, values):
    if model == "access":
        return [values["status"]["tag"], number(values["generation"])]
    if model == "decision_race":
        return [values["result"], number(values["generation"]), number(values["audits"])]
    return [number(values[k]) for k in ("published", "draft", "votes")]


def validate_itf(step, trace):
    model = step["model"]
    meta = trace["#meta"]
    variable = "request" if model == "access" else "state"
    if (meta["format"], meta["status"], meta["source"], trace["vars"]) != (
        "ITF",
        "passed",
        str(ROOT / (model + ".qnt")),
        [variable],
    ):
        raise ValueError("ITFの生成元が異なります。")
    observed = []
    for index, row in enumerate(trace["states"]):
        if row["#meta"] != {"index": index} or set(row) != {"#meta", variable}:
            raise ValueError("ITFの操作位置が異なります。")
        observed.append(project(model, row[variable]))
    if digest(observed) != digest(step["states"]):
        raise ValueError(f"ITFの各段階が独立例と異なります。{step['name']}")
    return step | dict(states=observed)
