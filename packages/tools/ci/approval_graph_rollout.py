"""本番の互換性床を、既存の本番実行と現在の公開版から照合する。"""

import argparse
import hashlib
import io
import json
import os
import re
import subprocess
from pathlib import Path
from zipfile import ZipFile

from packages.infra.approval_graph_floor import (
    GRAPH_FORMAT,
    deployment_configuration,
    deployment_identity,
    floor_record,
    graph_configuration,
)


def api_marker(previous):
    api = previous.get("functions", {}).get("Api")
    if api is None:
        raise ValueError("現在のHTTP APIの公開版を特定できません。")
    if api.get("approval_graph_format") != GRAPH_FORMAT:
        raise ValueError("公開中のHTTP APIが並列承認の保存形式に対応していません。")
    if not isinstance(api.get("version"), str) or not re.fullmatch("[1-9][0-9]*", api["version"]):
        raise ValueError("現在のHTTP API版を確認してください。")
    if (
        not isinstance(api.get("source_sha"), str)
        or not re.fullmatch("[a-f0-9]{40}", api["source_sha"])
        or not isinstance(api.get("code_sha256"), str)
        or not api["code_sha256"]
        or type(api.get("approval_graph_enabled")) is not bool
    ):
        raise ValueError("公開中のHTTP APIの配備元・コード・機能状態を確認してください。")
    return api


def source_matches(api, floor):
    return (
        api["version"] == str(floor["version"])
        and api["source_sha"] == floor["source_sha"]
        and api.get("approval_graph_enabled") is False
        and isinstance(api.get("code_sha256"), str)
        and bool(api["code_sha256"])
    )


def verify_run(run, repository, floor):
    if (
        run.get("id") != floor["production_run"]
        or run.get("head_sha") != floor["source_sha"]
        or run.get("head_branch") != "main"
        or run.get("event") not in ("push", "workflow_dispatch")
        or run.get("status") != "completed"
        or run.get("conclusion") != "success"
        or run.get("path") != ".github/workflows/deploy.yml"
        or run.get("repository", {}).get("full_name") != repository
        or type(run.get("run_attempt")) is not int
        or run["run_attempt"] < 1
    ):
        raise ValueError("互換性床の同一SHAの本番配備・G6成功を確認できません。")
    return "live-versions-" + floor["source_sha"] + "-" + str(run["run_attempt"])


def verify_g6(jobs):
    completed = [job for job in jobs if job.get("name") == "G6 配備・本番確認・証跡"]
    if (
        len(completed) != 1
        or completed[0].get("status") != "completed"
        or completed[0].get("conclusion") != "success"
    ):
        raise ValueError("同じ本番実行・試行のG6ジョブが成功していません。")


def verify_archive(archive, metadata, name):
    if (
        metadata.get("name") != name
        or metadata.get("expired") is not False
        or metadata.get("digest") != "sha256:" + hashlib.sha256(archive).hexdigest()
    ):
        raise ValueError("本番関数版証跡の名前・有効期限・ダイジェストが一致しません。")
    with ZipFile(io.BytesIO(archive)) as files:
        if files.namelist() != ["verified.json"]:
            raise ValueError("本番関数版証跡の構成が一致しません。")
        return json.loads(files.read("verified.json"))


def get_proof(repository, floor, *, joint=False, include_identity=False):
    """GitHub Actionsの成功した本番実行から、ダイジェスト付きの成果物だけを取得する。"""

    def gh(*args):
        return subprocess.check_output(["gh", "api", *args], timeout=30)

    base = "repos/" + repository + "/actions/"
    run = json.loads(gh(base + "runs/" + str(floor["production_run"])))
    name = verify_run(run, repository, floor)
    job_pages = json.loads(
        gh(
            "--paginate",
            "--slurp",
            base + "runs/" + str(floor["production_run"]) + "/attempts/" + str(run["run_attempt"]) + "/jobs",
        )
    )
    jobs = [job for page in job_pages for job in page["jobs"]]
    verify_g6(jobs)
    pages = json.loads(gh("--paginate", "--slurp", base + "runs/" + str(floor["production_run"]) + "/artifacts"))
    candidates = [a for page in pages for a in page["artifacts"] if a["name"] == name and not a["expired"]]
    if len(candidates) != 1 or type(candidates[0].get("id")) is not int or candidates[0]["id"] < 1:
        raise ValueError("同じ本番実行の関数版証跡を一意に確認できません。")
    meta = candidates[0]
    raw = gh(base + "artifacts/" + str(meta["id"]) + "/zip")
    if joint:
        from packages.tools.ci.native_spreadsheet_floor import read_proof

        return read_proof(
            run,
            jobs,
            meta,
            raw,
            repository=repository,
            run_id=floor["production_run"],
            sha=floor["source_sha"],
            include_identity=include_identity,
        )
    return verify_archive(raw, meta, name)


