"""ブラウザーの個別計測を、版と実行位置を照合して集約する。"""

import hashlib
import json
import runpy
import subprocess
import sys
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
