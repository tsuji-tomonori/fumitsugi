"""ブラウザーの個別計測を、版と実行位置を照合して集約する。"""

import hashlib
import json
import re
import runpy
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

import pytest

from packages.tools.testing.frontend_coverage_report import combine, verify_checkout

A = "reader.py"
B = "workspace.py"


def chart_presentation_fixture():
    """幅ごとの合成観測を作る。実ブラウザーの証跡ではない。"""
    return [
        {
            "width": width,
            "mode": mode,
            "view": view,
            "textContrast": 7.0,
            "focusContrast": 6.0,
            "focusWidth": 2,
            "fit": True,
            "svgFits": True,
            "fullLabel": True,
            "fold": True,
        }
        for widths in ((1280, 768), (320, 390))
        for view in ("editing", "published")
        for width in widths
        for mode in ("light", "dark")
    ]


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


def tracked_sources(monkeypatch, doc, *, extra=None, wrong_hash=False, missing=False, trailing=False):
    """照合先のGitコミットに、指定されたPythonだけがある状況を作る。"""
    contents = b"publish = True\n"
    inventory = doc["source_inventory"]
    for entry in inventory.values():
        entry["sha256"] = hashlib.sha256(contents).hexdigest()
    if wrong_hash:
        inventory[A]["sha256"] = "e" * 64
    paths = [entry["source"] for entry in inventory.values()]
    tracked = [*paths, extra] if extra else paths

    def git(command, *, input=None):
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
        assert command == ["git", "cat-file", "--batch=%(objecttype) %(objectsize)"]
        assert input.decode().splitlines() == [doc["sha"] + ":" + path for path in paths]
        if missing:
            return b"missing\n"
        block = f"blob {len(contents)}\n".encode() + contents + b"\n"
        return block * (len(paths) + int(trailing))

    monkeypatch.setattr(subprocess, "check_output", git)


