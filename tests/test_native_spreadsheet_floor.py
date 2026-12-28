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


def test_joint_native_floor_stages(expected_error, tmp_path, monkeypatch):
    """両形式対応OFF、同一APIの共同床登録OFF、G6後の個別活性化資材の実配置照合、床へのOFF切戻しの順だけを許す。"""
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

    # The new authorization asset is produced only for a G6-bound, distinct release.
    import runpy

    from packages.backend.src.native_activation import enabled as runtime_enabled
    from packages.infra.approval_graph_floor import (
        NATIVE_ACTIVATION_ASSET,
        native_activation_payload,
        stamp_native_activation,
    )

    root = tmp_path / "build/lambda"
    for graph_active in (False, True):
        settings, output, asset, environ, previous, verified = activation_fixture(
            root, monkeypatch, graph_active=graph_active
        )
        gate_record = json.loads(output.read_text())
        config_dir = tmp_path / "deploy"
        config_dir.mkdir(exist_ok=True)
        for name, filename in (
            ("approval_graph", "approval-graph.json"),
            ("native_spreadsheet", "native-spreadsheet.json"),
        ):
            (config_dir / filename).write_text(json.dumps(settings[name]), encoding="utf-8")
        (config_dir / "rollback.json").write_text("{}")
        with monkeypatch.context() as cli:
            cli.chdir(tmp_path)
            runpy.run_module("packages.infra.approval_graph_floor", run_name="__main__")
        asset_file = root / NATIVE_ACTIVATION_ASSET
        assert json.loads(asset_file.read_text()) == asset
        with expected_error(ValueError, match="上書き"):
            stamp_native_activation(root, config_dir)
        assert json.loads(asset_file.read_text()) == asset
        assert runtime_enabled(environ, root=root)
        assert native_activation_payload(settings, {}, root) == asset
        for key, invalid in (
            ("FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN", "11"),
            ("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN", "0"),
            ("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN", "13"),
            ("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN", "12"),
            ("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN", "11.0"),
            ("FUMITSUGI_SOURCE_SHA", "b" * 40),
            ("FUMITSUGI_SHARED_READER_SHA256", "f" * 64),
            ("FUMITSUGI_NATIVE_SPREADSHEET_FORMAT", "1"),
            ("FUMITSUGI_APPROVAL_GRAPH_FORMAT", "2"),
            ("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "0" if graph_active else "1"),
            ("FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN", "13"),
            ("AWS_LAMBDA_FUNCTION_VERSION", "3"),
            ("WIKI_DB", "isolated"),
            ("WIKI_OBJECTS", "isolated"),
        ):
            assert not runtime_enabled(environ | {key: invalid}, root=root), key
        for key in environ:
            shortened = {name: val for name, val in environ.items() if name != key}
            assert not runtime_enabled(shortened, root=root), key
        for key, invalid in (
            ("deployment", asset["deployment"] | {"sha": "d" * 40}),
            ("proof", asset["proof"] | {"run": 12}),
            ("proof", asset["proof"] | {"attempt": False}),
            ("proof", asset["proof"] | {"archive_sha256": "bad"}),
            ("proof", asset["proof"] | {"source_sha": "c" * 40}),
            ("previous_floor", None),
            ("floor", asset["floor"] | {"reader_contract": "f" * 64}),
            ("reader_sources", asset["reader_sources"][:-1]),
        ):
            asset_file.write_text(json.dumps(asset | {key: invalid}), encoding="utf-8")
            assert not runtime_enabled(environ, root=root), key
        asset_file.write_text(json.dumps(asset), encoding="utf-8")
        source = root / "packages/backend/src/spreadsheet.py"
        content = source.read_bytes()
        source.write_bytes(content + b"\n")
        assert not runtime_enabled(environ, root=root)
        with expected_error(ValueError, match="実配布資材"):
            native_activation_payload(settings, {}, root)
        source.write_bytes(content)
        # A symlink is not an immutable packaged reader or activation asset.
        source_copy = root / "reader-copy.py"
        source_copy.write_bytes(content)
        source.unlink()
        source.symlink_to(source_copy)
        assert not runtime_enabled(environ, root=root)
        with expected_error(ValueError, match="別配置"):
            native_activation_payload(settings, {}, root)
        source.unlink()
        source.write_bytes(content)
        source_copy.unlink()
        asset_copy = root / "receipt-copy.json"
        asset_copy.write_text(json.dumps(asset), encoding="utf-8")
        asset_file.unlink()
        asset_file.symlink_to(asset_copy)
        assert not runtime_enabled(environ, root=root)
        asset_file.unlink()
        asset_copy.unlink()
        assert not runtime_enabled(environ, root=root)
        asset_file.symlink_to(root / "absent-receipt.json")
        with expected_error(ValueError, match="上書き"):
            stamp_native_activation(root, config_dir)
        asset_file.unlink()
        for key, invalid in (
            ("deployment", gate_record["deployment"] | {"sha": "d" * 40}),
            ("deployment", gate_record["deployment"] | {"attempt": 99}),
            ("previous_floor", None),
            ("floor", gate_record["floor"] | {"reader_contract": "e" * 64}),
            ("proof", gate_record["proof"] | {"run": 12}),
            ("proof", gate_record["proof"] | {"attempt": 0}),
            ("previous_api", gate_record["previous_api"] | {"native_spreadsheet_enabled": True}),
        ):
            output.write_text(json.dumps(gate_record | {key: invalid}), encoding="utf-8")
            with expected_error(ValueError):
                native_activation_payload(settings, {}, root)
        output.write_text(json.dumps(gate_record), encoding="utf-8")
        with monkeypatch.context() as broken:
            broken.setenv("FUMITSUGI_NATIVE_DEPLOYMENT_GATE", str(output.parent / "other.json"))
            with expected_error(ValueError, match="保護配備"):
                native_activation_payload(settings, {}, root)
        with monkeypatch.context() as broken:
            broken.delenv("GITHUB_ACTIONS")
            with expected_error(ValueError, match="配備実行"):
                native_activation_payload(settings, {}, root)
        assert native_activation_payload(config(FLOOR), {}, root) is None
        with monkeypatch.context() as broken:
            broken.delenv("FUMITSUGI_NATIVE_DEPLOYMENT_GATE")
            with expected_error(ValueError, match="G6配備証跡"):
                stamp_native_activation(root, config_dir)
        assert not asset_file.exists()
        (config_dir / "native-spreadsheet.json").write_text(json.dumps(config(FLOOR)["native_spreadsheet"]))
        stamp_native_activation(root, config_dir)
        assert not asset_file.exists()
        (config_dir / "native-spreadsheet.json").write_text(json.dumps(settings["native_spreadsheet"]))
        # 版情報だけでは本番操作と片付けを証明できない。
        from packages.tools.ci import approval_graph_rollout as rollout

        scenario = tmp_path / "deployment-scenario"
        scenario.mkdir(exist_ok=True)
        deploy = scenario / "deploy"
        deploy.mkdir(exist_ok=True)
        (deploy / "approval-graph.json").write_text(json.dumps(settings["approval_graph"]))
        (deploy / "native-spreadsheet.json").write_text(json.dumps(settings["native_spreadsheet"]))
        (deploy / "rollback.json").write_text("{}")
        previous_file = scenario / "previous.json"
        previous_file.write_text(json.dumps(previous))
        emitted = scenario / "never-emit-native-gate.json"

        def checked_proof(repository, selected, *, joint, include_identity):
            assert repository == REPOSITORY and joint and include_identity
            assert selected == {"source_sha": previous["release_sha"], "production_run": 13}
            return verified

        with monkeypatch.context() as protected:
            protected.chdir(scenario)
            protected.setattr(rollout, "get_proof", checked_proof)
            with expected_error(ValueError, match="G6実測と片付け"):
                rollout.run(previous_file, emitted, REPOSITORY)
        assert not emitted.exists()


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


def activation_fixture(root, monkeypatch, *, graph_active=False):
    from packages.infra.approval_graph_floor import native_activation_payload, reader_sources
    from packages.tools.ci.approval_graph_rollout import native_gate_record

    for filename in reader_sources(ROOT):
        destination = root / filename
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes((ROOT / filename).read_bytes())
    floor = FLOOR
    active = {"approval_graph": 12} if graph_active else {}
    previous = snapshot(3, "b" * 40, floor, **active)
    settings = config(floor, native_spreadsheet=13, **active)
    runner = root.parent / "runner"
    output = runner / "aliases/graph-gate.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    for key, value in {
        "GITHUB_ACTIONS": "true",
        "GITHUB_REPOSITORY": REPOSITORY,
        "GITHUB_SHA": "c" * 40,
        "VERIFIED_COMMIT": "c" * 40,
        "GITHUB_RUN_ID": "14",
        "GITHUB_RUN_ATTEMPT": "3",
        "GITHUB_WORKFLOW_REF": REPOSITORY + "/.github/workflows/deploy.yml@refs/heads/main",
        "GITHUB_REF": "refs/heads/main",
        "GITHUB_EVENT_NAME": "push",
        "RUNNER_TEMP": str(runner),
        "FUMITSUGI_NATIVE_DEPLOYMENT_GATE": str(output),
    }.items():
        monkeypatch.setenv(key, value)
    run, jobs, meta, archive = bundle(13, previous)
    verified_proof = read_proof(
        run,
        jobs,
        meta | {"id": 99},
        archive,
        repository=REPOSITORY,
        run_id=13,
        sha=previous["release_sha"],
        include_identity=True,
    )
    gate_record = native_gate_record(settings, {}, previous, verified_proof)
    output.write_text(json.dumps(gate_record), encoding="utf-8")
    asset = native_activation_payload(settings, {}, root)
    env = {
        "FUMITSUGI_SOURCE_SHA": "c" * 40,
        "AWS_LAMBDA_FUNCTION_VERSION": "4",
        "DSQL_HOST": "synthetic.invalid",
        "BODY_BUCKET": "synthetic-no-network",
        "FUMITSUGI_APPROVAL_GRAPH_FORMAT": "1",
        "FUMITSUGI_NATIVE_SPREADSHEET_FORMAT": "2",
        "FUMITSUGI_SHARED_READER_SHA256": floor["reader_contract"],
        "FUMITSUGI_NATIVE_SPREADSHEETS": "1",
        "FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN": "13",
        "FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN": str(floor["production_run"]),
        "FUMITSUGI_APPROVAL_GRAPH_ENABLED": "1" if graph_active else "0",
        "FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN": "12" if graph_active else "0",
    }
    return settings, output, asset, env, previous, verified_proof


