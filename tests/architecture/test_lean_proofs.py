"""業務命題の信頼基点と再検査が有効に働くことを確認する。"""

import copy
import json
import sys
from pathlib import Path

from packages.tools.ci import lean_proofs as lean

SOURCE = {"sha": "a" * 40, "run": "12", "repository": "local/example", "event": "push", "pr": ""}
BASE = "b" * 40


def test_lean_floor(expected_error, monkeypatch):
    """審査者は比較元の型や遷移の差替え、結論を前提にする改変、証明の省略を拒否できる。"""
    texts = {k: (lean.ROOT / k).read_text() for k in lean.FLOOR}
    proof = (lean.ROOT / "Proofs.lean").read_text()
    lean.approve(texts, texts, proof)
    for old, new in (
        ("op.actor ≠ op.subject", "True"),
        ("HasAdmin r →", "HasAdmin (ops.foldl administer r) →"),
        ("SingleDecision : Prop :=", "SingleDecision : Prop := True ∨"),
        ("state.permission, op", "Permission.waiting, op"),
    ):
        changed = texts["Contracts.lean"].replace(old, new)
        assert changed != texts["Contracts.lean"]
        with expected_error(ValueError, match="別に審査"):
            lean.approve(texts | {"Contracts.lean": changed}, texts, proof)
    with expected_error(ValueError, match="別に審査"):
        lean.approve(texts, texts | {"SqlSpec.lean": ""}, proof)
    for word in (
        "sorry",
        "admit",
        "axiom weak : False",
        "unsafe",
        "opaque",
        "native_decide",
        "#eval 1",
        "def HasAdmin := True",
    ):
        with expected_error(ValueError, match="許可"):
            lean.approve(texts, texts, proof + "\n" + word)
    for body in (
        "",
        proof.replace("keepOne", "different"),
        proof.replace("AdminSafety :=", "True :="),
        proof + proof,
    ):
        with expected_error(ValueError, match="宣言"):
            lean.approve(texts, texts, body)
    with expected_error(ValueError, match="比較元"):
        lean.inputs("HEAD")
    head = lean.git("rev-parse", "HEAD").strip()
    assert len(head) == 40
    monkeypatch.setattr(lean, "git", lambda op, ref: texts[Path(ref).name])
    module, audit = lean.inputs(BASE)
    assert all(texts[key] in module for key in ("Contracts.lean", "SqlSpec.lean"))
    assert all(
        f"inspectProof `Fumitsugi.{name} `Fumitsugi.{claim}" in audit for name, (claim, _) in lean.GOALS.items()
    )


def logs():
    compiled = []
    checked = []
    for name, (goal, _) in lean.GOALS.items():
        key = "Fumitsugi." + name
        claim = "Fumitsugi." + goal
        compiled.append(f"'{key}' depends on axioms: [propext]")
        checked.append(f"checked|{key}|{claim}|3|" + ",".join(sorted([key, claim, "propext"])))
    return ["\n".join(compiled), "replaying Claims", "\n".join(checked), "different goal Fumitsugi.keepOne"]


def setup(monkeypatch, tmp_path):
    output = logs()

    def invoke(directory, extra, *args):
        assert (directory / "Challenge.lean").read_text().endswith("Fumitsugi.SingleDecision\n")
        assert bool(extra) == (args[-1] in ("Audit.lean", "Challenge.lean"))
        return {"args": list(args), "exit": int(args[-1] == "Challenge.lean"), "log": output.pop(0)}

    def git(op, ref, root=None):
        if op == "show":
            return (lean.ROOT / Path(ref).name).read_text()
        if op == "status":
            return ""
        return lean.CHAIN["lean4lean" if root == tmp_path else "batteries"]

    monkeypatch.setenv("LEAN4LEAN", str(tmp_path))
    monkeypatch.setattr(lean, "invoke", invoke)
    monkeypatch.setattr(lean, "git", git)
    monkeypatch.setattr(lean, "attempt", lambda: 4)
    monkeypatch.setattr(lean, "identity", lambda: SOURCE)
    monkeypatch.setattr(lean.subprocess, "check_output", lambda *a, **k: "version 4.30.0, " + lean.CHAIN["Lean"])
    file = tmp_path / lean.REPORT
    lean.main([str(file), "--base", BASE])
    assert not output
    return file


def test_kernel_replay(tmp_path, expected_error, monkeypatch):
    """検証者は公理、依存版、独立カーネル、型の負例の欠落・取違え・実行失敗を検出できる。"""
    assert lean.invoke(tmp_path, [], sys.executable, "-V")["exit"] == 0
    raw = json.loads(setup(monkeypatch, tmp_path).read_text())
    steps = raw["executions"]
    assert lean.checked(steps) == raw["results"]
    assert {goal["goal"] for goal in raw["results"].values()} == {v[0] for v in lean.GOALS.values()}
    for i in range(len(steps)):
        bad = copy.deepcopy(steps)
        bad[i]["exit"] = 2
        with expected_error(ValueError, match="実行"):
            lean.checked(bad)
        bad[i].update(exit=steps[i]["exit"], log="")
        with expected_error(ValueError):
            lean.checked(bad)
    for i, old, new in (
        (0, "propext", "weaken"),
        (2, "checked", "unchecked"),
        (2, "|3|", "|0|"),
        (2, "propext", "sorryAx"),
        (2, "Fumitsugi.AdminSafety", "Fumitsugi.SingleDecision"),
    ):
        bad = copy.deepcopy(steps)
        bad[i]["log"] = bad[i]["log"].replace(old, new, 1)
        with expected_error(ValueError):
            lean.checked(bad)
    monkeypatch.setattr(lean, "git", lambda *a, **k: "0" * 40)
    with expected_error(ValueError, match="依存"):
        lean.toolchain(tmp_path)
    monkeypatch.setattr(lean.subprocess, "check_output", lambda *a, **k: "unknown")
    with expected_error(ValueError, match="固定"):
        lean.toolchain(tmp_path)


def test_proof_receipt(tmp_path, monkeypatch, expected_error):
    """審査者は同一SHAの命題・依存ログと実装照合を公開し、旧原本、異なる試行や未実測を拒否できる。"""
    file = setup(monkeypatch, tmp_path)
    args = [str(file), "--base", BASE, "--check-attempt"]
    lean.main([*args, "4"])
    with expected_error(ValueError, match="未来"):
        lean.main([*args, "5"])
    with expected_error(ValueError, match="同版"):
        lean.main([*args, "1"])
    raw = json.loads(file.read_text())
    for key, value in (
        ("source", SOURCE | {"sha": BASE}),
        ("base", "c" * 40),
        ("inputs", {}),
        ("tools", {}),
        ("results", {}),
    ):
        with expected_error(ValueError, match="同版"):
            lean.validate(raw | {key: value}, BASE, SOURCE, 4)
    (tmp_path / "tools-cli-coverage.json").write_text(json.dumps({"attempt": 4, "base": BASE}))
    claims = {cid: {"case": [cid]} for _, ids in lean.GOALS.values() for cid in ids}
    graph = dict(
        source=SOURCE,
        attempt=2,
        forward=claims,
        observations={cid: {"checked": {"assertions": [1]}} for cid in claims},
    )
    lean.write(tmp_path, graph)
    report = (tmp_path / "lean-proofs.md").read_text()
    assert all(cid in report for cid in claims)
    graph["observations"]["QA-516"]["checked"] = {}
    with expected_error(ValueError, match="未実行"):
        lean.write(tmp_path, graph)