@pytest.mark.parametrize(
    "options, message",
    [
        ({"extra": "packages/frontend/src/web_app/extra.py"}, "確定コミットの配布Python"),
        ({"wrong_hash": True}, "対象のハッシュ"),
        ({"missing": True}, "取得できません"),
        ({"trailing": True}, "余分"),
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


def actual_cross_sheet_chart_trace():
    """別シートの実ピボット行列をグラフへ返す位置と観測内容を独立プロセスで検証する。"""
    import inspect

    from packages.model.src import spreadsheet_chart as charts
    from packages.tools.ci import native_spreadsheet_coverage as measure
    from tests.test_native_sheets import cross_pivot_chart, select_sheet

    g, source, target, book = cross_pivot_chart()
    graph = book["chart_views"][0]
    named = g.sheet["pivot_views"][0]["table"]
    assert g.sheet["id"] == target and g.sheet["pivot_views"][0]["source_sheet"] == source != target
    source_lines, start = inspect.getsourcelines(charts.raw_grid)
    [row] = [start + i for i, line in enumerate(source_lines) if measure.PIVOT_CHART_ROWS in line]
    [recompute] = [
        start + i
        for i, line in enumerate(source_lines)
        if "result = pivot.compute(sheet, p, table, legacy_labels=legacy_labels)" in line
    ]
    select_sheet(g, source)
    g.select(1, 1)
    g.write("22", kind="number")
    g.filter_named(named, {"column": "c1", "mode": "values", "values": [{"kind": "text", "value": "営業"}]})
    book["tables"][0] = g.table

    def observed(candidate):
        executed = set()

        def trace(frame, event, _arg):
            if frame.f_code is charts.raw_grid.__code__:
                if event == "line":
                    executed.add(frame.f_lineno)
                return trace
            return None

        previous = sys.gettrace()
        try:
            sys.settrace(trace)
            result = charts.observation(book, candidate)
        finally:
            sys.settrace(previous)
        return executed, result

    all_lines, all_result = observed(graph)
    assert all_result["error"] is None
    assert [item["values"] for item in all_result["items"]] == [[22], [20]]
    assert row in all_lines and recompute not in all_lines
    visible_lines, visible_result = observed(graph | {"scope": "visible"})
    assert visible_result["error"] is None
    assert [item["values"] for item in visible_result["items"]] == [[22]]
    assert {row, recompute} <= visible_lines
    detail_lines, detail_result = observed(
        graph
        | {
            "sheet": source,
            "pivot": None,
            "named": named,
            "category": "c1",
            "series": [graph["series"][0] | {"field": "c2"}],
        }
    )
    assert detail_result["error"] is None
    assert [item["values"] for item in detail_result["items"]] == [[22], [20]]
    assert row not in detail_lines and recompute not in detail_lines
    missing_lines, missing_result = observed(graph | {"pivot": "missing"})
    assert "ピボット" in missing_result["error"]
    assert row not in missing_lines and recompute not in missing_lines


def test_native_coverage_requires_distinct_on_measurements(tmp_path, expected_error):
    """同一の配布版で表計算有効の全局面と無効版を別に記録し、欠落・別実行・水増しを拒む。"""
    from copy import deepcopy
    from unittest.mock import patch

    from packages.tools.build_frontend import SHARED_MODELS, SOURCE, python_sources
    from packages.tools.ci import browser_coverage
    from packages.tools.ci import native_perf_receipt as perf
    from packages.tools.ci import native_spreadsheet_browser as native
    from packages.tools.ci import native_spreadsheet_coverage as measure
    from packages.tools.ci import native_travel_receipt as travel
    from tests.test_native_travel_journey import fixture_receipt as travel_fixture_receipt

    # 通常版は実ブラウザーの世代を上書きせず、計測版と同じ能力世代を要求する。
    # 全工程の実行は下の別々の集合で検証し、世代ラベルだけを成功根拠にはしない。
    assert re.findall(r'capability:"([^"]+)"', native.SCRIPT.read_text()) == ["native-spreadsheet-187-206"]
    native.check_base_capability({"capability": "native-spreadsheet-187-206"})
    for bad in ({}, {"capability": "native-spreadsheet-187-204"}, {"capability": True}):
        with expected_error(ValueError, match="能力世代"):
            native.check_base_capability(bad)

    # 合成証跡だけでなく、本当に配布する正本の実行位置を先に照合する。
    sources = python_sources()
    for phase in {phase for phases in measure.PHASES.values() for phase in phases}:
        for label, (name, expression) in measure.expected_anchors(phase).items():
            positions = [line for line in sources[name].read_text().splitlines() if expression in line]
            assert len(positions) == 1, (phase, label, name, positions)

    # 装飾文字列のspanを通常セルの描画として数えない。実ソースの関数所属と
    # JS計測側の選択式も照合し、元のセル値描画の観測を維持する。
    import ast

    native_source = sources["native_table_ui.py"].read_text()
    lines = native_source.splitlines()
    functions = {node.name: node for node in ast.parse(native_source).body if isinstance(node, ast.FunctionDef)}

    def cell_span(function):
        return [
            node.lineno
            for node in ast.walk(functions[function])
            if isinstance(node, ast.Call) and ast.unparse(node) == "t.span(text)"
        ]

    [cell_line] = cell_span("draw_table")
    [decoration_line] = cell_span("draw_marked_runs")
    assert cell_line != decoration_line
    assert measure.PUBLIC_CELL_DRAW in lines[cell_line - 1]
    assert measure.PUBLIC_CELL_DRAW not in lines[decoration_line - 1]
    assert [index for index, line in enumerate(lines, 1) if measure.PUBLIC_CELL_DRAW in line] == [cell_line]
    script = Path("tests/e2e/native_coverage.cjs").read_text()
    assert f'const publicCellDraw="{measure.PUBLIC_CELL_DRAW}";' in script
    assert script.count("publicCellDraw,") == 7
    assert '["t.span(",' not in script and "['t.span('," not in script

    # 入力欄の検証追加後も、数式の「読み取り」ではなく実確定、出力の
    # 「チェック」ではなく同意なし拒否の実行位置を必須とする。
    grid_source = sources["native_grid_ui.py"].read_text()
    grid_class = next(n for n in ast.parse(grid_source).body if isinstance(n, ast.ClassDef) and n.name == "Editor")
    commit = next(n for n in grid_class.body if isinstance(n, ast.FunctionDef) and n.name == "commit_formula")
    [formula_read] = [
        n for n in ast.walk(commit) if isinstance(n, ast.Assign) and ast.unparse(n) == "text = str(box.value)"
    ]

    def same_expr(node, expression):
        return ast.dump(node) == ast.dump(ast.parse(expression, mode="eval").body)

    [formula_write] = [
        n for n in ast.walk(commit) if isinstance(n, ast.Call) and same_expr(n, measure.FORMULA_COMMIT)
    ]
    assert formula_read.lineno < formula_write.lineno
    assert measure.FORMULA_COMMIT == 'self.grid.write(text, kind="formula")'
    export_source = sources["native_export_ui.py"].read_text()
    export_class = next(
        n for n in ast.parse(export_source).body if isinstance(n, ast.ClassDef) and n.name == "Export"
    )
    perform = next(n for n in export_class.body if isinstance(n, ast.AsyncFunctionDef) and n.name == "perform")
    [ack_guard] = [
        n for n in ast.walk(perform) if isinstance(n, ast.If) and same_expr(n.test, 'not self.node("ack").checked')
    ]
    [ack_error] = [
        n for n in ast.walk(ack_guard) if isinstance(n, ast.Call) and same_expr(n, measure.EXPORT_ACK_REJECTION)
    ]
    assert ack_guard.lineno < ack_error.lineno
    assert (
        measure.EXPORT_ACK_REJECTION
        == 'input_error(self.node("ack"), "プレビューの変換内容を確認し、同意してください。")'
    )
    input_error = next(
        n
        for n in ast.parse(sources["native_state.py"].read_text()).body
        if isinstance(n, ast.FunctionDef) and n.name == "input_error"
    )
    assert [ast.dump(n) for n in input_error.body] == [
        ast.dump(n)
        for n in ast.parse(
            'node.setAttribute("aria-invalid", "true")\nnode.focus()\nraise ValueError(message)'
        ).body
    ]
    assert f"const formulaCommit='{measure.FORMULA_COMMIT}';" in script and script.count("formulaCommit,") == 4
    assert (
        f"const exportAckRejection='{measure.EXPORT_ACK_REJECTION}';" in script
        and script.count("exportAckRejection,") == 1
    )
    # The candidate must acquire the foreign sheet ID in its distinct branch, then
    # pass validation before becoming the confirmed source. Reading the selection
    # or visiting the conditional alone is not the cross-sheet assignment.
    pivot_source = sources["native_pivot_ui.py"].read_text()
    pivot_class = next(
        n for n in ast.parse(pivot_source).body if isinstance(n, ast.ClassDef) and n.name == "PivotControls"
    )
    select_source = next(
        n for n in pivot_class.body if isinstance(n, ast.FunctionDef) and n.name == "source_selected"
    )
    [pivot_assignment] = [
        n
        for n in ast.walk(select_source)
        if isinstance(n, ast.Assign) and ast.dump(n) == ast.dump(ast.parse(measure.PIVOT_SOURCE_SHEET).body[0])
    ]
    [cross_sheet] = [
        n
        for n in ast.walk(select_source)
        if isinstance(n, ast.If) and same_expr(n.test, 'source["id"] != grid.sheet["id"]')
    ]
    assert pivot_assignment in cross_sheet.body and not cross_sheet.orelse
    [source_validation] = [
        n
        for n in ast.walk(select_source)
        if isinstance(n, ast.Call)
        and same_expr(
            n,
            "checked_input(self.node(self.source_field), lambda: self.populate_columns(grid, candidate))",
        )
    ]
    confirmation = ast.parse("self.source, self.confirmed_source = candidate, self.source_inputs()").body[0]
    [source_confirmation] = [
        n for n in ast.walk(select_source) if isinstance(n, ast.Assign) and ast.dump(n) == ast.dump(confirmation)
    ]
    assert cross_sheet.lineno < pivot_assignment.lineno < source_validation.lineno < source_confirmation.lineno
    assert measure.PIVOT_SOURCE_SHEET == 'candidate["source_sheet"] = source["id"]'
    assert f"const pivotSourceSheet='{measure.PIVOT_SOURCE_SHEET}';" in script
    assert script.count("pivotSourceSheet,") == 1
    # Actual committed sources and an independently constructed positional unit receipt.
    # This verifies the checker and its false-positive boundary, not browser execution itself.
    targeted = {
        "formula-1280-edited": ("数式の確定", "native_grid_ui.py", formula_write.lineno, formula_read.lineno),
        "formula-320-edited": ("数式の確定", "native_grid_ui.py", formula_write.lineno, formula_read.lineno),
        "functions-1280-edited": ("関数の確定", "native_grid_ui.py", formula_write.lineno, formula_read.lineno),
        "functions-320-edited": ("関数の確定", "native_grid_ui.py", formula_write.lineno, formula_read.lineno),
        "review-1280-submitted": ("数式の確定", "native_grid_ui.py", formula_write.lineno, formula_read.lineno),
        "review-320-submitted": ("数式の確定", "native_grid_ui.py", formula_write.lineno, formula_read.lineno),
        "travel-parent-formula-copy": ("式を確定", "native_grid_ui.py", formula_write.lineno, formula_read.lineno),
        "travel-independent-formula-copy": (
            "式を確定",
            "native_grid_ui.py",
            formula_write.lineno,
            formula_read.lineno,
        ),
        "export-1280-preview": ("同意のない出力を拒否", "native_export_ui.py", ack_error.lineno, ack_guard.lineno),
        "export-320-preview": ("同意のない出力を拒否", "native_export_ui.py", ack_error.lineno, ack_guard.lineno),
        "sheets-1280-pivot": (
            "別シートを集計元に設定",
            "native_pivot_ui.py",
            pivot_assignment.lineno,
            cross_sheet.lineno,
        ),
        "sheets-320-pivot": (
            "別シートを集計元に設定",
            "native_pivot_ui.py",
            pivot_assignment.lineno,
            cross_sheet.lineno,
        ),
    }
    exact_sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    changed_labels = {phase: label for phase, (label, _, _, _) in targeted.items()}
    assert {
        phase: label
        for phases in measure.PHASES.values()
        for phase in phases
        for label, (_, expression) in measure.expected_anchors(phase).items()
        if expression in {measure.FORMULA_COMMIT, measure.EXPORT_ACK_REJECTION, measure.PIVOT_SOURCE_SHEET}
    } == changed_labels
    for phase, (label, name, real, nearby) in targeted.items():
        receipt = {"sha": exact_sha, "source_inventory": {}, "flow_trace": {}, "files": {}}
        for name_label, (source_name, fragment) in measure.expected_anchors(phase).items():
            path = sources[source_name]
            [position] = [index for index, line in enumerate(path.read_text().splitlines(), 1) if fragment in line]
            receipt["source_inventory"][source_name] = {"source": path.as_posix()}
            receipt["flow_trace"][name_label] = {"source": path.as_posix(), "line": position}
            receipt["files"].setdefault(source_name, {"executed_lines": []})["executed_lines"].append(position)
        assert receipt["flow_trace"][label]["line"] == real
        measure.check_anchors(phase, receipt, Path("."))
        wrong = deepcopy(receipt)
        wrong["flow_trace"][label]["line"] = nearby
        wrong["files"][name]["executed_lines"].append(nearby)
        with expected_error(ValueError, match="操作位置が未実行"):
            measure.check_anchors(phase, wrong, Path("."))
        absent = deepcopy(receipt)
        absent["files"][name]["executed_lines"] = [
            nearby if line == real else line for line in absent["files"][name]["executed_lines"]
        ]
        with expected_error(ValueError, match="操作位置が未実行"):
            measure.check_anchors(phase, absent, Path("."))

    # 同scopeで再集計を省略しても、実ピボット行列を返す位置を必須とする。
    assert f"const pivotChartRows='{measure.PIVOT_CHART_ROWS}';" in script
    assert script.count("pivotChartRows,") == 1
    for width in (1280, 320):
        assert measure.expected_anchors(f"sheets-{width}-chart")["異なるシートのピボットを描画"] == (
            "spreadsheet_chart.py",
            measure.PIVOT_CHART_ROWS,
        )
    subprocess.run(
        [
            sys.executable,
            "-c",
            "from tests.architecture.test_frontend_coverage_report import actual_cross_sheet_chart_trace; "
            "actual_cross_sheet_chart_trace()",
        ],
        check=True,
    )

    # 店舗や本番ではなく、計測照合器を検証するための既知の位置を持つ合成Git正本。
    by_file = {}
    for phase in {phase for phases in measure.PHASES.values() for phase in phases}:
        for _, (name, expression) in measure.expected_anchors(phase).items():
            by_file.setdefault(name, set()).add(expression)
    by_file.setdefault("native_formula.py", set()).add("return cache")
    by_file.setdefault("spreadsheet_formula.py", set()).add("return 1")
    by_file.setdefault("spreadsheet_data_table.py", set()).add("return 1")
    by_file.setdefault("spreadsheet_limits.py", set()).add("return 1")
    # 分母には全操作で計測されないファイルも含める。
    by_file["native_unvisited.py"] = {"return 0"}
    by_file["unvisited.py"] = {"return 0"}
    paths = {
        name: (next((path for path in SHARED_MODELS if path.name == name), SOURCE / name)) for name in by_file
    }
    positions = {}
    for name, path in paths.items():
        file = tmp_path / path
        file.parent.mkdir(parents=True, exist_ok=True)
        lines = ["# synthetic positions", *sorted(by_file[name]), "# additional statement"]
        file.write_text("\n".join(lines) + "\n")
        positions[name] = {expression: index for index, expression in enumerate(lines, 1)}
    fixture_asset = tmp_path / perf.FIXTURE
    fixture_asset.parent.mkdir(parents=True, exist_ok=True)
    fixture_asset.write_bytes(perf.FIXTURE.read_bytes())
    (tmp_path / perf.CONTRACT).write_bytes(perf.CONTRACT.read_bytes())
    (tmp_path / travel.FIXTURE).write_bytes(travel.FIXTURE.read_bytes())
    (tmp_path / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline=90\nbranch=85\n")
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "add", "."], check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(tmp_path),
            "-c",
            "user.name=fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "commit",
            "-qm",
            "source",
        ],
        check=True,
    )
    sha = subprocess.check_output(["git", "-C", str(tmp_path), "rev-parse", "HEAD"], text=True).strip()
    source = {"sha": sha, "run": "fixture", "event": "push", "repository": "fixture/repo", "pr": ""}
    files = {name: hashlib.sha256((tmp_path / path).read_bytes()).hexdigest() for name, path in paths.items()}
    lock = {
        "packages": {
            name: {"file_name": name + ".whl", "sha256": "a" * 64} for name in browser_coverage.WHEEL_NAMES
        }
    }
    lock_bytes = json.dumps(lock).encode()
    files[browser_coverage.LOCK.as_posix()] = hashlib.sha256(lock_bytes).hexdigest()
    from packages.tools.ci.native_distribution import DERIVED, product_files

    files.update({name: hashlib.sha256(name.encode()).hexdigest() for name in DERIVED})
    digest = native.fingerprint(files)

    def measured(*, on):
        rows = {}
        for name, mapping in positions.items():
            statements = set(mapping.values())
            last = max(statements)
            branches = {(2, last), (2, -1)}
            selected = statements - {last} if on else {last}
            covered = {(2, last)} if on else {(2, -1)}
            if name in {"unvisited.py", "native_unvisited.py"}:
                selected = covered = set()
            rows[name] = file_row(statements, selected, branches, covered)
        return {
            "trace_schema": 2,
            "sha": sha,
            "distribution": digest,
            "browser": "141.0.7390.37",
            "standard_build_unchanged": True,
            "external_browser_requests": 0,
            "runtime": "3.12.7",
            "platform": "emscripten",
            "coverage_version": "7.4.4",
            "trace_core": "pytrace",
            "excluded": {},
            "source_inventory": {
                name: {"source": path.as_posix(), "sha256": files[name]} for name, path in paths.items()
            },
            "measured": sorted(set(rows) - {"unvisited.py", "native_unvisited.py"}),
            "files": rows,
            "totals": {
                key: sum(row[key] for row in rows.values())
                for key in ("covered_lines", "num_statements", "covered_branches", "num_branches")
            },
            "production_gate": "not evaluated",
        }

    perf_contract = perf.contract(tmp_path)

    def perf_record(width, elapsed):
        return {
            "case": f"perf-{width}",
            "width": width,
            "height": 1000 if width == 1280 else 1024,
            "input": [elapsed] * perf_contract["samples"],
            "derived": [elapsed] * perf_contract["samples"],
            "inputP95": elapsed,
            "derivedP95": elapsed,
            "candidateOriginalAdmissible": True,
            "timeoutRecovery": {
                "before": {"status": 504, "generation": None},
                "after": {"status": 504, "generation": 1},
                "retryAttempts": 7,
                "retryStatus": 200,
                "finalGeneration": 1,
            },
            "thresholdMetWithinLegalFixture": elapsed <= perf_contract["inputTarget"]
            and elapsed <= perf_contract["derivedTarget"],
            "browser": "141.0.7390.37",
            "cpu": "synthetic validation fixture",
            "parallelism": 1,
            **perf_contract["legal_fixture"],
        }

    baseline = {
        "source": source,
        "distribution": digest,
        "browser": "Chromium 141.0.7390.37",
        "externalRequests": 0,
        "pageErrors": 0,
        "capability": "native-spreadsheet-187-206",
        "guideGapCases": native.GUIDE_GAP_CASES,
        "gridCases": native.GRID_CASES,
        "cases": native.CASES,
        "http": {"personalSaved": 200, "personalConflict": 409, "publicationConflict": 409},
        "gridObservations": {"fixture": "real acceptance report validated elsewhere", "pasteBounds": "5000/100KB"},
        "borderCases": native.BORDER_CASES,
        "mergeCases": native.MERGE_CASES,
        "formatCases": native.FORMAT_CASES,
        "batchCases": native.BATCH_CASES,
        "borderObservations": native.BORDER_OBSERVATIONS,
        "mergeObservations": native.MERGE_OBSERVATIONS,
        "formatObservations": native.FORMAT_OBSERVATIONS,
        "batchObservations": native.BATCH_OBSERVATIONS,
        "formulaCases": native.FORMULA_CASES,
        "formulaObservations": native.FORMULA_OBSERVATIONS,
        "functionCases": native.FUNCTION_CASES,
        "functionObservations": native.FUNCTION_OBSERVATIONS,
        "dataCases": native.DATA_CASES,
        "dataObservations": native.DATA_OBSERVATIONS,
        "pivotCases": native.PIVOT_CASES,
        "pivotObservations": native.PIVOT_OBSERVATIONS,
        "chartCases": native.CHART_CASES,
        "chartObservations": native.CHART_OBSERVATIONS,
        "chartPresentation": chart_presentation_fixture(),
        "reviewCases": native.REVIEW_CASES,
        "reviewObservations": native.REVIEW_OBSERVATIONS,
        "reviewBrowser": "Chromium 141.0.7390.37",
        "perfContract": perf_contract,
        "perfCases": [f"perf-{width}" for width in perf.WIDTHS],
        "perfMeasurements": [perf_record(width, 1) for width in perf.WIDTHS],
        "perfObservations": native.PERF_OBSERVATIONS,
        "perfBrowser": "Chromium 141.0.7390.37",
        "journeyCases": travel.CASES,
        "journeyObservations": native.TRAVEL_OBSERVATIONS,
        "journeyBrowser": "Chromium 141.0.7390.37",
        "journeyMeasurements": travel_fixture_receipt(),
        "exportCases": native.EXPORT_CASES,
        "exportObservations": native.EXPORT_OBSERVATIONS,
        "exportBrowser": "Chromium 141.0.7390.37",
        "importCases": native.IMPORT_CASES,
        "importObservations": native.IMPORT_OBSERVATIONS,
        "importBrowser": "Chromium 141.0.7390.37",
        "sheetCases": native.SHEETS_CASES,
        "sheetObservations": native.SHEETS_OBSERVATIONS,
        "sheetBrowser": "Chromium 141.0.7390.37",
        "rulesCases": native.RULES_CASES,
        "rulesObservations": native.RULES_OBSERVATIONS,
        "rulesBrowser": "Chromium 141.0.7390.37",
        "evidenceCases": native.EVIDENCE_CASES,
        "evidenceObservations": native.EVIDENCE_OBSERVATIONS,
        "evidenceBrowser": "Chromium 141.0.7390.37",
    }
    stages = {}
    for stage, phases in measure.PHASES.items():
        entries = {}
        for phase in phases:
            anchors = measure.expected_anchors(phase)
            entries[phase] = measured(on=True) | {
                "workflow": "native-spreadsheet",
                "scope": "native-on / " + phase,
                "feature_flag": "on-for-fixture",
                "feature_flag_observed": True,
                "flow_trace": {
                    label: {"source": paths[name].as_posix(), "line": positions[name][fragment]}
                    for label, (name, fragment) in anchors.items()
                },
            }
        observed = measure.expected_observations(stage, baseline)
        if stage.startswith("perf-"):
            operation = stage.rsplit("-", 1)[1]
            trace = perf_record(int(stage.split("-")[1]), 2000)
            trace.pop("thresholdMetWithinLegalFixture")
            if operation != "recovery":
                trace.pop("timeoutRecovery")
            for kind in ("input", "derived"):
                if kind != operation:
                    trace.pop(kind)
                    trace.pop(kind + "P95")
            trace["operation"] = operation
            observed |= {
                "perfTimingScope": measure.PERF_TRACE_SCOPE,
                "perfTraceOperation": operation,
                "perfTraceMeasurements": [trace],
            }
        if stage.startswith("travel-"):
            case, segment = stage.rsplit("-", 1)
            raw = deepcopy(next(row for row in baseline["journeyMeasurements"] if row["case"] == case))
            # Both segments have independent IDs while running all the same business assertions.
            prefix = str(list(measure.TRAVEL_STAGES).index(stage) + 1)
            changes = {
                raw["oldVersion"]: prefix + "a" * 31,
                raw["newVersion"]: prefix + "b" * 31,
                raw["document"]: prefix + "c" * 31,
                raw["immediate"]["revision"]: prefix + "d" * 31,
            }

            def replace_ids(value):
                if isinstance(value, str):
                    return changes.get(value, value)
                if isinstance(value, list):
                    return [replace_ids(item) for item in value]
                if isinstance(value, dict):
                    return {name: replace_ids(item) for name, item in value.items()}
                return value

            observed["journeyMeasurements"] = [replace_ids(raw)]
            observed["journeyTraceSegment"] = segment
        stages[stage] = {"stage": stage, "observations": observed, "receipts": entries}
    # 生成元単独の封印でも旧世代を拒む。両者を同じ誤った値にしても比較を通さない。
    base_row = {"base": stages["base"]}
    assert len(measure.stage_receipts(base_row, source, files, tmp_path, None, {"base"})) == len(
        measure.PHASES["base"]
    )
    managed_phase = "guide-managed-delete-readback"
    guide_script = native.GUIDE_GAP_SCRIPT.read_text()
    assert f'coverage.checkpoint("{managed_phase}",reader)' in guide_script
    assert f'phase==="{managed_phase}"' in script
    assert measure.expected_anchors(managed_phase) == {
        "公開表の描画": ("native_table_ui.py", measure.PUBLIC_CELL_DRAW),
    }
    missing = deepcopy(base_row)
    del missing["base"]["receipts"][managed_phase]
    with expected_error(ValueError, match="工程・通常版との実操作比較が不一致"):
        measure.stage_receipts(missing, source, files, tmp_path, None, {"base"})
    extra = deepcopy(base_row)
    extra["base"]["receipts"]["unregistered"] = extra["base"]["receipts"][managed_phase]
    with expected_error(ValueError, match="工程・通常版との実操作比較が不一致"):
        measure.stage_receipts(extra, source, files, tmp_path, None, {"base"})
    unobserved = deepcopy(base_row)
    unobserved["base"]["receipts"][managed_phase]["flow_trace"] = {}
    with expected_error(ValueError, match="操作位置が不足"):
        measure.stage_receipts(unobserved, source, files, tmp_path, None, {"base"})
    stale = deepcopy(base_row)
    stale["base"]["observations"]["capability"] = "native-spreadsheet-187-204"
    with expected_error(ValueError, match="能力世代"):
        measure.stage_receipts(stale, source, files, tmp_path, None, {"base"})
    with expected_error(ValueError, match="能力世代"):
        measure.stage_receipts(
            stale, source, files, tmp_path, baseline | {"capability": "native-spreadsheet-187-204"}, {"base"}
        )
    normal_receipts = {}
    for mode, phases in browser_coverage.WORKFLOWS.items():
        row = measured(on=False) | {"workflow": mode, "scope": mode}
        if mode == "usage" or mode in browser_coverage.EXTENDED_PHASES:
            row["baseline_matched"] = True
        if mode == "usage":
            row["observations"] = membership_move_fixture()
        if mode == "input-validation":
            row["observations"] = input_validation_fixture()
        normal_receipts[mode] = row if mode == "reader" else row | {"phases": dict.fromkeys(phases, row)}
    normal_report = browser_coverage.summarize(normal_receipts, sha, files, tmp_path)
    normal = {"receipts": normal_receipts, "report": normal_report, "timing": timing_fixture(normal_report)}
    with patch.object(perf, "contract", wraps=perf.contract) as read_contract:
        report = measure.summarize(stages, source, files, tmp_path, baseline, normal)
        read_contract.assert_called_once_with(tmp_path)
    traces = {name: row for name, row in stages.items() if name.startswith("perf-")}
    assert len(traces) == 6
    incomplete = deepcopy(baseline)
    incomplete["perfMeasurements"][1]["derived"].pop()
    with expected_error(ValueError, match="実時間"):
        measure.stage_receipts(traces, source, files, tmp_path, incomplete, set(traces))
    contract_file = tmp_path / perf.CONTRACT
    contract_file.write_text(json.dumps(json.loads(contract_file.read_text()) | {"samples": 0}))
    with expected_error(ValueError, match="ブラウザー契約"):
        measure.stage_receipts(traces, source, files, tmp_path, None, set(traces))
    contract_file.write_bytes(perf.CONTRACT.read_bytes())
    bundle = {"source": source, "stages": stages, "report": report}
    assert measure.check_report(bundle, source, files, tmp_path, baseline, normal) == report
    assert len(report["native"]["stages"]) == 196
    assert (
        stages["sheets-1280"]["observations"]["sheetCases"] + stages["sheets-320"]["observations"]["sheetCases"]
        == native.SHEETS_CASES
    )
    assert (
        stages["rules-1280"]["observations"]["rulesCases"] + stages["rules-320"]["observations"]["rulesCases"]
        == native.RULES_CASES
    )
    assert (
        stages["evidence-1280"]["observations"]["evidenceCases"]
        + stages["evidence-320"]["observations"]["evidenceCases"]
        == native.EVIDENCE_CASES
    )
    assert (
        stages["review-1280"]["observations"]["reviewCases"] + stages["review-320"]["observations"]["reviewCases"]
        == native.REVIEW_CASES
    )
    assert (
        stages["base"]["observations"]["gridCases"] + stages["bounds"]["observations"]["gridCases"]
        == native.GRID_CASES
    )
    assert (
        stages["base"]["observations"]["gridObservations"] | stages["bounds"]["observations"]["gridObservations"]
        == baseline["gridObservations"]
    )
    assert (
        report["native"]["totals"]["line"]["total"]
        == report["normal"]["totals"]["line"]["total"]
        == report["union"]["totals"]["line"]["total"]
    )
    assert "unvisited.py" not in report["native_sources"]["files"]
    assert report["native_sources"]["files"]["native_unvisited.py"]["counts"]["branch"] == {
        "covered": 0,
        "total": 2,
    }
    assert report["native_sources"]["files"]["native_unvisited.py"]["missing_branches"] == [[2, -1], [2, 3]]
    assert report["native"]["files"]["unvisited.py"]["branch"] == {"covered": 0, "total": 2}
    assert report["union"]["totals"]["branch"]["covered"] > report["native"]["totals"]["branch"]["covered"]
    assert report["union"]["files"]["unvisited.py"]["line"]["covered"] == 0
    assert report["verdict"]["normal"]["branch"]["status"] == "未達"
    assert (
        measure.verdict({"totals": {"line": {"covered": 90, "total": 100}}}, {"line": 90})["line"]["status"]
        == "合格"
    )
    assert (
        measure.verdict({"totals": {"branch": {"covered": 84, "total": 100}}}, {"branch": 85})["branch"]["status"]
        == "未達"
    )

    for change, message in (
        (lambda value: value["stages"].pop("functions"), "工程または通常版"),
        (lambda value: value["stages"].pop("pivot"), "工程または通常版"),
        (lambda value: value["stages"].pop("chart"), "工程または通常版"),
        (lambda value: value["stages"]["review-320"]["observations"]["reviewCases"].clear(), "工程・通常版"),
        (lambda value: value["stages"]["sheets-320"]["observations"]["sheetCases"].clear(), "工程・通常版"),
        (lambda value: value["stages"]["import-320"]["observations"]["importCases"].clear(), "工程・通常版"),
        (lambda value: value["stages"]["export-320"]["observations"]["exportCases"].clear(), "工程・通常版"),
        (
            lambda value: value["stages"]["perf-768-input"]["observations"].update(perfTimingScope="normal"),
            "計測器付き時間",
        ),
        (
            lambda value: value["stages"]["perf-768-input"]["observations"]["perfTraceMeasurements"][0][
                "input"
            ].pop(),
            "実時間",
        ),
        (
            lambda value: value["stages"]["perf-1280-input"]["observations"]["perfTraceMeasurements"][0].update(
                inputP95=1
            ),
            "p95",
        ),
        (
            lambda value: value["stages"]["perf-1280-input"]["observations"]["perfTraceMeasurements"][0].update(
                thresholdMetWithinLegalFixture=True
            ),
            "幅・fixture",
        ),
        (
            lambda value: value["stages"]["perf-1280-recovery"]["observations"]["perfTraceMeasurements"][0].update(
                input=[1] * 30
            ),
            "幅・fixture",
        ),
        (
            lambda value: value["stages"]["perf-768-derived"]["observations"]["perfTraceMeasurements"][0][
                "derived"
            ].pop(),
            "実時間",
        ),
        (lambda value: value["stages"].pop("perf-1280-derived"), "工程"),
        (
            lambda value: value["stages"]["travel-parent-before"]["observations"]["journeyMeasurements"][0][
                "citation"
            ].update(revision="a" * 32),
            "引用の版",
        ),
        (
            lambda value: value["stages"]["travel-independent-after"]["observations"][
                "journeyMeasurements"
            ].clear(),
            "シナリオ",
        ),
        (
            lambda value: value["stages"]["travel-independent-after"]["receipts"].pop(
                "travel-independent-touch-ime"
            ),
            "工程・通常版",
        ),
        (lambda value: value["stages"].pop("travel-parent-after"), "工程"),
        (
            lambda value: value["stages"]["travel-parent-before"]["observations"].update(
                journeyTraceSegment="after"
            ),
            "旅費業務計測",
        ),
        (
            lambda value: value["stages"]["travel-parent-after"]["observations"].update(
                journeyMeasurements=value["stages"]["travel-parent-before"]["observations"]["journeyMeasurements"]
            ),
            "独立計測",
        ),
        (lambda value: value["stages"]["chart"]["observations"]["chartPresentation"].pop(), "グラフ表示"),
        (
            lambda value: value["stages"]["chart"]["observations"]["chartPresentation"][0].update(
                textContrast=4.49
            ),
            "グラフ表示",
        ),
        (
            lambda value: value["stages"]["chart"]["observations"]["chartPresentation"][1].update(mode="light"),
            "グラフ表示",
        ),
        (
            lambda value: value["stages"]["chart"]["observations"]["chartPresentation"][0].update(fullLabel=False),
            "グラフ表示",
        ),
        (lambda value: value["stages"].pop("perf-768-recovery"), "工程"),
        (lambda value: value["stages"]["rules-320"]["observations"]["rulesCases"].clear(), "工程・通常版"),
        (lambda value: value["stages"]["evidence-320"]["observations"]["evidenceCases"].clear(), "工程・通常版"),
        (lambda value: value["stages"]["bounds"]["observations"]["gridObservations"].clear(), "工程・通常版"),
        (lambda value: value["stages"]["base"]["receipts"].pop("base-editor"), "工程・通常版"),
        (lambda value: value["stages"]["base"]["observations"].update(pageErrors=1), "工程・通常版"),
        (lambda value: value["stages"]["base"]["receipts"]["base-reader"].update(feature_flag="off"), "有効状態"),
        (lambda value: value["stages"]["base"]["receipts"]["base-reader"].update(sha="a" * 40), "有効状態"),
        (lambda value: value["stages"]["base"]["receipts"]["base-reader"]["flow_trace"].clear(), "操作位置が不足"),
        (
            lambda value: value["stages"]["base"]["receipts"]["base-reader"]["flow_trace"]["公開表の描画"].update(
                line=1
            ),
            "操作位置が未実行",
        ),
        (lambda value: value["stages"]["base"]["receipts"]["base-reader"]["files"].pop("unvisited.py"), "欠落"),
        (lambda value: value["stages"]["base"]["receipts"]["base-reader"].update(runtime="3.13.2"), "計測環境"),
        (lambda value: value["report"]["native"]["totals"]["branch"].update(covered=999), "集計"),
        (lambda value: value["source"].update(run="other"), "実行元"),
    ):
        broken = deepcopy(bundle)
        change(broken)
        with expected_error(ValueError, match=message):
            measure.check_report(broken, source, files, tmp_path, baseline, normal)

    # 別jobの成果物を実際に再読込して、配布jobの生成元・試行と入力バイトの照合を検査する。
    distribution_root = tmp_path / "distribution"
    inputs = {
        "build/frontend.json": json.dumps({"sha": sha, "files": files}).encode(),
        native.REPORT.as_posix(): json.dumps(baseline).encode(),
        browser_coverage.REPORT.as_posix(): json.dumps(normal).encode(),
        ("build/verified-site/" + browser_coverage.LOCK.as_posix()): lock_bytes,
    }
    for name, data in inputs.items():
        path = distribution_root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    manifest = {
        "source": source,
        "files": {name: hashlib.sha256(data).hexdigest() for name, data in inputs.items()},
    }
    (distribution_root / "distribution.json").write_text(json.dumps(manifest))
    producer = {"artifact": "21", "attempt": "2", "digest": "sha256:" + "c" * 64}
    timing = {
        "stages": {stage: 10 for stage in measure.PHASES},
        "wall_ms": len(measure.PHASES) * 10 + 10,
        "wheels": {
            name: {"file": row["file_name"], "sha256": row["sha256"], "cache_hit": True}
            for name, row in lock["packages"].items()
        },
    }
    sealed = measure.sealed(stages, timing, source, tmp_path, distribution_root, producer, 3)
    assert sealed["attempt"] == 3 and sealed["distribution_producer"]["artifact"] == "21"
    assert measure.check_sealed(sealed, source, tmp_path, distribution_root, producer, 3) == report
    assert any("有効・表計算専用" in line for line in measure.markdown(report))
    for modified in (
        producer | {"artifact": "22"},
        producer | {"digest": "sha256:" + "d" * 64},
        producer | {"attempt": "3"},
    ):
        with expected_error(ValueError, match="生成元・元データ"):
            measure.check_sealed(sealed, source, tmp_path, distribution_root, modified, 3)
    with expected_error(ValueError, match="試行"):
        measure.check_sealed(sealed, source, tmp_path, distribution_root, producer, 2)
    with expected_error(ValueError, match="生成元・試行"):
        measure.sealed(stages, timing, source, tmp_path, distribution_root, producer | {"attempt": "4"}, 3)
    broken = deepcopy(sealed)
    broken["inputs_sha256"]["normal"] = "b" * 64
    with expected_error(ValueError, match="元データ"):
        measure.check_sealed(broken, source, tmp_path, distribution_root, producer, 3)
    broken = deepcopy(sealed)
    broken["timing"]["stages"].pop("data")
    with expected_error(ValueError, match="実行時間"):
        measure.check_sealed(broken, source, tmp_path, distribution_root, producer, 3)
    broken = deepcopy(sealed)
    broken["timing"]["wheels"]["coverage"]["sha256"] = "b" * 64
    with expected_error(ValueError, match="固定依存"):
        measure.check_sealed(broken, source, tmp_path, distribution_root, producer, 3)
    path = distribution_root / browser_coverage.REPORT
    path.write_bytes(path.read_bytes() + b"\n")
    with expected_error(ValueError, match="入力が改変"):
        measure.check_sealed(sealed, source, tmp_path, distribution_root, producer, 3)

    # 通常ONが存在しないcoreでも生計測を先行できる。統合時のみ通常ONとの全操作照合を要求。
    from shutil import copytree

    core_root = tmp_path / "core"
    copytree(distribution_root, core_root)
    (core_root / browser_coverage.REPORT).write_bytes(inputs[browser_coverage.REPORT.as_posix()])
    (core_root / native.REPORT).unlink()
    core_manifest = deepcopy(manifest)
    core_manifest["attempt"] = 3
    del core_manifest["files"][native.REPORT.as_posix()]
    core_bytes = json.dumps(core_manifest).encode()
    (core_root / "distribution-core.json").write_bytes(core_bytes)
    raw = measure.raw_sealed(stages, timing, source, tmp_path, core_root, producer, 3)
    assert raw["baseline_matched"] is False and "native" not in raw["inputs_sha256"]
    assert raw["measurements"]["report"] == report
    combined_root = tmp_path / "combined"
    copytree(core_root, combined_root)
    (combined_root / "distribution-core.json").write_bytes(core_bytes)
    independent_baseline = baseline | {"distribution": native.fingerprint(product_files(files))}
    independent_bytes = json.dumps(independent_baseline).encode()
    (combined_root / native.REPORT).write_bytes(independent_bytes)
    combined_manifest = deepcopy(manifest)
    combined_manifest["files"][native.REPORT.as_posix()] = hashlib.sha256(independent_bytes).hexdigest()
    combined_manifest["files"]["distribution-core.json"] = hashlib.sha256(core_bytes).hexdigest()
    (combined_root / "distribution.json").write_text(json.dumps(combined_manifest))
    final = measure.finalize_raw(raw, source, tmp_path, combined_root, combined_root, producer, 3)
    assert final["baseline_matched"] is True and final["measurements"]["report"] == report
    assert final["baseline_inputs_sha256"]["core"] == raw["inputs_sha256"]["distribution"]
    # 3つの独立runnerの原本は同一SHA・同一配布・現在試行に限って全33stage/196局面へ統合する。
    assert len(measure.partition()) == 33
    assert sum(len(phases) for phases in measure.PHASES.values()) == 196
    assert not (measure.partition("a") & measure.partition("b"))
    assert not (measure.partition("a") & measure.partition("c"))
    assert not (measure.partition("b") & measure.partition("c"))
    assert measure.partition("a") | measure.partition("b") | measure.partition("c") == measure.partition()
    with expected_error(ValueError, match="分割工程"):
        measure.partition("unknown")

    with patch.dict(measure.PARTS, {"a": measure.PARTS["a"] | {"border"}}):
        with expected_error(ValueError, match="欠落・重複"):
            measure.partition()
    with patch.dict(measure.PHASES, {"bounds": measure.PHASES["bounds"] | {"base-editor"}}):
        with expected_error(ValueError, match="欠落・重複"):
            measure.partition()
    from packages.tools.ci.core_capture import CAPTURE, PROOF, encoded

    core_producer = producer | {"attempt": "3"}
    capture_producer = {"artifact": "29", "digest": "d" * 64, "attempt": "3"}
    capture = deepcopy(core_manifest)
    del capture["files"][browser_coverage.REPORT.as_posix()]
    captured = tmp_path / "capture"
    copytree(core_root, captured)
    (captured / CAPTURE).write_bytes(encoded(capture))
    (captured / browser_coverage.REPORT).unlink()
    (captured / "distribution-core.json").unlink()
    for folder in (core_root, combined_root):
        (folder / PROOF).write_bytes(encoded({"capture": capture, "producer": capture_producer}))
    before = measure.part_inputs(captured, source, capture_producer, 3)
    assert before == measure.part_inputs(core_root, source, core_producer, 3)
    assert before[2]["capture"] == hashlib.sha256((captured / CAPTURE).read_bytes()).hexdigest()
    (captured / CAPTURE).write_bytes(encoded(capture) + b" ")
    with expected_error(ValueError, match="正規形"):
        measure.part_inputs(captured, source, capture_producer, 3)
    (captured / CAPTURE).write_bytes(encoded(capture))
    with expected_error(ValueError, match="配布入力"):
        measure.part_inputs(captured, source | {"run": "other"}, capture_producer, 3)
    with expected_error(ValueError, match="生成元が重複"):
        measure.part_inputs(core_root, source, capture_producer, 3)

    origins = {
        "a": {"artifact": "31", "digest": "sha256:" + "e" * 64, "attempt": "3"},
        "b": {"artifact": "32", "digest": "sha256:" + "f" * 64, "attempt": "3"},
        "c": {"artifact": "33", "digest": "sha256:" + "a" * 64, "attempt": "3"},
    }
    parts = {
        key: measure.raw_part(
            key,
            {name: stages[name] for name in measure.partition(key)},
            timing
            | {
                "stages": {name: 10 for name in measure.partition(key)},
                "wall_ms": len(measure.partition(key)) * 10 + 10,
            },
            source,
            tmp_path,
            core_root,
            core_producer,
            3,
        )
        for key in ("a", "b", "c")
    }
    for key, record in parts.items():
        path = tmp_path / (key + ".json")
        path.write_bytes(measure.canonical_record(record))
        assert measure.read_canonical_record(path) == record
        assert record["baseline_matched"] is False and record["source"] == source
        assert set(record["stages"]) == measure.partition(key)
        assert record["locations"]["totals"]["line"]["total"] == report["native"]["totals"]["line"]["total"]
    bad_path = tmp_path / "not-canonical.json"
    bad_path.write_bytes(measure.canonical_record(parts["a"]) + b" ")
    with expected_error(ValueError, match="元データ"):
        measure.read_canonical_record(bad_path)
    merged = measure.merge_parts(parts, origins, source, tmp_path, core_root, core_producer, 3)
    assert merged["baseline_matched"] is False
    assert merged["measurements"]["report"] == report
    assert merged["timing"]["wall_ms"] == sum(part["timing"]["wall_ms"] for part in parts.values())
    assert merged["timing_scope"] == "sum of runner work; not parallel elapsed wall time"
    for key in parts:
        assert merged["parts"][key]["sha256"] == hashlib.sha256(measure.canonical_record(parts[key])).hexdigest()
    proven = measure.finalize_parts(
        merged, origins, source, tmp_path, combined_root, combined_root, core_producer, 3
    )
    assert proven["baseline_matched"] is True and proven["measurements"]["report"] == report
    assert proven["parts"] == merged["parts"]
    # 実CLIの収集/結合/最終報告を通す。ブラウザー計測だけ既知の合成観測へ差し替え、
    # 引数・厳密なGit版・現在試行・元artifact照合と実ファイル生成は製品入口のまま検査する。
    import os

    cli_env = {
        "VERIFIED_COMMIT": source["sha"],
        "GITHUB_RUN_ID": source["run"],
        "GITHUB_REPOSITORY": source["repository"],
        "GITHUB_EVENT_NAME": source["event"],
        "PR_NUMBER": source["pr"],
        "GITHUB_RUN_ATTEMPT": "3",
        "DISTRIBUTION_PRODUCER": json.dumps(core_producer),
        "PART_PRODUCERS": json.dumps(origins),
    }
    old_cwd = Path.cwd()
    cli_merged = tmp_path / "cli-merged.json"
    cli_final = tmp_path / "cli-final.json"
    cli_part = tmp_path / "cli-part-a.json"
    try:
        os.chdir(tmp_path)
        with patch.dict(os.environ, cli_env):
            collected_args = [
                "native_spreadsheet_coverage",
                str(tmp_path / "wheels"),
                "--distribution",
                str(captured),
                "--collect-part",
                "a",
                "--output",
                str(cli_part),
            ]
            with (
                patch.object(sys, "argv", collected_args),
                patch.dict(os.environ, DISTRIBUTION_PRODUCER=json.dumps(capture_producer)),
                patch.object(measure, "inventory", return_value=measure.core_inputs(core_root, source)[0]),
                patch.object(
                    measure, "collect", return_value=(parts["a"]["stages"], parts["a"]["timing"])
                ) as collector,
            ):
                measure.main()
                collector.assert_called_once_with(tmp_path / "wheels", "a")
            assert measure.read_canonical_record(cli_part) == parts["a"]
            merge_args = [
                "native_spreadsheet_coverage",
                "--distribution",
                str(core_root),
                "--output",
                str(cli_merged),
                "--merge-part-a",
                str(cli_part),
                "--merge-part-b",
                str(tmp_path / "b.json"),
                "--merge-part-c",
                str(tmp_path / "c.json"),
            ]
            with patch.object(sys, "argv", merge_args[:-2]):
                with expected_error(SystemExit):
                    measure.main()
            assert not cli_merged.exists()
            with patch.object(sys, "argv", merge_args):
                measure.main()
            assert measure.read_canonical_record(cli_merged) == merged
            final_args = [
                "native_spreadsheet_coverage",
                "--distribution",
                str(combined_root),
                "--baseline-distribution",
                str(combined_root),
                "--output",
                str(cli_merged),
                "--check-attempt",
                "3",
                "--final-output",
                str(cli_final),
            ]
            with patch.object(sys, "argv", final_args):
                del os.environ["PART_PRODUCERS"]
                with expected_error(ValueError, match="現在の生成元が不足"):
                    measure.main()
                os.environ["PART_PRODUCERS"] = json.dumps(origins)
                measure.main()
            assert measure.read_canonical_record(cli_final) == proven
    finally:
        os.chdir(old_cwd)
    for modified, message in (
        ({"a": origins["a"]}, "生成元が不足"),
        (origins | {"b": origins["a"]}, "生成元が重複"),
        (origins | {"b": origins["b"] | {"digest": origins["a"]["digest"]}}, "生成元が重複"),
        (origins | {"b": origins["b"] | {"attempt": "2"}}, "試行が不正"),
        (origins | {"a": origins["a"] | {"artifact": core_producer["artifact"]}}, "生成元が重複"),
    ):
        with expected_error(ValueError, match=message):
            measure.merge_parts(parts, modified, source, tmp_path, core_root, core_producer, 3)
    with expected_error(ValueError, match="工程原本が不足"):
        measure.merge_parts({"a": parts["a"]}, origins, source, tmp_path, core_root, core_producer, 3)
    with expected_error(ValueError, match="工程原本が不正"):
        measure.merge_parts(
            {"a": parts["b"], "b": parts["a"], "c": parts["c"]},
            origins,
            source,
            tmp_path,
            core_root,
            core_producer,
            3,
        )
    bad_part = deepcopy(parts["a"])
    bad_part["stages"].pop("base")
    with expected_error(ValueError, match="工程が不足"):
        measure.merge_parts(parts | {"a": bad_part}, origins, source, tmp_path, core_root, core_producer, 3)
    with expected_error(ValueError, match="試行が不正"):
        measure.merge_parts(parts, origins, source, tmp_path, core_root, core_producer | {"attempt": "2"}, 3)
    bad_part = deepcopy(parts["a"])
    bad_part["source"]["run"] = "other-run"
    bad_part["attempt"] = 2
    with expected_error(ValueError, match="原本・実行元"):
        measure.merge_parts(parts | {"a": bad_part}, origins, source, tmp_path, core_root, core_producer, 3)
    with expected_error(ValueError, match="配布元の試行"):
        measure.raw_part(
            "a",
            parts["a"]["stages"],
            parts["a"]["timing"],
            source,
            tmp_path,
            core_root,
            core_producer | {"attempt": "4"},
            4,
        )
    wrong = deepcopy(merged)
    wrong["parts"]["a"]["sha256"] = "0" * 64
    with expected_error(ValueError, match="生成元・元データ・合成結果"):
        measure.finalize_parts(wrong, origins, source, tmp_path, combined_root, combined_root, core_producer, 3)
    wrong = deepcopy(raw)
    wrong["baseline_matched"] = True
    with expected_error(ValueError, match="生成元・元データ・集計結果"):
        measure.finalize_raw(wrong, source, tmp_path, combined_root, combined_root, producer, 3)
    with expected_error(ValueError, match="試行"):
        measure.finalize_raw(raw, source, tmp_path, combined_root, combined_root, producer, 2)
    bad = deepcopy(independent_baseline)
    bad["gridCases"] = []
    bad_bytes = json.dumps(bad).encode()
    (combined_root / native.REPORT).write_bytes(bad_bytes)
    combined_manifest["files"][native.REPORT.as_posix()] = hashlib.sha256(bad_bytes).hexdigest()
    (combined_root / "distribution.json").write_text(json.dumps(combined_manifest))
    with expected_error(ValueError, match="通常版"):
        measure.finalize_raw(raw, source, tmp_path, combined_root, combined_root, producer, 3)

    # 新jobは正式reportsの必須入力。過去の3生成元台帳を置き換えない。
    from packages.tools.ci.artifact_source import report_sources

    keys = ("acceptance", "distribution", "scale", "architecture", "replay", "references", "native-coverage")
    outputs = {
        key: {"result": "success", "outputs": {"artifact": str(i), "attempt": "1", "digest": "a" * 64}}
        for i, key in enumerate(keys, 1)
    }
    selected = report_sources(outputs, 3, require_native=True)
    assert set(selected["jobs"]) == {"acceptance", "distribution", "scale"}
    assert selected["native_coverage"]["artifact"] == "7"
    with expected_error(ValueError, match="表計算計測の生成元が不足"):
        report_sources(
            {key: value for key, value in outputs.items() if key != "native-coverage"}, 3, require_native=True
        )
    with expected_error(ValueError, match="生成元の失敗"):
        report_sources(
            outputs | {"native-coverage": outputs["native-coverage"] | {"result": "failure"}},
            3,
            require_native=True,
        )
    invalid = deepcopy(outputs)
    invalid["native-coverage"]["outputs"]["artifact"] = outputs["distribution"]["outputs"]["artifact"]
    with expected_error(ValueError, match="生成元が重複"):
        report_sources(invalid, 3, require_native=True)

    import yaml

    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    staged = jobs["native-coverage"]
    parts = ("native-coverage-a", "native-coverage-b", "native-coverage-c")
    assert staged["needs"] == ["distribution-core", *parts] and staged["timeout-minutes"] == 10
    assert {"native-coverage", *parts} <= set(jobs["reports"]["needs"])
    assert set(jobs["G5"]["needs"]) == {"reports", "native-pyodide-unit", "native-coverage", *parts}
    for name in parts:
        part_job = jobs[name]
        assert part_job["needs"] == ["distribution-capture"] and part_job["timeout-minutes"] == 25
        assert any(
            step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-capture.outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in part_job["steps"]
        )
        assert any(
            step.get("with", {}).get("artifact-ids") == "${{ needs." + name + ".outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in staged["steps"]
        )
    assert any(
        step.get("with", {}).get("digest-mismatch") == "error"
        and step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-core.outputs.artifact }}"
        for step in staged["steps"]
    )
    assert any(
        step.get("with", {}).get("digest-mismatch") == "error"
        and step.get("with", {}).get("artifact-ids") == "${{ needs.native-coverage.outputs.artifact }}"
        for step in jobs["reports"]["steps"]
    )
    assert any(step.get("env", {}).get("NATIVE_PRODUCER_REQUIRED") == "1" for step in jobs["reports"]["steps"])
    pure = {"result": "success", "outputs": {"artifact": "8", "attempt": "3", "digest": "b" * 64}}
    full = outputs | {"native-pyodide-unit": pure}
    selected = report_sources(full, 3, require_native=True, require_native_pure=True)
    assert selected["native_pure_unit"] == pure["outputs"]
    with expected_error(ValueError, match="Wasm純処理の生成元が不足"):
        report_sources(outputs, 3, require_native=True, require_native_pure=True)
    for edits, message in (
        ({"attempt": "2"}, "過去試行"),
        ({"artifact": "7"}, "重複"),
        ({"digest": "bad"}, "ハッシュ"),
    ):
        with expected_error(ValueError, match=message):
            report_sources(
                full | {"native-pyodide-unit": pure | {"outputs": pure["outputs"] | edits}},
                3,
                require_native=True,
                require_native_pure=True,
            )
    with expected_error(ValueError, match="生成元の失敗"):
        report_sources(full | {"native-pyodide-unit": pure | {"result": "failure"}}, 3, require_native_pure=True)
    assert any(
        step.get("env", {}).get("NATIVE_PURE_PRODUCER_REQUIRED") == "1" for step in jobs["reports"]["steps"]
    )
    # 中間の3生成元は別artifact/現在試行を要求。旧台帳の3基本producerは維持。
    split = deepcopy(full)
    split["native-coverage"]["outputs"]["attempt"] = "3"
    for idx, name in enumerate(parts, 9):
        split[name] = {
            "result": "success",
            "outputs": {"artifact": str(idx), "digest": ("c", "d", "e")[idx - 9] * 64, "attempt": "3"},
        }
    selected = report_sources(split, 3, require_native=True, require_native_pure=True, require_native_parts=True)
    assert selected["native_coverage_parts"] == {name.rsplit("-", 1)[-1]: split[name]["outputs"] for name in parts}
    assert set(selected["jobs"]) == {"acceptance", "distribution", "scale"}
    for missing in (*parts, "native-coverage"):
        with expected_error(ValueError, match="生成元が不足"):
            report_sources(
                {key: value for key, value in split.items() if key != missing}, 3, require_native_parts=True
            )
    with expected_error(ValueError, match="生成元が不足"):
        report_sources(full, 3, require_native_parts=True)
    for name, edits, message in (
        (parts[0], {"attempt": "2"}, "過去試行"),
        (parts[1], {"artifact": "9"}, "重複"),
        (parts[1], {"digest": "bad"}, "ハッシュ"),
        (parts[1], {"digest": "c" * 64}, "ハッシュが重複"),
        (parts[1], {"digest": split["native-coverage"]["outputs"]["digest"]}, "ハッシュが重複"),
        ("native-coverage", {"attempt": "2"}, "結合の過去試行"),
    ):
        broken = deepcopy(split)
        broken[name]["outputs"].update(edits)
        with expected_error(ValueError, match=message):
            report_sources(broken, 3, require_native_parts=True)
    with expected_error(ValueError, match="生成元の失敗"):
        report_sources(split | {parts[0]: split[parts[0]] | {"result": "failure"}}, 3, require_native_parts=True)
    assert any(
        step.get("env", {}).get("NATIVE_PART_PRODUCERS_REQUIRED") == "1" for step in jobs["reports"]["steps"]
    )
    pure_job = jobs["native-pyodide-unit"]
    assert pure_job["needs"] == ["distribution-core"]
    assert pure_job["timeout-minutes"] == 10
    assert any("frontend_pyodide_unit.cjs" in step.get("run", "") for step in pure_job["steps"])
    assert any(
        step.get("with", {}).get("artifact-ids") == "${{ needs.native-pyodide-unit.outputs.artifact }}"
        and step.get("with", {}).get("digest-mismatch") == "error"
        for step in jobs["reports"]["steps"]
    )


