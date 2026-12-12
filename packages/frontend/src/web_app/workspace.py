import base64
from urllib.parse import quote

from editor import blocks, sections, suggestions, validate_title
from editor_contract import BODY_REQUIRED, TITLE_MAX, TITLE_REQUIRED
from js import Uint8Array, document
from navigation import address
from puepy import t
from session import StaleDecision, request
from ui import (
    auto_values,
    button,
    choices,
    copy_link,
    draw_progress,
    field,
    group_options,
    link,
    navigate,
    open_doc,
    progress_summary,
    route_input,
    selected,
    state,
    value,
    words,
)


async def create_doc():
    obj = await request(
        "documents",
        "POST",
        {"project": value("project"), **conditions()},
    )
    await open_doc({"id": obj["id"]}, True)


async def settings():
    doc = state["view"]["settings"]
    await request(
        "documents/" + doc["id"] + "/settings",
        "PUT",
        {
            "project": doc["project"],
            "expected": doc["sequence"],
            **conditions(),
        },
    )
    await navigate("編集・承認")


def suggest_metadata(event):
    text = (value("title") + "\n" + value("body")).casefold()
    found = []
    matches = suggestions(text, state["groups"])
    for option in document.getElementById("doc-metadata").options:
        label = str(option.textContent).strip()
        if term := matches.get(str(option.value)):
            option.selected = True
            found.append(label if term == label else f"{label}（一致語 {term}）")
    if found:
        state["dirty"] = True
        event.currentTarget.closest("[data-edit]").setAttribute("data-dirty", "true")
    document.getElementById("suggestion-result").textContent = (
        "選択した候補：" + "、".join(found) if found else "登録済みの分類に一致する候補はありません。"
    )


def preview(event):
    target = document.getElementById("preview-content")
    if not target or not target.parentElement.open:
        return
    target.replaceChildren()
    try:
        draft = sections(value("body"))
    except ValueError as exc:
        target.textContent = str(exc)
        return

    def append(tag, text):
        node = document.createElement(tag)
        node.textContent = text
        target.appendChild(node)

    append("h3", value("title"))
    for section in draft:
        append("h4", section["heading"])
        for tag, entries in blocks(section["text"]):
            if tag == "table":
                wrapper = document.createElement("div")
                wrapper.className = "table-scroll"
                wrapper.tabIndex = 0
                table = document.createElement("table")
                wrapper.appendChild(table)
                target.appendChild(wrapper)
                for i, row in enumerate(entries):
                    tr = document.createElement("tr")
                    table.appendChild(tr)
                    for cell in row:
                        td = document.createElement("td" if i else "th")
                        if not i:
                            td.scope = "col"
                        tr.appendChild(td)
                        for kind, text in cell:
                            part = document.createElement(kind)
                            part.textContent = text
                            td.appendChild(part)
                continue
            node = document.createElement(tag)
            target.appendChild(node)
            for pieces in entries if tag == "ul" else [entries]:
                parent = document.createElement("li") if tag == "ul" else node
                if parent != node:
                    node.appendChild(parent)
                for kind, text in pieces:
                    item = document.createElement(kind)
                    item.textContent = text
                    parent.appendChild(item)


async def save():
    doc = state["view"]["settings"]
    draft = sections(value("body"))
    files = document.getElementById("files").files
    attachments = []
    for name in selected("keep-files"):
        data = await fetch_file(doc["id"], name, True)
        attachments.append({"name": name, "data": base64.b64encode(data).decode()})
    for i in range(files.length):
        file = files.item(i)
        data = Uint8Array.new(await file.arrayBuffer()).to_py().tobytes()
        attachments.append({"name": str(file.name), "data": base64.b64encode(data).decode()})
    await request(
        "documents/" + doc["id"] + "/revisions",
        "POST",
        {
            "expected": doc["sequence"],
            "title": validate_title(value("title"), TITLE_MAX),
            "reason": value("revision-reason") or None,
            "sections": draft,
            "attachments": attachments,
            "metadata": selected("doc-metadata"),
        },
    )
    await navigate("編集・承認")
    state["message"] = "文書を保存しました。"


