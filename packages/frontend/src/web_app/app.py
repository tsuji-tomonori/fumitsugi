"""ポータル画面。

入出力：利用者の入力とAPI応答から文書・承認画面を描画する。
副作用：ブラウザーの表示を更新し、業務操作をAPIに送信する。
"""

import asyncio

from actions.reader_ai import reader_panel, select_citation
from apis.session import (
    ResourceUnavailable,
    ServiceUnavailable,
    StaleDecision,
    bind_session,
    callback,
    current_access,
    login,
    logout,
    request,
    store,
)
from components.shell import banner, close_search, header, location, sidebar
from components.ui import (
    allow_leave,
    app,
    button,
    choices,
    citation,
    copy_link,
    field,
    history_index,
    link,
    mark_dirty,
    perform,
    render,
    section_pager,
    state,
    validation,
    value,
    visit,
)
from js import document, window
from pages.governance_ui import access_page, apply_access, configuration
from pages.reader import reader, resume_reader
from pages.review_ui import reviews
from pages.workspace import attachment_list, content, edit_page, organizations
from puepy import Page, t
from pyodide.ffi import create_proxy
from pyodide.http import pyfetch
from routing.navigation import access_detail_available, address, document_page
from runtime.dashboard_inputs import filter_errors
from runtime.guide import GUIDES
from runtime.reader_state import clear_reader_chat, refresh_visible_results


def guides():
    for role, steps in GUIDES.items():
        if role == "管理者" and not state["me"]["admin"]:
            continue
        if role == "監査担当" and not (state["me"]["auditor"] or state["me"]["admin"]):
            continue
        with t.details(classes="panel", open=role == state.get("guide_role")):
            t.summary(role)
            with t.ol():
                for page, key, text in steps:
                    if page not in {p for pages in state["sections"].values() for p in pages}:
                        continue
                    with t.li(data_step=key):
                        t.p(text)
                        for mode in ("light", "dark"):
                            prefix = f"/guide-images/{key}-{mode}"
                            with t.div(classes="guide-shot guide-" + mode):
                                with t.a(href=prefix + "-original.png", target="_blank", rel="noopener"):
                                    t.img(
                                        src=prefix + "-original.png",
                                        alt=page + "の実画面を原寸表示",
                                        loading="lazy",
                                    )
                                with t.details():
                                    t.summary("赤枠で操作箇所を見る")
                                    t.img(src=prefix + "-marked.png", alt=page + "の操作箇所", loading="lazy")
                        link(page + "を開く", address(page))


async def authenticate():
    login(state["config"])


async def signout():
    await logout(state["config"])


async def filter_documents():
    tag = value("metadata-filter") if document.getElementById("metadata-filter") else ""
    await visit(address("文書", tag=tag, q=value("search"), shelf=state.get("shelf"), space=state.get("space")))


async def example_question():
    state.update(query="復旧の手順を教えてください", result=None)


async def ask():
    query = value("question")
    state["query"] = query
    state["result"] = None
    try:
        state["result"] = await asyncio.wait_for(request("answers", "POST", {"query": query}), timeout=25)
    except (TimeoutError, ValueError) as exc:
        render()
        if isinstance(exc, TimeoutError):
            raise ValueError("回答が時間内に届きませんでした。再度お試しください。") from exc
        raise


async def show_event(trace):
    state["history_detail"] = None
    state["history_detail"] = await request("activity/" + trace + "?scope=" + state["history_scope"])


async def contact_operations(trace, scope=None, proof=None):
    await request(
        "activity/" + trace + "/inquiries?scope=" + (scope or state["history_scope"]), "POST", answer_proof=proof
    )
    state["message"] = "要求IDで問い合わせを受け付けました。"


async def show_inquiries():
    await visit(address("操作履歴", board="すべて"))


def restore_ticket_draft(field_id, draft):
    """再取得後も回答できる場合に限り、同じ欄に入力とフォーカスを戻す。"""
    if draft and (reply := document.getElementById(field_id)):
        reply.value = draft
        reply.focus()


