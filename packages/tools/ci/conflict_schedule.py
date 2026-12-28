"""単独の業務規則から二者の確定順、再認可と版・副作用を導く。"""

import json
from collections import defaultdict

from packages.tools.ci.obligation_scope import digest, unique
from packages.tools.design_docs import save

PAIRS = {
    "admin": ("demote", "disable"),
    "move": ("transfer", "disable"),
    "epoch": ("transfer", "grant"),
    "publish": ("publish", "resend-publish"),
    "grant": ("grant", "resend-grant"),
    "search": ("search", "cancel"),
    "quote": ("quote", "cancel"),
    "worker": ("worker", "cancel"),
}
SYNC = {
    "SELECT": "read",
    "INSERT": "write",
    "UPDATE": "write",
    "DELETE": "write",
    "COMMIT": "commit",
    "ROLLBACK": "rollback",
}
NODE = "tests/test_conflict_schedules.py::test_conflict_orders"
LOSS = "tests/test_conflict_schedules.py::test_response_loss"
BOUNDARY = "tests/test_conflict_schedules.py::test_external_boundary"


def phases(session, sequence):
    return [[session, key] for key in sequence.split()]


def steps(name, reverse):
    if name.startswith("lost-"):
        return phases("original", "read decide write commit lost") + phases(
            "resend", "read reauthorize rollback reject-409"
        )
    if name in {"search", "quote", "worker"}:
        cancel = phases("cancel", "read decide write commit reply")
        fresh = phases("latest", "read decide rollback reauthorize commit reply")
        if name == "worker":
            process = phases("worker", "read decide write commit lost")
            return (
                (cancel + process if reverse else process + cancel)
                + phases("redelivery", "read decide commit reply")
                + fresh
            )
        start = phases("lookup", "read decide")
        audit = "write " if name == "quote" and not reverse else ""
        final = phases("lookup", f"rollback reauthorize {audit}commit reply")
        return start + (cancel + final if reverse else final + cancel) + fresh
    result = phases("A", "read decide") + phases("B", "read decide")
    result += phases("A", "write commit reply") + phases("B", "write rollback busy-snapshot")
    if (name == "epoch" and reverse) or (name == "move" and not reverse):
        outcome = "write commit reply"
    else:
        outcome = "rollback reject-403" if name in ("admin", "move") else "rollback reject-409"
    return result + phases("retry", "read reauthorize " + outcome)


def outcome(case, reverse):
    name = case.removeprefix("lost-")
    moved = name == "epoch" or (name == "move" and not reverse)
    disabled = name == "move" or (name == "admin" and reverse)
    published = name == "publish"
    granted = name == "grant" or (name == "epoch" and reverse)
    canceled = name in ("search", "quote", "worker")
    admins = ["operator", "other"]
    if disabled:
        admins.remove("operator")
    elif name == "admin":
        admins.remove("other")
    events = steps(case, reverse)
    versions = defaultdict(list)
    audit = []
    notifications = []
    extra = {}

    def bump(kind, start=1, inc=1):
        versions[kind].append([start, start + inc])

    if moved or name in ("admin", "move"):
        bumps = int(moved) + 2 * int(disabled or name == "admin")
        bump("governance", 1, bumps)
        for _ in range(int(moved) + int(disabled or name == "admin")):
            bump("org-audit", 0)
    if disabled:
        bump("profile")
    if moved:
        bump("group")
    if published or canceled or granted or disabled or name == "admin":
        bump("policy", 0)
    if moved or published or canceled or granted:
        increments = int(moved) + int(published or canceled or granted)
        bump("doc", 1, increments)
        bump("group", 1, increments)
    if published or granted or canceled:
        bump("group")
    if published:
        audit.extend(["公開", "承認"])
        bump("rev")
        bump("outbox", 0)
        notifications.append(["outbox", "r5"])
    if granted or canceled:
        bump("access")
        audit.append("閲覧承認取消" if canceled else "閲覧承認")
    if name in ("search", "quote"):
        extra.update(hits=[] if reverse else [["doc", "r5"]], latest=[])
        if name == "quote" and not reverse:
            audit.append("回答参照")
    if name == "worker":
        bump("outbox", 1, -1)
        for kind in ("index", "notice"):
            bump(kind, 0)
            notifications.append([kind, "r5"])
        extra.update(duplicate=False, latest=[])
    if case.startswith("lost-"):
        extra.update(duplicate=False)
    for _ in audit:
        bump("audit", 0)
        bump("audit-trace", 0)
    return dict(
        events=events,
        connections=len({slot for slot, _ in events}),
        unchanged=True,
        changes={k: len(v) for k, v in versions.items()},
        versions={k: sorted(v) for k, v in versions.items()},
        audit=sorted(audit),
        admins=admins,
        disabled=["operator"] if disabled else [],
        sequence=5 + int(moved or published),
        parent="destination" if moved else None,
        epoch=3 + int(moved),
        published="r5",
        generation=4 + int(canceled or granted),
        status="取消済み" if canceled else ("承認待ち" if name == "epoch" and not granted else "承認済み"),
        notifications=notifications,
        **extra,
    )