async def keep_personal():
    settings = state["view"]["settings"]
    if document.getElementById("files").files.length:
        raise ValueError("添付の選択を解除してください。個人保存は文書名・本文・改訂理由だけを保存します。")
    body = dict(
        title=value("title"),
        text=value("body"),
        reason=value("revision-reason") or None,
        generation=(state.get("personal") or {}).get("generation", 0),
        expected=settings["sequence"],
    )
    state["personal"] = await request("documents/" + settings["id"] + "/personal-draft", "PUT", body)
    state.update(use_personal=True, dirty=False, message="自分の作業として保存しました。")


async def load_personal():
    from ui import allow_leave

    if allow_leave():
        state.update(use_personal=True, dirty=True)


async def show_versions(key):
    state["versions"] = await request("documents/" + key + "/versions")


async def change_publication(settings, action):
    from js import window

    if not window.confirm(action + "を確定しますか？"):
        return
    await request(
        "documents/" + settings["id"] + "/publication", "POST", dict(action=action, expected=settings["sequence"])
    )
    await navigate("編集・承認")
    state["message"] = action + "を反映しました。"


async def withdraw_submission(doc):
    await request(
        "documents/" + doc["document"] + "/withdrawal", "POST", {"expected": doc["settings"]["sequence"]}
    )
    await navigate("編集・承認")
    state["message"] = "公開申請を取り下げました。"


async def vote(accept):
    doc = state["view"]
    try:
        await request(
            "documents/" + doc["document"] + "/votes",
            "POST",
            {
                "revision": doc["id"],
                "accept": accept,
                "expected": doc["settings"]["sequence"],
                "reason": None if accept else value("vote-reason").strip() or None,
            },
        )
    except StaleDecision:
        await navigate("編集・承認")
        state["message"] = "他の担当者が更新しました。最新の承認状況を表示しました。"
        return
    await navigate("編集・承認")


async def fetch_file(key, name, work):
    path = f"documents/{key}/attachments/{quote(name, safe='')}?workspace={str(work).lower()}"
    return await request(path, binary=True)


async def download(key, name, work):
    data = await fetch_file(key, name, work)
    anchor = document.createElement("a")
    anchor.download = name
    anchor.href = "data:application/octet-stream;base64," + base64.b64encode(data).decode()
    anchor.click()


def content(doc, work=False):
    if work and doc["title"]:
        t.h2(doc["title"])
    if doc.get("metadata"):
        t.p(" · ".join(doc["metadata"].values()))
    if doc.get("id"):
        t.small(f"第{doc['number']}版 · {doc['created'][:10]}")
    for i, section in enumerate(doc["sections"], 1):
        t.h3(f"§{i} {section['heading']}")
        for tag, entries in blocks(section["text"]):
            if tag == "table":
                with t.div(classes="table-scroll", tabindex="0"), t.table():
                    for j, row in enumerate(entries):
                        with t.tr():
                            for cell in row:
                                with t.td() if j else t.th(scope="col"):
                                    for kind, text in cell:
                                        getattr(t, kind)(text)
                continue
            with getattr(t, tag)():
                if tag == "ul":
                    for pieces in entries:
                        with t.li():
                            for kind, text in pieces:
                                getattr(t, kind)(text)
                else:
                    for kind, text in entries:
                        getattr(t, kind)(text)
    for name in doc["attachments"]:
        button("添付 · " + name, download, doc["document"], name, work)


def conditions():
    return {
        "viewers": selected("viewers"),
        "steps": words("step-order"),
        "access_steps": words("access-order"),
        "auto_values": selected("auto-values"),
        "request_access": bool(document.getElementById("read-mode") and value("read-mode") == "申請制"),
    }


def condition_summary(doc):
    configured = any(doc.get(k) for k in ("viewers", "steps", "access_steps", "auto_values", "request_access"))
    return "文書の公開条件・閲覧範囲　" + ("設定済み" if configured else "上位設定を継承")


def update_summary(event):
    event.currentTarget.querySelector("summary").textContent = condition_summary(conditions())


def restrictions(doc, document_settings=True):
    options = group_options()
    listed = {key for key, _ in options}
    options.extend((key, "設定済みの閲覧先") for key in doc.get("viewers", []) if key not in listed)
    choices(
        "viewers",
        "閲覧できる部署・プロジェクト（未選択は上位設定を継承）",
        options,
        doc.get("viewers", []),
        multi=True,
    )
    route_input("step-order", "公開承認順", doc.get("steps", []))
    route_input("access-order", "閲覧承認順", doc.get("access_steps", []))
    auto_values(doc)
    if document_settings:
        choices(
            "read-mode",
            "閲覧方法（上位の承認経路は常に適用）",
            [("直接閲覧", "直接閲覧"), ("申請制", "申請制")],
            "申請制" if doc.get("request_access") else "直接閲覧",
        )


