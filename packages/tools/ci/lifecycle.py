"""同じ配備SHAの文書操作を独立した三人で検証し、G6に渡す。"""

import json
import os
import re
import secrets
import subprocess
import sys
from contextlib import ExitStack
from pathlib import Path

import boto3

from packages.tools.ci.auth_smoke import identity, invoke
from packages.tools.ci.release import marker, native_required


def verify(observed, sha, *, native=False):
    required = ["入口", "公開承認", "閲覧承認", "実ナビ", "失効", "別タブ"]
    if native:
        required += ["表計算の公開値・集計・棒グラフ・版指定の失効"]
    if observed != {**marker(sha), "checks": required}:
        raise ValueError("本番検証のSHAまたは検査集合が一致しません。")
    return sha


def verify_delivery(proof, identity):
    """配備後と次回の配備前に同じ関数版・試行の本番操作と片付けを検査する。"""
    from packages.tools.ci.native_spreadsheet_floor import api_marker

    live = proof["verified"]
    api = api_marker(live)
    native = api["native_spreadsheet_enabled"]
    receipt = proof.get("lifecycle")
    if (
        not isinstance(receipt, dict)
        or set(receipt) != {"sha", "checks", "deployment", "data_removed", "users_removed", "native_revisions"}
        or receipt["deployment"] != identity
        or type(receipt["deployment"]["attempt"]) is not int
        or type(receipt["deployment"]["run"]) is not int
        or str(identity["run"]) != proof["production_run"]
        or identity["sha"] != live["release_sha"]
        or receipt["data_removed"] is not True
        or type(receipt["users_removed"]) is not int
        or receipt["users_removed"] != 3
    ):
        raise ValueError("同じ実行と試行のG6実測と片付けを確認できません。")
    verify({"sha": receipt["sha"], "checks": receipt["checks"]}, identity["sha"], native=native)
    revisions = receipt["native_revisions"]
    if not native:
        if revisions is not None or "native_grant" in proof:
            raise ValueError("無効な表計算に本番の書込証跡が含まれています。")
        return
    grant = proof.get("native_grant")
    if (
        not isinstance(revisions, str)
        or not re.fullmatch("[0-9a-f]{64}", revisions)
        or api["source_sha"] != identity["sha"]
        or api.get("native_release_run") != identity["run"]
        or api.get("native_release_attempt") != identity["attempt"]
        or not isinstance(grant, dict)
        or grant.get("deployment") != identity
        or grant.get("proof", {}).get("run") != api["native_spreadsheet_activation_run"]
        or grant.get("floor") != live["native_spreadsheet_floor"]
        or grant.get("previous_floor") != grant["floor"]
        or grant.get("previous_api", {}).get("native_spreadsheet_enabled") is not False
    ):
        raise ValueError("配備した表計算の二版、書込許可と実行・試行が一致しません。")


def diagnostic(stage, status, started):
    import time

    if not (directory := os.environ.get("DIAGNOSTICS")):
        return
    try:
        path = Path(directory) / (stage + ".json")
        path.write_text(
            json.dumps(
                dict(
                    stage=stage,
                    status=status,
                    sha=os.environ.get("GITHUB_SHA"),
                    run=os.environ.get("GITHUB_RUN_ID"),
                    attempt=os.environ.get("GITHUB_RUN_ATTEMPT"),
                    ms=round(1000 * (time.monotonic() - started)),
                ),
                ensure_ascii=False,
            )
        )
    except OSError:
        print("工程の保存に失敗しました。", file=sys.stderr)


def run(outputs, client, sha, *, receipt=None):
    import time

    marker(sha)
    stack = ExitStack()
    started = time.monotonic()
    try:
        observed = exercise(outputs, client, sha, stack, started)
    finally:
        begin = time.monotonic()
        failed = sys.exc_info()[0] is not None
        try:
            stack.close()
        except Exception:
            diagnostic("片付け", "失敗", begin)
            if not failed:
                raise
        else:
            diagnostic("片付け", "成功", begin)
    if receipt is not None:
        from packages.infra.approval_graph_floor import deployment_identity

        result = observed | {"deployment": deployment_identity(), "data_removed": True, "users_removed": 3}
        with receipt.open("x", encoding="utf-8") as out:
            json.dump(result, out, sort_keys=True)
    return sha


def exercise(outputs, client, sha, stack, started):
    marker(sha)
    label = "FT-" + secrets.token_hex(16)
    try:
        accounts = [stack.enter_context(identity(outputs, client)) for _ in range(3)]
    except Exception:
        diagnostic("利用者準備", "失敗", started)
        raise
    else:
        diagnostic("利用者準備", "成功", started)
        config = {
            "marker": label,
            "native": native_required(),
            "sha": sha,
            "portal": outputs["PortalUrl"],
            "origin": outputs["OriginUrl"],
            "accounts": accounts,
        }
        payload = {"marker": label, "users": [a["username"] for a in accounts]}
        revisions = None

        def cleanup():
            reply = invoke(client, outputs["TestDataCleanupFunction"], payload)
            if reply.get("removed") is not True or reply.get("native_revisions") != revisions:
                raise RuntimeError("本番検証の対象版と片付けの結果が一致しません。")

        stack.callback(cleanup)
        result = subprocess.run(
            ["node", "tests/e2e/lifecycle.cjs"],
            input=json.dumps(config),
            stdout=subprocess.PIPE,
            text=True,
            check=True,
            timeout=360,
        )
        observed = json.loads(result.stdout)
        if config["native"]:
            digest = observed.pop("native_revisions", None)
            if not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
                raise ValueError("検証した表計算の二版を確認できません。")
            revisions = digest
            payload["native"] = True
        verify(observed, sha, native=config["native"])
        return observed | {"native_revisions": revisions}


if __name__ == "__main__":
    sha = run(
        json.loads(Path(sys.argv[1]).read_text())["Fumitsugi"],
        boto3.client("lambda"),
        os.environ["GITHUB_SHA"],
        receipt=Path(sys.argv[2]) if len(sys.argv) > 2 else None,
    )
    if native_required():
        print(f"本番E2E {sha} 表計算の公開値・集計・棒グラフ・版指定の失効を確認")
        print("表計算の二版、申請中の旧値、承認済みの新版、旧版再読込と検証データの削除を照合")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
        out.write(f"lifecycle_sha={sha}\n")
