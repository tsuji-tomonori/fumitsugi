"""共同互換性床に登録するAPIと、配備前後の状態・同一版のG6証跡を照合する。"""

import hashlib
import io
import json
import re
from pathlib import Path
from zipfile import ZipFile

from packages.infra.approval_graph_floor import (
    FEATURES,
    GRAPH_FORMAT,
    NATIVE_READER_FORMAT,
    coordinated_configuration,
    floor_record,
    reader_contract,
)

FORMATS = {"approval_graph": GRAPH_FORMAT, "native_spreadsheet": NATIVE_READER_FORMAT}
ROOT = Path(__file__).resolve().parents[3]


def configuration(config, pins):
    floor = coordinated_configuration(config, pins)
    if floor is not None and floor["reader_contract"] != reader_contract(ROOT):
        raise ValueError("共同床の読取り契約と現在の読取り契約が一致しません。")
    return floor


def api_marker(snapshot):
    api = snapshot.get("functions", {}).get("Api", {})
    if (
        not isinstance(api.get("version"), str)
        or not re.fullmatch("[1-9][0-9]*", api["version"])
        or not isinstance(api.get("source_sha"), str)
        or not re.fullmatch("[a-f0-9]{40}", api["source_sha"])
        or not isinstance(api.get("code_sha256"), str)
        or not api["code_sha256"]
        or api.get("reader_contract") != reader_contract(ROOT)
        or any(
            type(api.get(feature + "_format")) is not int
            or api[feature + "_format"] != FORMATS[feature]
            or type(api.get(feature + "_enabled")) is not bool
            or feature + "_activation_run" not in api
            or (
                api[feature + "_enabled"]
                and (type(api[feature + "_activation_run"]) is not int or api[feature + "_activation_run"] < 1)
                or not api[feature + "_enabled"]
                and api[feature + "_activation_run"] is not None
            )
            for feature in FEATURES
        )
    ):
        raise ValueError("両保存形式に対応する公開中APIの版・コード・状態を確認できません。")
    return api


def read_proof(run, jobs, metadata, archive, *, repository, run_id, sha, include_identity=False):
    """同一G6実行・試行・公開関数証跡を、提供された検証済み素材から照合する。"""
    if (
        type(run_id) is not int
        or run.get("id") != run_id
        or run.get("head_sha") != sha
        or run.get("head_branch") != "main"
        or run.get("event") not in ("push", "workflow_dispatch")
        or run.get("status") != "completed"
        or run.get("conclusion") != "success"
        or run.get("path") != ".github/workflows/deploy.yml"
        or run.get("repository", {}).get("full_name") != repository
        or type(run.get("run_attempt")) is not int
        or run["run_attempt"] < 1
    ):
        raise ValueError("同一SHAの本番配備実行を照合できません。")
    g6 = [job for job in jobs if job.get("name") == "G6 配備・本番確認・証跡"]
    if (
        len(g6) != 1
        or g6[0].get("status") != "completed"
        or g6[0].get("conclusion") != "success"
        or g6[0].get("run_id") != run_id
        or g6[0].get("run_attempt") != run["run_attempt"]
    ):
        raise ValueError("同じ本番実行・試行のG6成功が必要です。")
    if (
        metadata.get("name") != f"live-versions-{sha}-{run['run_attempt']}"
        or metadata.get("expired") is not False
        or metadata.get("digest") != "sha256:" + hashlib.sha256(archive).hexdigest()
    ):
        raise ValueError("本番関数版証跡の名前・試行・ダイジェストが一致しません。")
    with ZipFile(io.BytesIO(archive)) as zipped:
        if zipped.namelist() != ["verified.json"]:
            raise ValueError("本番関数版証跡の構成が一致しません。")
        saved = json.loads(zipped.read("verified.json"))
    if str(saved.get("production_run")) != str(run_id) or saved.get("verified", {}).get("release_sha") != sha:
        raise ValueError("本番G6の証跡に記録した実行番号・配備SHAが一致しません。")
    if include_identity:
        if type(metadata.get("id")) is not int or metadata["id"] < 1:
            raise ValueError("本番関数版証跡の成果物番号が必要です。")
        return saved | {
            "proof_identity": {
                "repository": repository,
                "source_sha": sha,
                "run": run_id,
                "attempt": run["run_attempt"],
                "artifact_id": metadata["id"],
                "archive_sha256": hashlib.sha256(archive).hexdigest(),
            }
        }
    return saved


