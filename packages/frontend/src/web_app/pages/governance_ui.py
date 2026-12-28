from apis.session import ResourceUnavailable, StaleDecision, request
from components.approval_ui import route_value, selected_stage, stage_selection
from components.ui import (
    auto_values,
    button,
    choices,
    copy_link,
    draw_progress,
    field,
    link,
    navigate,
    render,
    route_input,
    selected,
    state,
    value,
)
from js import window
from puepy import t
from routing.navigation import access_detail_available, address


async def apply_access(key):
    await request("documents/" + key + "/access-requests", "POST", {})
    await navigate("閲覧申請")


async def refresh_stale_access(row):
    row["actions_stale"] = True
    row["can_vote"] = row["can_revoke"] = False
    try:
        await navigate("閲覧申請")
    except Exception:
        render()
        raise
    state["message"] = "申請状態または操作権限が変わりました。最新の申請を表示しました。"


async def withdraw_access(row):
    try:
        await request("access-requests/" + row["id"] + "/withdrawal", "POST", {"expected": row["generation"]})
    except (StaleDecision, ResourceUnavailable) as _:
        await refresh_stale_access(row)
        return
    await navigate("閲覧申請")
    state["message"] = "閲覧申請を取り下げました。"


async def vote_access(row, accept):
    try:
        await request(
            "access-requests/" + row["id"] + "/votes",
            "POST",
            {
                "expected": row["generation"],
                "accept": accept,
                "reason": None if accept else value("reason-" + row["id"]).strip() or None,
                **selected_stage(row, "access-stage-" + row["id"]),
            },
        )
    except (StaleDecision, ResourceUnavailable) as exc:
        row["can_vote"] = False
        try:
            await navigate("閲覧申請")
        except Exception:
            render()
            raise
        state["message"] = (
            "承認権限が変わりました。最新の承認状況を表示しました。"
            if isinstance(exc, ResourceUnavailable)
            else "他の担当者が更新しました。最新の承認状況を表示しました。"
        )
        return
    await navigate("閲覧申請")


async def revoke(row):
    try:
        await request("access-requests/" + row["id"] + "/revocation", "POST", {"expected": row["generation"]})
    except (StaleDecision, ResourceUnavailable) as _:
        await refresh_stale_access(row)
        return
    await navigate("閲覧申請")
    state["message"] = "閲覧承認を取り消しました。"


def access_page():
    if not state["requests"]:
        t.p("自分の申請と担当する申請はありません。")
    pending = [row for row in state["requests"] if row["can_vote"]]
    others = [row for row in state["requests"] if not row["can_vote"]]
    for label, rows in (("自分の承認待ち", pending), ("申請と処理履歴", others)):
        if rows:
            t.h2(f"{label}（{len(rows)}件）")
        for row in rows:
            access_card(row)


def reveal_revocation_focus(event):
    # Tab 移動で scroll-margin を考慮しない環境でも、枠が欠ける分だけスクロールする。
    target = event.target
    if not target.matches(":focus-visible"):
        return
    rect = target.getBoundingClientRect()
    style = window.getComputedStyle(target)
    margin = window.parseFloat(style.outlineWidth) + window.parseFloat(style.outlineOffset) + 1
    if rect.bottom + margin > window.innerHeight:
        window.scrollBy(0, rect.bottom + margin - window.innerHeight)
    elif rect.top < margin:
        window.scrollBy(0, rect.top - margin)


def access_card(row):
    with t.div(classes="panel"):
        t.h2(row["title"])
        if access_detail_available(row["status"]):
            link("この閲覧承認を開く", address("閲覧申請", row["id"]))
            button("閲覧承認の件名とリンクをコピー", copy_link, row["title"], "閲覧申請", row["id"])
        t.p("申請者　" + row["author"])
        draw_progress(row, access_title=row["title"])
        if row.get("can_revoke"):
            with t.details(classes="access-revocation", on_focusin=reveal_revocation_focus):
                t.summary("閲覧承認の取消")
                t.p(row["author"] + " のこの文書に対する閲覧承認を取り消します。")
                button("取消を確定", revoke, row, style="danger")
        if row.get("decision"):
            t.p("差戻し理由　" + row["decision"]["reason"])
        if (
            row["status"] == "承認待ち"
            and row["author"] == state["me"]["subject"]
            and not row.get("actions_stale")
        ):
            button("閲覧申請を取り下げる", withdraw_access, row)
        if row["can_vote"]:
            stage_selection(row, "access-stage-" + row["id"], {g["id"]: g["name"] for g in state["groups"]})
            reason_key = "reason-" + row["id"]
            field(reason_key, "差戻し理由", count_characters=True)
            t.p(
                "文字数の上限を確認してください。",
                id="validation-for-" + reason_key,
                classes="required",
                hidden=True,
                data_inline_validation="true",
                data_required_hint="文字数の上限を確認してください。",
            )
            button("閲覧を承認", vote_access, row, True, style="primary")
            button("閲覧を差し戻す", vote_access, row, False, validate_inline=reason_key)
        elif (
            row["status"] in ("再申請が必要", "差戻し", "取消済み", "取下げ")
            and row["author"] == state["me"]["subject"]
        ):
            button("再申請", apply_access, row["document"])


async def choose_field(item):
    state["view"] = item


async def save_field(item):
    key = item.get("id") or value("field-key").strip()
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
            "steps": route_value("publish-order"),
            "access_steps": route_value("read-order"),
            "auto_values": selected("auto-values"),
            "expected": state["policy"]["generation"],
        },
    )
    await navigate("メタデータ・承認設定")
    state["message"] = "全体の承認経路を保存しました。"


def configuration():
    item = state["view"]
    if item is not None:
        with t.div(classes="panel", data_edit="true"):
            if "id" not in item:
                field(
                    "field-key",
                    "項目キー（英小文字で始め、英小文字・数字・ハイフンを使用）",
                    count_characters=True,
                )
            field("field-label", "項目名", item.get("label", ""), required=True, count_characters=True)
            scopes = ["全員", "所属者", "所属者と上長"]
            choices(
                "field-scope",
                "値を表示する相手",
                [(s, s) for s in scopes],
                item.get("visibility", "所属者"),
            )
            button(
                "項目を保存", save_field, item, style="primary", validate=True, cancel=True, preserve_on_error=True
            )
        return
    button("メタデータ項目を追加", choose_field, {})
    for item in state["fields"]:
        with t.div(classes="entry"):
            t.span(item["label"] + " · " + item["visibility"])
            button(item["label"] + "を設定", choose_field, item)
    with t.details(classes="panel", data_edit="true", data_collapse_on_cancel="true"):
        t.summary("全体の承認経路")
        route_input("publish-order", "公開承認順", state["policy"]["steps"])
        route_input("read-order", "閲覧承認順", state["policy"]["access_steps"])
        auto_values(state["policy"])
        button("全体の経路を保存", save_policy, style="primary", cancel=True, validate=True)