def validate(name, reverse, record):
    if (name not in PAIRS and (name not in ("lost-grant", "lost-publish") or reverse)) or type(
        reverse
    ) is not bool:
        raise ValueError("競合の組と順序が未登録です。")
    required = outcome(name, reverse)
    observed = {k: v for k, v in record.items() if k != "sql"}
    if digest(required) != digest(observed):
        diff = [k for k in required if required[k] != observed.get(k)]
        raise ValueError(f"競合の順序、応答、再送または確定行が不一致です。{name} {diff}")
    trace = []
    for slot, verb in record["sql"]:
        if verb in {"BEGIN", "PRAGMA", "CREATE"}:
            continue
        if verb not in SYNC:
            raise ValueError("未登録の同期点です。")
        point = [slot, SYNC[verb]]
        if point not in trace:
            trace.append(point)
    if trace != [step for step in required["events"] if step[1] in SYNC.values()]:
        raise ValueError("SQLの同期点が実測されていません。")
    return observed


def write(out, graph):
    required = {f"{NODE}[{name}-{int(reverse)}]": (name, reverse) for name in PAIRS for reverse in (False, True)}
    required.update({f"{LOSS}[{name}]": ("lost-" + name, False) for name in ("publish", "grant")})
    events = graph["observations"]
    if {key for key, e in events.items() if e["conflict_case"]} != required.keys():
        raise ValueError("競合再生の実行原本に過不足があります。")
    rows = {}
    for case, (name, reverse) in required.items():
        [raw] = events[case]["conflict_case"]
        record = json.loads(raw, object_pairs_hook=unique)
        validate(name, reverse, record)
        rows[case] = dict(name=name, reverse=reverse, item=events[case]["item"], record=record)
    [raw] = events[BOUNDARY]["external_boundary"]
    boundary = json.loads(raw, object_pairs_hook=unique)
    if boundary != {
        "sqlstate": "40001",
        "status": 409,
        "retry_limit": 1,
        "simulated_deliveries": 2,
        "external_atomic": False,
    }:
        raise ValueError("外部送信または模擬競合の扱いが一致しません。")
    (out / "conflicts.json").write_text(
        json.dumps(
            dict(source=graph["source"], attempt=graph["attempt"], cases=rows, boundary=boundary),
            ensure_ascii=False,
            sort_keys=True,
        )
        + "\n"
    )
    lines = [
        "# 二者の確定順と応答消失",
        "",
        f"対象版 `{graph['source']['sha']}`　実行 {graph['source']['run']}　試行 {graph['attempt']}",
        "",
        "SQLiteの独立接続で読取時点を固定。書込み競合の実験では遅延トランザクションを使い、古い読取点の拒否後に新しい取引で一度だけ再認可する。",
        "応答消失は確定後の合成障害。検索・回答と再配信は実際の処理を実行する。外部キューは二重送信があり得る。SQLSTATE 40001 は模擬であり実DSQLの計測を含めない。",
        "再送上限はこの検査での1回。利用者の再操作や外部配信全体の上限ではない。",
        "",
        "[各接続のSQL・同期点・物理版・監査・通知](conflicts.json)",
        "",
    ]
    for case, row in rows.items():
        lines.append(
            f"- [{case}]({row['item']})　接続 {row['record']['connections']}　同期点 {len(row['record']['events'])}"
        )
    save(out / "conflicts.md", lines)