async def update_ticket(row, action):
    """問い合わせを更新し、失敗時は再取得できた状態と未送信の入力を保つ。"""
    key = row["id"]
    field_id = "reply-" + key
    draft = str(document.getElementById(field_id).value) if action == "回答" else ""
    command = {"action": action, "expected": row["generation"]}
    if action == "回答":
        command["answer"] = draft.strip()
        if not command["answer"]:
            raise ValueError("回答を入力してください。")
    try:
        accepted = await request("inquiry-threads/" + key, "POST", command)
    except Exception as failure:
        try:
            state["inquiries"] = await request("inquiry-threads")
        except Exception:
            current_access()
            if isinstance(failure, ResourceUnavailable):
                state["inquiries"] = [item for item in state["inquiries"] if item["id"] != key]
                render()
            elif isinstance(failure, StaleDecision):
                state["inquiries"] = [
                    {**item, "actions": []} if item["id"] == key else item for item in state["inquiries"]
                ]
                render()
        else:
            fresh = next((item for item in state["inquiries"] if item["id"] == key), None)
            if (
                draft
                and fresh
                and fresh["generation"] == row["generation"] + 1
                and fresh["status"] == "回答済み"
                and fresh["assignee"] == state["me"]["subject"]
                and fresh["answer"] == command["answer"]
            ):
                state.update(message="一覧で回答の登録を確認しました。", inquiry_result_focus=key)
                return
            render()
        restore_ticket_draft(field_id, draft)
        raise
    try:
        state["inquiries"] = await request("inquiry-threads")
    except Exception:
        current_access()
        state["inquiries"] = [accepted if item["id"] == key else item for item in state["inquiries"]]
        state["message"] = "操作は受け付けました。一覧全体の再取得に失敗しました。"
    else:
        if draft:
            state["message"] = "回答を登録しました。"
    state["inquiry_result_focus"] = key


def task_board():
    from datetime import datetime, timezone

    from routing.navigation import board_page, elapsed

    rows = state["inquiries"]
    if rows is None:
        return
    selection = state["board"]
    pending = "1" if state["board_pending"] else ""
    cards, counts, number, last = board_page(
        rows, state["review_work"], state["access_work"], selection, state["number"], pending=bool(pending)
    )
    t.h2("承認待ち" if pending else "自分のタスク", id="task-board-heading", tabindex="-1")
    with t.nav(classes="row", aria_label="タスクの絞り込み"):
        for label, count in counts.items():
            link(
                f"{label}（{count}）",
                address("操作履歴", board=label, pending=pending),
                current=label == selection,
            )
    if not cards:
        t.p("該当するタスクはありません。")
    observed = datetime.now(timezone.utc)
    for kind, row in cards:
        with t.div(classes="panel", data_ticket=row["id"]):
            heading = {"id": "inquiry-outcome-" + row["id"], "tabindex": "-1"} if kind == "問い合わせ" else {}
            t.h3(kind + " ・ " + row["status"], **heading)
            t.p("申請者　" + row["author"] + "　担当　" + (row.get("assignee") or "未割当"))
            if row.get("time"):
                t.small("受付　" + audit_time(row["time"]) + "　" + elapsed(row["time"], observed))
            if kind == "閲覧承認" and not access_detail_available(row["status"]):
                t.p(row["title"])
                continue
            if kind != "問い合わせ":
                t.p(row["next_action"])
                link(row["title"], address("閲覧申請" if kind == "閲覧承認" else "編集・承認", row["id"]))
                continue
            t.small("要求ID　" + row["trace"])
            if row["answer"]:
                t.p(row["answer"])
            if row["history"]:
                with t.details():
                    t.summary("対応履歴")
                    for item in row["history"]:
                        t.p(audit_time(item["time"]) + "　" + item["actor"] + "　" + item["operation"])
            for action in row["actions"]:
                if action == "回答":
                    field("reply-" + row["id"], "回答", count_characters=True)
                    t.p(
                        "回答を入力してください。",
                        id="validation-for-reply-" + row["id"],
                        classes="required",
                        hidden=True,
                        data_inline_validation="true",
                        data_required_hint="回答を入力してください。",
                    )
                label = {
                    "引受": "担当する",
                    "引継": "担当を引き継ぐ",
                    "回答": "回答を送る",
                    "確認": "回答を確認して完了",
                }[action]
                button(
                    label,
                    update_ticket,
                    row,
                    action,
                    element_id="inquiry-action-" + row["id"] + "-" + action,
                    validate_inline="reply-" + row["id"] if action == "回答" else None,
                )
    if last > 1:
        with t.nav(classes="row", aria_label="タスクのページ"):
            for n in sorted({1, number - 1, number, number + 1, last}):
                if 1 <= n <= last:
                    link(str(n), address("操作履歴", board=selection, p=n, pending=pending), current=n == number)