def stored_floor(snapshot):
    graph, native = [floor_record(snapshot.get(key + "_floor")) for key in FEATURES]
    if graph != native:
        raise ValueError("既存の共同互換性床が一致しません。配備を停止します。")
    return graph


def all_off(api):
    return all(api.get(feature + "_enabled") is False for feature in FEATURES)


def proof_matches(proof, run, snapshot):
    verified = (proof or {}).get("verified", {})
    return (
        str((proof or {}).get("production_run")) == str(run)
        and verified.get("release_sha") == snapshot.get("release_sha")
        and stored_floor(verified) == stored_floor(snapshot)
        and api_marker(verified) == api_marker(snapshot)
    )


def gate(config, pins, previous, *, registration=None, activation=None):
    """OFF対応版→共同床登録OFF→G6済みの活性化以外の経路を拒否する。"""
    floor = configuration(config, pins)
    stored = stored_floor(previous)
    if stored is not None and floor != stored:
        raise ValueError("保存済みの共同床は解除・置換できません。")
    if floor is None:
        api = previous.get("functions", {}).get("Api", {})
        if any(api.get(name + "_enabled") is True for name in FEATURES):
            raise ValueError("有効な機能の共同床を消せません。")
        return {"floor": None, "enabled": dict.fromkeys(FEATURES, False)}
    api = api_marker(previous)
    if stored is None:
        if pins or any(config[name]["enabled"] for name in FEATURES) or not all_off(api):
            raise ValueError("共同床登録は両機能OFF・切戻しなしで先に配備してください。")
        if (
            api["version"] != str(floor["version"])
            or api["source_sha"] != floor["source_sha"]
            or previous.get("release_sha") != floor["source_sha"]
            or not proof_matches(registration, floor["production_run"], previous)
        ):
            raise ValueError("同一API版・両形式対応OFFのG6証跡が必要です。")
    elif (
        int(api["version"]) < floor["version"]
        or int(api["version"]) == floor["version"]
        and api["source_sha"] != floor["source_sha"]
    ):
        raise ValueError("公開中のAPIが共同床を下回るか配備SHAが異なります。")
    for feature in FEATURES:
        if not config[feature]["enabled"]:
            continue
        if api[feature + "_enabled"] is True:
            if config[feature]["activation_run"] != api[feature + "_activation_run"]:
                raise ValueError("有効化済みのG6実行番号を変更できません。")
        else:
            if api["source_sha"] != previous.get("release_sha"):
                raise ValueError("有効化の前に、APIとサイトが同一SHAのOFF配備G6で確認済みである必要があります。")
            if not proof_matches((activation or {}).get(feature), config[feature]["activation_run"], previous):
                raise ValueError("共同床登録後の同一版G6成功を確認できません。")
    return {"floor": floor, "enabled": {name: config[name]["enabled"] for name in FEATURES}}


def verify_after(config, pins, current):
    floor = configuration(config, pins)
    if stored_floor(current) != floor:
        raise ValueError("配備後の共同床が一致しません。")
    if floor is None and "Api" in pins:
        if any(
            current.get("functions", {}).get("Api", {}).get(feature + "_enabled") is True for feature in FEATURES
        ):
            raise ValueError("未活性のはずの機能が有効です。")
        return
    api = api_marker(current)
    if any(
        api[feature + "_enabled"] is not config[feature]["enabled"]
        or api[feature + "_activation_run"] != config[feature]["activation_run"]
        for feature in FEATURES
    ):
        raise ValueError("配備後の活性状態が一致しません。")
    if floor and (
        int(api["version"]) < floor["version"]
        or int(api["version"]) == floor["version"]
        and api["source_sha"] != floor["source_sha"]
        or "Api" in pins
        and api["version"] != str(pins["Api"])
    ):
        raise ValueError("配備後のAPI版が共同床・指定版と一致しません。")