def test_native_pyodide_unit_rejects_missing_or_mixed_measurement(tmp_path, expected_error):
    """独立Wasm純処理は全配布分母と実行fixtureを照合し、別環境・欠測・品質未達を拒む。"""
    import ast
    import os
    import sys
    from copy import deepcopy
    from unittest.mock import patch

    from packages.tools.build_frontend import SHARED_MODELS, SOURCE
    from packages.tools.ci import native_pyodide_unit as unit
    from packages.tools.ci import native_spreadsheet_browser as native
    from packages.tools.testing import frontend_pyodide_unit as runner

    with expected_error(ValueError, match="バックエンド依存"):
        runner.FixtureImports().visit(ast.parse("from packages.backend.src.spreadsheet import Workbook"))
    with expected_error(ValueError, match="未対応のpytest"):
        runner.FixtureImports().visit(ast.parse("pytest.skip('should fail')"))
    mixed = tmp_path / "mixed"
    mixed.mkdir()
    mixed_fixture = mixed / "test_native_rules.py"
    integration_imports = (
        "from packages.backend.src.spreadsheet import Workbook\n"
        "from tests.test_native_spreadsheets import approve, create, database, login, payload, submit, view\n"
        "from tests.test_native_spreadsheets import table_client as table_client\n"
    )
    pure_test = "def test_pure():\n    assert 1 + 2 == 3\n"
    skipped_rules = {name for name in runner.EXCLUDED if name.startswith("test_native_rules.")}
    excluded_tests = "".join(
        f"def {name.split('.')[1]}():\n    raise AssertionError('integration only')\n"
        for name in sorted(skipped_rules)
    )
    mixed_fixture.write_text(integration_imports + pure_test + excluded_tests)
    with patch.dict(sys.modules):
        module, excluded = runner.fixture_module("test_native_rules", expected_error, mixed)
        assert excluded == skipped_rules and len(excluded) == 2
        assert module.test_pure() is None
    mixed_fixture.write_text(
        integration_imports.replace("Workbook", "Workbook, unknown") + pure_test + excluded_tests
    )
    with expected_error(ValueError, match="入力規則・複数シート結合import"):
        runner.fixture_module("test_native_rules", expected_error, mixed)
    sheet_fixture = mixed / "test_native_sheets.py"
    sheet_imports = "from packages.backend.src import native_evidence\n" + integration_imports
    excluded_sheets = {name for name in runner.EXCLUDED if name.startswith("test_native_sheets.")}
    sheet_exclusions = "".join(
        f"def {name.split('.')[1]}():\n    raise AssertionError('integration only')\n"
        for name in sorted(excluded_sheets)
    )
    sheet_fixture.write_text(sheet_imports + pure_test + sheet_exclusions)
    with patch.dict(sys.modules):
        module, excluded = runner.fixture_module("test_native_sheets", expected_error, mixed)
        assert excluded == excluded_sheets and len(excluded) == 2
        assert module.test_pure() is None
    sheet_fixture.write_text(
        sheet_imports.replace("native_evidence", "native_evidence, unknown") + pure_test + sheet_exclusions
    )
    with expected_error(ValueError, match="複数シート結合import"):
        runner.fixture_module("test_native_sheets", expected_error, mixed)
    capacity_fixture = mixed / "test_native_capacity.py"
    capacity_imports = (
        "from packages.backend.src.spreadsheet import Sheet, Value, Workbook\n"
        "from tests.test_native_spreadsheets import create, database, login\n"
        "from tests.test_native_spreadsheets import table_client as table_client\n"
    )
    excluded_capacity = {name for name in runner.EXCLUDED if name.startswith("test_native_capacity.")}
    capacity_exclusions = "".join(
        f"def {name.split('.')[1]}():\n    raise AssertionError('integration only')\n"
        for name in sorted(excluded_capacity)
    )
    capacity_fixture.write_text(capacity_imports + pure_test + capacity_exclusions)
    with patch.dict(sys.modules):
        module, excluded = runner.fixture_module("test_native_capacity", expected_error, mixed)
        assert excluded == excluded_capacity and len(excluded) == 4
        assert "test_native_capacity.test_personal_draft_response_consistency" in excluded
        assert module.test_pure() is None
    capacity_fixture.write_text(
        capacity_imports.replace("Sheet, Value", "Sheet, Value, unknown") + pure_test + capacity_exclusions
    )
    with expected_error(ValueError, match="性能・容量の混合fixture"):
        runner.fixture_module("test_native_capacity", expected_error, mixed)
    travel_fixture = mixed / "test_native_travel_journey.py"
    travel_imports = (
        "from packages.tools.ci.native_travel_receipt import expected\n"
        "from tests.test_native_spreadsheets import approve, create, database, login\n"
        "from tests.test_native_spreadsheets import table_client as table_client\n"
    )
    travel_excluded = {name for name in runner.EXCLUDED if name.startswith("test_native_travel_journey.")}
    travel_exclusions = "".join(
        f"def {name.split('.')[1]}():\n    raise AssertionError('integration only')\n"
        for name in sorted(travel_excluded)
    )
    travel_fixture.write_text(travel_imports + pure_test + travel_exclusions)
    with patch.dict(sys.modules):
        module, excluded = runner.fixture_module("test_native_travel_journey", expected_error, mixed)
        assert excluded == travel_excluded and len(excluded) == 4
        assert module.test_pure() is None and callable(module.expected)
    travel_fixture.write_text(
        travel_imports.replace("approve, create", "approve, create, unknown") + pure_test + travel_exclusions
    )
    with expected_error(ValueError, match="旅費の混合fixture"):
        runner.fixture_module("test_native_travel_journey", expected_error, mixed)
    travel_fixture.write_text(travel_imports.split("\n", 1)[1] + pure_test + travel_exclusions)
    with expected_error(ValueError, match="旅費の独立期待fixture"):
        runner.fixture_module("test_native_travel_journey", expected_error, mixed)
    transformed = runner.FixtureImports().visit(
        ast.parse("from packages.model.src import spreadsheet_formula as f")
    )
    assert (
        isinstance(transformed.body[0], ast.Import) and transformed.body[0].names[0].name == "spreadsheet_formula"
    )
    paths = {
        name: next((path for path in SHARED_MODELS if path.name == name), SOURCE / name)
        for name in (*runner.PURE, "native_ui.py")
    }
    for name, path in paths.items():
        target = tmp_path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("result = 1\n" if name in runner.BRANCHLESS else "if True: result = 1\n")
    tests = tmp_path / "tests"
    tests.mkdir()
    for module in runner.MODULES:
        (tests / (module + ".py")).write_text(
            "def test_bad(expected_error):\n    with expected_error(ValueError):\n        raise ValueError()\n"
            "def helper():\n    return True\n"
        )
    for excluded in runner.EXCLUDED:
        module, name = excluded.split(".")
        with (tests / (module + ".py")).open("a") as target:
            target.write(f"def {name}():\n    raise AssertionError('excluded integration')\n")
    for name in runner.FIXTURE_ASSETS:
        target = tmp_path / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text('{"fixture": "synthetic"}')
    for path in unit.TOOLS:
        target = tmp_path / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("# fixture measurement tool\n")
    (tmp_path / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline=90\nbranch=85\n")
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "add", "."], check=True)
    subprocess.run(
        [
            "git",
            "-C",
            str(tmp_path),
            "-c",
            "user.name=fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "commit",
            "-qm",
            "source",
        ],
        check=True,
    )
    sha = subprocess.check_output(["git", "-C", str(tmp_path), "rev-parse", "HEAD"], text=True).strip()
    source = {"sha": sha, "repository": "example/project", "run": "123", "pr": "", "event": "push"}
    files = {name: hashlib.sha256((tmp_path / path).read_bytes()).hexdigest() for name, path in paths.items()}
    lock = {
        "info": {"python": "3.12.7"},
        "packages": {
            name: {"file_name": name + ".whl", "sha256": "a" * 64, "version": "7.4.4"} for name in unit.WHEELS
        },
    }
    hashes, ids, negatives = unit.fixture_plan(tmp_path, sha)
    assert hashes.keys() == set(runner.MODULES) | set(runner.FIXTURE_ASSETS)
    for name in runner.FIXTURE_ASSETS:
        assert hashes[name] == hashlib.sha256((tmp_path / name).read_bytes()).hexdigest()
    assert ids == negatives == {module + ".test_bad" for module in runner.MODULES}
    rows = {
        name: file_row(
            {1},
            {1} if name in runner.PURE else set(),
            set() if name in runner.BRANCHLESS else {(1, -1)},
            {(1, -1)} if name in runner.PURE and name not in runner.BRANCHLESS else set(),
        )
        for name in paths
    }
    data = {
        "scope": unit.SCOPE,
        "workflow": "native-pure-unit",
        "trace_schema": 2,
        "sha": sha,
        "distribution": native.fingerprint(files),
        "production_gate": "not evaluated",
        "browser": "not a browser; Node 24.24.0",
        "standard_build_unchanged": True,
        "external_browser_requests": 0,
        "runtime": "3.12.7",
        "platform": "emscripten",
        "coverage_version": "7.4.4",
        "trace_core": "pytrace",
        "network_policy": "fixed-local-only",
        "flow_trace": {},
        "source_inventory": {
            name: {"source": path.as_posix(), "sha256": files[name]} for name, path in paths.items()
        },
        "excluded": {},
        "pure_sources": sorted(runner.PURE),
        "measured": sorted(runner.PURE),
        "fixture_hashes": hashes,
        "excluded_fixtures": runner.EXCLUDED,
        "observations": [{"id": name, "rejections": ["ValueError"], "status": "success"} for name in sorted(ids)],
        "tools": {path: hashlib.sha256((tmp_path / path).read_bytes()).hexdigest() for path in unit.TOOLS},
        "wheels": {
            name: {"file": item["file_name"], "sha256": item["sha256"]} for name, item in lock["packages"].items()
        },
        "files": rows,
        "totals": {
            key: sum(row[key] for row in rows.values())
            for key in ("covered_lines", "num_statements", "covered_branches", "num_branches")
        },
    }
    report = unit.summarize(data, source, files, lock, tmp_path)
    assert report["full"]["totals"]["line"]["total"] == len(paths)
    assert report["pure"]["totals"]["line"]["total"] == len(runner.PURE)
    assert set(report["unexecuted_in_pure"]) == {"native_ui.py"}
    assert report["expected_errors"] == len(ids)
    unit.enforce(report)
    branchless = runner.BRANCHLESS[0]
    assert report["pure"]["files"][branchless]["counts"]["branch"] == {"covered": 0, "total": 0}
    with expected_error(ValueError, match="分岐なし正本の構文"):
        runner.validate_branchless("def capacity():\n    return 1 if True else 2\n")
    broken = deepcopy(data)
    broken["files"][branchless] = file_row({1}, {1}, {(1, -1)}, {(1, -1)})
    broken["totals"]["num_branches"] += 1
    broken["totals"]["covered_branches"] += 1
    with expected_error(ValueError, match="分岐なし正本の実行位置"):
        unit.summarize(broken, source, files, lock, tmp_path)
    from packages.tools.ci import browser_coverage
    from packages.tools.ci.native_distribution import CORE

    distribution_root = tmp_path / "core-distribution"
    inputs = {
        "build/frontend.json": {"sha": sha, "files": files},
        browser_coverage.REPORT.as_posix(): {},
        (Path("build/verified-site") / browser_coverage.LOCK).as_posix(): lock,
    }
    digests = {}
    for name, value in inputs.items():
        path = distribution_root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value))
        digests[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    manifest_path = distribution_root / f"{CORE}.json"
    manifest = {"source": source, "attempt": 3, "files": digests}
    manifest_path.write_text(json.dumps(manifest))
    producer = {"artifact": "11", "digest": "b" * 64, "attempt": "3"}
    receipt = unit.sealed(data, source, tmp_path, distribution_root, producer, 3)
    assert unit.check(receipt, source, tmp_path, distribution_root, producer, 3) == report
    with expected_error(ValueError, match="生成元・試行・元データ"):
        unit.check(receipt | {"report": {}}, source, tmp_path, distribution_root, producer, 3)
    with expected_error(ValueError, match="生成元の成果物"):
        unit.sealed(data, source, tmp_path, distribution_root, producer | {"attempt": "2"}, 3)
    manifest_path.write_text(json.dumps(manifest | {"attempt": 2}))
    with expected_error(ValueError, match="過去試行"):
        unit.sealed(data, source, tmp_path, distribution_root, producer, 3)
    manifest_path.write_text(json.dumps(manifest))
    raw = tmp_path / "raw-pure.json"
    raw.write_text(json.dumps(data))
    sealed_path = tmp_path / "sealed-pure.json"
    argv = ["native_pyodide_unit", "--distribution", str(distribution_root), "--output", str(sealed_path)]
    env = {
        "VERIFIED_COMMIT": sha,
        "GITHUB_REPOSITORY": source["repository"],
        "GITHUB_RUN_ID": source["run"],
        "PR_NUMBER": source["pr"],
        "GITHUB_EVENT_NAME": source["event"],
        "GITHUB_RUN_ATTEMPT": "3",
        "DISTRIBUTION_PRODUCER": json.dumps(producer),
    }
    old_cwd = Path.cwd()
    try:
        os.chdir(tmp_path)
        with patch.dict(os.environ, env):
            with patch.object(sys, "argv", argv):
                with expected_error(SystemExit):
                    unit.main()
            with patch.object(sys, "argv", argv + ["--receipt", str(raw)]):
                unit.main()
            assert json.loads(sealed_path.read_text()) == receipt
            with patch.object(sys, "argv", argv + ["--check-attempt", "3"]):
                unit.main()
            with patch.object(sys, "argv", argv + ["--check-attempt", "2"]):
                with expected_error(ValueError, match="試行が不一致"):
                    unit.main()
    finally:
        os.chdir(old_cwd)
    (distribution_root / browser_coverage.REPORT).write_text('{"tampered": true}')
    with expected_error(ValueError, match="配布入力が改変"):
        unit.check(receipt, source, tmp_path, distribution_root, producer, 3)
    for change, message in (
        (lambda row: row.update(browser="Chromium 141"), "実行環境"),
        (lambda row: row.update(network_policy="download"), "実行環境"),
        (lambda row: row["observations"].pop(), "fixture"),
        (lambda row: row["observations"][0]["rejections"].clear(), "期待例外"),
        (lambda row: row["fixture_hashes"].clear(), "fixture"),
        (lambda row: row["fixture_hashes"].pop("tests/e2e/native_import_fixture.json"), "fixture"),
        (lambda row: row["fixture_hashes"].pop("tests/e2e/native_export_fixture.json"), "fixture"),
        (lambda row: row["fixture_hashes"].pop("tests/e2e/native_perf_fixture.json"), "fixture"),
        (lambda row: row["fixture_hashes"].pop("tests/e2e/native_perf_contract.json"), "fixture"),
        (lambda row: row["fixture_hashes"].pop("tests/e2e/native_travel_fixture.json"), "fixture"),
        (lambda row: row["fixture_hashes"].pop("packages/tools/ci/native_travel_receipt.py"), "fixture"),
        (lambda row: row["tools"].clear(), "計測器"),
        (lambda row: row["wheels"].clear(), "固定wheel"),
        (lambda row: row["pure_sources"].pop(), "配布在庫"),
        (lambda row: row["files"].pop("native_ui.py"), "欠落"),
        (lambda row: row["totals"].update(num_statements=0), "合計"),
    ):
        broken = deepcopy(data)
        change(broken)
        with expected_error(ValueError, match=message):
            unit.summarize(broken, source, files, lock, tmp_path)
    failed = deepcopy(data)
    name = runner.PURE[0]
    failed["files"][name] = file_row({1}, set(), {(1, -1)}, set())
    failed["totals"]["covered_lines"] -= 1
    failed["totals"]["covered_branches"] -= 1
    observed = unit.summarize(failed, source, files, lock, tmp_path)
    # 同じ分母で1件だけ未実行ならC0/C1下限内。未達では分母を変更せず拒否する。
    if len(runner.PURE) >= 10:
        unit.enforce(observed)
    for name in runner.PURE[1:4]:
        failed["files"][name] = file_row({1}, set(), {(1, -1)}, set())
        failed["totals"]["covered_lines"] -= 1
        failed["totals"]["covered_branches"] -= 1
    with expected_error(ValueError, match="独立品質未達"):
        unit.enforce(unit.summarize(failed, source, files, lock, tmp_path))
