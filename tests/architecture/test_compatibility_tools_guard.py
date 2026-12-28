"""互換検査器の封印、分母・実行元・互換業務の独立した拒否条件。"""

import json
import subprocess
from copy import deepcopy
from hashlib import sha256

from coverage.parser import PythonParser

from packages.infra.approval_graph_floor import NATIVE_READER_FORMAT, READER_SOURCES
from packages.infra.approval_graph_floor import reader_contract as actual_reader_contract
from packages.tools.testing.coverage_gate import (
    COMPATIBILITY_RECEIPTS,
    COMPATIBILITY_TOOLS,
    COMPATIBILITY_TOOLS_RUNNER,
    floor_configs,
    verify_compatibility_tools,
)
from packages.tools.testing.native_spreadsheet_compatibility import JOINT_STEPS, LEGACY, LEGACY_READER
from packages.tools.testing.native_spreadsheet_compatibility import (
    archived_reader_contract as actual_archived_reader_contract,
)


def synthetic_compatibility_report(root, source, base):
    """架空の全実行位置。実計測ではなく、配布証跡の拒否検査専用。"""
    files = {}
    hashes = {}
    for name in COMPATIBILITY_TOOLS:
        path = root / name
        hashes[name] = sha256(path.read_bytes()).hexdigest()
        parser = PythonParser(text=path.read_text(), filename=name)
        parser.parse_source()
        lines = sorted(parser.statements)
        starts = {line for line, count in parser.exit_counts().items() if count > 1}
        arcs = sorted([list(arc) for arc in parser.arcs() if arc[0] in starts])
        files[name] = {
            "summary": {
                "covered_lines": len(lines),
                "num_statements": len(lines),
                "covered_branches": len(arcs),
                "num_branches": len(arcs),
            },
            "executed_lines": lines,
            "missing_lines": [],
            "excluded_lines": sorted(parser.excluded),
            "executed_branches": arcs,
            "missing_branches": [],
        }
    return {
        "source": source,
        "attempt": 1,
        "base": base,
        "source_hashes": hashes,
        "runner_sha256": sha256((root / COMPATIBILITY_TOOLS_RUNNER).read_bytes()).hexdigest(),
        "existing_receipts": {
            name: sha256((root / "build/evidence" / name).read_bytes()).hexdigest()
            for name in COMPATIBILITY_RECEIPTS
        },
        "coverage": {"meta": {"branch_coverage": True}, "files": files},
    }