def edit_page():
    doc = state["view"]
    if doc:
        settings_doc = doc["settings"]
        if doc.get("id"):
            with t.div(classes="panel"):
                content(doc, True)
                if doc.get("progress"):
                    draw_progress(doc["progress"])
                    button(
                        "公開承認の件名とリンクをコピー",
                        copy_link,
                        doc["title"],
                        "編集・承認",
                        doc["document"],
                        doc["id"],
                    )
                if doc.get("decision"):
                    t.p("差戻し理由　" + doc["decision"]["reason"])
                if doc["author"] == state["me"]["subject"] and doc["status"] == "承認待ち" and doc.get("editable"):
                    button("公開申請を取り下げる", withdraw_submission, doc)
                if doc.get("progress", {}).get("can_vote"):
                    field("vote-reason", "差戻し理由", maxlength=200)
                    with t.div(classes="row"):
                        button("この版を承認", vote, True, style="primary")
                        button("差し戻す", vote, False)
        if not doc.get("editable", True):
            return
        if settings_doc["published"]:
            button("公開履歴を確認", show_versions, settings_doc["id"])
            for version in state.get("versions") or []:
                t.p(
                    f"第{version['number']}版　"
                    + ("現行" if version["current"] else "公開履歴")
                    + "　"
                    + version["title"]
                    + "　"
                    + (version["reason"] or "改訂理由なし")
                )
            if doc.get("can_configure"):
                t.p("通常の改訂では閲覧権を維持します。掲載停止や閲覧範囲変更後は再承認が必要です。")
                for action in (
                    "再公開" if settings_doc.get("paused") else "掲載停止",
                    "受付再開" if settings_doc.get("closed") else "受付停止",
                ):
                    button(
                        action,
                        change_publication,
                        settings_doc,
                        action,
                        style="danger" if action.endswith("停止") else "",
                    )
        if state.get("personal"):
            t.p("公開版の更新後は差分を確認してから提出してください。")
            button("自分の作業を読み込む", load_personal)
        saved = (state.get("personal") or {}) if state.get("use_personal") else {}
        with t.div(classes="panel", on_input=preview, data_edit="true"):
            field(
                "title", "文書名", saved.get("title", doc["title"]), required=TITLE_REQUIRED, maxlength=TITLE_MAX
            )
            field(
                "body",
                "本文（各節を「## 見出し」で開始）",
                saved.get("text")
                or "\n".join("## " + s["heading"] + "\n" + s["text"] for s in doc["sections"])
                or "## 概要\n",
                True,
                required=BODY_REQUIRED,
            )
            tags = [(g["id"], g["name"]) for g in state["groups"] if g["kind"] not in ("部署", "プロジェクト")]
            choices("doc-metadata", "文書のメタデータ", tags, list(doc.get("metadata", {})), multi=True)
            if tags:
                t.button("本文から分類候補を選択", type="button", on_click=suggest_metadata)
                t.p(id="suggestion-result", role="status")
            with t.details(on_toggle=preview):
                t.summary("保存前のプレビュー", id="preview")
                t.div(id="preview-content")
                if (plan := doc.get("publication_plan")) is not None:
                    t.h4("保存後の公開")
                    if plan:
                        with t.ol():
                            for stage in plan:
                                t.li(stage)
                    else:
                        t.p("保存するとすぐに公開されます。")
            choices(
                "keep-files", "引き継ぐ添付", [(n, n) for n in doc["attachments"]], doc["attachments"], multi=True
            )
            t.label("追加する添付", for_="files")
            t.input(type="file", id="files", multiple=True)
            field("revision-reason", "改訂理由", saved.get("reason") or "", maxlength=200)
            t.p("自分の作業には文書名・本文・改訂理由を保存します。分類と添付は新版の提出時に指定してください。")
            button("自分の作業を保存", keep_personal, validate=True)
            button("新版を保存", save, style="primary", validate=True, cancel=True)
        if not doc.get("can_configure"):
            return
        with t.details(data_edit="true", on_input=update_summary):
            t.summary(condition_summary(settings_doc))
            restrictions(settings_doc)
            button("条件を更新", settings, cancel=True)
        return
    if state["projects"]:
        with t.details(classes="panel create", data_edit="true"):
            t.summary("文書を作成")
            choices("project", "プロジェクト", [(g["id"], g["name"]) for g in state["projects"]], required=True)
            with t.details(on_input=update_summary):
                t.summary(condition_summary({}))
                restrictions({})
            button("執筆を始める", create_doc, style="primary", validate=True, cancel=True)
    pending = [row for row in state["docs"] if (row.get("progress") or {}).get("can_vote")]
    others = [row for row in state["docs"] if row not in pending]
    for heading, rows in (("自分が担当する公開承認", pending), ("作業版と公開承認の履歴", others)):
        if rows:
            t.h2(f"{heading}（{len(rows)}件）")
        for row in rows:
            with t.div(classes="entry"):
                link(row["title"], address("編集・承認", row["id"]), style="actionlink")
                t.small(progress_summary(row.get("progress")), classes="badge")
    if not state["docs"]:
        t.p("担当する作業版はまだありません。")
        link("執筆の手順を確認", address("操作ガイド", role="執筆する人"))