def gate(config, pins, previous, *, proof=None, activation_proof=None):
    config = graph_configuration(config, pins)
    floor = config["floor"]
    stored = floor_record(previous.get("approval_graph_floor"))
    live = previous.get("functions", {}).get("Api") or {}
    if stored is not None and floor != stored:
        raise ValueError("保存済みの互換性床を解除・置換できません。")
    if floor is None:
        if live.get("approval_graph_enabled") is True:
            raise ValueError("並列承認が有効な配備から互換性床を消せません。")
        return {"result": "未活性", "floor": None, "enabled": False}
    api = api_marker(previous)
    if stored is None:
        # CloudFormationの自動切戻し先にも床が残るよう、まずOFFの配備で床を固定する。
        if config["enabled"]:
            raise ValueError("互換性床の登録を無効状態で先に配備・本番検証してください。")
        # 先に同じ保存形式を理解する版を機能OFFで本番検証する。
        if not source_matches(api, floor) or previous.get("release_sha") != floor["source_sha"]:
            raise ValueError("有効化前のHTTP API・サイト・切戻し床が一致しません。")
        verified = (proof or {}).get("verified") or {}
        if (
            str((proof or {}).get("production_run")) != str(floor["production_run"])
            or verified.get("release_sha") != floor["source_sha"]
            or verified.get("approval_graph_floor") is not None
            or api_marker(verified) != api
        ):
            raise ValueError("同じ公開関数版・コードの本番確認済み証跡がありません。")
        if pins:
            raise ValueError("互換性床を初めて登録する配備では切戻しを混在させないでください。")
    elif int(api["version"]) < floor["version"]:
        raise ValueError("現在のHTTP API版が互換性床を下回っています。")
    elif int(api["version"]) == floor["version"] and api.get("source_sha") != floor["source_sha"]:
        raise ValueError("互換性床の版と配備元が一致しません。")
    if config["enabled"] and api.get("approval_graph_enabled") is not True:
        verified = (activation_proof or {}).get("verified") or {}
        if (
            str((activation_proof or {}).get("production_run")) != str(config["activation_run"])
            or verified.get("release_sha") != previous.get("release_sha")
            or verified.get("approval_graph_floor") != floor
            or api_marker(verified) != api
        ):
            raise ValueError("互換性床の登録済み・無効状態の本番G6確認が必要です。")
    return {"result": "互換性床確認済み", "floor": floor, "enabled": config["enabled"]}


def verify_after(config, pins, current):
    config = graph_configuration(config, pins)
    if floor_record(current.get("approval_graph_floor")) != config["floor"]:
        raise ValueError("配備した互換性床が一致しません。")
    if config["floor"] is None and "Api" in pins:
        # 未活性の間だけ既存の旧API切戻しを許す。
        if current.get("functions", {}).get("Api", {}).get("approval_graph_enabled") is True:
            raise ValueError("未活性のはずの並列承認が有効です。")
        return
    api = api_marker(current)
    if api.get("approval_graph_enabled") is not config["enabled"]:
        raise ValueError("配備した並列承認の有効化状態が一致しません。")
    if config["floor"] and int(api["version"]) < config["floor"]["version"]:
        raise ValueError("配備したHTTP API版が互換性床を下回っています。")
    if (
        config["floor"]
        and int(api["version"]) == config["floor"]["version"]
        and api["source_sha"] != config["floor"]["source_sha"]
    ):
        raise ValueError("配備した互換性床の版と配備元が一致しません。")


