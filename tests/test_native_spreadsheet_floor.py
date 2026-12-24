"""両保存形式の共同互換性床と独立G6証跡。実AWSには接続しない。"""

import copy
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZipFile

from packages.infra.approval_graph_floor import READER_SOURCES, reader_contract, reader_sources
from packages.tools.ci.native_spreadsheet_floor import (
    FEATURES,
    FORMATS,
    configuration,
    gate,
    read_proof,
    verify_after,
)

REPOSITORY = "fixture/fumitsugi"
ROOT = Path(__file__).resolve().parents[1]
CONTRACT = reader_contract(ROOT)
FLOOR = {"version": 2, "source_sha": "a" * 40, "production_run": 11, "reader_contract": CONTRACT}


def config(floor=None, **active):
    return {
        name: {"floor": copy.deepcopy(floor), "enabled": name in active, "activation_run": active.get(name)}
        for name in FEATURES
    }


def snapshot(version, sha, floor=None, **active):
    return {
        "release_sha": sha,
        "functions": {
            "Api": {
                "version": str(version),
                "source_sha": sha,
                "code_sha256": f"code-{version}",
                **{name + "_format": FORMATS[name] for name in FEATURES},
                "reader_contract": CONTRACT,
                **{name + "_enabled": bool(active.get(name)) for name in FEATURES},
                **{name + "_activation_run": active.get(name) for name in FEATURES},
            }
        },
        **{name + "_floor": copy.deepcopy(floor) for name in FEATURES},
    }


def bundle(run_id, state):
    run = {
        "id": run_id,
        "head_sha": state["release_sha"],
        "head_branch": "main",
        "event": "push",
        "status": "completed",
        "conclusion": "success",
        "path": ".github/workflows/deploy.yml",
        "repository": {"full_name": REPOSITORY},
        "run_attempt": 2,
    }
    jobs = [
        {
            "name": "G6 配備・本番確認・証跡",
            "status": "completed",
            "conclusion": "success",
            "run_id": run_id,
            "run_attempt": 2,
        }
    ]
    record = {"production_run": str(run_id), "verified": state}
    output = io.BytesIO()
    with ZipFile(output, "w") as archive:
        archive.writestr("verified.json", json.dumps(record))
    raw = output.getvalue()
    meta = {
        "name": f"live-versions-{state['release_sha']}-2",
        "expired": False,
        "digest": "sha256:" + hashlib.sha256(raw).hexdigest(),
    }
    return run, jobs, meta, raw


def proof(run_id, state):
    return read_proof(*bundle(run_id, state), repository=REPOSITORY, run_id=run_id, sha=state["release_sha"])


def test_joint_native_floor_stages(expected_error):
    """両形式対応OFF、同一APIの共同床登録OFF、G6後の個別活性化、床へのOFF切戻しの順だけを許す。"""
    unregistered = snapshot(2, FLOOR["source_sha"])
    assert gate(config(), {}, unregistered) == {"floor": None, "enabled": dict.fromkeys(FEATURES, False)}
    verify_after(config(), {}, unregistered)
    assert gate(config(FLOOR), {}, unregistered, registration=proof(11, unregistered))["floor"] == FLOOR
    registered = snapshot(3, "b" * 40, FLOOR)
    verify_after(config(FLOOR), {}, registered)
    native = config(FLOOR, native_spreadsheet=12)
    assert gate(native, {}, registered, activation={"native_spreadsheet": proof(12, registered)})["enabled"] == {
        "approval_graph": False,
        "native_spreadsheet": True,
    }
    native_live = snapshot(4, "c" * 40, FLOOR, native_spreadsheet=12)
    verify_after(native, {}, native_live)
    both = config(FLOOR, native_spreadsheet=12, approval_graph=13)
    assert gate(both, {}, native_live, activation={"approval_graph": proof(13, native_live)})[
        "enabled"
    ] == dict.fromkeys(FEATURES, True)
    both_live = snapshot(5, "d" * 40, FLOOR, approval_graph=13, native_spreadsheet=12)
    verify_after(both, {}, both_live)
    assert gate(both, {}, both_live)["enabled"] == dict.fromkeys(FEATURES, True)
    with expected_error(ValueError, match="実行番号"):
        gate(config(FLOOR, native_spreadsheet=14, approval_graph=13), {}, both_live)
    with expected_error(ValueError, match="配備後"):
        verify_after(config(FLOOR, native_spreadsheet=14, approval_graph=13), {}, both_live)
    assert gate(config(FLOOR), {"Api": 2}, both_live)["floor"] == FLOOR
    # 配備全体のrelease SHAは変わっても、pinしたAPIの実版とコード元は床のまま。
    rolled = snapshot(2, FLOOR["source_sha"], FLOOR)
    rolled["release_sha"] = "e" * 40
    verify_after(config(FLOOR), {"Api": 2}, rolled)