async def save_group(existing):
    key = existing.get("id", "")
    payload = {
        "kind": value("kind"),
        "name": value("name"),
        "parent": value("parent") or None,
        "leaders": words("leaders"),
        "members": words("members"),
        "viewers": selected("viewers"),
        "steps": words("step-order"),
        "access_steps": words("access-order"),
        "auto_values": selected("auto-values"),
        "expected": existing.get("generation", 0),
    }
    if state["me"]["admin"] and payload["kind"] not in ("部署", "プロジェクト"):
        payload.update({k: words(k) for k in ("aliases", "keywords", "exclusions")})
    await request("groups" + ("/" + key if key else ""), "PUT" if key else "POST", payload)
    await navigate("組織")
    state["message"] = "組織の設定を保存しました。"


async def choose_group(group):
    state["view"] = group


async def show_roster(key, offset=0):
    state["roster"] = key, await request("groups/" + key + f"/members?offset={offset}&limit=21"), offset


async def invite_person():
    body = {key: value("invite-" + key) for key in ("email", "name", "display_name")}
    await request("invitations", "POST", body)
    await navigate("組織")
    state["message"] = "利用者を招待しました。"


async def preview_admin_change():
    action = value("change-action")
    command = {"action": action, "target": value("change-target")}
    if action == "移管":
        command["parent"] = value("change-parent")
    impact = await request("organization-changes/preview", "POST", command)
    state.update(change_preview=(command, impact), dirty=False)


async def commit_admin_change():
    command, impact = state["change_preview"]
    await request("organization-changes", "POST", {"change": command, "receipt": impact["receipt"]})
    await navigate("組織")
    state["message"] = "管理変更を記録しました。"


def change_controls():
    if item := state.get("change_preview"):
        command, impact = item
        with t.div(classes="panel"):
            t.h2("管理変更の確認")
            t.p(f"{command['action']}の対象　{command['target']}")
            if command.get("parent"):
                t.p("移管先　" + command["parent"])
            for field_name, label in (("groups", "配下組織"), ("documents", "文書")):
                values = impact[field_name]
                t.p(f"{label} {len(values)}件　" + "、".join(values))
            if command["action"] == "利用停止":
                t.p("既存セッションも次の照会から停止します。再招待だけでは解除されません。")
                t.p(f"引継ぎが必要な単独リーダーの組織 {len(impact['sole'])}件　" + "、".join(impact["sole"]))
                t.p(f"担当中の問い合わせ {len(impact['tickets'])}件　関連する閲覧申請 {len(impact['pending'])}件")
            else:
                t.p(f"設定・規程からの参照 {impact['references']}件")
            button("変更を確定", commit_admin_change)
            button("変更を取り消す", navigate, "組織")
        return
    with t.details(classes="panel", data_edit="true"):
        t.summary("組織と管理権限の変更")
        choices(
            "change-action", "変更内容", [(v, v) for v in ("移管", "削除", "付与", "剥奪", "利用停止")], "移管"
        )
        field("change-target", "対象の組織IDまたは利用者ID", "", required=True)
        choices(
            "change-parent",
            "移管先部署",
            [(g["id"], g["name"]) for g in state["groups"] if g["kind"] == "部署"],
            None,
            optional=True,
        )
        button("影響範囲を確認", preview_admin_change, validate=True, cancel=True)


