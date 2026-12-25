"""ブラウザーの個別計測を、版と実行位置を照合して集約する。"""

import hashlib
import json
import runpy
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

import pytest

from packages.tools.testing.frontend_coverage_report import combine, verify_checkout

A = "reader.py"
B = "workspace.py"


def file_row(statements, lines, possible, arcs):
    """同じファイルの分母と各局面の実行位置から、小さな計測明細を作る。"""
    return {
        "covered_lines": len(lines),
        "num_statements": len(statements),
        "covered_branches": len(arcs),
        "num_branches": len(possible),
        "executed_lines": sorted(lines),
        "missing_lines": sorted(statements - lines),
        "excluded_lines": [],
        "executed_branches": [list(pair) for pair in sorted(arcs)],
        "missing_branches": [list(pair) for pair in sorted(possible - arcs)],
    }


def receipt(scope, lines, arcs, *, restored=False):
    """同じ版の閲覧と復元で一部が重なる例を作る。"""
    files = {
        A: file_row({1, 2, 4}, lines, {(2, 3), (2, 4), (4, -1)}, arcs),
        B: file_row({10, 12}, {10, 12} if restored else set(), {(10, 12), (10, -1)}, set()),
    }
    return {
        "trace_schema": 2,
        "sha": "a" * 40,
        "distribution": "b" * 64,
        "browser": "141.0.7390.37",
        "standard_build_unchanged": True,
        "external_browser_requests": 0,
        "runtime": "3.13.2",
        "platform": "emscripten",
        "coverage_version": "7.17.4",
        "trace_core": "pytrace",
        "scope": scope,
        "excluded": {},
        "source_inventory": {
            name: {"source": "packages/frontend/src/web_app/" + name, "sha256": "c" * 64} for name in files
        },
        "measured": [A, B] if restored else [A],
        "files": files,
        "totals": {
            key: sum(row[key] for row in files.values())
            for key in ("covered_lines", "num_statements", "covered_branches", "num_branches")
        },
    }


def test_browser_coverage_union_across_reload():
    """二度実行した行や分岐を一度だけ数え、未計測ファイルと別局面の分母を保つ。"""
    reader = receipt("閲覧", {1, 2}, {(2, 3)})
    saved = receipt("編集", {2, 4}, {(2, 3), (2, 4)})
    restored = receipt("編集", {1, 4}, {(4, -1)}, restored=True)
    editor = saved | {"phases": {"saved": saved, "restored": restored}}
    result = combine([reader, editor])
    assert result["totals"] == {"line": {"covered": 5, "total": 5}, "branch": {"covered": 3, "total": 5}}
    assert result["files"][B]["branch"] == {"covered": 0, "total": 2}
    assert result["production_gate"] == "not evaluated"
    recorded = ["publication", "request", "approval", "revocation-owner", "revocation-viewer", "returned"]
    life = saved | {"workflow": "lifecycle", "scope": "承認", "phases": dict.fromkeys(recorded, saved)}
    life_result = combine([reader, life])
    assert {phase for scope, phase in life_result["stages"] if scope == "承認"} == set(recorded)
    assert life_result["totals"]["branch"]["covered"] == 2
    assert {tuple(row) for row in result["stages"]} == {
        ("閲覧", "single"),
        ("編集", "saved"),
        ("編集", "restored"),
    }


def test_browser_coverage_rule_review_counts_distinct_stages(expected_error):
    """規程の提案・承認・判定・再現がそろうときだけ、実行位置の和集合を集計する。"""
    owner = receipt("規程レビュー", {1, 2}, {(2, 3)})
    reviewer = receipt("規程レビュー", {2, 4}, {(2, 3), (2, 4)})
    replayed = receipt("規程レビュー", {1, 4}, {(4, -1)})
    run = owner | {
        "workflow": "rule-review",
        "phases": {
            "proposed": owner,
            "approved": reviewer,
            "evaluated": reviewer,
            "replayed": replayed,
        },
    }
    result = combine([run])
    assert {phase for _, phase in result["stages"]} == {"proposed", "approved", "evaluated", "replayed"}
    assert result["totals"]["line"] == {"covered": 3, "total": 5}
    assert result["totals"]["branch"] == {"covered": 3, "total": 5}
    for missing in run["phases"]:
        incomplete = run | {"phases": {phase: snap for phase, snap in run["phases"].items() if phase != missing}}
        with expected_error(ValueError, match="規程レビューの.*計測に不足"):
            combine([incomplete])


