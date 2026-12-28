"""構成管理・名簿・組織変更の画面操作と確定行を対応させる。"""

import json
from collections import Counter
from pathlib import Path

from packages.tools.testing.admin_actions99 import ORG

SETTINGS = ORG + Counter({("GET", "/api/approval-policy", 200, ""): 1})
ROSTER = "/api/groups/{key}/members"
FIELD = "/api/metadata/{key}"
POLICY = "/api/approval-policy"
PREVIEW = "/api/organization-changes/preview"
CHANGE = "/api/organization-changes"
ACTIONS = {
    "profile-open-first": Counter({("GET", "/api/profile", 200, ""): 1}),
    "profile-open-second": Counter({("GET", "/api/profile", 200, ""): 1}),
    "profile-update": ORG + Counter({("PUT", "/api/profile", 200, ""): 1}),
    "profile-stale": Counter({("PUT", "/api/profile", 409, ""): 1}),
    "profile-reopen": Counter({("GET", "/api/profile", 200, ""): 1}),
    "profile-contact-cancel": Counter(),
    "profile-contact": Counter({("GET", "/api/profile", 200, "contact=true"): 1}),
    "roster-first": Counter({("GET", ROSTER, 200, "offset=0&limit=21"): 1}),
    "roster-next": Counter({("GET", ROSTER, 200, "offset=20&limit=21"): 1}),
    "field-create": SETTINGS + Counter({("PUT", FIELD, 200, ""): 1}),
    "field-stale": Counter({("PUT", FIELD, 409, ""): 1}),
    "field-update": SETTINGS + Counter({("PUT", FIELD, 200, ""): 1}),
    "policy-save": SETTINGS + Counter({("PUT", POLICY, 200, ""): 1}),
    "org-preview": Counter({("POST", PREVIEW, 200, ""): 1}),
    "org-cancel": ORG,
    "org-confirm": ORG + Counter({("POST", CHANGE, 200, ""): 1}),
    "org-stale-confirm": Counter({("POST", CHANGE, 409, ""): 1, ("POST", PREVIEW, 200, ""): 1}),
    "org-denied-confirm": ORG + Counter({("POST", CHANGE, 403, ""): 1}),
}
WRITES = {
    "profile-update": {"UPDATE profile"},
    "field-create": {"INSERT field"},
    "field-update": {"UPDATE field"},
    "policy-save": {"UPDATE policy"},
    "org-confirm": {"DELETE group", "UPDATE governance", "INSERT org-audit"},
}
# A stale receipt reaches the physical fence but rolls it back; it is not a committed update.
ROLLBACK_WRITES = {("org-stale-confirm", "POST", CHANGE, 409): {"UPDATE governance"}}
# These two distinct requests must each observe current authority; one may not
# borrow the other request's recorded read-set.
REQUEST_READS = {
    ("org-stale-confirm", "POST", CHANGE, 409): {
        "SELECT governance",
        "SELECT group",
        "SELECT doc",
        "SELECT policy",
        "SELECT rule",
        "SELECT org-audit",
    },
    ("org-stale-confirm", "POST", PREVIEW, 200): {
        "SELECT governance",
        "SELECT group",
        "SELECT doc",
        "SELECT policy",
        "SELECT rule",
    },
    ("org-denied-confirm", "POST", CHANGE, 403): {"SELECT governance"},
}
READS = {
    **dict.fromkeys(
        (
            "profile-open-first",
            "profile-open-second",
            "profile-update",
            "profile-stale",
            "profile-reopen",
            "profile-contact",
        ),
        {"SELECT governance", "SELECT profile"},
    ),
    "roster-first": {"SELECT group", "SELECT profile", "SELECT governance"},
    "roster-next": {"SELECT group", "SELECT profile", "SELECT governance"},
    "field-create": {"SELECT governance", "SELECT field"},
    "field-stale": {"SELECT governance", "SELECT field"},
    "field-update": {"SELECT governance", "SELECT field"},
    "policy-save": {"SELECT governance", "SELECT policy"},
    "org-preview": {"SELECT governance", "SELECT group", "SELECT doc", "SELECT policy", "SELECT rule"},
    "org-stale-confirm": {
        "SELECT governance",
        "SELECT group",
        "SELECT doc",
        "SELECT policy",
        "SELECT rule",
        "SELECT org-audit",
    },
    "org-denied-confirm": {"SELECT governance"},
    "org-confirm": {
        "SELECT governance",
        "SELECT group",
        "SELECT doc",
        "SELECT policy",
        "SELECT rule",
        "SELECT org-audit",
    },
}
SCREENS = {key: "settings" if key.startswith(("field-", "policy-")) else "organization" for key in ACTIONS}


