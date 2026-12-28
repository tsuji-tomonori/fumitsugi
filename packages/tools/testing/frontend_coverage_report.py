"""同じ配布物を使ったブラウザー計測を、行と分岐の実行位置の和集合で集計する。"""

import argparse
import hashlib
import json
import re
import subprocess
from io import BytesIO
from pathlib import Path

from packages.tools.build_frontend import SHARED_MODELS, SOURCE
from packages.tools.testing.coverage_gate import METRICS, coverage_points, inventory, verify_file_details

SOURCE_FIELDS = ("sha", "distribution", "browser", "source_inventory", "excluded")
RUNTIME_FIELDS = ("runtime", "platform", "coverage_version", "trace_core")
DETAILS = ("executed_lines", "missing_lines", "excluded_lines", "executed_branches", "missing_branches")
LIFECYCLE_PHASES = {"publication", "request", "approval", "revocation-owner", "revocation-viewer", "returned"}
RULE_REVIEW_PHASES = {"proposed", "approved", "evaluated", "replayed"}
USAGE_PHASES = {"owner-metrics", "auditor-detail", "after-membership-move"}
EXTENDED_PHASES = {
    "approval-graph": {
        "graph-settings",
        "publication-s2",
        "publication-s1",
        "publication-s3",
        "access-s2",
        "access-s1",
        "policy-graph",
        "group-graph",
        "layer-trial",
    },
    "input-validation": {
        "selection-limit",
        "editor-limit",
        "document-route",
        "document-recovery-owner",
        "document-recovery-reader",
        "document-recovery-writer",
    },
    "role-boundaries": {"reader-role", "auditor-role", "writer-role", "reviewer-role"},
    "management-recovery": {"audit-snapshot", "rule-proposal-retry", "metadata-retry", "bulletin-preview"},
}


def valid_source(receipt):
    """版・配布物・計測対象と、計測中に配布ファイルを変えていないことを確認する。"""
    source = {key: receipt[key] for key in SOURCE_FIELDS}
    if (
        receipt.get("trace_schema") != 2
        or receipt.get("standard_build_unchanged") is not True
        or type(receipt.get("external_browser_requests")) is not int
        or receipt["external_browser_requests"] != 0
        or not re.fullmatch("[0-9a-f]{40}", source["sha"])
        or not re.fullmatch("[0-9a-f]{64}", source["distribution"])
        or not source["browser"]
        or not source["source_inventory"]
    ):
        raise ValueError("ブラウザー計測元または配布ファイルが不正です。")
    for name, entry in source["source_inventory"].items():
        path = Path(entry["source"])
        if (
            not (
                path in SHARED_MODELS
                and name == path.name
                or path.is_relative_to(SOURCE)
                and path.relative_to(SOURCE).as_posix() == name
            )
            or ".." in path.parts
            or path.suffix != ".py"
            or not re.fullmatch("[0-9a-f]{64}", entry["sha256"])
        ):
            raise ValueError("計測対象のパスまたはハッシュが不正です。")
    return source


