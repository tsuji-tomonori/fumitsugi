from js import document
from puepy import t
from session import request
from ui import button, choices, field, navigate, state, value, words


def route_input(key, title, steps):
    options = [
        ("admin", "管理者"),
        ("project_leader", "所有プロジェクトのリーダー"),
        ("department", "上位部署のリーダー"),
        ("provider", "所有プロジェクトのメンバー"),
        *((g["id"], g["name"] + "のリーダー") for g in state["groups"]),
    ]
    choices(key + "-choice", title + "の担当", options)

    def append(event):
        target = document.getElementById(key)
        target.value = (str(target.value).strip() + "\n" + value(key + "-choice")).strip()

    t.button("担当を末尾に追加", type="button", on_click=append)
    field(key, title + "（上から順に1行1段。個人は person/利用者ID）", "\n".join(steps), True)


def draw_progress(item):
    t.strong(item["status"])
    if item["stages"]:
        with t.table():
            with t.thead():
                with t.tr():
                    for label in ("順番", "承認担当", "状況", "処理者"):
                        t.th(label)
            with t.tbody():
                for i, stage in enumerate(item["stages"], 1):
                    with t.tr():
                        for label in (str(i), stage["label"], stage["status"], stage["actor"] or "—"):
                            t.td(label)


async def apply_access(key):
    await request("documents/" + key + "/access-requests", "POST", {})
    await navigate("閲覧申請")


async def vote_access(row, accept):
    await request("access-requests/" + row["id"] + "/votes", "POST", {"expected": row["generation"], "accept": accept})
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
        {"steps": words("publish-order"), "access_steps": words("read-order"), "expected": state["policy"]["generation"]},
    )
    await navigate("メタデータ・承認設定")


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
        button("全体の経路を保存", save_policy)