def activity_page():
    button("自分のタスクを開く", show_inquiries)
    task_board()
    link("自分の履歴", address("操作履歴"), id="activity-history-link")
    if state["me"]["auditor"] or state["me"]["admin"]:
        link("所属組織の監査", address("操作履歴", scope="organization"))
        if state.get("history_scope") == "organization":
            audit_panel()
    rows = state.get("history_detail")
    if rows:
        t.h2("操作の詳細")
        t.p("要求ID：" + rows[0]["trace"])
        t.p(f"参照可能な操作履歴：{len(rows)}件", id="activity-count")
        stamps = sorted(row["time"] for row in rows)
        t.p("操作時間帯（JST）：" + audit_time(stamps[0]) + "〜" + audit_time(stamps[-1]), id="activity-window")
        button("この要求IDで運営に問い合わせる", contact_operations, rows[0]["trace"])
    for event in rows if rows is not None else state["history_rows"]:
        with t.div(classes="entry"):
            t.strong(event["kind"])
            t.small(audit_time(event["time"]))
            if event["trace"] and rows is None:
                button("操作の詳細", show_event, event["trace"])
    if not state["history_rows"]:
        t.p("表示できる履歴はありません。")
    if state["me"]["admin"]:
        button("問い合わせ受付一覧", show_inquiries)


def dashboard_validation(audit=False):
    prefix = "audit-" if audit else "period-"
    period = {key: value(prefix + key) for key in ("start", "end")}
    errors = filter_errors(period["start"], period["end"], value("audit-trace") if audit else "")
    if audit:
        errors = {key.replace("period-", "audit-", 1): message for key, message in errors.items()}
    return validation(document.getElementById("audit-filters" if audit else "period-fields"), errors)


def preserve_audit_input():
    if document.getElementById("audit-trace"):
        state["audit_input"] = audit_filters()
        state["audit_open"] = bool(document.getElementById("audit-filters").open)


def preserve_usage_input():
    if document.getElementById("period-start"):
        state["period"] = {key: value("period-" + key) for key in ("start", "end")}


async def stats(row, detail):
    path = "documents/" + row["id"]
    from urllib.parse import urlencode

    period = {key: value("period-" + key) for key in ("start", "end")}
    state["period"] = period
    preserve_audit_input()
    query = {key: val for key, val in period.items() if val}
    if not detail:
        query["by_group"] = "true"
    try:
        data = await request(path + ("/audit" if detail else "/metrics") + "?" + urlencode(query))
    except ServiceUnavailable:
        state["result"] = {"title": row["title"], "unavailable": True}
        return
    state["result"] = {"title": row["title"], "data": data, "detail": detail, "period": period}
    if detail:
        state["audit_result_focus"] = True


def audit_time(stamp):
    from datetime import datetime, timedelta, timezone

    return datetime.fromisoformat(stamp).astimezone(timezone(timedelta(hours=9))).strftime("%Y/%m/%d %H:%M:%S")


def period_preset(days):
    from datetime import datetime, timedelta, timezone

    end = datetime.now(timezone(timedelta(hours=9))).date()
    for key, date in (("start", end - timedelta(days=days - 1)), ("end", end)):
        document.getElementById("period-" + key).value = date.isoformat()


async def summarize():
    from urllib.parse import urlencode

    period = {key: value("period-" + key) for key in ("start", "end")}
    state["period"] = period
    preserve_audit_input()
    params = {k: v for k, v in period.items() if v}
    state["usage"] = None
    try:
        state["usage"] = await request("usage?" + urlencode(params))
    except ValueError:
        render()
        raise


def audit_filters():
    return {
        key: item for key in ("trace", "document", "operation", "start", "end") if (item := value("audit-" + key))
    }