def test_joint_native_floor_rejects_unsafe(expected_error):
    """別々の床、早すぎる活性化、床の削除・置換・旧版pin、片機能ONの切戻しを拒否する。"""
    unregistered = snapshot(2, FLOOR["source_sha"])
    registered = snapshot(3, "b" * 40, FLOOR)
    live = snapshot(4, "c" * 40, FLOOR, native_spreadsheet=12)
    bad = config(FLOOR)
    bad["native_spreadsheet"]["floor"]["version"] = 3
    with expected_error(ValueError, match="同一"):
        configuration(bad, {})
    with expected_error(ValueError, match="先に"):
        gate(config(FLOOR, native_spreadsheet=11), {}, unregistered, registration=proof(11, unregistered))
    with expected_error(ValueError, match="G6"):
        gate(config(FLOOR), {}, unregistered)
    other = copy.deepcopy(unregistered)
    other["functions"]["Api"]["code_sha256"] = "different-code"
    with expected_error(ValueError, match="G6"):
        gate(config(FLOOR), {}, unregistered, registration=proof(11, other))
    for malformed in (True, 0, "2"):
        broken = config(FLOOR | {"version": malformed})
        with expected_error(ValueError, match="互換性床"):
            configuration(broken, {})

    with expected_error(ValueError, match="解除"):
        gate(config(), {}, live)
    with expected_error(ValueError, match="解除"):
        gate(config(FLOOR | {"version": 3}), {}, live)
    for pins in ({"Api": 1}, {"Api": 4}):
        with expected_error(ValueError, match="切戻し"):
            gate(config(FLOOR), pins, live)
    with expected_error(ValueError, match="両機能OFF"):
        gate(config(FLOOR, native_spreadsheet=12), {"Api": 2}, live)
    with expected_error(ValueError, match="G6"):
        gate(
            config(FLOOR, native_spreadsheet=12),
            {},
            registered,
            activation={"native_spreadsheet": proof(11, unregistered)},
        )
    with expected_error(ValueError, match="下回る"):
        gate(config(FLOOR), {}, snapshot(1, "a" * 40, FLOOR))
    with expected_error(ValueError, match="両保存形式"):
        stale = snapshot(3, "b" * 40, FLOOR)
        stale["functions"]["Api"].pop("native_spreadsheet_format")
        gate(config(FLOOR), {}, stale)
    with expected_error(ValueError, match="配備後"):
        verify_after(config(FLOOR), {"Api": 2}, snapshot(3, "b" * 40, FLOOR))
    with expected_error(ValueError, match="配備後"):
        verify_after(config(FLOOR), {"Api": 2}, snapshot(2, "b" * 40, FLOOR))
    with expected_error(ValueError, match="配備後"):
        verify_after(config(FLOOR), {}, live)


def test_joint_native_floor_evidence_identity(expected_error):
    """成功していないG6、別の実行・試行・SHA、失効または不一致の成果物を採用しない。"""
    previous = snapshot(2, FLOOR["source_sha"])
    run, jobs, meta, archive = bundle(11, previous)
    kwargs = {"repository": REPOSITORY, "run_id": 11, "sha": FLOOR["source_sha"]}
    assert read_proof(run, jobs, meta, archive, **kwargs)["verified"] == previous
    for mutation in (
        {"head_sha": "b" * 40},
        {"run_attempt": True},
        {"conclusion": "failure"},
        {"head_branch": "feature"},
    ):
        with expected_error(ValueError, match="本番配備"):
            read_proof(run | mutation, jobs, meta, archive, **kwargs)
    for mutation in ({"conclusion": "failure"}, {"run_attempt": 1}, {"run_id": 12}):
        with expected_error(ValueError, match="G6"):
            read_proof(run, [jobs[0] | mutation], meta, archive, **kwargs)
    for mutation in ({"expired": True}, {"digest": "sha256:invalid"}, {"name": "live-versions-other"}):
        with expected_error(ValueError, match="ダイジェスト"):
            read_proof(run, jobs, meta | mutation, archive, **kwargs)
    for filename, record, match in (
        ("wrong.json", {}, "構成"),
        ("verified.json", {"production_run": "12", "verified": previous}, "実行番号"),
    ):
        output = io.BytesIO()
        with ZipFile(output, "w") as zipped:
            zipped.writestr(filename, json.dumps(record))
        malformed = output.getvalue()
        with expected_error(ValueError, match=match):
            read_proof(
                run,
                jobs,
                meta | {"digest": "sha256:" + hashlib.sha256(malformed).hexdigest()},
                malformed,
                **kwargs,
            )
    inconsistent = previous | {"approval_graph_floor": FLOOR}
    with expected_error(ValueError, match="既存の共同"):
        gate(config(), {}, inconsistent)
    enabled_without_floor = snapshot(2, FLOOR["source_sha"], approval_graph=12)
    with expected_error(ValueError, match="有効な機能"):
        gate(config(), {}, enabled_without_floor)
    with expected_error(ValueError, match="未活性"):
        verify_after(config(), {"Api": 2}, enabled_without_floor)
    verify_after(config(), {"Api": 2}, {"functions": {"Api": {"version": "2"}}})