def input_validation_observations(receipt):
    """入力検査に追加した作成復帰は、実役割とAPI応答・保存結果を局面別に照合する。"""
    error = "作成復帰の役割別HTTP・保存観測が不足または不一致です。"
    observed = receipt.get("observations")
    if not isinstance(observed, dict) or set(observed) != EXTENDED_PHASES["input-validation"]:
        raise ValueError(error)
    for phase, row in observed.items():
        if (
            not isinstance(row, dict)
            or not isinstance(row.get("route"), str)
            or not isinstance(row.get("writes"), list)
            or not all(
                isinstance(w, list)
                and len(w) == 3
                and w[0] in ("POST", "PUT", "PATCH", "DELETE")
                and isinstance(w[1], str)
                and w[1].startswith("/api/")
                and type(w[2]) is int
                and 100 <= w[2] <= 599
                for w in row["writes"]
            )
        ):
            raise ValueError(error)
        if phase in {"selection-limit", "editor-limit"}:
            if set(row) != {"route", "writes"}:
                raise ValueError(error)
            continue
        required_keys = {"route", "writes", "subject", "recoveryReads"}
        if phase != "document-route":
            required_keys.add("outcome")
        if (
            set(row) != required_keys
            or not isinstance(row["recoveryReads"], list)
            or not all(
                isinstance(read, list)
                and len(read) == 2
                and type(read[0]) is int
                and 100 <= read[0] <= 599
                and (read[1] is None or type(read[1]) is int and read[1] >= 0)
                for read in row["recoveryReads"]
            )
        ):
            raise ValueError(error)
    route = observed["document-route"]
    if (
        route["subject"] != "browser-user"
        or route["route"] != "#/workspace/{key}"
        or route["writes"] != [["PUT", "/api/documents/{key}/settings", 200], ["POST", "/api/documents", 201]]
    ):
        raise ValueError(error)
    owner = observed["document-recovery-owner"]
    reader = observed["document-recovery-reader"]
    writer = observed["document-recovery-writer"]
    if (
        owner["subject"] != "browser-user"
        or owner["route"] != "#/workspace/{key}"
        or owner["writes"] != [["POST", "/api/documents", status] for status in (503, 201, 201)]
        or owner["recoveryReads"] != [[503, None], [200, 1], [200, 1]]
        or owner["outcome"] != {"failedDelta": 0, "committedDelta": 1, "retryDelta": 0, "newDelta": 1, "posts": 3}
        or not all(type(n) is int for n in owner["outcome"].values())
        or reader["subject"] != "document-recovery-outsider"
        or reader["route"] != "#/workspace"
        or reader["writes"]
        or reader["recoveryReads"]
        or reader["outcome"]
        != {
            "createControls": 0,
            "directStatus": 403,
            "documentDelta": 0,
            "deniedPage": True,
            "projectMemberships": 0,
            "workspaceRows": 0,
            "workAvailable": False,
            "admin": False,
            "auditor": False,
        }
        or not all(
            type(reader["outcome"][k]) is int
            for k in ("createControls", "directStatus", "documentDelta", "projectMemberships", "workspaceRows")
        )
        or reader["outcome"]["deniedPage"] is not True
        or any(reader["outcome"][k] is not False for k in ("workAvailable", "admin", "auditor"))
        or writer["subject"] != "writer"
        or writer["route"] != "#/workspace"
        or writer["writes"] != [["POST", "/api/documents", 201]]
        or writer["recoveryReads"] != [[200, 0]]
        or not isinstance(writer["outcome"], dict)
        or set(writer["outcome"]) != {"deniedRows", "directStatus", "posts", "documentDelta", "retained"}
        or any(
            type(writer["outcome"][key]) is not int
            for key in ("deniedRows", "directStatus", "posts", "documentDelta")
        )
        or writer["outcome"]["directStatus"] not in (403, 404)
        or {k: writer["outcome"][k] for k in ("deniedRows", "posts", "documentDelta")}
        != {"deniedRows": 0, "posts": 1, "documentDelta": 1}
        or writer["outcome"]["retained"] is not True
    ):
        raise ValueError(error)