@pytest.mark.parametrize(
    "variant, message",
    [
        ("版", "異なる版"),
        ("実行環境", "計測環境"),
        ("ファイル欠落", "網羅率ファイル欠落"),
        ("実行位置の二重", "欠落または重複"),
        ("同じ件数の別分岐", "計測する位置や除外"),
        ("分岐数の水増し", "件数が不一致"),
        ("未計測行を合格にする", "未計測ファイルに実行位置"),
        ("同じ導線", "計測が重複"),
        ("復元なし", "保存・復元"),
        ("役割別の局面欠落", "役割別"),
        ("配布の変更", "配布ファイルが不正"),
        ("配布外のパス", "計測対象のパス"),
        ("導線名なし", "計測導線"),
        ("計測対象の重複", "実行されたファイル"),
        ("合計が異なる", "合計と明細"),
    ],
)
def test_browser_coverage_union_rejects_inconsistent_records(variant, message, expected_error):
    """件数が同じでも異なる位置は混ぜず、片方の局面や実行明細が欠けたら止める。"""
    reader = receipt("閲覧", {1, 2}, {(2, 3)})
    other = receipt("編集", {2, 4}, {(2, 3), (2, 4)})
    if variant == "版":
        other["sha"] = "d" * 40
    elif variant == "実行環境":
        other["runtime"] = "3.13.3"
    elif variant == "ファイル欠落":
        del other["files"][B]
    elif variant == "実行位置の二重":
        other["files"][A]["executed_lines"].append(2)
    elif variant == "同じ件数の別分岐":
        other["files"][A]["missing_branches"] = [[9, -1]]
    elif variant == "分岐数の水増し":
        other["files"][A]["covered_branches"] += 1
    elif variant == "未計測行を合格にする":
        other = receipt("編集", {2, 4}, {(2, 3), (2, 4)}, restored=True)
        other["measured"].remove(B)
    elif variant == "同じ導線":
        other["scope"] = reader["scope"]
    elif variant == "復元なし":
        other["phases"] = {"saved": other.copy()}
    elif variant == "役割別の局面欠落":
        other.update(workflow="lifecycle", phases={"request": other.copy()})
    elif variant == "配布外のパス":
        other["source_inventory"][A]["source"] = "packages/backend/src/reader.py"
    elif variant == "導線名なし":
        other["scope"] = ""
    elif variant == "計測対象の重複":
        other["measured"].append(A)
    elif variant == "合計が異なる":
        other["totals"]["covered_lines"] += 1
    else:
        other["standard_build_unchanged"] = False
    with expected_error(ValueError, match=message):
        combine([reader, other])


def test_browser_coverage_union_refuses_empty_measurements(expected_error):
    """実行結果がないか、全ファイルの分岐分母が空の場合は、比率を出さない。"""
    with expected_error(ValueError, match="計測結果が必要"):
        combine([])
    row = receipt("閲覧", {1, 2}, {(2, 3)})
    for file in [row["totals"], *row["files"].values()]:
        file.update(num_branches=0, covered_branches=0)
        if "executed_branches" in file:
            file.update(executed_branches=[], missing_branches=[])
    with expected_error(ValueError, match="分母がありません"):
        combine([row])


def test_browser_coverage_report_cli_keeps_existing_result(tmp_path, monkeypatch, expected_error):
    """集計結果に実行した局面を記録し、すでにある結果を上書きしない。"""
    src, dst = tmp_path / "reader.json", tmp_path / "combined.json"
    doc = receipt("閲覧", {1, 2}, {(2, 3)})
    tracked_sources(monkeypatch, doc)
    src.write_text(json.dumps(doc), encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["frontend_coverage_report", str(src), "--output", str(dst)])
    run = Path("packages/tools/testing/frontend_coverage_report.py")
    runpy.run_path(str(run), run_name="__main__")
    before = dst.read_bytes()
    assert json.loads(before)["stages"] == [["閲覧", "single"]]
    with expected_error(FileExistsError):
        runpy.run_path(str(run), run_name="__main__")
    assert dst.read_bytes() == before


