"""実行分割の分母、比較元と本文だけの編集を独立して照合する。"""

import io
import json
import zipfile
from copy import deepcopy
from datetime import UTC, datetime, timedelta
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree

import yaml

from packages.tools.ci import architecture_matrix as runner
from packages.tools.ci import difference as diff
from packages.tools.ci import review_check as review

SHA, BASE, REPO = "3" * 40, "4" * 40, "example/project"
SOURCE = dict(event="pull_request", sha=SHA, pr="64", run="202", repository=REPO)
WIKI = "packages/backend/src/wiki.py"
ENTRY = "tests/architecture/test_api.py"
CASE = ENTRY + "::test_api_routes"


def run(event="pull_request", sha=SHA):
    return dict(
        id=201,
        run_attempt=2,
        event=event,
        head_sha=sha,
        repository={"full_name": REPO},
        created_at=datetime.now(UTC).isoformat(),
        status="completed",
        conclusion="success",
        path=".github/workflows/check.yml",
    )


def encode(value):
    return json.dumps(value).encode()


def environment(monkeypatch, tmp_path):
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "2")
    monkeypatch.setenv("RUNNER_TEMP", str(tmp_path))
    monkeypatch.setenv("GITHUB_OUTPUT", str(tmp_path / "outputs"))
    monkeypatch.setenv("BASE", BASE)
    monkeypatch.setenv("PR_BASE", BASE)
    for module in (diff, review, runner):
        monkeypatch.setattr(module, "identity", lambda: SOURCE)
    monkeypatch.setattr(diff, "git", lambda cmd, *_: ("a" * 40 + "\n") if cmd == "rev-parse" else WIKI + "\0")


def test_difference_source(monkeypatch, tmp_path, expected_error):
    """比較版の固定証跡と最新実行を照合し、欠測、実行中、失敗、別版・古い試行・原本改変時は全件を実行する。"""
    environment(monkeypatch, tmp_path)
    source = dict(event="push", sha=BASE, pr="", run="201", repository=REPO)
    good = run("push", BASE)
    now = datetime.now(UTC)
    for change in (
        dict(status="in_progress"),
        dict(conclusion="failure"),
        dict(head_sha=SHA),
        dict(created_at=(now - timedelta(days=31)).isoformat()),
        dict(run_attempt=0),
        dict(path="other"),
        dict(event="pull_request"),
        dict(repository=dict(full_name="elsewhere")),
    ):
        with expected_error(ValueError, match="最新"):
            diff.latest([good, good | change | dict(id=205)], BASE, REPO, "push", now)
    calls = {CASE: {"calls": [[WIKI, 42]]}}
    prior = {
        "obligations.json": dict(observations=calls, source=source, attempt=2),
        "test-plan.json": [CASE],
        "producers.json": dict(source=source, attempt=2, jobs={"acceptance": {"attempt": "2"}}),
    }
    ref = "1" * 40
    expected = {k: sha256(encode(v)).hexdigest() for k, v in prior.items()}
    files = {"verification.json": dict(source=source, files=expected), **prior}

    def api(command, timeout, stderr):
        assert command[:2] == ["gh", "api"] and timeout > 0 and stderr is not None
        path = command[2]
        if "/git/ref" in path:
            return encode({"object": {"sha": ref}})
        if "/actions/workflows/" in path:
            return encode(dict(workflow_runs=[good]))
        name = path.partition("?")[0].rsplit("/", 1)[1]
        assert f"/commits/{BASE}/" in path and path.endswith("?ref=" + ref)
        return encode(files[name])

    monkeypatch.setattr(diff.subprocess, "check_output", api)
    rows, marker = diff.baseline(REPO, BASE, now)
    assert rows == calls and marker["revision"] == ref and marker["attempt"] == 2
    assert marker["sha256"] == expected["obligations.json"]
    for base in (None, "unknown", "0" * 40):
        assert diff.prepare(SOURCE, base)["parts"] == {"full": diff.SUITE}
    files["test-plan.json"] = []
    with expected_error(ValueError, match="原本"):
        diff.baseline(REPO, BASE, now)
    expected["test-plan.json"] = sha256(encode([])).hexdigest()
    with expected_error(ValueError, match="実測分母"):
        diff.baseline(REPO, BASE, now)
    assert diff.prepare(SOURCE, BASE)["reason"] == "比較元を確認できないため全件"
    ref = "bad"
    with expected_error(ValueError, match="参照"):
        diff.baseline(REPO, BASE, now)


