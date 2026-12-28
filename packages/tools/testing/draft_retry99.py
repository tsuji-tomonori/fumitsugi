"""個人下書きの確定済み応答消失と再送の実通信を照合する。"""

import re
from collections import Counter

from packages.tools.testing.browser_actions import DRAFT

PUT = ("PUT", DRAFT, 200, "")
LOST = "draft-response-lost99"
REPLAY = "draft-response-replay99"
ACTIONS = {LOST: Counter({PUT: 1}), REPLAY: Counter({PUT: 2})}
FENCE = {"UPDATE doc", "UPDATE group", "UPDATE policy"}
WRITES = (
    FENCE | {"INSERT personal-draft", "INSERT personal-draft-file"},
    set(),
    FENCE | {"UPDATE personal-draft", "UPDATE personal-draft-file"},
)
DELTAS = tuple(
    sorted(("C " if item.startswith("INSERT") else "U ") + item.split()[1] for item in choices)
    for choices in WRITES
)
READS = {"SELECT doc", "SELECT group", "SELECT personal-draft"}
FIELDS = {"actor", "retry", "request", "response", "generation", "saved", "delta", "sequence"}


def query_shape(query, actor):
    if query != "" or actor != "writer":
        raise ValueError("個人下書き再送の認可主体または照会条件が不一致です。")
    return query


def checked_actions(events, checks):
    if Counter(row.get("action") for row in checks) != Counter(ACTIONS.keys()):
        raise ValueError("個人下書き再送の区間が欠落または重複しています。")
    records = {row["action"]: row for row in checks}
    phases = []
    for action, delivery, dom in (
        (LOST, ["failed"], "failure-new-input-retained"),
        (REPLAY, [200, 200], "saved-new-input-retained"),
    ):
        row = records[action]
        expected = [["PUT", DRAFT, result, ""] for result in delivery]
        if (
            set(row) != {"action", "requests", "phases", "dom"}
            or row["requests"] != expected
            or row["dom"] != dom
            or not isinstance(row["phases"], list)
            or len(row["phases"]) != len(delivery)
        ):
            raise ValueError("個人下書き再送のブラウザー応答または表示が不一致です。")
        phases.extend(row["phases"])
    actual = [event for event in events if len(event) == 7 and event[5] in ACTIONS]
    if Counter((r[5], *r[1:4], r[6]) for r in actual) != Counter(
        (action, *route) for action, routes in ACTIONS.items() for route in routes.elements()
    ) or [event[5] for event in actual] != [LOST, REPLAY, REPLAY]:
        raise ValueError("個人下書き再送のサーバー実通信が不一致です。")
    for index, (phase, event) in enumerate(zip(phases, actual, strict=True)):
        if (
            not isinstance(phase, dict)
            or set(phase) != FIELDS
            or phase["actor"] != "writer"
            or any(
                not isinstance(phase[k], str) or not re.fullmatch(r"[a-f0-9]{64}", phase[k])
                for k in ("request", "response")
            )
            or not isinstance(phase["retry"], str)
            or not re.fullmatch(r"[a-f0-9]{32}", phase["retry"])
            or type(phase["generation"]) is not int
            or type(phase["saved"]) is not int
            or type(phase["sequence"]) is not int
            or phase["generation"] != int(index == 2)
            or phase["saved"] != int(index == 2) + 1
            or phase["sequence"] <= 0
            or phase["delta"] != DELTAS[index]
        ):
            raise ValueError("個人下書き再送の確定行・認可主体・世代が不一致です。")
        writes = {q for q in event[4] if not q.startswith("SELECT ")}
        if event[0] != "workspace" or writes != WRITES[index] or not READS <= set(event[4]):
            raise ValueError("個人下書き再送の実行SQLが不一致です。")
    first, replay, next_save = phases
    if (
        any(first[key] != replay[key] for key in ("retry", "request", "response", "sequence"))
        or first["retry"] == next_save["retry"]
        or first["request"] == next_save["request"]
        or first["response"] == next_save["response"]
        or first["sequence"] != next_save["sequence"]
    ):
        raise ValueError("個人下書き再送の同一要求または変更後の再保存が不一致です。")


def report_rows(events, checks):
    checked_actions(events, checks)
    return [
        "",
        "## 個人下書きの確定済み応答消失と再送（QA-176・QA-232）",
        "",
        "|操作区間|サーバー実応答|ブラウザー到達|確定行差分|個人世代|",
        "|---|---|---|---|---|",
        f"|初回保存|200|通信失敗|{'、'.join(DELTAS[0])}|1|",
        "|同一要求の再送|200|200|なし|1|",
        f"|保存中に変更した入力の保存|200|200|{'、'.join(DELTAS[2])}|2|",
        "",
        "合成執筆者の実HTTP応答を受け取った後にブラウザーへの配送だけを中断する。"
        "再送の要求・応答ハッシュ、別IDの新入力、SQLite物理版・添付スロット・公開版・監査・原本・別執筆者の不変を照合する。実AWSは対象外。",
    ]
