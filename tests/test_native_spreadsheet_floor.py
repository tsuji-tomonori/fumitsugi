"""両保存形式の共同互換性床と独立G6証跡。実AWSには接続しない。"""

import copy
import hashlib
import io
import json
from zipfile import ZipFile

from packages.tools.ci.native_spreadsheet_floor import FEATURES, configuration, gate, read_proof, verify_after

REPOSITORY = "fixture/fumitsugi"
FLOOR = {"version": 2, "source_sha": "a" * 40, "production_run": 11}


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
                **{name + "_format": 1 for name in FEATURES},
                **{name + "_enabled": bool(active.get(name)) for name in FEATURES},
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


def test_joint_native_floor_stages():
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
    native_live = snapshot(4, "c" * 40, FLOOR, native_spreadsheet=True)
    verify_after(native, {}, native_live)
    both = config(FLOOR, native_spreadsheet=12, approval_graph=13)
    assert gate(both, {}, native_live, activation={"approval_graph": proof(13, native_live)})[
        "enabled"
    ] == dict.fromkeys(FEATURES, True)
    both_live = snapshot(5, "d" * 40, FLOOR, approval_graph=True, native_spreadsheet=True)
    verify_after(both, {}, both_live)
    assert gate(config(FLOOR), {"Api": 2}, both_live)["floor"] == FLOOR
    # 配備全体のrelease SHAは変わっても、pinしたAPIの実版とコード元は床のまま。
    rolled = snapshot(2, FLOOR["source_sha"], FLOOR)
    rolled["release_sha"] = "e" * 40
    verify_after(config(FLOOR), {"Api": 2}, rolled)


def test_joint_native_floor_rejects_unsafe(expected_error):
    """別々の床、早すぎる活性化、床の削除・置換・旧版pin、片機能ONの切戻しを拒否する。"""
    unregistered = snapshot(2, FLOOR["source_sha"])
    registered = snapshot(3, "b" * 40, FLOOR)
    live = snapshot(4, "c" * 40, FLOOR, native_spreadsheet=True)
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