def test_difference_selection(monkeypatch, tmp_path, expected_error):
    """実装の依存・共有ソースの実呼出・文書を優先し、不明な差分と定期実行で全件を新規測定する。"""
    rows = {CASE: dict(calls=[[WIKI, 4], ["packages/model/src/decision.py", 9]])}
    for module in (WIKI, "packages/model/src/decision.py", ENTRY, "README.md"):
        parts, observed, _ = diff.split([module], rows)
        assert set(parts) == {"impact", "other"} and sorted(parts["impact"] + parts["other"]) == diff.SUITE
        if module.endswith(".md"):
            assert set(parts["impact"]) == diff.DOCS
        elif module != ENTRY:
            assert ENTRY in parts["impact"] and observed == [ENTRY]
            assert set(diff.selection([module])["impacted_suites"]).intersection(diff.SUITE) <= set(
                parts["impact"]
            )
    for path, tests in diff.REGISTRIES.items():
        parts, _, _ = diff.split([path], rows)
        assert set(parts["impact"]) == tests and sorted(parts["impact"] + parts["other"]) == diff.SUITE
    combined = [
        ENTRY,
        WIKI,
        "tests/obligations.json",
        "rules/testing/policy.toml",
        "rules/reference/comparison.toml",
    ]
    parts, direct, _ = diff.split(combined, rows)
    assert direct == [ENTRY]
    assert {ENTRY, diff.ARCH + "test_obligations.py", diff.ARCH + "test_development.py"} <= set(parts["impact"])
    assert sorted(parts["impact"] + parts["other"]) == diff.SUITE
    for path in ("rules/testing/unknown.toml", "tests/unknown.json", "uv.lock", "conftest.py"):
        assert diff.split(combined + [path], rows)[0] == {"full": diff.SUITE}
    for path in ("uv.lock", "pyproject.toml", "conftest.py", "packages/tools/not_observed.py", "unknown"):
        assert diff.split([path], rows)[0] == {"full": diff.SUITE}
    assert diff.split([], rows)[0] == {"full": diff.SUITE}
    assert diff.split([WIKI], {})[0] == {"full": diff.SUITE}
    environment(monkeypatch, tmp_path)
    monkeypatch.setattr(diff, "baseline", lambda *_: (rows, dict(revision="a" * 40)))
    assert diff.prepare(SOURCE | dict(event="schedule"), BASE)["baseline"] is None
    expected = diff.binding(SOURCE, 2)
    plan = expected | diff.prepare(SOURCE, BASE)
    assert plan["paths"] == [WIKI] and plan["observed"] == [ENTRY]
    for patch in ({"tree": "b" * 40}, {"inputs": "c" * 64}, {"policy": "old"}, {"attempt": 1}, {"reason": ""}):
        with expected_error(ValueError, match="方針"):
            diff.require(plan | patch, expected)
    for broken in (
        {"full": diff.SUITE[:-1]},
        {"impact": diff.SUITE, "other": []},
        {"bogus": diff.SUITE},
        {"impact": diff.SUITE, "other": [ENTRY]},
    ):
        with expected_error(ValueError, match="不足"):
            diff.require(plan | dict(parts=broken), expected)
    with expected_error(ValueError, match="独立全件"):
        diff.require(plan | dict(baseline=None), expected)
    monkeypatch.setattr(diff, "binding", lambda *_: expected)
    monkeypatch.chdir(tmp_path)
    diff.main()
    assert json.loads(Path("build/difference.json").read_text()) == plan
    outputs = dict(line.split("=", 1) for line in Path("outputs").read_text().splitlines())
    assert json.loads(outputs["matrix"]) == {"part": ["impact", "other"]} and outputs["plan"] == diff.digest(plan)
    assert outputs["parts_path"] == "architecture-parts"
    monkeypatch.setattr(diff, "identity", lambda: SOURCE | {"event": "schedule"})
    monkeypatch.setattr(diff, "binding", lambda source, _: expected | {"source": source})
    diff.main()
    outputs = dict(line.split("=", 1) for line in Path("outputs").read_text().splitlines())
    assert json.loads(outputs["matrix"]) == {"part": ["full"]}
    assert outputs["parts_path"] == "architecture-parts/architecture-2-full"