def native_gate_record(config, pins, previous, proof):
    """直前OFF G6を確認した共同床から、同一配布へ引き渡す証跡を組み立てる。"""
    from packages.tools.ci.native_spreadsheet_floor import api_marker, gate, stored_floor

    identity = deployment_identity()
    api = api_marker(previous)
    if (
        api["native_spreadsheet_enabled"]
        or not config["native_spreadsheet"]["enabled"]
        or config["approval_graph"]["enabled"] is not api["approval_graph_enabled"]
        or config["approval_graph"]["activation_run"] != api["approval_graph_activation_run"]
        or pins
    ):
        raise ValueError("実本番表計算の初回有効化は単独で行ってください。")
    result = gate(config, pins, previous, activation={"native_spreadsheet": proof})
    proof_id = proof.get("proof_identity") if proof else None
    if (
        not isinstance(proof_id, dict)
        or proof_id.get("repository") != identity["repository"]
        or proof_id.get("source_sha") != previous["release_sha"]
        or proof_id.get("run") != config["native_spreadsheet"]["activation_run"]
    ):
        raise ValueError("本番表計算の直前G6と成果物の実行証跡が必要です。")
    return {
        "deployment": identity,
        "floor": result["floor"],
        "features": config,
        "previous_floor": stored_floor(previous),
        "previous_release": previous["release_sha"],
        "previous_api": api,
        "proof": proof_id,
    }


def authorized_native_release(config, pins, previous, activation, repository):
    from packages.tools.ci.lifecycle import verify_delivery
    from packages.tools.ci.native_spreadsheet_floor import api_marker, proof_matches

    api = api_marker(previous)
    identity = deployment_identity()
    active = api["native_spreadsheet_enabled"]
    if pins or api["source_sha"] != previous["release_sha"] or identity["repository"] != repository:
        raise ValueError("表計算の配備元と切戻し指定を確認してください。")
    if active:
        run_id = api.get("native_release_run")
        if type(run_id) is not int or run_id <= 0:
            raise ValueError("有効化したAPIの直前の実行が不明です。")
        proof = get_proof(
            repository,
            {"source_sha": previous["release_sha"], "production_run": run_id},
            joint=True,
            include_identity=True,
        )
    else:
        run_id = config["native_spreadsheet"]["activation_run"]
        proof = activation["native_spreadsheet"]
    if not proof_matches(proof, run_id, previous):
        raise ValueError("公開版と直前のG6本番証跡が一致しません。")
    receipt = proof["proof_identity"]
    expected = {
        "repository": repository,
        "sha": previous["release_sha"],
        "run": run_id,
        "attempt": receipt["attempt"],
    }
    verify_delivery(proof, expected)
    if not active:
        return native_gate_record(config, pins, previous, proof)

    # 直前のON版を再検証し、初回のOFF版G6に結び付いた許可だけを引き継ぐ。
    grant = proof["native_grant"]
    if grant.get("features") != config or receipt["run"] != run_id or identity["run"] == run_id:
        raise ValueError("有効化済みの設定と直前の本番検証が異なります。")
    return grant | {"deployment": identity}


def run(before, output, repository):
    from packages.tools.ci.native_spreadsheet_floor import (
        FEATURES,
        stored_floor,
    )
    from packages.tools.ci.native_spreadsheet_floor import (
        api_marker as joint_marker,
    )
    from packages.tools.ci.native_spreadsheet_floor import (
        gate as joint_gate,
    )

    pins = json.loads(Path("deploy/rollback.json").read_text())
    config = deployment_configuration(
        Path("deploy/approval-graph.json"), Path("deploy/native-spreadsheet.json"), pins
    )
    if config["native_spreadsheet"]["enabled"]:
        deployment_identity()
    previous = json.loads(before.read_text())
    floor = config["approval_graph"]["floor"]
    stored = stored_floor(previous)
    registration = get_proof(repository, floor, joint=True) if floor is not None and stored is None else None
    activation = {}
    for feature in FEATURES:
        if config[feature]["enabled"] and stored is not None and not joint_marker(previous)[feature + "_enabled"]:
            activation[feature] = get_proof(
                repository,
                {
                    "source_sha": previous["release_sha"],
                    "production_run": config[feature]["activation_run"],
                },
                joint=True,
                **({"include_identity": True} if feature == "native_spreadsheet" else {}),
            )
    result = joint_gate(config, pins, previous, registration=registration, activation=activation)
    if config["native_spreadsheet"]["enabled"]:
        result = authorized_native_release(config, pins, previous, activation, repository)
    else:
        result["previous_release"] = previous.get("release_sha")
        result["previous_api"] = previous.get("functions", {}).get("Api")
        result["target_sha"] = os.environ["GITHUB_SHA"]
    output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("before", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.before, args.output, os.environ["GITHUB_REPOSITORY"])