def membership_table(rows):
    with t.div(classes="table-scroll"), t.table():
        t.caption("所属一覧")
        with t.thead(), t.tr():
            for label in ("所属区分", "所属先", "氏名", "表示名", "利用者ID", "役割"):
                t.th(label, scope="col")
        with t.tbody():
            for row in rows:
                with t.tr():
                    for field_name in ("membership", "source", "name", "display_name", "subject", "role"):
                        t.td(row[field_name] or "未登録")


async def load_profile():
    state["profile"] = await request("profile")


async def save_profile(profile):
    await request(
        "profile",
        "PUT",
        dict(expected=profile["generation"], name=value("my-name"), display_name=value("my-display")),
    )
    await navigate("組織")
    state["message"] = "プロフィールを更新しました。"


def organizations():
    group = state["view"]
    if group is None:
        button("自分のプロフィールを確認", load_profile)
        if profile := state.get("profile"):
            with t.div(classes="panel", data_edit="true"):
                field("my-name", "自分の氏名", profile["name"], required=True, maxlength=200)
                field("my-display", "自分の表示名", profile["display_name"], required=True, maxlength=200)
                button("プロフィールを保存", save_profile, profile, validate=True, cancel=True, style="primary")
        create_label = "部署・プロジェクト・属性値を作成" if state["me"]["admin"] else "部署・プロジェクトを作成"
        with t.div(classes="entry"):
            t.strong(f"表示できる部署・プロジェクト・属性値　{len(state['groups'])}件")
            button(create_label, choose_group, {}, style="primary")
        if state["me"]["admin"]:
            change_controls()
            with t.details(classes="panel", data_edit="true"):
                t.summary("利用者を招待")
                field("invite-email", "メールアドレス", "", required=True)
                field("invite-name", "氏名", "", required=True)
                field("invite-display_name", "表示名", "", required=True)
                button("招待を送る", invite_person, validate=True, cancel=True)
        labels = {f["id"]: f["label"] for f in state["fields"]}
        for g in state["groups"]:
            with t.div(classes="entry"):
                with t.div():
                    t.strong(g["name"])
                    t.p(labels[g["kind"]] + " · " + g["id"], classes="muted")
                if g.get("can_list_members"):
                    button("所属一覧", show_roster, g["id"])
                    if state.get("roster") and state["roster"][0] == g["id"]:
                        _, people, offset = state["roster"]
                        membership_table(people[:20])
                        if offset:
                            button("名簿の前へ", show_roster, g["id"], offset - 20)
                        if len(people) > 20:
                            button("名簿の次へ", show_roster, g["id"], offset + 20)
                leads = state["me"]["subject"] in g.get("leaders", [])
                if state["me"]["admin"] or (leads and g["kind"] in ("部署", "プロジェクト")):
                    button("設定", choose_group, g)
                elif "members" in g:
                    with t.details():
                        t.summary("所属を確認")
                        t.p("リーダー　" + "、".join(g["leaders"]))
                        t.p("メンバー　" + ("、".join(g["members"]) or "なし"))
        return
    with t.div(classes="panel", data_edit="true"):
        choices(
            "kind",
            "組織の種別",
            [
                (f["id"], f["label"])
                for f in state["fields"]
                if state["me"]["admin"] or f["id"] in ("部署", "プロジェクト")
            ],
            group.get("kind"),
            required=True,
        )
        field("name", "名称", group.get("name", ""), required=True)
        if state["me"]["admin"]:
            with t.details():
                t.summary("分類候補の辞書（部署・プロジェクトを除く）")
                for key, label in [("aliases", "別名"), ("keywords", "判定語"), ("exclusions", "除外語")]:
                    field(key, label + "（1行に1語）", "\n".join(group.get(key, [])), True)
        choices("parent", "上位の部署・属性値", group_options(), group.get("parent"), optional=True)
        field(
            "leaders",
            "リーダーの利用者ID（1行に1人）",
            "\n".join(group.get("leaders", [state["me"]["subject"]])),
            True,
            required=True,
        )
        field("members", "メンバーの利用者ID（1行に1人）", "\n".join(group.get("members", [])), True)
        with t.details(on_input=update_summary):
            t.summary(condition_summary(group))
            restrictions(group, False)
        button("保存", save_group, group, style="primary", validate=True, cancel=True)