def query_shape(query):
    if query not in ("", "catalog=true", "offset=0&limit=21", "offset=20&limit=21", "contact=true"):
        raise ValueError("組織・設定の照会条件が未登録です。")
    return query


def delta_for(action):
    codes = {"INSERT": "C", "UPDATE": "U", "DELETE": "D"}
    return sorted(codes[verb] + " " + kind for verb, kind in map(str.split, WRITES.get(action, set())))


def checked_settings_actions(events, checks):
    actual = Counter(row.get("action") for row in checks)
    required = Counter(ACTIONS.keys())
    if actual != required:
        raise ValueError(
            "設定の操作区間が欠落または重複しています。"
            f" 欠落: {list((required - actual).elements())}、余剰: {list((actual - required).elements())}"
        )
    for row in checks:
        action = row["action"]
        if (
            set(row) != {"action", "requests", "storage_checked", "delta", "readback"}
            or row["storage_checked"] is not True
            or row["readback"] is not True
            or row["delta"] != delta_for(action)
        ):
            raise ValueError(f"設定の確定行・読み戻しが不一致です。{action}")
        actual = [r for r in events if len(r) == 7 and r[5] == action]
        if (
            Counter(tuple(x) for x in row["requests"]) != ACTIONS[action]
            or Counter((*r[1:4], r[6]) for r in actual) != ACTIONS[action]
        ):
            raise ValueError(f"設定の全通信が不一致です。{action}")
        mandatory = READS.get(action, set())
        measured = set()
        for screen, method, route, status, queries, _, _ in actual:
            if screen != SCREENS[action]:
                raise ValueError(f"設定の画面起点が不一致です。{action}")
            writes = {q for q in queries if not q.startswith("SELECT ")}
            if method == "GET" and route not in (ROSTER, "/api/profile"):
                if writes:
                    raise ValueError("自動再読込に更新が混在しています。")
                continue
            expected = ROLLBACK_WRITES.get((action, method, route, status), WRITES.get(action, set()))
            if writes != expected:
                raise ValueError(f"設定の実SQL更新が不一致です。{action}")
            if not REQUEST_READS.get((action, method, route, status), set()) <= set(queries):
                raise ValueError(f"設定の個別要求のSQL読取りが不足です。{action}")
            measured |= set(queries)
        if not mandatory <= measured:
            raise ValueError(f"設定の実SQL読取りが不足です。{action}")


def report_rows(events, checks):
    checked_settings_actions(events, checks)
    rows = [
        "",
        "## 本人プロフィール・名簿・全体設定・組織削除の操作区間（QA-131）",
        "",
        "合成利用者で本人プロフィールの保存・競合・連絡先確認、合成管理者で名簿の頁、メタデータの世代競合、全体の承認経路、削除影響の確認・取消・確定、旧確認票・権限喪失後の拒否と復帰を操作する。"
        "ブラウザーの要求全件、実SQL、SQLite確定物理行、再取得と原本不変を照合する。",
        "",
        "| 操作区間 | 画面 | 全通信 | 確定行差分 |",
        "|---|---|---|---|",
    ]
    for row in checks:
        action = row["action"]
        requests = "、".join(
            f"{m} {path} {status} {q} ×{n}" for (m, path, status, q), n in sorted(ACTIONS[action].items())
        )
        rows.append(f"|{action}|{SCREENS[action]}|{requests}|{'、'.join(row['delta']) or '不変'}|")
    rows.append(
        "連絡先は検証済み合成境界で取得しDBには保存しない。本番・実AWSには接続しない。削除は専用の参照なし合成組織のみ。全体承認経路は試験後に復元する。"
    )
    return rows


def check_browser_file(path=Path("build/evidence/browser.jsonl")):
    """通常撮影の封印前に、後段と同じ18区間の実通信・SQL・確定行を照合する。"""
    records = [json.loads(row) for row in path.read_text(encoding="utf-8").splitlines()]
    events = [row for row in records if isinstance(row, list)]
    checks = [row for row in records if isinstance(row, dict)]
    if len(events) + len(checks) != len(records) or any(len(row) not in (5, 7) for row in events):
        raise ValueError("画面通信記録の形式が不正です。")
    checked_settings_actions(events, [row for row in checks if row.get("action") in ACTIONS])


if __name__ == "__main__":
    check_browser_file()