def previous_audit():
    view = state.get("audit_view")
    if not view or audit_filters() != state.get("audit_filters"):
        raise ValueError("監査記録を検索し直してください。")
    return state["audit_filters"] | {"as_of": view["as_of"], "snapshot": view["snapshot"]}


async def audit_search(page=None):
    from urllib.parse import urlencode

    submitted = audit_filters()
    state.update(audit_input=submitted, audit_open=True)
    preserve_usage_input()
    try:
        params = submitted if page is None else previous_audit()
        if page is None:
            state["audit_filters"] = submitted
        state["audit_view"] = await request(
            "audit-records?" + urlencode(params | {"page": page or 1, "limit": 20})
        )
        state["audit_search_focus"] = True
    except Exception:
        state["audit_view"] = None
        render()
        raise


async def audit_download():
    import base64
    import json
    from urllib.parse import urlencode

    submitted = audit_filters()
    state.update(audit_input=submitted, audit_open=True)
    preserve_usage_input()
    try:
        rows = await request("audit-export?" + urlencode(previous_audit()), "POST")
    except Exception:
        state["audit_view"] = None
        render()
        raise
    anchor = document.createElement("a")
    anchor.download = "audit.json"
    anchor.href = (
        "data:application/json;base64," + base64.b64encode(json.dumps(rows, ensure_ascii=False).encode()).decode()
    )
    anchor.click()
    state["message"] = f"監査記録を{len(rows)}件出力しました。"


def audit_panel():
    current = state.get("audit_view")
    filters = state.get("audit_input", {})
    with t.details(classes="panel", id="audit-filters", open=bool(state.get("audit_open") or current or filters)):
        t.summary("所属組織の監査を出力")
        t.p("開始日の午前0時から終了日の翌日午前0時未満（日本時間）。空欄は指定なし。")
        t.p("承認理由の本文と文書本文は出力しません。記録された理由の有無と判断結果を照合できます。")
        with t.div(classes="row"):
            for key, label in (("start", "監査開始日"), ("end", "監査終了日")):
                with t.div():
                    t.label(label + "（日本時間）", for_="audit-" + key)
                    t.input(type="date", id="audit-" + key, value=filters.get(key, ""))
        for key, label in (("trace", "要求ID"), ("document", "文書ID"), ("operation", "操作名")):
            field("audit-" + key, label, filters.get(key, ""))
        with t.div(classes="row"):
            button("監査記録を検索", audit_search, validate=lambda: dashboard_validation(True))
            button("監査記録を出力", audit_download, validate=lambda: dashboard_validation(True))
        if not current:
            return
        t.h2("監査記録の検索結果", id="audit-search-result", tabindex="-1")
        t.p("検索時点（日本時間・この時刻未満）：" + audit_time(current["as_of"]))
        t.p(f"{current['total']}件・{current['page']}/{current['pages']}ページ")
        if not current["rows"]:
            t.p("対象の監査記録はありません。")
        else:
            t.small("横にスクロールすると、すべての項目を確認できます。")
            with (
                t.div(classes="table-scroll", tabindex="0", aria_label="監査記録の横スクロール"),
                t.table(classes="audit audit-records", aria_label="監査記録"),
            ):
                with t.thead(), t.tr():
                    for name in ("日時（日本時間）", "要求ID", "文書ID", "版ID", "操作・結果", "担当", "判断記録"):
                        t.th(name, scope="col")
                with t.tbody():
                    for row in current["rows"]:
                        with t.tr():
                            for item in (
                                audit_time(row["time"]),
                                row.get("trace"),
                                row["document"],
                                row.get("revision"),
                                row["kind"],
                                row["actor"],
                            ):
                                t.td(item or "未記録")
                            with t.td():
                                if decision := row.get("decision"):
                                    t.p(decision["result"] + "：" + decision["id"])
                                    t.small("判断日時：" + audit_time(decision["time"]))
                                    t.p("理由記録あり" if decision["reason_recorded"] else "理由未記録")
                                elif row.get("reason_recorded") is False:
                                    t.p("理由未記入")
                                else:
                                    t.p("未記録")
        with t.div(classes="row"):
            if current["page"] > 1:
                button(
                    "前の監査ページ",
                    audit_search,
                    current["page"] - 1,
                    validate=lambda: dashboard_validation(True),
                )
            if current["page"] < current["pages"]:
                button(
                    "次の監査ページ",
                    audit_search,
                    current["page"] + 1,
                    validate=lambda: dashboard_validation(True),
                )