def snapshots(receipt):
    """ページの再読込をまたぐ保存・復元と、単一ページの記録を分ける。"""
    scope = receipt.get("scope")
    if not isinstance(scope, str) or not scope:
        raise ValueError("計測導線の識別名がありません。")
    if receipt.get("workflow") == "lifecycle":
        phases = receipt.get("phases", {})
        if set(phases) != LIFECYCLE_PHASES:
            raise ValueError("公開・閲覧承認と取消の役割別計測に不足があります。")
        return {(scope, phase): data for phase, data in phases.items()}
    if receipt.get("workflow") == "rule-review":
        phases = receipt.get("phases", {})
        if set(phases) != RULE_REVIEW_PHASES:
            raise ValueError("規程レビューの提案・承認・判定・再現の計測に不足があります。")
        return {(scope, phase): data for phase, data in phases.items()}
    if receipt.get("workflow") == "usage":
        phases = receipt.get("phases", {})
        if set(phases) != USAGE_PHASES or receipt.get("baseline_matched") is not True:
            raise ValueError("利用集計・閲覧明細の役割別計測または通常版との比較が不足しています。")
        observations = receipt.get("observations")
        move = observations.get("membershipMove") if isinstance(observations, dict) else None
        if not isinstance(move, dict):
            raise ValueError("所属異動後の利用集計・監査履歴の実観測が不足しています。")
        prior, retained, screen = move.get("auditBefore"), move.get("auditAfter"), move.get("screenKinds")
        if (
            set(move) != {"singleAffiliation", "afterMove", "auditBefore", "auditAfter", "screenKinds"}
            or move.get("singleAffiliation") != [["運搬記録の利用集計", "3", "1", "2", "1", "1"]]
            or move.get("afterMove") != [["運搬記録の利用集計", "2", "0", "0", "0", "0"]]
            or not isinstance(prior, list)
            or not all(
                isinstance(row, list) and len(row) == 3 and all(isinstance(item, str) for item in row)
                for row in prior
            )
            or retained != prior
            or screen != sorted(row[1] for row in prior)
            or screen.count("閲覧") != 2
            or screen.count("回答参照") != 1
            or sum(row[2] == "検索" for row in prior) != 1
        ):
            raise ValueError("所属異動後の利用集計・監査履歴の実観測が不足しています。")
        return {(scope, phase): data for phase, data in phases.items()}
    if receipt.get("workflow") in EXTENDED_PHASES:
        phases = receipt.get("phases", {})
        if set(phases) != EXTENDED_PHASES[receipt["workflow"]] or receipt.get("baseline_matched") is not True:
            raise ValueError("追加導線の局面または通常版との比較が不足しています。")
        if receipt["workflow"] == "input-validation":
            input_validation_observations(receipt)
        return {(scope, phase): data for phase, data in phases.items()}
    if "phases" in receipt:
        if set(receipt["phases"]) != {"saved", "restored"}:
            raise ValueError("保存・復元のどちらかの計測がありません。")
        return {(scope, phase): data for phase, data in receipt["phases"].items()}
    return {(scope, "single"): receipt}


def measured_files(snap, source_names):
    """集計値と実行・未実行の位置が一致し、ファイルに欠落や余剰がないことを確認する。"""
    rows = {
        name: {
            "summary": {metric: row.get(metric) for pair in METRICS.values() for metric in pair},
            **{key: row.get(key) for key in DETAILS},
        }
        for name, row in snap["files"].items()
    }
    inventory(rows, source_names, exact=True)
    measured = snap["measured"]
    if not measured or len(measured) != len(set(measured)) or not set(measured) <= source_names:
        raise ValueError("実行されたファイルの明細が不正です。")
    for name, row in rows.items():
        verify_file_details(name, row)
        if name not in measured and any(row["summary"][key] for key, _ in METRICS.values()):
            raise ValueError(f"未計測ファイルに実行位置があります: {name}")
    totals = {key: sum(row["summary"][key] for row in rows.values()) for pair in METRICS.values() for key in pair}
    if totals != snap["totals"]:
        raise ValueError("ブラウザー計測の合計と明細が一致しません。")
    return rows


def accumulate(aggregate, files):
    """分母の位置が同じ記録だけを重ね、同じ位置の実行を複数回数えない。"""
    for name, data in files.items():
        excluded = coverage_points(data, "excluded_lines", name)
        for metric, suffix in (("line", "lines"), ("branch", "branches")):
            ran = coverage_points(data, "executed_" + suffix, name)
            if metric == "line":
                ran -= excluded
            universe = ran | coverage_points(data, "missing_" + suffix, name)
            known, omitted, observed = aggregate.setdefault((name, metric), (universe, excluded, set()))
            if (known, omitted) != (universe, excluded):
                raise ValueError(f"計測する位置や除外が一致しません: {name} {metric}")
            observed.update(ran)