def test_difference_execution(monkeypatch, tmp_path, expected_error):
    """二つの担当を全件収集・受入と再照合し、未実行、分母の増減・二重実行、計測と合成テンプレートの改変を拒否する。"""
    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    assert jobs["references"]["outputs"]["parts_path"] == "${{ steps.difference.outputs.parts_path }}"
    (download,) = [step["with"] for step in jobs["architecture"]["steps"] if "pattern" in step.get("with", {})]
    assert download == {
        "pattern": "architecture-${{ github.run_attempt }}-*",
        "path": "${{ runner.temp }}/${{ needs.references.outputs.parts_path }}",
        "digest-mismatch": "error",
    }
    environment(monkeypatch, tmp_path)
    expected = diff.binding(SOURCE, 2)
    monkeypatch.setattr(runner, "binding", lambda *_: expected)
    plan = expected | dict(
        parts={"impact": [ENTRY], "other": sorted(set(diff.SUITE) - {ENTRY})},
        reason="比較",
        baseline={"source": BASE},
    )
    monkeypatch.setenv("PLAN", diff.digest(plan))
    monkeypatch.chdir(tmp_path)
    root = Path("archive")
    root.mkdir()
    build = Path("build")
    (build / "evidence").mkdir(parents=True)
    (build / "difference.json").write_bytes(encode(plan))
    synth = tmp_path / "architecture/synth0/cdk.out"
    synth.mkdir(parents=True)
    (synth / runner.TEMPLATE).write_text("合成原本")
    nodes = []
    with expected_error(ValueError, match="未登録"):
        runner.exclusions(plan, "typo")
    for part, names in plan["parts"].items():
        monkeypatch.setenv("PART", part)
        folder = root / ("architecture-2-" + part)
        folder.mkdir()
        runner.main(["select", str(tmp_path)])
        args = (tmp_path / "arguments").read_text().splitlines()
        assert args == ["--ignore=" + p for p in sorted(set(diff.SUITE) - set(names))]
        assert all("--ignore=" + p not in args for p in names)
        xml = ElementTree.Element("testsuite")
        for key in names:
            case = ElementTree.SubElement(xml, "testcase")
            node = key + "::test_case"
            ElementTree.SubElement(
                ElementTree.SubElement(case, "properties"), "property", name="nodeid", value=node
            )
            nodes.append(node)
        result = build / "architecture.xml"
        ElementTree.ElementTree(xml).write(result)
        with expected_error(ValueError, match="独立計測"):
            runner.measure(plan, part, folder, result)
        (folder / "coverage").write_text("行と分岐" + part)
        runner.main(["measure", str(folder)])
        other = "other" if part == "impact" else "impact"
        with expected_error(ValueError, match="誤分割"):
            runner.measure(plan, other, folder, result)
        ElementTree.SubElement(case, "skipped")
        ElementTree.ElementTree(xml).write(result)
        with expected_error(ValueError, match="未実行"):
            runner.executed(result)
    (build / "architecture.json").write_bytes(encode(nodes))
    (build / "evidence/test-plan.json").write_bytes(encode(nodes + ["tests/test_api.py::test_operation"]))
    runner.main(["combine", str(root)])
    runner.main(["check", "build"])
    data = json.loads((build / runner.RECEIPT).read_text())
    template = build / "synthetic-lifecycle-template.json"
    assert template.read_text() == "合成原本" and len(data["rows"]) == 2
    assert (build / "provenance-coverage.impact").read_text() == "行と分岐impact"
    with expected_error(ValueError, match="全件収集"):
        runner.verify(data, expected, nodes[:-1], template)
    for key, value in (
        ("coverage", ""),
        ("part", "other"),
        ("plan", "0" * 64),
        ("nodes", []),
        ("template", "fake"),
    ):
        broken = deepcopy(data)
        broken["rows"]["impact"][key] = value
        with expected_error(ValueError, match="独立計測"):
            runner.verify(broken, expected, nodes, template)
    template.write_text("古い合成")
    with expected_error(ValueError, match="独立計測"):
        runner.verify(data, expected, nodes, template)
    with expected_error(ValueError, match="分割結果"):
        runner.verify(data | dict(rows={}), expected, nodes, template)
    folder = root / "architecture-2-impact"
    summary = folder / "result.json"
    row = json.loads(summary.read_bytes())
    summary.write_bytes(encode(row | {"junit": "9" * 64}))
    with expected_error(ValueError, match="JUnit"):
        runner.main(["combine", str(root)])
    summary.write_bytes(encode(row))
    source = folder / "junit.xml"
    xml = source.read_bytes()
    assert sha256(xml).hexdigest() == row["junit"]
    source.unlink()
    with expected_error(ValueError, match="構成"):
        runner.main(["combine", str(root)])
    source.write_bytes(xml.replace(b"::test_case", b"::test_old"))
    summary.write_bytes(encode(row | {"junit": sha256(source.read_bytes()).hexdigest()}))
    with expected_error(ValueError, match="JUnit"):
        runner.main(["combine", str(root)])
    source.write_bytes(xml.replace(b"</testcase>", b"<skipped/></testcase>"))
    summary.write_bytes(encode(row | {"junit": sha256(source.read_bytes()).hexdigest()}))
    with expected_error(ValueError, match="未実行"):
        runner.main(["combine", str(root)])
    source.write_bytes(xml)
    summary.write_bytes(encode(row))
    (folder / "coverage").write_text("変更")
    with expected_error(ValueError, match="計測原本"):
        runner.main(["combine", str(root)])
    (folder / "coverage").unlink()
    with expected_error(ValueError, match="構成"):
        runner.main(["combine", str(root)])
    (root / "extra").mkdir()
    with expected_error(ValueError, match="余剰"):
        runner.main(["combine", str(root)])
    monkeypatch.setenv("PLAN", "0" * 64)
    with expected_error(ValueError, match="原本"):
        runner.main(["select", str(tmp_path)])