def tracked_sources(monkeypatch, doc, *, extra=None, wrong_hash=False):
    """照合先のGitコミットに、指定されたPythonだけがある状況を作る。"""
    contents = b"publish = True\n"
    inventory = doc["source_inventory"]
    for entry in inventory.values():
        entry["sha256"] = hashlib.sha256(contents).hexdigest()
    if wrong_hash:
        inventory[A]["sha256"] = "e" * 64
    paths = [entry["source"] for entry in inventory.values()]
    tracked = [*paths, extra] if extra else paths

    def git(command):
        if command[1] == "ls-tree":
            assert command == [
                "git",
                "ls-tree",
                "-r",
                "-z",
                "--name-only",
                doc["sha"],
                "--",
                "packages/frontend/src/web_app",
            ]
            return ("\0".join(tracked) + "\0").encode()
        assert command[:3] == ["git", "cat-file", "blob"]
        assert command[-1] in {doc["sha"] + ":" + path for path in paths}
        return contents

    monkeypatch.setattr(subprocess, "check_output", git)


@pytest.mark.parametrize(
    "options, message",
    [
        ({"extra": "packages/frontend/src/web_app/extra.py"}, "確定コミットの配布Python"),
        ({"wrong_hash": True}, "対象のハッシュ"),
    ],
)
def test_browser_coverage_report_checks_committed_inventory(monkeypatch, options, message, expected_error):
    """どの局面も同じファイルを欠かした場合や、同名の異なるソースを使った場合を拒む。"""
    doc = receipt("閲覧", {1, 2}, {(2, 3)})
    tracked_sources(monkeypatch, doc, **options)
    with expected_error(ValueError, match=message):
        verify_checkout(combine([doc]))