def combine(receipts):
    """ブラウザー専用の実測値を算出する。本番ゲートや単体測定の代用にはしない。"""
    if not receipts:
        raise ValueError("ブラウザー計測結果が必要です。")
    source = valid_source(receipts[0])
    combined = {}
    observed = set()
    runtime = None
    for receipt in receipts:
        if valid_source(receipt) != source:
            raise ValueError("異なる版・配布物・ブラウザー・計測対象を混ぜられません。")
        for identity, snap in snapshots(receipt).items():
            if identity in observed:
                raise ValueError("同じ導線・局面の計測が重複しています。")
            observed.add(identity)
            current = {key: snap[key] for key in RUNTIME_FIELDS}
            if (
                current["platform"] != "emscripten"
                or current["trace_core"] != "pytrace"
                or not current["runtime"]
                or not current["coverage_version"]
                or runtime is not None
                and runtime != current
            ):
                raise ValueError("ブラウザーPythonの計測環境が一致しません。")
            runtime = current
            accumulate(combined, measured_files(snap, set(source["source_inventory"])))
    files = {
        name: {
            metric: {"covered": len(combined[name, metric][2]), "total": len(combined[name, metric][0])}
            for metric in METRICS
        }
        for name in sorted(source["source_inventory"])
    }
    totals = {
        metric: {key: sum(counts[metric][key] for counts in files.values()) for key in ("covered", "total")}
        for metric in METRICS
    }
    if any(not value["total"] for value in totals.values()):
        raise ValueError("ブラウザー計測の分母がありません。")
    return {
        **source,
        "runtime": runtime,
        "production_gate": "not evaluated",
        "scope": "browser synthetic / union of executed positions, not unit coverage",
        "stages": [list(identity) for identity in sorted(observed)],
        "files": files,
        "totals": totals,
    }


def verify_checkout(result, checkout=None):
    """全計測で同じファイルを欠かしていても、確定コミットの在庫との照合で拒む。"""
    commit = result["sha"]
    git = ["git"] if checkout is None else ["git", "-C", str(checkout)]
    tracked = subprocess.check_output(
        [*git, "ls-tree", "-r", "-z", "--name-only", commit, "--", SOURCE.as_posix()]
    )
    actual = {path for path in tracked.decode().split("\0") if path.endswith(".py")}
    if (SOURCE / "native_formula.py").as_posix() in actual:
        actual.update(path.as_posix() for path in SHARED_MODELS)
    inventory = result["source_inventory"]
    sources = {entry["source"] for entry in inventory.values()}
    if not actual or actual != sources:
        raise ValueError("計測対象が確定コミットの配布Pythonと一致しません。")
    requests = "".join(f"{commit}:{entry['source']}\n" for entry in inventory.values())
    stream = BytesIO(
        subprocess.check_output([*git, "cat-file", "--batch=%(objecttype) %(objectsize)"], input=requests.encode())
    )
    for entry in inventory.values():
        path = entry["source"]
        header = re.fullmatch(rb"blob ([0-9]+)\n", stream.readline())
        if not header:
            raise ValueError(f"確定コミットのファイルを取得できません: {path}")
        content = stream.read(int(header[1]))
        if stream.read(1) != b"\n" or hashlib.sha256(content).hexdigest() != entry["sha256"]:
            raise ValueError(f"確定コミットと計測対象のハッシュが不一致です: {path}")
    if stream.read():
        raise ValueError("確定コミットの一括取得に余分なデータがあります。")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("receipts", type=Path, nargs="+")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = combine([json.loads(path.read_text(encoding="utf-8")) for path in args.receipts])
    verify_checkout(result)
    with args.output.open("x", encoding="utf-8") as report:
        json.dump(result, report, ensure_ascii=False, indent=2)
        report.write("\n")