def test_compatibility_tools_receipt_guard(tmp_path, expected_error, monkeypatch):
    """合成の既知位置・原本で同一実行と共同床の登録・活性前の実Git互換を照合する。"""
    reader = "c" * 64

    def git(*args):
        return subprocess.check_output(
            ["git", "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", *args],
            cwd=tmp_path,
            text=True,
        ).strip()

    def commit_settings(floor=None, *, graph=None, native=None):
        for feature, run in (("approval-graph", graph), ("native-spreadsheet", native)):
            path = tmp_path / "deploy" / (feature + ".json")
            path.parent.mkdir(exist_ok=True)
            path.write_text(json.dumps(dict(enabled=run is not None, floor=floor, activation_run=run)))
        git("add", "deploy")
        git("commit", "--allow-empty", "-m", "fixture floor")
        return git("rev-parse", "HEAD")

    git("init", "-q")
    git("commit", "--allow-empty", "-m", "fixture legacy")
    legacy = git("rev-parse", "HEAD")
    base = commit_settings()
    source = {"sha": commit_settings(), "run": "1", "event": "push"}
    monkeypatch.delenv("GITHUB_EVENT_PATH", raising=False)
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    monkeypatch.setattr("packages.infra.approval_graph_floor.reader_contract", lambda _: reader)
    monkeypatch.setattr(
        "packages.tools.testing.native_spreadsheet_compatibility.archived_reader_contract", lambda *_: reader
    )
    for name in (*COMPATIBILITY_TOOLS, COMPATIBILITY_TOOLS_RUNNER):
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("def check(n):\n    if n:\n        return 1\n    return 2\n")
    (tmp_path / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline=90\nbranch=85\n")
    evidence = tmp_path / "build/evidence"
    evidence.mkdir(parents=True)
    native = {
        "candidate": source["sha"],
        "legacy": LEGACY,
        "legacy_reader": LEGACY_READER,
        "reader_contract": reader,
        "native_reader_format": NATIVE_READER_FORMAT,
        "production_activation": False,
        "scope": "synthetic-only",
        "legacy_reader_http_statuses": [409, 409, 409],
        "cases": ["legacy", "off", "on", "old-client", "pending", "rollback-off", "restore-on"],
        "verified_immutable_versions": 3,
        "joint": {
            "previous": base,
            "candidate": source["sha"],
            "replay_previous": base,
            "replay_kind": "cross-source",
            "previous_reader_contract": reader,
            "reader_contract": reader,
            "scope": "synthetic-only",
            "production_activation": False,
            "status": "verified",
            "cases": list(JOINT_STEPS),
            "immutable_versions": 2,
            "audited_reads": 3,
            "rejected_operations": 7,
        },
    }
    graph = {
        "current": source["sha"],
        "previous": base,
        "old": {
            "graph_aware": True,
            "workspace": 200,
            "legacy_vote": 422,
            "delete_references": 1,
            "rejected_operations_unchanged": True,
            "read_audit": 2,
            "audit_index": True,
        },
        "floor": {
            "feature": "OFF",
            "pending_routes": "preserved",
            "delete": "refused",
            "legacy_vote": "refused",
            "settings": "refused",
            "publication": "joined",
            "access": "joined",
            "storage": "verified",
            "read_audit": 2,
            "audit_index": True,
        },
    }

    def build(native_value=native, graph_value=graph):
        for name, value in zip(COMPATIBILITY_RECEIPTS, (native_value, graph_value), strict=True):
            (evidence / name).write_text(json.dumps(value))
        return synthetic_compatibility_report(tmp_path, source, base)

    report = build()

    def check(value):
        return verify_compatibility_tools(tmp_path, evidence, value, source, 1, base)

    assert all(row == {"line": (4, 4), "branch": (2, 2)} for row in check(report).values())
    for key, value in (
        ("source", source | {"run": "2"}),
        ("attempt", 2),
        ("base", "c" * 40),
        ("source_hashes", {}),
        ("runner_sha256", "f" * 64),
        ("existing_receipts", {}),
    ):
        with expected_error(ValueError, match="一致しません"):
            check(report | {key: value})
    for edit, message in (
        (lambda row: row["coverage"]["meta"].update(branch_coverage=False), "分岐測定"),
        (lambda row: row["coverage"]["files"].pop(COMPATIBILITY_TOOLS[0]), "欠落"),
        (
            lambda row: row["coverage"]["files"][COMPATIBILITY_TOOLS[0]]["executed_lines"].__setitem__(0, 100),
            "実ソース分母",
        ),
    ):
        wrong = deepcopy(report)
        edit(wrong)
        with expected_error(ValueError, match=message):
            check(wrong)
    wrong = deepcopy(report)
    row = wrong["coverage"]["files"][COMPATIBILITY_TOOLS[0]]
    row["missing_branches"].append(row["executed_branches"].pop())
    row["summary"]["covered_branches"] -= 1
    with expected_error(ValueError, match="下回っています"):
        check(wrong)
    for bad in (
        {"legacy_reader_http_statuses": [409, 200, 409]},
        {"production_activation": True},
        {"reader_contract": "incorrect"},
        {"verified_immutable_versions": 2},
    ):
        with expected_error(ValueError, match="表計算互換"):
            check(build(native | bad))
    for bad in (
        None,
        native["joint"] | {"previous": "d" * 40},
        native["joint"] | {"candidate": base},
        native["joint"] | {"replay_previous": source["sha"]},
        native["joint"] | {"replay_kind": "self-replay"},
        native["joint"] | {"status": "reader-contract-mismatch"},
        native["joint"] | {"cases": ["joint-seed"]},
        native["joint"] | {"immutable_versions": 1},
        native["joint"] | {"audited_reads": 2},
        native["joint"] | {"rejected_operations": 6},
        native["joint"] | {"production_activation": True},
        native["joint"] | {"production_activation": 0},
        native["joint"] | {"previous_reader_contract": "d" * 64},
    ):
        with expected_error(ValueError, match="共同床"):
            check(build(native | {"joint": bad}))
    with monkeypatch.context() as isolated:
        isolated.setattr(
            "packages.tools.testing.native_spreadsheet_compatibility.archived_reader_contract", lambda *_: "d" * 64
        )
        mismatch = native["joint"] | {
            "previous_reader_contract": "d" * 64,
            "replay_previous": source["sha"],
            "replay_kind": "self-replay",
            "status": "reader-contract-mismatch",
        }
        assert check(build(native | {"joint": mismatch}))
        with expected_error(ValueError, match="共同床"):
            check(build(native | {"joint": mismatch | {"replay_previous": base}}))
        with expected_error(ValueError, match="共同床"):
            check(build(native | {"joint": mismatch | {"replay_kind": "cross-source", "status": "verified"}}))
        with expected_error(ValueError, match="共同床"):
            check(build(native))
    for bad in ({"feature": "ON"}, {"publication": "pending"}):
        with expected_error(ValueError, match="並列承認互換"):
            check(build(graph_value=graph | {"floor": graph["floor"] | bad}))
    with expected_error(ValueError, match="監査原本"):
        check(build(graph_value=graph | {"floor": graph["floor"] | {"read_audit": 1}}))
    report = build()
    path = evidence / COMPATIBILITY_RECEIPTS[0]
    path.write_text("changed")
    with expected_error(ValueError, match="実測原本"):
        check(report)
    path.unlink()
    with expected_error(ValueError, match="不足"):
        check(report)

    def transition(previous, current, *, prior_reader=reader, current_reader=reader, event_base=None):
        nonlocal source, base
        base = previous
        source = {"sha": current, "run": "2", "event": "push"}
        native["candidate"] = current
        native["reader_contract"] = current_reader
        matched = previous != current and prior_reader == current_reader
        native["joint"] = {
            **native["joint"],
            "previous": previous,
            "candidate": current,
            "replay_previous": previous if matched else current,
            "replay_kind": "cross-source" if matched else "self-replay",
            "status": "verified"
            if matched
            else "same-source"
            if previous == current
            else "reader-contract-mismatch",
            "previous_reader_contract": prior_reader,
            "reader_contract": current_reader,
        }
        graph["previous"] = previous
        graph["current"] = current
        event = tmp_path / "event.json"
        event.write_text(json.dumps({"before": event_base or previous, "after": current}))
        monkeypatch.setenv("GITHUB_EVENT_PATH", str(event))
        monkeypatch.setattr(
            "packages.tools.testing.native_spreadsheet_compatibility.archived_reader_contract",
            lambda *_: prior_reader,
        )
        return build()

    # OFFの通常変更でreaderが異なっても従来の自己再生を許す。
    off = git("rev-parse", "HEAD")
    assert check(transition(legacy, off, prior_reader="d" * 64))
    # 正式CIがイベントを失った場合、自己申告のbaseだけでは照合できない。
    with monkeypatch.context() as ci:
        ci.setenv("GITHUB_ACTIONS", "true")
        ci.delenv("GITHUB_EVENT_PATH", raising=False)
        with expected_error(ValueError, match="実イベントが不足"):
            check(build())
    next_off = commit_settings()
    assert check(transition(off, next_off, prior_reader="d" * 64))
    # 実前版の登録はhashが同一で、別Gitへの互換試験を実行した場合だけ。
    floor = dict(version=2, source_sha=next_off, production_run=11, reader_contract=reader)
    registered = commit_settings(floor)
    assert check(transition(next_off, registered))
    # 現worktreeと前版は同じでも、本当の候補Gitのreaderが異なる場合は承認しない。
    with monkeypatch.context() as different_candidate:
        different_candidate.setattr(
            "packages.tools.testing.native_spreadsheet_compatibility.archived_reader_contract",
            lambda _, sha: "d" * 64 if sha == registered else reader,
        )
        with expected_error(ValueError, match="候補Git原本"):
            check(build())
    with expected_error(ValueError, match="実イベント"):
        # sourceとbaseを同一に偽装し、登録差分を隠すことはできない。
        check(transition(registered, registered, event_base=next_off))
    assert check(transition(next_off, registered))
    source["event"] = "pull_request"
    event = tmp_path / "event.json"
    event.write_text(json.dumps({"pull_request": {"base": {"sha": next_off}, "head": {"sha": registered}}}))
    assert check(build())
    event.write_text(json.dumps({"pull_request": {"base": {"sha": off}, "head": {"sha": registered}}}))
    with expected_error(ValueError, match="実イベント"):
        check(build())
    with expected_error(ValueError, match="別Git互換"):
        check(transition(next_off, registered, prior_reader="d" * 64))
    with expected_error(ValueError, match="実イベント"):
        check(transition(next_off, registered, event_base=off))
    transition(next_off, registered, prior_reader="d" * 64)
    forged = build(
        native
        | {
            "joint": native["joint"]
            | {"replay_kind": "cross-source", "status": "verified", "replay_previous": next_off}
        }
    )
    with expected_error(ValueError, match="共同床"):
        check(forged)
    # 実前版とは異なるfloor.source_shaを登録できない。単にhashが同一でも不可。
    git("checkout", "--detach", next_off)
    wrong_floor = commit_settings(floor | {"source_sha": off})
    with expected_error(ValueError, match="実前版を床"):
        check(transition(next_off, wrong_floor))
    git("checkout", "--detach", next_off)
    wrong_reader = commit_settings(floor | {"reader_contract": "d" * 64})
    with expected_error(ValueError, match="読取り契約"):
        check(transition(next_off, wrong_reader))
    # 床の初登録と有効化を同じコミットに含めない。
    git("checkout", "--detach", next_off)
    combined = commit_settings(floor, graph=12)
    with expected_error(ValueError, match="先に登録"):
        check(transition(next_off, combined))
    # 同じ床を保持した別コミットから、1機能ずつ有効化する。
    git("checkout", "--detach", registered)
    activated = commit_settings(floor, graph=12)
    assert check(transition(registered, activated))
    with expected_error(ValueError, match="別Git互換"):
        check(transition(registered, activated, prior_reader="d" * 64))
    with expected_error(ValueError, match="実イベント"):
        check(transition(registered, activated, event_base=next_off))
    # 別Gitだがsourceの祖先でないbase、公認済みでない床への差替えも拒否。
    git("checkout", "--detach", registered)
    git("commit", "--allow-empty", "-m", "divergent fixture")
    divergent = git("rev-parse", "HEAD")
    git("checkout", "--detach", activated)
    with expected_error(ValueError, match="別Git互換"):
        check(transition(divergent, activated))
    git("checkout", "--detach", registered)
    replaced = commit_settings(floor | {"version": 3})
    invalid_activation = commit_settings(floor, graph=12)
    with expected_error(ValueError, match="登録済み前版"):
        check(transition(replaced, invalid_activation))
    git("checkout", "--detach", activated)
    activated_both = commit_settings(floor, graph=12, native=13)
    assert check(transition(activated, activated_both))
    # 既に同じ設定で有効の通常変更は登録/有効化ではない。
    ordinary = commit_settings(floor, graph=12, native=13)
    assert check(transition(activated_both, ordinary))
    # 無効化は新機能を開く操作ではない。床を保持したOFF切戻しに誤警報を出さない。
    disabled = commit_settings(floor)
    assert check(transition(ordinary, disabled))
    # 実Git設定を汚してON判定を迂回できない。
    dirty = tmp_path / "deploy/approval-graph.json"
    dirty.write_text(json.dumps(dict(enabled=False, floor=None, activation_run=None)))
    with expected_error(ValueError, match="設定原本"):
        check(transition(ordinary, disabled))
    git("restore", "deploy/approval-graph.json")

    # 定義追加前のGit版と不正な現版を区別し、欠損や実行元違いを拒否する。
    with expected_error(ValueError, match="設定元SHA"):
        floor_configs(tmp_path, "not-a-sha")
    with expected_error(ValueError, match="設定元Git版"):
        floor_configs(tmp_path, "e" * 40)
    with expected_error(ValueError, match="設定原本"):
        floor_configs(tmp_path, legacy, current=True)
    with expected_error(ValueError, match="検査対象SHA"):
        check(transition(ordinary, ordinary))
    assert check(transition(ordinary, disabled))
    source["event"] = "schedule"
    (tmp_path / "event.json").write_text("{}")
    assert check(build())
    source["event"] = "unknown"
    with expected_error(ValueError, match="実イベント種別"):
        check(build())

    # 実Gitでも候補コミットのreaderだけを変え、worktreeを旧readerへ偽装する。
    # fake coverage/receiptの分母は既存の合成fixtureのまま。reader hashだけは本物の
    # git archive / source解析で独立比較し、設定やsourceの自己申告に依存しない。
    git("checkout", "--detach", legacy)
    for filename in READER_SOURCES:
        path = tmp_path / filename
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("VALUE = 1\n")
    git("add", *READER_SOURCES)
    actual_base = commit_settings()
    digest = actual_reader_contract(tmp_path)
    changed_reader = tmp_path / READER_SOURCES[0]
    changed_reader.write_text("VALUE = 2\n")
    git("add", READER_SOURCES[0])
    actual_registration = commit_settings(
        dict(version=2, source_sha=actual_base, production_run=11, reader_contract=digest)
    )
    git("restore", "--source", actual_base, READER_SOURCES[0])
    assert actual_reader_contract(tmp_path) == digest
    transition(actual_base, actual_registration, prior_reader=digest, current_reader=digest)
    with monkeypatch.context() as actual_sources:
        actual_sources.setattr("packages.infra.approval_graph_floor.reader_contract", actual_reader_contract)
        actual_sources.setattr(
            "packages.tools.testing.native_spreadsheet_compatibility.archived_reader_contract",
            actual_archived_reader_contract,
        )
        assert actual_archived_reader_contract(tmp_path, actual_base) == digest
        assert actual_archived_reader_contract(tmp_path, actual_registration) != digest
        with expected_error(ValueError, match="候補Git原本"):
            check(build())
    git("restore", READER_SOURCES[0])