def timing_fixture(report, workers=1):
    from packages.tools.ci.browser_coverage import WHEEL_NAMES, scenario_plan

    plan = scenario_plan(8044, workers)
    return {
        "sha": report["sha"],
        "distribution": report["distribution"],
        "workers": workers,
        "wall_ms": len(plan) * 10,
        "stages": {
            mode: {"port": port, "start_ms": (i // workers) * 10, "end_ms": (i // workers) * 10 + 10}
            for i, (mode, port) in enumerate(plan.items())
        },
        "wheels": {name: {"file": name + ".whl", "sha256": "a" * 64, "cache_hit": True} for name in WHEEL_NAMES},
    }


def membership_move_fixture():
    """架空のusage証跡に所属異動・監査明細の必須観測を明示する。"""
    audit_rows = [
        ["reader", "回答参照", ""],
        ["reader", "閲覧", ""],
        ["reader", "閲覧", "検索"],
        ["writer", "保存", ""],
        ["writer", "公開", ""],
        ["writer", "再公開", ""],
        ["writer", "掲載停止", ""],
    ]
    return {
        "membershipMove": {
            "singleAffiliation": [["運搬記録の利用集計", "3", "1", "2", "1", "1"]],
            "afterMove": [["運搬記録の利用集計", "2", "0", "0", "0", "0"]],
            "auditBefore": audit_rows,
            "auditAfter": [list(row) for row in audit_rows],
            "screenKinds": sorted(entry[1] for entry in audit_rows),
        }
    }


def input_validation_fixture():
    return {
        "selection-limit": {"route": "#/workspace", "writes": []},
        "editor-limit": {"route": "#/workspace/{key}", "writes": []},
        "document-route": {
            "route": "#/workspace/{key}",
            "writes": [["PUT", "/api/documents/{key}/settings", 200], ["POST", "/api/documents", 201]],
            "subject": "browser-user",
            "recoveryReads": [],
        },
        "document-recovery-owner": {
            "route": "#/workspace/{key}",
            "writes": [["POST", "/api/documents", status] for status in (503, 201, 201)],
            "subject": "browser-user",
            "recoveryReads": [[503, None], [200, 1], [200, 1]],
            "outcome": {"failedDelta": 0, "committedDelta": 1, "retryDelta": 0, "newDelta": 1, "posts": 3},
        },
        "document-recovery-reader": {
            "route": "#/workspace",
            "writes": [],
            "subject": "document-recovery-outsider",
            "recoveryReads": [],
            "outcome": {
                "createControls": 0,
                "directStatus": 403,
                "documentDelta": 0,
                "deniedPage": True,
                "projectMemberships": 0,
                "workspaceRows": 0,
                "workAvailable": False,
                "admin": False,
                "auditor": False,
            },
        },
        "document-recovery-writer": {
            "route": "#/workspace",
            "writes": [["POST", "/api/documents", 201]],
            "subject": "writer",
            "recoveryReads": [[200, 0]],
            "outcome": {"deniedRows": 0, "directStatus": 404, "posts": 1, "documentDelta": 1, "retained": True},
        },
    }


def test_browser_coverage_archive_binds_workflows_to_distribution(monkeypatch, expected_error):
    """閉じた証跡に既存と追加導線の実行局面をそろえ、配布元と異なる記録や加算した集計を拒む。"""
    from copy import deepcopy

    from packages.tools.ci.browser_coverage import EXTENDED_PHASES, WORKFLOWS, check_report, summarize

    files = {A: "c" * 64, B: "c" * 64}
    digest = hashlib.sha256("\n".join(f"{name} {value}" for name, value in sorted(files.items())).encode())
    sha = "a" * 40
    receipts = {}
    for mode, phases in WORKFLOWS.items():
        row = receipt(mode, {1, 2}, {(2, 3)}) | {
            "workflow": mode,
            "distribution": digest.hexdigest(),
            "production_gate": "not evaluated",
        }
        if mode == "usage" or mode in EXTENDED_PHASES:
            row["baseline_matched"] = True
        if mode == "usage":
            row["observations"] = membership_move_fixture()
        if mode == "input-validation":
            row["observations"] = input_validation_fixture()
        receipts[mode] = row if mode == "reader" else row | {"phases": dict.fromkeys(phases, row)}
    verified = []
    monkeypatch.setattr(
        "packages.tools.ci.browser_coverage.verify_checkout",
        lambda value, *, checkout: verified.append((value["sha"], checkout)),
    )
    root = Path("checkout-fixture")
    report = summarize(receipts, sha, files, root)
    bundle = {"receipts": receipts, "report": report, "timing": timing_fixture(report)}
    assert check_report(bundle, sha, files, root) == report
    assert verified == [(sha, root), (sha, root)]
    assert len(report["stages"]) == 18 + sum(len(phases) for phases in EXTENDED_PHASES.values())
    for mode, phases in EXTENDED_PHASES.items():
        assert {phase for scope, phase in report["stages"] if scope == mode} == phases
    assert {phase for scope, phase in report["stages"] if scope == "usage"} == {
        "owner-metrics",
        "auditor-detail",
        "after-membership-move",
    }

    missing = deepcopy(bundle)
    del missing["receipts"]["rule-review"]
    with expected_error(ValueError, match="導線が不足"):
        check_report(missing, sha, files, root)
    missing = deepcopy(bundle)
    del missing["receipts"]["rule-review"]["phases"]["replayed"]
    with expected_error(ValueError, match="再現の計測に不足"):
        check_report(missing, sha, files, root)
    for missing_input in ("owner-metrics", "auditor-detail", "after-membership-move", "baseline_matched"):
        missing = deepcopy(bundle)
        row = missing["receipts"]["usage"]
        if missing_input == "baseline_matched":
            row[missing_input] = False
        else:
            del row["phases"][missing_input]
        with expected_error(ValueError, match="利用集計・閲覧明細の役割別計測"):
            check_report(missing, sha, files, root)
    for field in ("singleAffiliation", "afterMove", "auditBefore", "auditAfter", "screenKinds"):
        missing = deepcopy(bundle)
        del missing["receipts"]["usage"]["observations"]["membershipMove"][field]
        with expected_error(ValueError, match="所属異動後"):
            check_report(missing, sha, files, root)
    for field, values in (
        ("afterMove", [["運搬記録の利用集計", "3", "1", "2", "1", "1"]]),
        ("auditAfter", [["reader", "閲覧", "検索"]]),
        ("screenKinds", ["閲覧"]),
    ):
        altered = deepcopy(bundle)
        altered["receipts"]["usage"]["observations"]["membershipMove"][field] = values
        with expected_error(ValueError, match="所属異動後"):
            check_report(altered, sha, files, root)
    for mode in EXTENDED_PHASES:
        broken = deepcopy(bundle)
        broken["receipts"][mode]["baseline_matched"] = False
        with expected_error(ValueError, match="追加導線"):
            check_report(broken, sha, files, root)
    for phase in (
        "document-route",
        "document-recovery-owner",
        "document-recovery-reader",
        "document-recovery-writer",
    ):
        missing = deepcopy(bundle)
        del missing["receipts"]["input-validation"]["phases"][phase]
        with expected_error(ValueError, match="追加導線の局面"):
            check_report(missing, sha, files, root)
        missing = deepcopy(bundle)
        del missing["receipts"]["input-validation"]["observations"][phase]
        with expected_error(ValueError, match="役割別HTTP"):
            check_report(missing, sha, files, root)
    for phase, field, wrong in (
        ("document-recovery-owner", "subject", "reader"),
        ("document-recovery-owner", "writes", [["POST", "/api/documents", 201]]),
        ("document-recovery-owner", "recoveryReads", [[200, 1]]),
        ("document-recovery-reader", "subject", "reader"),
        ("document-recovery-reader", "writes", [["POST", "/api/documents", 403]]),
        ("document-recovery-writer", "recoveryReads", [[200, 1]]),
        (
            "document-recovery-reader",
            "outcome",
            {
                **input_validation_fixture()["document-recovery-reader"]["outcome"],
                "directStatus": 200,
            },
        ),
        (
            "document-recovery-reader",
            "outcome",
            {
                **input_validation_fixture()["document-recovery-reader"]["outcome"],
                "projectMemberships": 1,
            },
        ),
        (
            "document-recovery-reader",
            "outcome",
            {**input_validation_fixture()["document-recovery-reader"]["outcome"], "workAvailable": True},
        ),
        (
            "document-recovery-reader",
            "outcome",
            {**input_validation_fixture()["document-recovery-reader"]["outcome"], "workspaceRows": False},
        ),
        (
            "document-recovery-writer",
            "outcome",
            {"deniedRows": 0, "directStatus": 404, "posts": 1, "documentDelta": 1, "retained": False},
        ),
    ):
        altered = deepcopy(bundle)
        altered["receipts"]["input-validation"]["observations"][phase][field] = wrong
        with expected_error(ValueError, match="役割別HTTP"):
            check_report(altered, sha, files, root)
    foreign = deepcopy(bundle)
    foreign["receipts"]["reader"]["workflow"] = "editor-history"
    with expected_error(ValueError, match="導線・局面・用途"):
        check_report(foreign, sha, files, root)
    with expected_error(ValueError, match="対象の配布物と一致しません"):
        check_report(bundle, sha, files | {"index.html": "d" * 64}, root)
    wrong_source = deepcopy(bundle)
    wrong_source["receipts"]["reader"]["sha"] = "e" * 40
    with expected_error(ValueError, match="異なる版"):
        check_report(wrong_source, sha, files, root)
    inflated = deepcopy(bundle)
    inflated["report"]["totals"]["line"]["covered"] += 1
    with expected_error(ValueError, match="集計が実行位置と一致"):
        check_report(inflated, sha, files, root)


def test_browser_coverage_usage_has_independent_fixtures(tmp_path):
    """通常版・計測版の利用集計は別々のDBとポートで走り、終了時に両方停止する。"""
    from packages.tools.ci.browser_coverage import scenario_environment

    calls = []

    @contextmanager
    def server(root, port):
        assert root.is_dir()
        calls.append(("start", root.name, port))
        try:
            yield {"FUMITSUGI_TEST_PORT": str(port), "WIKI_DB": str(root / "fixture.sqlite")}
        finally:
            calls.append(("stop", root.name, port))

    with scenario_environment(server, tmp_path, 8044, "usage") as env:
        assert env == {
            "FUMITSUGI_TEST_PORT": "8044",
            "FUMITSUGI_USAGE_BASELINE_PORT": "8045",
            "WIKI_DB": str(tmp_path / "measured" / "fixture.sqlite"),
        }
        assert calls == [("start", "baseline", 8045), ("start", "measured", 8044)]
    assert calls[-2:] == [("stop", "measured", 8044), ("stop", "baseline", 8045)]


def test_browser_coverage_wheels_are_pinned(tmp_path, expected_error):
    """計測に必要な資材だけを固定URL・ハッシュで取得し、内容やパスが異なる資材を拒む。"""
    from io import BytesIO

    from packages.tools.ci.browser_coverage import WHEEL_NAMES, prepare_wheels

    data = b"locked fixture"
    package = {
        name: {"file_name": name + ".whl", "sha256": hashlib.sha256(data).hexdigest()} for name in WHEEL_NAMES
    }
    lock = {"info": {"version": "0.27.7"}, "packages": package}
    urls = []

    def fetch(url, timeout):
        urls.append((url, timeout))
        return BytesIO(data)

    first = prepare_wheels(tmp_path, lock, fetch=fetch)
    assert {row["cache_hit"] for row in first.values()} == {False}
    assert urls == [(f"https://cdn.jsdelivr.net/pyodide/v0.27.7/full/{name}.whl", 30) for name in WHEEL_NAMES]
    assert {p.name for p in tmp_path.iterdir()} == {name + ".whl" for name in WHEEL_NAMES}
    for path in tmp_path.iterdir():
        assert path.read_bytes() == data
    second = prepare_wheels(tmp_path, lock, fetch=fetch)
    assert {row["cache_hit"] for row in second.values()} == {True}
    assert len(urls) == len(WHEEL_NAMES)

    (tmp_path / "coverage.whl").write_bytes(b"wrong")
    with expected_error(ValueError, match="固定版と一致しません"):
        prepare_wheels(tmp_path, lock, fetch=fetch)
    assert len(urls) == len(WHEEL_NAMES)
    package["coverage"]["file_name"] = "../coverage.whl"
    with expected_error(ValueError, match="名前またはハッシュ"):
        prepare_wheels(tmp_path, lock, fetch=fetch)
    assert not (tmp_path.parent / "coverage.whl").exists()


def test_browser_coverage_parallel_receipts(expected_error):
    """同じ全導線を1・2並列で一度ずつ実行し、時間・独立ポート・依存の記録の欠落や改変を拒む。"""
    from copy import deepcopy
    from threading import Barrier
    from time import sleep

    import yaml

    from packages.tools.ci.browser_coverage import WORKFLOWS, check_timing, run_scenarios, scenario_plan

    workflow = yaml.safe_load(Path(".github/workflows/check.yml").read_text())
    steps = workflow["jobs"]["distribution-core"]["steps"]
    (script,) = [
        step["run"] for step in steps if "python -m packages.tools.ci.browser_coverage" in step.get("run", "")
    ]
    assert "--download-wheels --workers 2" in script

    source = {"sha": "a" * 40, "distribution": "b" * 64}
    results = []
    for workers in (1, 2):
        rendezvous = Barrier(2) if workers == 2 else None

        def runner(mode, port):
            if rendezvous is not None and mode in tuple(WORKFLOWS)[:2]:
                rendezvous.wait(timeout=3)
            sleep(0.02)
            return {"mode": mode, "port": port}

        values, measured = run_scenarios(8044, workers, runner)
        assert values == {
            mode: {"mode": mode, "port": port} for mode, port in scenario_plan(8044, workers).items()
        }
        assert set(values) == WORKFLOWS.keys()
        timing = measured | source | {"wheels": timing_fixture(source)["wheels"]}
        assert check_timing(timing, source) == workers
        results.append(values)

        for bad, message in (
            (timing | {"sha": "c" * 40}, "版"),
            (timing | {"wall_ms": 0}, "実行時間"),
            (timing | {"workers": 3}, "並列計測"),
            (timing | {"stages": {}}, "導線"),
            (timing | {"wheels": {}}, "依存"),
        ):
            with expected_error(ValueError, match=message):
                check_timing(bad, source)
        broken = deepcopy(timing)
        broken["stages"]["usage"]["port"] = 8044
        with expected_error(ValueError, match="ポート"):
            check_timing(broken, source)
        broken = deepcopy(timing)
        broken["wheels"]["coverage"]["cache_hit"] = "yes"
        with expected_error(ValueError, match="キャッシュ記録"):
            check_timing(broken, source)
    assert results[0] == results[1]
    with expected_error(ValueError, match="並列数"):
        scenario_plan(8044, 0)
    with expected_error(ValueError, match="予備ポート"):
        scenario_plan(65535, 1)


def test_extended_browser_fixtures_are_isolated(tmp_path):
    """追加導線では実測と通常版を別DBで動かし、並列承認の明示機能有効化をその導線だけに限定する。"""
    from packages.tools.ci.browser_coverage import EXTENDED_PHASES, scenario_environment

    for mode in EXTENDED_PHASES:
        calls = []

        @contextmanager
        def server(root, port, **options):
            calls.append((root.name, port, options))
            yield {"WIKI_DB": str(root / "fixture.sqlite")}

        scenario = tmp_path / mode
        scenario.mkdir()
        with scenario_environment(server, scenario, 8044, mode) as env:
            assert env["FUMITSUGI_BASELINE_PORT"] == "8045"
            assert env["WIKI_DB"] == str(scenario / "measured" / "fixture.sqlite")
        expected = {"approval_graph": True} if mode == "approval-graph" else {}
        assert calls == [("baseline", 8045, expected), ("measured", 8044, expected)]