def dashboard():
    t.p("期間を指定し、文書ごとの集計または閲覧明細を開きます。")
    with t.div(classes="row"):
        for days in (7, 30):
            t.button(f"直近{days}日", type="button", on_click=lambda _, d=days: period_preset(d))
    with t.div(id="usage-filters"):
        with t.div(classes="row", id="period-fields"):
            for key, label in (("start", "開始日"), ("end", "終了日")):
                with t.div():
                    t.label(label + "（日本時間）", for_="period-" + key)
                    t.input(type="date", id="period-" + key, value=state.get("period", {}).get(key, ""))
        button("文書横断で集計", summarize, validate=dashboard_validation)
    if state["me"]["auditor"] or state["me"]["admin"]:
        audit_panel()
    if state.get("usage") is not None:
        t.h2("文書別の利用状況", id="usage-title")
        t.p("現在の名簿・所属から閲覧可能な人を対象に集計します。検索経由は検索結果から開いた回数です。")
        if not state["usage"]:
            t.p("集計できる公開文書はありません。")
        else:
            with t.div(classes="table-scroll"), t.table(aria_labelledby="usage-title"):
                with t.thead(), t.tr():
                    for header in ("文書", "対象者", "閲覧者", "閲覧", "検索経由", "回答引用"):
                        t.th(header, scope="col")
                with t.tbody():
                    for row in state["usage"]:
                        with t.tr():
                            for k in ("title", "audience", "readers", "views", "arrivals", "citations"):
                                t.td(str(row[k]))
    result = state["result"]
    if result:
        with t.div(classes="panel"):
            attrs = {"id": "audit-result-heading", "tabindex": "-1"} if result.get("detail") else {}
            t.h2(result["title"], **attrs)
            data = result.get("data")
            if period := result.get("period"):
                start, end = (period[key] or "指定なし" for key in ("start", "end"))
                t.p(f"この文書の集計・明細の取得期間（日本時間）：開始日 {start}、終了日 {end}")
            if result.get("unavailable"):
                t.p("集計情報を取得できませんでした。もう一度集計できます。")
            elif result["detail"]:
                t.p(f"閲覧明細　{len(data)}件")
                with t.div(classes="table-scroll"), t.table(classes="audit", aria_label="閲覧明細"):
                    with t.thead():
                        with t.tr():
                            for title in ("日時（日本時間）", "利用者", "操作", "版"):
                                t.th(title, scope="col")
                    with t.tbody():
                        for item in data:
                            with t.tr():
                                for key in ("time", "actor", "kind", "revision"):
                                    t.td(audit_time(item[key]) if key == "time" else item[key])
            else:
                with t.div(classes="row"):
                    for key, label in (
                        ("views", "閲覧回数"),
                        ("readers", "閲覧者数"),
                        ("citations", "回答の引用回数"),
                    ):
                        with t.div(classes="panel"):
                            t.small(label)
                            t.div(
                                str(data[key]) if data.get(key) is not None else "取得できません", classes="metric"
                            )
                if groups := data.get("by_group"):
                    t.h3("所属別の閲覧状況", id="group-metrics-title")
                    t.p("名簿を参照できる現在の所属で集計します。複数所属の利用者は各所属に含まれます。")
                    with t.table(aria_labelledby="group-metrics-title"):
                        with t.thead():
                            with t.tr():
                                for label in ("所属", "種別", "閲覧者数", "閲覧回数"):
                                    t.th(label, scope="col")
                        with t.tbody():
                            for group in groups:
                                with t.tr():
                                    for key in ("name", "kind", "readers", "views"):
                                        t.td(str(group[key]))
    measured = [row for row in state["docs"] if row.get("can_view_metrics", state["me"]["auditor"])]
    if page := state.get("section_page"):
        section_pager("閲覧状況", page)
    if not measured:
        t.p("閲覧状況を確認できる文書はありません。")
    for row in measured:
        with t.div(classes="entry"):
            t.strong(row["title"])
            with t.div(classes="row"):
                button("集計", stats, row, False, validate=dashboard_validation)
                if state["me"]["auditor"]:
                    button("閲覧明細", stats, row, True, validate=dashboard_validation)