def test_edited_review(monkeypatch, tmp_path, expected_error):
    """本文編集は元のコード検査を打ち切らず、最新の正文と同じPR・同じ版の成功した原本だけを照合する。"""
    check = yaml.safe_load(Path(".github/workflows/check.yml").read_text())
    edited = yaml.safe_load(Path(".github/workflows/review.yml").read_text())
    assert check[True]["pull_request"]["types"] == ["opened", "synchronize", "reopened"]
    assert check[True]["schedule"] and edited[True]["pull_request"]["types"] == ["edited"]
    assert set(edited["jobs"]) == {"review"} and edited["concurrency"]["group"] != check["concurrency"]["group"]
    assert edited["permissions"] == {"contents": "read", "actions": "read", "pull-requests": "read"}
    environment(monkeypatch, tmp_path)
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(tmp_path / "event.json"))
    monkeypatch.setenv("PR_TITLE", "test: 差分を照合")
    monkeypatch.setenv("PR_BRANCH", "issue-432")
    prior = SOURCE | dict(run="201")
    current = run()
    checked = diff.binding(prior, 2)
    monkeypatch.setattr(review, "binding", lambda *_: checked)
    monkeypatch.chdir(tmp_path)
    pull = dict(
        number=64,
        title="test: 差分を照合",
        state="open",
        body="新しい正文",
        head=dict(sha=SHA, ref="issue-432"),
        base=dict(sha=BASE, repo=dict(full_name=REPO)),
    )
    Path("event.json").write_bytes(encode(dict(action="edited", pull_request=pull)))
    original = dict(
        producer=prior,
        attempt=2,
        base=BASE,
        source=SHA,
        declaration=dict(status="照合済み", body_sha256=sha256("旧本文".encode()).hexdigest()),
        paths=[WIKI],
    )
    new = deepcopy(original)
    new["producer"] = SOURCE
    new["declaration"]["body_sha256"] = sha256(pull["body"].encode()).hexdigest()
    post = review.content(pull)

    def bundle(name, data):
        output = io.BytesIO()
        with zipfile.ZipFile(output, "w") as archive:
            archive.writestr(name, encode(data))
        return output.getvalue()

    zip_files = {1: bundle("pr-impact.json", original), 2: bundle("difference.json", checked)}
    entries = [
        dict(
            id=i,
            name=name,
            expired=False,
            workflow_run=dict(id=201, head_sha=SHA),
            digest="sha256:" + sha256(zip_files[i]).hexdigest(),
        )
        for i, name in ((1, "pr-impact-2"), (2, "difference-2"))
    ]
    listing = dict(total_count=2, artifacts=entries)

    def api(path):
        if "/pulls/" in path:
            return encode(pull)
        if "/workflows/" in path:
            return encode(dict(workflow_runs=[current]))
        if path.endswith("/zip"):
            return zip_files[int(path.split("/")[-2])]
        return encode(listing)

    monkeypatch.setattr(review, "api", api)
    calls = []
    monkeypatch.setattr(review.requirements, "main", lambda: calls.append("要求"))
    monkeypatch.setattr(review.gates, "references", lambda: calls.append("理由・参照"))
    Path("build/evidence").mkdir(parents=True)
    Path("build/evidence/pr-impact.json").write_bytes(encode(new))
    review.main()
    receipt = json.loads(Path("build/review.json").read_bytes())
    assert calls == ["要求", "理由・参照"] and receipt["code"] == prior and receipt["source"] == SOURCE
    assert receipt["body_sha256"] == new["declaration"]["body_sha256"]
    assert receipt["body_sha256"] != original["declaration"]["body_sha256"]
    for key, val in (("number", 65), ("title", "異なる表題"), ("body", "別の正文"), ("state", "closed")):
        with monkeypatch.context() as patch:
            patch.setitem(pull, key, val)
            with expected_error(ValueError, match="最新の編集"):
                review.current(SOURCE)
    for key, val in (("pr", "63"), ("sha", BASE), ("repository", "other/repo")):
        with expected_error(ValueError, match="最新の編集"):
            review.current(SOURCE | {key: val})
    for change in (
        dict(declaration=original["declaration"]),
        dict(attempt=1),
        dict(producer=SOURCE | dict(pr="999")),
    ):
        with expected_error(ValueError, match="古い本文"):
            review.verify(SOURCE, post, new | change, current)
    with expected_error(ValueError, match="影響範囲"):
        review.verify(SOURCE, post, new | dict(paths=["unknown"]), current)
    for key in ("tree", "inputs", "policy"):
        with monkeypatch.context() as patch:
            patch.setitem(checked, key, "取り違え")
            with expected_error(ValueError, match="ツリー"):
                review.verify(SOURCE, post, new, current)
    for key, val, reason in (
        ("expired", True, "失効"),
        ("workflow_run", dict(id=12), "別の版"),
        ("digest", "wrong", "変更"),
    ):
        with monkeypatch.context() as patch:
            patch.setitem(entries[0], key, val)
            with expected_error(ValueError, match=reason):
                review.original("repo", current, "pr-impact", "pr-impact.json")
    with expected_error(ValueError, match="構成"):
        review.original("repo", current, "pr-impact", "old.json")
    listing["total_count"] = 3
    with expected_error(ValueError, match="全件照合"):
        review.original("repo", current, "pr-impact", "pr-impact.json")
    listing["total_count"] = 2
    edits = iter([post, post | dict(body="別の編集")])
    monkeypatch.setattr(review, "current", lambda *_: next(edits))
    with expected_error(ValueError, match="検査中"):
        review.main()