def test_native_release_and_continuation(tmp_path, expected_error, monkeypatch):
    """表計算の有効化・継続配備で、直前の関数版、同一試行の本番操作と片付け、登録後の初回許可を照合し、証跡の取り違えを拒否する。"""
    import os
    import subprocess

    import yaml

    from packages.backend.src.native_activation import enabled
    from packages.infra.approval_graph_floor import deployment_identity, stamp_native_activation
    from packages.tools.ci import approval_graph_rollout as rollout
    from packages.tools.ci.lifecycle import verify_delivery

    root = tmp_path / "lambda"
    settings, output, _, env, old, off = activation_fixture(root, monkeypatch)
    old_id = {"repository": REPOSITORY, "sha": old["release_sha"], "run": 13, "attempt": 2}
    base = ["入口", "公開承認", "閲覧承認", "実ナビ", "失効", "別タブ"]
    off["lifecycle"] = {
        "sha": old["release_sha"],
        "deployment": old_id,
        "checks": base,
        "native_revisions": None,
        "users_removed": 3,
        "data_removed": True,
    }
    verify_delivery(off, old_id)
    with expected_error(ValueError, match="無効"):
        verify_delivery(off | {"native_grant": {}}, old_id)

    def observed(repository, target, *, joint, include_identity):
        assert joint and include_identity and repository == REPOSITORY
        assert target == {
            "source_sha": last["verified"]["release_sha"],
            "production_run": int(last["production_run"]),
        }
        return copy.deepcopy(last)

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(rollout, "get_proof", observed)
    deploy = tmp_path / "deploy"
    deploy.mkdir()
    (deploy / "rollback.json").write_text("{}")
    for name, config_row in settings.items():
        (deploy / (name.replace("_", "-") + ".json")).write_text(json.dumps(config_row))
    before = output.with_name("previous.json")
    before.write_text(json.dumps(old))
    last = off
    output.unlink()
    rollout.run(before, output, REPOSITORY)
    grant = json.loads(output.read_text())
    first = deployment_identity()
    assert grant["deployment"] == first and grant["proof"] == off["proof_identity"]
    assert grant["previous_api"] == old["functions"]["Api"]

    current = snapshot(4, first["sha"], FLOOR, native_spreadsheet=13)
    api = current["functions"]["Api"]
    api.update(native_release_run=14, native_release_attempt=3)
    live = {
        "verified": current,
        "production_run": "14",
        "native_grant": grant,
        "lifecycle": off["lifecycle"]
        | {
            "deployment": first,
            "sha": first["sha"],
            "native_revisions": "1" * 64,
            "checks": [*base, "表計算の公開値・集計・棒グラフ・版指定の失効"],
        },
        "proof_identity": off["proof_identity"]
        | {"run": 14, "attempt": 3, "source_sha": first["sha"], "artifact_id": 100},
    }
    verify_delivery(live, first)
    for change in (
        {"users_removed": 2},
        {"data_removed": False},
        {"checks": base},
        {"native_revisions": None},
        {"deployment": first | {"attempt": 1}},
        {"sha": old["release_sha"]},
    ):
        with expected_error(ValueError):
            verify_delivery(live | {"lifecycle": live["lifecycle"] | change}, first)
    for field, value in (("native_release_run", 15), ("native_release_attempt", 1), ("source_sha", "f" * 40)):
        broken = copy.deepcopy(live)
        broken["verified"]["functions"]["Api"][field] = value
        with expected_error(ValueError):
            verify_delivery(broken, first)
    with expected_error(ValueError):
        verify_delivery(live | {"native_grant": grant | {"proof": grant["proof"] | {"run": 14}}}, first)

    actions = yaml.safe_load((ROOT / ".github/workflows/deploy.yml").read_text())["jobs"]
    release = actions["release"]["steps"]
    assert any(
        step.get("with", {}).get("artifact-ids") == "${{ needs.deploy.outputs.versions }}" for step in release
    )
    script = next(s["run"] for s in release if s.get("name", "").startswith("同じ版"))
    check = script.split('test "$LIFECYCLE_SHA" = "$GITHUB_SHA"')[1].split("helper=")[0]
    (tmp_path / "verified-source").mkdir()
    (tmp_path / "verified-source" / "deploy").symlink_to(deploy, target_is_directory=True)
    published = tmp_path / "live-versions" / "verified.json"
    published.parent.mkdir()

    def g6(record):
        published.write_text(json.dumps(record))
        return subprocess.run(
            ["bash", "-e", "-c", check], env=os.environ | {"RUNNER_TEMP": str(tmp_path)}, check=False
        ).returncode

    assert g6(live) == 0
    for invalid in (
        off,
        live | {"production_run": "13"},
        live | {"lifecycle": live["lifecycle"] | {"users_removed": 0}},
        live | {"lifecycle": live["lifecycle"] | {"native_revisions": None}},
    ):
        assert g6(invalid) != 0

    before.write_text(json.dumps(current))
    monkeypatch.setenv("GITHUB_RUN_ID", "15")
    monkeypatch.setenv("GITHUB_SHA", "d" * 40)
    monkeypatch.setenv("VERIFIED_COMMIT", "d" * 40)
    output.unlink()
    for invalid in (
        live | {"lifecycle": live["lifecycle"] | {"checks": base}},
        live | {"native_grant": grant | {"features": config(FLOOR)}},
        live | {"verified": snapshot(5, first["sha"], FLOOR, native_spreadsheet=13)},
    ):
        last = invalid
        with expected_error(ValueError):
            rollout.run(before, output, REPOSITORY)
        assert not output.exists()
    last = live
    with expected_error(ValueError):
        rollout.authorized_native_release(settings, {"Worker": 1}, current, {}, REPOSITORY)
    with expected_error(ValueError):
        rollout.authorized_native_release(
            settings, {}, snapshot(4, first["sha"], FLOOR, native_spreadsheet=13), {}, REPOSITORY
        )
    rollout.run(before, output, REPOSITORY)
    assert json.loads(output.read_text()) == grant | {"deployment": deployment_identity()}
    stamp_native_activation(root, deploy)
    continued = env | {"FUMITSUGI_SOURCE_SHA": "d" * 40, "AWS_LAMBDA_FUNCTION_VERSION": "5"}
    assert enabled(continued, root=root) and not enabled(env, root=root)

    (deploy / "native-spreadsheet.json").write_text(json.dumps(config(FLOOR)["native_spreadsheet"]))
    with monkeypatch.context() as reset:
        reset.setenv("GITHUB_SHA", old["release_sha"])
        reset.setenv("GITHUB_RUN_ID", "13")
        reset.setenv("GITHUB_RUN_ATTEMPT", "2")
        assert g6(off) == 0
        assert g6(off | {"native_grant": grant}) != 0
