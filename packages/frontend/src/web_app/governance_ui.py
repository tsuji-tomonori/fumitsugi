from puepy import t
from session import request
from ui import (
    auto_values,
    button,
    choices,
    draw_progress,
    field,
    navigate,
    route_input,
    selected,
    state,
    value,
    words,
)


async def apply_access(key):
    await request("documents/" + key + "/access-requests", "POST", {})
    await navigate("閲覧申請")


async def vote_access(row, accept):
    await request(
        "access-requests/" + row["id"] + "/votes", "POST", {"expected": row["generation"], "accept": accept}
    )
    await navigate("閲覧申請")


def access_page():
    if not state["requests"]:
        t.p("自分の申請と担当する申請はありません。")
    for row in state["requests"]:
        with t.div(classes="panel"):
            t.h2(row["title"])
            t.p("申請者　" + row["author"])
            draw_progress(row)
            if row["can_vote"]:
                button("閲覧を承認", vote_access, row, True)
                button("閲覧を差し戻す", vote_access, row, False)
            elif row["status"] in ("再申請が必要", "差戻し") and row["author"] == state["me"]["subject"]:
                button("再申請", apply_access, row["document"])


async def choose_field(item):
    state["view"] = item


async def save_field(item):
    key = item.get("id") or value("field-key")
    await request(
        "metadata/" + key,
        "PUT",
        {"label": value("field-label"), "visibility": value("field-scope"), "expected": item.get("generation", 0)},
    )
    await navigate("メタデータ・承認設定")


async def save_policy():
    await request(
        "approval-policy",
        "PUT",
        {
            "steps": words("publish-order"),
            "access_steps": words("read-order"),
            "auto_values": selected("auto-values"),
            "expected": state["policy"]["generation"],
        },
    )
    await navigate("メタデータ・承認設定")
    state["message"] = "全体の承認経路を保存しました。"


def configuration():
    item = state["view"]
    if item is not None:
        if "id" not in item:
            field("field-key", "項目キー（半角英小文字・数字・ハイフン）")
        field("field-label", "項目名", item.get("label", ""))
        scopes = ["全員", "所属者", "所属者と上長"]
        choices("field-scope", "値を表示する相手", [(s, s) for s in scopes], item.get("visibility", "所属者"))
        button("項目を保存", save_field, item)
        return
    button("メタデータ項目を追加", choose_field, {})
    for item in state["fields"]:
        with t.div(classes="entry"):
            t.span(item["label"] + " · " + item["visibility"])
            button(item["label"] + "を設定", choose_field, item)
    with t.details(classes="panel"):
        t.summary("全体の承認経路")
        route_input("publish-order", "公開承認順", state["policy"]["steps"])
        route_input("read-order", "閲覧承認順", state["policy"]["access_steps"])
        auto_values(state["policy"])
        button("全体の経路を保存", save_policy)