async def shelf_change(key, revision, action):
    await request("shelf/" + key, "PUT", {"revision": revision, "action": action})
    if action != "追加":
        await visit(state["url"], history=True)
    state["message"] = {
        "追加": "お気に入りに追加しました。",
        "解除": "お気に入りを解除しました。",
        "履歴から削除": "最近開いた文書から削除しました。",
    }[action]


def list_page(rows):
    if catalog := state.get("catalog_page"):
        count = catalog["total"]
        number, last, visible = catalog["number"], max(1, (count + 9) // 10), rows
    else:
        count = len(rows)
        number, last, visible = document_page(rows, state["number"])
    t.p(f"{count}件" + (f"　{number} / {last} ページ" if last > 1 else ""), classes="count")
    if last > 1:
        with t.nav(aria_label="ページ送り", classes="row"):
            positions = sorted(
                {1, last, number - 1, number, number + 1, *range(10, last, max(10, 10 * (last // 100)))}
            )
            for label, target in [("前へ", number - 1), *((str(n), n) for n in positions), ("次へ", number + 1)]:
                if 1 <= target <= last:
                    link(
                        label,
                        address(
                            "文書",
                            tag=state["metadata_filter"],
                            q=state["query"],
                            p=target,
                            shelf=state.get("shelf"),
                            space=state.get("space"),
                        ),
                        current=target == number and label.isdecimal(),
                    )
    return visible


def reader_side(doc):
    if doc.get("attachments"):
        with t.div(classes="panel", aria_label="文書の添付"):
            attachment_list(doc)


async def open_messages():
    state.update(feed=await request("messages"), feed_load_failed=False)


async def read_notice(key):
    state["feed"] = await request("messages/" + key + "/read", "PUT")


async def preview_message():
    body = dict(target=value("audience-id"), title=value("bulletin-title"), nonce=str(window.crypto.randomUUID()))
    preview = await request("bulletins", "POST", body)
    state.update(bulletin=(body, preview), dirty=False)


async def publish_message(body, preview):
    await request("bulletins", "POST", {**body, "receipt": preview["receipt"]})
    state["bulletin"] = None
    state["message"] = "対象者へ周知しました。"
    await open_messages()


def notifications():
    button("未読と要対応を確認", open_messages)
    if state.get("feed_load_failed"):
        t.p("通知を読み込めませんでした。未読と要対応を確認から再試行できます。", role="status")
    if feed := state.get("feed"):
        t.p(f"未読 {feed['unread']}件　要対応 {feed['pending']}件", id="notice-count", role="status")
        for row in feed["items"]:
            with t.div(classes="entry"):
                t.strong(row["kind"] + "　" + row["title"])
                if row["action"]:
                    link("対応する", address("操作履歴", board="すべて"))
                elif row["kind"] == "公開":
                    link("公開版へ", address("文書", row["target"]))
                if not row["read"]:
                    button("既読にする", read_notice, row["id"])
                else:
                    t.small("既読")
    if not state["me"]["admin"]:
        return
    if proposal := state.get("bulletin"):
        body, preview = proposal
        with t.div(classes="panel"):
            t.p(f"{preview['kind']}「{preview['target']}」の{preview['count']}人に周知します。")
            t.p(body["title"])
            button("この対象へ送信", publish_message, body, preview, style="primary")
            button("送信せず戻る", visit, address("公開通知"))
    else:
        with t.details(classes="panel", data_edit="true"):
            t.summary("部署・プロジェクトへ周知")
            choices(
                "audience-id",
                "対象",
                [
                    (g["id"], g["kind"] + " ・ " + g["name"])
                    for g in state["groups"]
                    if g["kind"] in ("部署", "プロジェクト")
                ],
            )
            field("bulletin-title", "周知内容", count_characters=True)
            button("対象と内容を確認", preview_message, validate=True, cancel=True)


def documents(page):
    if view := state["view"]:
        with t.div(classes="row detail-actions"):
            link("一覧に戻る", state.get("list_url") or address(page))
            button("お気に入りに追加", shelf_change, view["document"], view["id"], "追加")
            button("文書名とリンクをコピー", copy_link, view["title"], "文書", view["document"])
        reader(
            view,
            lambda data: content(data, show_attachments=False, show_revision=False),
            reader_side,
            reader_panel,
            state,
        )
        return
    if page == "文書":
        if key := state.get("space"):
            label = state["spaces"].get(key, ("閲覧できないスペース", ()))[0]
            t.p("スペース： " + label, classes="badge space-badge")
        with t.nav(classes="row", aria_label="文書の表示範囲"):
            for label, select in (("すべての文書", ""), ("最近開いた文書", "最近"), ("お気に入り", "お気に入り")):
                link(label, address("文書", shelf=select, space=state.get("space")))
        with t.details(classes="panel filters", open=state.get("filters_open", True)):
            t.summary("検索条件")
            tags = [(g["id"], g["name"]) for g in state["groups"] if g["kind"] not in ("部署", "プロジェクト")]
            field("search", "文書名・本文を検索", state["query"], count_characters=True)
            if tags:
                choices("metadata-filter", "メタデータ", tags, state.get("metadata_filter"), optional=True)
            button("検索", filter_documents, style="primary", validate=True, preserve_on_error=True)
        rows = state["result"] if state["result"] is not None else state["docs"]
        if not rows:
            has_filters = bool(state["query"] or state["metadata_filter"])
            if has_filters or state.get("space"):
                t.p("該当する公開文書がありません。")
                if has_filters:
                    link("検索条件を解除", address("文書", shelf=state.get("shelf"), space=state.get("space")))
            else:
                t.p("該当する文書はありません。" if state.get("shelf") else "閲覧できる公開文書はまだありません。")
                link("操作ガイドを読む", address("操作ガイド", role="閲覧する人"))
        if state["result"] is not None:
            for hit in list_page(rows):
                citation(hit)
                if hit.get("native"):
                    button("引用箇所を開く", select_citation, None, hit, "検索")
                else:
                    link("文書を開く", address("文書", hit["document"], source="検索"))
            return
    else:
        notifications()
        rows = state["docs"][:10]
        if state["cursor"]:
            link("最新の一覧を開く", address("公開通知"))
        if len(state["docs"]) > 10:
            link("次の通知へ", address("公開通知", after=rows[-1]["id"]))
        if not rows:
            t.p("公開通知はまだありません。")
            link("文書一覧を開く", address("文書"))
    for row in list_page(rows) if page == "文書" else rows:
        with t.div(classes="entry"):
            if row.get("requires_request"):
                t.strong(row["title"])
                button("閲覧を申請", apply_access, row["id"])
            else:
                link(row["title"], address("文書", row["id"]), style="actionlink")
                if page == "文書" and state.get("shelf"):
                    action = "解除" if state["shelf"] == "お気に入り" else "履歴から削除"
                    button(action, shelf_change, row["id"], row["revision"], action)
                if row.get("metadata"):
                    t.span(" · ".join(row["metadata"].values()))
            if row.get("organizations"):
                t.small(" · ".join(row["organizations"]))
            t.small(f"第{row['sequence']}版")


@app.page()
class Portal(Page):
    def on_ready(self):
        resume_reader(state)

    def populate(self):
        signed = bool(store.getItem("access") and state["me"] and "sections" in state)
        header(signed, GUIDES, signout)
        if not signed:
            with t.article(classes="login"):
                banner()
                t.h1("文継にログイン")
                t.p("社内アカウントでログインして、文書の閲覧・編集・承認を行います。")
                t.p(
                    "初回は招待の仮パスワードを変更し、認証アプリで二次元コードを読み取って確認コードを入力します。"
                )
                if state["config"]:
                    button("社内アカウントでログイン", authenticate, style="primary")
            return
        with t.div(classes="workspace"):
            sidebar()
            with t.div(classes="work-area"):
                location()
                with t.article():
                    banner()
                    page = state["page"]
                    view = state["view"]
                    if page not in ("文書", "公開通知") or not view:
                        t.h1(page)
                    if state.get("board_return"):
                        link("タスク一覧へ戻る", state["board_return"])
                    elif state.get("work_return"):
                        link("作業版一覧へ戻る", state["work_return"])
                    if state.get("denied"):
                        if not state["message"]:
                            t.p("この画面を開く権限がないか、画面が見つかりません。")
                        link("文書一覧を開く", address("文書"))
                    elif page in ("文書", "公開通知"):
                        documents(page)
                    elif page == "メタデータ・承認設定":
                        configuration()
                    elif page == "閲覧申請":
                        access_page()
                    elif page == "編集・承認":
                        edit_page()
                    elif page == "操作ガイド":
                        guides()
                    elif page == "組織":
                        organizations()
                    elif page == "レビュー":
                        reviews()
                    elif page == "操作履歴":
                        activity_page()
                    elif page == "閲覧状況":
                        dashboard()
                    elif page == "質問":
                        with t.div(classes="panel"):
                            field(
                                "question",
                                "公開文書への質問",
                                state["query"],
                                True,
                                required=True,
                                count_characters=True,
                            )
                            button("質問例を入力", example_question)
                            button("根拠を調べる", ask, style="primary ai-primary", validate=True)
                        if result := state["result"]:
                            t.h2("回答" if result["citations"] else "根拠不足")
                            t.p(result["answer"])
                            for hit in result["citations"]:
                                citation(hit)
                                if hit.get("native"):
                                    button("引用した版と節を開く", select_citation, result, hit)
                                else:
                                    link(
                                        "引用した版と節を開く",
                                        address(
                                            "文書",
                                            hit["document"],
                                            revision=hit["revision"],
                                            section=hit["section"],
                                        ),
                                    )
                            t.p("問い合わせでは受付用の要求IDだけを送ります。")
                            button(
                                "この回答について運営に問い合わせる",
                                contact_operations,
                                result["request_id"],
                                "self",
                                result["inquiry_proof"],
                            )


async def start():
    document.documentElement.setAttribute("data-mode", store.getItem("visual-mode") or "system")
    state["config"] = await (await pyfetch("/auth.json")).json()
    await callback(state["config"])
    if bind_session():
        state["me"] = await request("me")
        state["index"] = history_index(window.history.state)
        await visit(str(window.location.hash) or address("文書"))


async def restore(href):
    while state["busy"]:
        await asyncio.sleep(0.02)
    if href == str(window.location.hash):
        await perform(visit, (href, True))


def back(event):
    if not state["me"] or state.get("url") == str(window.location.hash):
        return
    if allow_leave():
        close_search()
        asyncio.ensure_future(restore(str(window.location.hash)))
    else:
        offset = state.get("index", 0) - history_index(event.state)
        if offset:
            window.history.go(offset)
        else:
            window.history.replaceState(state.get("index", 0), "", state["url"])


def unload(event):
    if state.get("dirty"):
        event.preventDefault()
        event.returnValue = ""


window.addEventListener("popstate", create_proxy(back))
window.addEventListener("beforeunload", create_proxy(unload))
document.addEventListener("input", create_proxy(mark_dirty))


def session_changed(event):
    if event.key in ("access", None):
        window.location.reload()


def visibility_changed(_):
    if document.hidden:
        close_search()
        keep = bool(state.get("reader_turns") or state.get("reader_question") or state.get("reader_request"))
        clear_reader_chat(state)

        if state.get("feed"):
            state.update(feed=None, refresh_feed=True)
            render()
        page = state.get("page")
        if keep:
            state["refresh_results"] = state.get("url")
            render()
        if page in ("文書", "質問") and state.get("result"):
            state["result"] = [] if page == "文書" else None
            state["refresh_results"] = state.get("url") if page == "文書" else None
            render()
    elif state.pop("refresh_feed", False) and state.get("page") == "公開通知":
        asyncio.ensure_future(perform(open_messages, ()))
    elif href := state.get("refresh_results"):
        asyncio.ensure_future(
            refresh_visible_results(
                state, href, lambda: bool(document.hidden), lambda target: perform(visit, (target, True))
            )
        )


document.addEventListener("visibilitychange", create_proxy(visibility_changed))
window.addEventListener("storage", create_proxy(session_changed))
render()
asyncio.ensure_future(perform(start, ()))
