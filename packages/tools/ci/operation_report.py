"""SQLと同区間で確認した行・項目・返却を工程、操作、経路から逆引きする。"""

import json
from collections import defaultdict

from packages.tools.ci.obligation_scope import digest, load, unique
from packages.tools.design_docs import save
from packages.tools.testing import operation_contract
from packages.tools.testing.record_fields import FIELDS, REFERENCES

API = "packages.backend.src.api.handler"
ENCODER = "handler.handler"
EXTERNAL = {
    "packages.backend.src.directory.provision": "認証ディレクトリへの招待と確認",
    "packages.backend.src.browser_session.handler": "本人確認とセッションの発行",
    "packages.backend.src.operations.notify": "障害通知の外部配送",
    "packages.backend.src.outbox.dispatch": "外部キューへの送信",
    "packages.backend.src.worker.migrate": "DDLと権限設定。業務行へのCRUDは許可しない",
    "index.handler": "検証用の認証利用者の作成と削除",
    ENCODER: "分離した配布物での埋め込み推論",
}
JOB = {"SELECT doc", "SELECT outbox", "SELECT rev", "INSERT index", "INSERT notice", "DELETE outbox"}
CLEANUP = {"SELECT " + kind for kind in ("doc", "access", "audit", "group", "rev")} | {
    "DELETE " + kind
    for kind in ("doc", "access", "audit", "audit-trace", "group", "rev", "outbox", "notice", "index")
}
STACK = {
    "consume": JOB,
    "process": JOB,
    "recover": {"SELECT outbox", "UPDATE outbox"},
    "cleanup": CLEANUP,
    "verification": CLEANUP,
}
WORKERS = {
    "packages.backend.src.worker.consume": "consume",
    "packages.backend.src.worker.process": "process",
    "packages.backend.src.outbox.recover": "recover",
    "packages.backend.src.verification_cleanup.handler": "verification",
}
VERBS = ("SELECT", "INSERT", "UPDATE", "DELETE")


def handlers(graph):
    inventory = graph["inventory"]["handlers"]
    registered = graph["reverse"]["executed_handler"]
    if inventory.keys() != {API} | EXTERNAL.keys() | WORKERS.keys() or registered.keys() != inventory.keys() - {
        ENCODER
    }:
        raise ValueError("非HTTP・配備入口の登録または実行が不足しています。")
    observed = defaultdict(set)
    for event in graph["observations"].values():
        for name, verb, kind in event["entry_sql"]:
            if name != "api":
                observed[name].add(f"{verb} {kind}")
    if observed != STACK:
        raise ValueError("非HTTPの必須SQL欠落または禁止SQLの発行です。")
    rows = {}
    for name, entry in inventory.items():
        row = {"condition": entry["condition"], "witnesses": registered.get(name, [])}
        if name == API:
            row.update(delegates=sorted(graph["inventory"]["routes"]))
        elif name in EXTERNAL:
            row.update(allowed=[], reason=EXTERNAL[name])
        else:
            row.update(allowed=sorted(observed[WORKERS[name]]))
        rows[name] = row
    return rows


def matrix(graph, cases):
    data = graph["inventory"]
    if set(FIELDS) != data["kinds"].keys():
        raise ValueError("保存種別と許可項目の分母が異なります。")
    [case] = data["claims"]["QA-114"]["cases"]
    evidence = graph["observations"]
    if {node for node, evt in evidence.items() if evt["operation_contract"]} != {case}:
        raise ValueError("操作別CRUDの実測ケースが一致しません。")
    [raw] = evidence[case]["operation_contract"]
    expected = {label: digest(row) for label, row in cases.items()}
    if json.loads(raw, object_pairs_hook=unique) != expected:
        raise ValueError("操作別CRUDの実測に欠落・差し替えがあります。")
    all_pairs = {f"{verb} {kind}" for verb in VERBS for kind in FIELDS}
    groups = defaultdict(list)
    for name, row in cases.items():
        method, path, status = row["write"]["route"]
        observed = set(row["write"]["mutations"]) | {"SELECT " + k for k in row["reads"]}
        if not observed or not observed <= all_pairs or row["write"]["commit"] != (status < 400):
            raise ValueError("未登録の読書きまたは確定・拒否区分の不一致です。")
        groups[f"{method} {path}"].append((name, status, observed))
    if groups.keys() != data["routes"].keys() | {"WORKER consume", "WORKER cleanup"}:
        raise ValueError("HTTP経路・非同期経路に過不足があります。")
    result = {}
    for name, rows in groups.items():
        successes = [observed for _, status, observed in rows if status < 300]
        if not successes:
            raise ValueError(f"成功経路が未観測です。{name}")
        required = set.intersection(*successes)
        allowed = set.union(*successes)
        result[name] = {
            "required": sorted(required),
            "optional": sorted(allowed - required),
            "prohibited": sorted(all_pairs - allowed),
            "success": [label for label, status, _ in rows if status < 300],
            "rejections": {label: sorted(observed) for label, status, observed in rows if status >= 400},
        }
    return result


def write(out, graph, encoder):
    spec = load(operation_contract.SPEC)
    cases = operation_contract.inventory(spec, load(operation_contract.WRITES)["audit-trace"])
    routes = matrix(graph, cases)
    functions = handlers(graph)
    functions[ENCODER]["coverage"] = encoder
    summary = {
        "source": graph["source"],
        "attempt": graph["attempt"],
        "claim": "QA-114",
        "routes": routes,
        "handlers": functions,
        "cases": cases,
        "schemas": FIELDS,
        "references": REFERENCES,
        "columns": spec["columns"],
    }
    (out / "operation-contract.json").write_text(
        json.dumps(summary, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
    )
    lines = [
        "# 操作別の読取・書込・返却",
        "",
        f"対象版 `{graph['source']['sha']}`　実行 {graph['source']['run']}　試行 {graph['attempt']}",
        "",
        f"HTTP {len(graph['inventory']['routes'])} 操作、非同期を含む {len(cases)} 工程、{len(FIELDS)} 種別。",
        "",
        "合成SQLiteで操作前の別接続から作った複製と照合する。実DSQL・外部配送の結果は範囲外。IDは準備・生成工程の名前で示す。",
        "必須は各成功工程で共通、許可は成功工程により異なる操作。その他は禁止。拒否時は別に読書きと巻戻しを照合し、工程ごとの列・対象行・返却・同値更新の件数を固定する。",
        "",
        "[工程別の義務・読取列・禁止一覧](operation-contract.json) ・ [QA-114](obligations.md#qa-114)",
        "",
    ]
    for name, row in sorted(routes.items()):
        lines.extend(
            [
                f"## {name}",
                "",
                "- 必須　" + ("、".join(row["required"]) or "なし"),
                "- 条件付き　" + ("、".join(row["optional"]) or "なし"),
                "- 成功工程　" + "、".join(row["success"]),
                "- 拒否工程　" + ("、".join(row["rejections"]) or "なし"),
                "",
            ]
        )
    for name, row in functions.items():
        lines.append(
            f"- `{name}` {row['condition']}　"
            + (row.get("reason") or "、".join(row.get("allowed", [])) or "HTTP操作へ委譲")
        )
    save(out / "operation-contract.md", lines)