def test_reader_contract_floor_rejects_legacy(tmp_path, monkeypatch, expected_error):
    """保存形式v1が同じでも、新型を読める実配布資材とG6の共同契約が一致しなければ床登録・活性化・切戻しを拒否する。"""
    from packages.tools.ci.native_spreadsheet_floor import api_marker

    # 配布用Lambdaに含まれる実ソースの同じ内容だけが同じ指紋となる。
    for filename in reader_sources(ROOT):
        destination = tmp_path / filename
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes((ROOT / filename).read_bytes())
    assert reader_contract(tmp_path) == CONTRACT
    for filename in READER_SOURCES:
        destination = tmp_path / filename
        original = destination.read_bytes()
        destination.write_bytes(original + b"\n")
        assert reader_contract(tmp_path) != CONTRACT
        destination.write_bytes(original)
    additional = tmp_path / "packages/model/src/spreadsheet_future.py"
    additional.write_text("# 新しい表計算の正本\n")
    assert reader_contract(tmp_path) != CONTRACT
    additional.unlink()
    missing = tmp_path / READER_SOURCES[-1]
    original = missing.read_bytes()
    missing.unlink()
    with expected_error(FileNotFoundError):
        reader_contract(tmp_path)
    missing.write_bytes(original)
    current = snapshot(2, FLOOR["source_sha"])
    assert api_marker(current)["reader_contract"] == CONTRACT
    # 旧G6の証跡が正しく成功していても、同じ保存format_versionは新readerを意味しない。
    for changes, remove in (
        ({"native_spreadsheet_format": 1}, False),
        ({"native_spreadsheet_format": True}, False),
        ({"native_spreadsheet_format": 9}, False),
        ({"reader_contract": "0" * 64}, False),
        ({}, True),
    ):
        legacy = copy.deepcopy(current)
        old_api = legacy["functions"]["Api"]
        old_api.update(changes)
        if remove:
            del old_api["reader_contract"]
        with expected_error(ValueError, match="両保存形式"):
            gate(config(FLOOR), {}, legacy, registration=proof(11, legacy))
        # まだ両機能未活性・床未登録なら、最新版OFFへの移行は可能。
        assert gate(config(), {}, legacy)["floor"] is None
        with expected_error(ValueError, match="両保存形式"):
            verify_after(config(), {}, legacy)
    # 旧共同床記録は再利用できない。ただし旧graph単独のAPI検証は従来形式で動く。
    from packages.tools.ci.approval_graph_rollout import gate as old_graph_gate

    old_floor = {k: v for k, v in FLOOR.items() if k != "reader_contract"}
    graph_only = {"enabled": False, "floor": old_floor, "activation_run": None}
    old_graph_snapshot = {
        "release_sha": old_floor["source_sha"],
        "approval_graph_floor": None,
        "functions": {
            "Api": {
                "version": str(old_floor["version"]),
                "source_sha": old_floor["source_sha"],
                "approval_graph_format": 1,
                "approval_graph_enabled": False,
                "code_sha256": "old-graph-code",
            }
        },
    }
    assert (
        old_graph_gate(
            graph_only,
            {},
            old_graph_snapshot,
            proof={"production_run": str(old_floor["production_run"]), "verified": old_graph_snapshot},
        )["floor"]
        == old_floor
    )
    with expected_error(ValueError, match="読取り契約"):
        configuration(config(old_floor), {})
    with expected_error(ValueError, match="現在"):
        configuration(config(FLOOR | {"reader_contract": "0" * 64}), {})
    assert gate(config(FLOOR), {}, current, registration=proof(11, current))["floor"] == FLOOR
    registered = snapshot(3, "b" * 40, FLOOR)
    activation = config(FLOOR, approval_graph=12)
    assert gate(activation, {}, registered, activation={"approval_graph": proof(12, registered)})["enabled"][
        "approval_graph"
    ]
    rolled = snapshot(2, FLOOR["source_sha"], FLOOR)
    rolled["release_sha"] = "d" * 40
    with expected_error(ValueError, match="同一SHA"):
        gate(activation, {}, rolled, activation={"approval_graph": proof(12, rolled)})
    # 新機能・式の追加によって読取り資材が変わった場合、過去のG6を無断で使い続けない。
    (tmp_path / READER_SOURCES[-1]).write_bytes(original + b"\n")
    monkeypatch.setattr("packages.tools.ci.native_spreadsheet_floor.ROOT", tmp_path)
    with expected_error(ValueError, match="現在"):
        gate(activation, {}, registered, activation={"approval_graph": proof(12, registered)})
    with expected_error(ValueError, match="現在"):
        verify_after(config(FLOOR), {"Api": 2}, current | {name + "_floor": FLOOR for name in FEATURES})


def test_reader_contract_dependency_closure(tmp_path, expected_error):
    """互換性床は保存段階の型・派生版証跡・新しい表計算正本と内部依存を実配布資材で特定し、欠落や動的依存で登録できない。"""
    source_paths = set(reader_sources(ROOT))
    required = {
        "packages/backend/src/approval_graph.py",
        "packages/backend/src/schemas.py",
        "packages/backend/src/errors.py",
        "packages/backend/src/native_review.py",
        "packages/backend/src/native_evidence.py",
        "packages/backend/src/spreadsheet.py",
    }
    assert required <= source_paths
    for name in source_paths:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes((ROOT / name).read_bytes())
    original = reader_contract(tmp_path)
    assert original == reader_contract(ROOT)
    for name in required:
        path = tmp_path / name
        data = path.read_bytes()
        path.write_bytes(data + b"\n")
        assert reader_contract(tmp_path) != original
        path.unlink()
        with expected_error(FileNotFoundError):
            reader_contract(tmp_path)
        path.write_bytes(data)
    assert reader_contract(tmp_path) == original

    native = tmp_path / "packages/backend/src/native_review.py"
    saved = native.read_text()
    first = tmp_path / "packages/model/src/new_read_layout.py"
    nested = tmp_path / "packages/model/src/new_read_types.py"
    first.write_text("from . import new_read_types\n")
    nested.write_text("type Cell = str\n")
    # 保存形式を読む正本から任意の共有モジュールへ依存が移った時に、接頭辞に頼らない。
    native.write_text(saved + "\nfrom packages.model.src import new_read_layout as shared_layout\n")
    after = reader_contract(tmp_path)
    assert after != original and {
        "packages/model/src/new_read_layout.py",
        "packages/model/src/new_read_types.py",
    } <= set(reader_sources(tmp_path))
    nested.write_text("type Cell = int\n")
    assert reader_contract(tmp_path) != after
    nested.unlink()
    with expected_error(FileNotFoundError, match="内部読取り資材"):
        reader_contract(tmp_path)
    nested.write_text("type Cell = str\n")
    assert reader_contract(tmp_path) == after

    # 配布に存在しない共有依存を、未知の形式として拒否する。
    native.write_text(saved + "\nimport packages.model.src.missing_reader as missing_reader\n")
    with expected_error(FileNotFoundError, match="内部読取り資材"):
        reader_contract(tmp_path)
    for fragment in ("\nimport importlib\n", '\n__import__("packages.model.src.new_read_layout")\n'):
        native.write_text(saved + fragment)
        with expected_error(ValueError, match="動的読取り依存"):
            reader_contract(tmp_path)

    # パッケージ初期化子がある場合も、明示指定した子モジュールは指紋に含める。
    sub = tmp_path / "packages/model/src/read_schema"
    sub.mkdir()
    (sub / "__init__.py").write_text("value = 42\n")
    (sub / "definition.py").write_text("name = 'cell'\n")
    native.write_text(saved + "\nfrom packages.model.src.read_schema import definition\n")
    assert {
        "packages/model/src/read_schema/__init__.py",
        "packages/model/src/read_schema/definition.py",
    } <= set(reader_sources(tmp_path))
    old = reader_contract(tmp_path)
    (sub / "definition.py").write_text("name = 'column'\n")
    assert reader_contract(tmp_path) != old
    native.write_text(saved)
    assert reader_contract(tmp_path) == original
    # 未参照の一般業務ファイルだけでは読取り契約の値を変えない。
    (tmp_path / "packages/backend/src/unrelated_operation.py").write_text("value = 42\n")
    assert reader_contract(tmp_path) == original
