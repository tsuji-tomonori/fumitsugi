import asyncio
import base64
from contextlib import ExitStack
from uuid import uuid4

import pages.office_ui as office_ui
from actions.attachment_download import UNAVAILABLE, attachment_saver, fetch_attachment, transfer_attachment
from actions.markdown_import import (
    check_files,
    draft_attachment_names,
    missing_links,
    name_key,
    reader_ranges,
    validate_sections,
)
from actions.reader_ai import draw_evidence
from apis.session import ResourceUnavailable, ServiceUnavailable, StaleDecision, request
from components.approval_ui import graph_cards, parse_stage, route_value, selected_stage, stage_selection
from components.controls import edit_button, view_button
from components.document_editor import auxiliary, draft_preview, draw_draft_body, switcher, update_editor
from components.publication_review import progress_heading, render_comparison
from components.ui import (
    auto_values,
    bubbles_options,
    button,
    choices,
    copy_link,
    draw_progress,
    field,
    focus_field,
    group_options,
    link,
    navigate,
    notify,
    open_doc,
    perform,
    progress_summary,
    render,
    route_input,
    section_pager,
    selected,
    state,
    validation,
    value,
    words,
)
from components.visuals import avatar, face, file_label, file_receipt, icon, numbered_heading
from editor import (
    draft_response_matches,
    external_href,
    link_label_projection,
    list_kind,
    sections,
    source_blocks,
    structured_quote,
    suggestions,
    table_quotes,
    validate_title,
)
from editor_contract import (
    BODY_REQUIRED,
    COVER_MAX_BYTES,
    IMPORT_LIMITS,
    OFFICE_LIMITS,
    PERSONAL_DRAFT_BODY_MAX_BYTES,
    TITLE_MAX,
    TITLE_REQUIRED,
)
from js import Event, Uint8Array, document, window
from native_chart_ui import draw_chart, raw_chart
from native_export_ui import Export
from native_inline_ui import render as render_native
from native_state import form_book, submission_data
from native_table_ui import controls as native_controls
from native_table_ui import draw_table
from native_tables import all_locations, source_with_markers
from pages.intake_ui import (
    blank_options,
    draw_imported_files,
    file_list,
    import_form,
    imported_files,
    update_destination,
)
from puepy import t
from rich_editor import RichEditor, rich_controls
from routing.navigation import address
from runtime.organization_inputs import eligible_parents, leader_error

save_attachment = attachment_saver(document)


async def created_document(project, pending):
    proposed = {"project": project, **conditions()}
    if pending.get("document") is not None:
        if proposed != pending["command"]:
            raise ValueError("文書は作成済みです。元の条件で文書を開いてから設定を変更してください。")
        return pending["document"]
    if pending.get("uncertain") and not window.confirm(
        "前回の文書作成の結果が不明です。作業版一覧で重複がないことを確認して、再実行しますか？"
    ):
        raise ValueError("文書作成の再実行を中止しました。入力内容を保持しています。")
    try:
        obj = await request("documents", "POST", proposed)
    except ServiceUnavailable as exc:
        pending["uncertain"] = True
        raise ValueError("文書作成の結果を確認できませんでした。作業版一覧をご確認ください。") from exc
    except ValueError:
        raise
    except Exception as exc:
        pending["uncertain"] = True
        raise ValueError("文書作成の結果を確認できませんでした。作業版一覧をご確認ください。") from exc
    # POST成功を確認したら、その後の画面取得障害では同じ文書を開く操作だけ再試行する。
    pending.clear()
    pending.update(command=proposed, document=obj)
    return obj


async def open_created_document(obj):
    try:
        await open_doc(obj, True, recover_created=True)
    except ServiceUnavailable as exc:
        raise ValueError("文書は作成済みです。同じ条件で文書を開き直してください。") from exc
    doc = state.get("view")
    if not doc or doc["settings"]["id"] != obj["id"] or state.get("denied"):
        raise ValueError("作成済みの文書を開けませんでした。")
    return doc


async def create_doc(pending, fmt=None):
    doc = await open_created_document(await created_document(value("project"), pending))
    if fmt:
        doc["start_office"] = fmt


async def prepare_import(project, intake, pending):
    doc = await open_created_document(await created_document(project, pending))
    doc["intake"] = intake
    state["dirty"] = True
    state["message"] = "Markdownと添付を読み込みました。内容を確認して保存してください。"


async def settings():
    doc = state["view"]["settings"]
    proposed = conditions()
    settings_body = {"project": doc["project"], "expected": doc["sequence"], **proposed}
    if any(isinstance(stage, dict) for name in ("steps", "access_steps") for stage in proposed[name]):
        # 個人IDなどはブラウザーに全名簿を渡さず、権限付きの試行で保存前に確認する。
        await request(
            "documents/" + doc["id"] + "/approval-preview",
            "POST",
            {"applicant": state["me"]["subject"], "settings": settings_body},
        )
        if proposed != conditions():
            raise ValueError("入力が変わりました。再度条件を更新してください。")
    await request("documents/" + doc["id"] + "/settings", "PUT", settings_body)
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
        native = submission_data(value("body"), (state.get("view") or {}).get("settings", {}).get("id"))
        draft = native[0] if native else sections(value("body"))
    except ValueError as exc:
        target.textContent = str(exc)
        return

    def append(tag, text):
        node = document.createElement(tag)
        node.textContent = text
        target.appendChild(node)

    doc = state.get("view") or {}
    names = draft_attachment_names(
        selected("keep-files"),
        imported_files(doc),
        (str(file.name) for file in file_list(document.getElementById("files").files)),
    )

    append("h3", value("title"))
    tables = {table["id"]: table for table in native[1]["tables"]} if native and native[1] else {}
    charts = {chart["id"]: chart for chart in native[1].get("chart_views", [])} if native and native[1] else {}
    for section in draft:
        append("h4", section["heading"])
        pos = 0
        for start, end, identifier, is_chart in all_locations(section["text"]) if tables or charts else []:
            draw_draft_body(target, section["text"][pos:start], names)
            block = document.createElement("div")
            block.className = "native-preview"
            target.appendChild(block)
            if is_chart:
                raw_chart(block, native[1], charts[identifier])
            else:
                render_native(block, tables[identifier], False)
            pos = end
        draw_draft_body(target, section["text"][pos:], names)


def cover_candidates(doc, kept, uploads):
    names = [*kept, *(file["name"] for file in imported_files(doc)), *(str(file.name) for file in uploads)]
    return list(dict.fromkeys(name for name in names if name.casefold().endswith(".png")))


def refresh_cover(event):
    target = event.target
    picker = document.getElementById("cover-attachment")
    if not picker or target.id not in ("keep-files", "files", "cover-attachment"):
        return
    doc = state["view"]
    uploads = file_list(document.getElementById("files").files)
    chosen = str(picker.value)
    items = cover_candidates(doc, selected("keep-files"), uploads)
    picker.replaceChildren()
    for name in ["", *items, *([chosen] if chosen and chosen not in items else [])]:
        option = document.createElement("option")
        option.value = name
        option.textContent = (
            name if name in items else (name + "（添付を引き継いでください）" if name else "指定なし")
        )
        picker.appendChild(option)
    picker.value = chosen


def cover_picker(doc, saved):
    retained = [item["name"] for item in saved["attachments"]] if "attachments" in saved else doc["attachments"]
    carried = [file["name"] for file in (doc.get("intake") or {}).get("files", [])]
    names = list(dict.fromkeys(name for name in [*retained, *carried] if name.casefold().endswith(".png")))
    chosen = (saved.get("cover_attachment") or "") if saved else (doc.get("cover") or {}).get("name", "")
    t.p("この版のPNG添付をカバーにできます（250 KB以内）。", id="cover-guidance", classes="muted")
    t.label("カバー画像", for_="cover-attachment")
    with t.select(id="cover-attachment", aria_describedby="cover-guidance", on_focus=refresh_cover):
        for name in ["", *names]:
            t.option(name or "指定なし", value=name, selected=name == chosen)


def attachment_size(data):
    return len(data) * 3 // 4 - (len(data) - len(data.rstrip("=")))


def editor_attachment_inventory():
    view = state["view"]
    saved = (state.get("personal") or {}) if state.get("use_personal") else {}
    sizes = {item["name"]: item["size"] for item in view.get("attachment_details", [])}
    sizes.update({item["name"]: attachment_size(item["data"]) for item in saved.get("attachments", [])})
    retained = [(name, sizes.get(name), "keep-files") for name in selected("keep-files")]
    imported = [
        (file["name"], file["size"], f"import-file-{i}")
        for i, file in enumerate(view.get("intake", {}).get("files", []))
        if document.getElementById(f"import-file-{i}").checked
    ]
    added = [
        (str(file.name), int(file.size), "files") for file in file_list(document.getElementById("files").files)
    ]
    return [*retained, *imported, *added]


def editor_attachment_errors():
    inventory = editor_attachment_inventory()
    errors = {}
    for name, size, field_key in inventory:
        if size is None:
            errors[field_key] = f"{name}：添付のサイズを確認できません。選び直してください。"
    if not errors:
        for problem in check_files([(name, size) for name, size, _ in inventory], IMPORT_LIMITS, intake=False):
            index = problem.index if problem.index is not None else len(inventory) - 1
            field_key = inventory[index][2]
            errors[field_key] = f"{problem.name}：{problem.message}"
    if cover := value("cover-attachment"):
        matches = [size for name, size, _ in inventory if name == cover]
        if len(matches) != 1 or not cover.casefold().endswith(".png"):
            errors["cover-attachment"] = "カバーは今回の添付から選択してください。"
        elif matches[0] is not None and matches[0] > COVER_MAX_BYTES:
            errors["cover-attachment"] = f"カバーは{COVER_MAX_BYTES:,}バイト以内にしてください。"
    return errors


def publication_errors():
    errors = editor_attachment_errors()
    if body := value("body"):
        try:
            validate_sections(sections(body), IMPORT_LIMITS)
        except ValueError as exc:
            errors["body"] = str(exc)
    return errors


async def collect_attachments(*, submitting=False):
    if errors := editor_attachment_errors():
        raise ValueError("　".join(errors.values()))
    view = state["view"]
    doc = view["settings"]
    intake = imported_files(view)
    files = file_list(document.getElementById("files").files)
    kept = selected("keep-files")
    names = draft_attachment_names(kept, intake, (str(file.name) for file in files))
    seen = set()
    for name in names:
        key = name_key(name)
        if key in seen:
            raise ValueError(f"{name}：添付名が重複しています。")
        seen.add(key)
    if submitting and (view.get("intake") or state.get("use_personal")):
        if errors := missing_links(value("body"), names):
            raise ValueError("　".join(f"{name}：{reason}" for name, reason in errors))
    saved = (state.get("personal") or {}) if state.get("use_personal") else {}
    saved_files = {file["name"]: file for file in saved.get("attachments", [])}
    attachments = []
    for name in kept:
        if name in saved_files:
            attachments.append(saved_files[name])
        else:
            data = await fetch_file(doc["id"], name, True, view.get("id"))
            attachments.append({"name": name, "data": base64.b64encode(data).decode()})
    attachments.extend({"name": file["name"], "data": file["data"]} for file in intake)
    for file in files:
        data = Uint8Array.new(await file.arrayBuffer()).to_py().tobytes()
        if len(data) != int(file.size):
            raise ValueError(f"{file.name}：サイズが選択時と異なります。選び直してください。")
        attachments.append({"name": str(file.name), "data": base64.b64encode(data).decode()})
    if errors := check_files(
        [(item["name"], attachment_size(item["data"])) for item in attachments], IMPORT_LIMITS, intake=False
    ):
        raise ValueError("　".join(f"{problem.name}：{problem.message}" for problem in errors))
    return attachments


async def save():
    view = state["view"]
    doc = view["settings"]
    native = submission_data(value("body"), doc["id"])
    draft = native[0] if native else sections(value("body"))
    validate_sections(draft, IMPORT_LIMITS)
    attachments = await collect_attachments(submitting=True)
    await request(
        "documents/" + doc["id"] + "/revisions",
        "POST",
        {
            "expected": doc["sequence"],
            "title": validate_title(value("title"), TITLE_MAX),
            "reason": value("revision-reason") or None,
            "sections": draft,
            **office_ui.publication(view),
            **({"spreadsheet": native[1]} if native else {}),
            "expected_route": view.get("publication_route"),
            "attachments": attachments,
            "cover_attachment": str(document.getElementById("cover-attachment").value) or None,
            "metadata": selected("doc-metadata"),
        },
    )
    await navigate("編集・承認")
    state["message"] = "公開申請しました。" if view.get("publication_plan") else "公開しました。"


def personal_signature():
    files = file_list(document.getElementById("files").files)
    native = document.getElementById("native-book")
    grid = document.getElementById("native-grid-dialog")
    return (
        value("title"),
        value("body"),
        value("revision-reason"),
        str(native.value) if native else None,
        tuple(selected("keep-files")),
        tuple((str(f.name), int(f.size), int(f.lastModified)) for f in files),
        tuple(selected("doc-metadata")),
        str(document.getElementById("cover-attachment").value),
        bool(document.querySelector("[data-native-editing]")),
        bool(grid and grid.open),
    )


def personal_finished(saved, signature):
    latest = personal_signature() != signature
    state["personal"] = saved
    state["view"].pop("intake", None)
    state.update(use_personal=True, dirty=latest, message="下書きを保存しました。")
    if latest:
        state["preserve_editor_after_save"] = True
        notify("下書きは保存されました。保存中に変更した入力は未保存のままこの画面に保持しています。")


async def personal_request(key, body):
    try:
        saved = await request("documents/" + key + "/personal-draft", "PUT", body)
        if not draft_response_matches(body, saved):
            raise ServiceUnavailable("保存応答と送信した版が一致しません。再試行してください。")
        return saved
    except ServiceUnavailable:
        # A server commit may have preceded an incomplete or unavailable response.
        raise
    except ValueError:
        # A definitive refusal (including an obsolete session) cannot be replayed
        # instead of the next corrected input.
        state.pop("personal_retry", None)
        raise


async def keep_personal():
    text = value("body")
    if len(text.encode()) > PERSONAL_DRAFT_BODY_MAX_BYTES:
        focus_field(document.getElementById("body"))
        raise ValueError(f"下書きの本文は{PERSONAL_DRAFT_BODY_MAX_BYTES // 1000} KB以内にしてください。")
    if (errors := editor_attachment_errors()) and not validation(
        document.getElementById("title").closest("[data-edit]"), errors
    ):
        raise ValueError("添付内容を確認してください。")
    notify("下書きを保存中…")
    try:
        settings = state["view"]["settings"]
        signature = personal_signature()
        native = submission_data(text, settings["id"])
        attachments = await collect_attachments()
        if personal_signature() != signature:
            raise ValueError("保存の準備中に入力が変わりました。新しい入力を保持しているので再試行してください。")
        candidate = dict(
            title=value("title"),
            text=text,
            reason=value("revision-reason") or None,
            **({"spreadsheet": native[1]} if native else {}),
            expected=settings["sequence"],
            attachments=attachments,
            metadata=selected("doc-metadata"),
            cover_attachment=str(document.getElementById("cover-attachment").value) or None,
        )
        pending = state.get("personal_retry")
        if pending and pending["document"] == settings["id"]:
            prior = pending["body"]
            if prior["expected"] != settings["sequence"]:
                state.pop("personal_retry", None)
                raise ValueError(
                    "公開版が更新されました。未確定の保存内容はこの画面に保持しています。最新版を確認してください。"
                )
            # An uncertain earlier PUT must be resolved before saving a changed local snapshot.
            saved = await personal_request(settings["id"], prior)
            state["personal"] = saved
            state.pop("personal_retry", None)
            if candidate == {k: v for k, v in prior.items() if k not in ("generation", "retry_id")}:
                personal_finished(saved, signature)
                return
            if personal_signature() != signature:
                state.update(use_personal=True, dirty=True, preserve_editor_after_save=True)
                notify("前回の保存は確定しました。新しい入力は未保存です。再試行してください。")
                return
        body = {
            **candidate,
            "generation": (state.get("personal") or {}).get("generation", 0),
            "retry_id": uuid4().hex,
        }
        state["personal_retry"] = {"document": settings["id"], "body": body}
        saved = await personal_request(settings["id"], body)
        state.pop("personal_retry", None)
        personal_finished(saved, signature)
    except StaleDecision as exc:
        state.pop("personal_retry", None)
        if form_book() is None:
            raise
        raise ValueError(
            f"保存が競合しました。本文と表の入力はこの画面に残っています。最新版を別タブで確認してください。{exc}"
        ) from exc
    except ServiceUnavailable as exc:
        raise ValueError(
            f"下書きの保存を確認できませんでした。入力内容はこの画面に残っています。再試行できます。{exc}"
        ) from exc


def open_submission(event):
    event.preventDefault()
    if not state["busy"] and validation(event.currentTarget.closest("[data-edit]"), publication_errors()):
        document.getElementById("submission-title").textContent = value("title")
        document.getElementById("publication-submit").showModal()


def close_submission(_event=None):
    if not state["busy"]:
        document.getElementById("publication-submit").close()


def block_submission_cancel(event):
    if state["busy"]:
        event.preventDefault()


async def confirm_submission():
    dialog = document.getElementById("publication-submit")
    cancel = document.getElementById("submission-cancel")
    status = document.getElementById("submission-status")
    cancel.disabled = True
    notify("公開申請中…" if state["view"].get("publication_plan") else "即時公開中…")
    status.focus()
    try:
        await save()
    except StaleDecision as exc:
        if form_book() is None:
            raise
        raise ValueError(
            f"保存が競合しました。本文と表の入力はこの画面に残っています。最新版を別タブで確認してください。{exc}"
        ) from exc
    finally:
        status.hidden = True
        status.textContent = ""
        cancel.disabled = False
        dialog.close()


def submission_controls(doc):
    plan = doc.get("publication_plan")
    view_button(
        "公開申請へ" if plan else "公開へ",
        t,
        classes="primary submit-trigger",
        aria_label="公開申請へ" if plan else "公開へ",
        on_click=open_submission,
        render_label=lambda: face("review" if plan else "upload", "承認を申請" if plan else "公開へ"),
    )
    with t.dialog(id="publication-submit", aria_label="公開内容を確認", on_cancel=block_submission_cancel):
        t.h2("公開承認の申請" if plan else "即時公開の確認")
        with t.div(classes="submission-document"):
            icon("doc", 25)
            t.p(id="submission-title")
            t.small(f"対象：第{doc['settings']['sequence'] + 1}版")
        if plan:
            t.h3("承認ルート", aria_label="承認経路")
            with t.ol():
                for stage in plan:
                    with t.li():
                        avatar(stage, 42)
                        t.span(stage)
        else:
            t.p("この文書は承認なしで公開し、閲覧できる人にすぐ反映します。")
        t.p(id="submission-status", role="status", tabindex=-1, data_operation_status=True, hidden=True)
        with t.div(classes="row"):
            view_button("キャンセル", t, id="submission-cancel", on_click=close_submission)
            button("申請する" if plan else "即時公開する", confirm_submission, style="primary")
            view_button(
                "確認を閉じる",
                t,
                classes="dialog-close",
                on_click=close_submission,
                render_label=lambda: face("close", "確認を閉じる", compact=True),
            )


async def load_personal():
    from components.ui import allow_leave

    if allow_leave():
        state.update(use_personal=True, dirty=True)


async def show_versions(key):
    state["history_detail"] = None
    state["versions"] = await request("documents/" + key + "/versions")


async def show_archived_version(key, revision):
    state["history_detail"] = None
    state["history_detail"] = await request("documents/" + key + "/versions/" + revision)


PUBLICATION_CONFIRMATIONS = {
    "受付停止": "新しい閲覧申請だけを止めます。承認済みの利用者は引き続き閲覧できます。",
    "受付再開": "新しい閲覧申請を受け付けます。閲覧権は自動では付与されません。",
    "掲載停止": "公開版と添付は閲覧できなくなります。掲載停止前の個別の閲覧承認は失効します。",
    "再公開": "公開版を現在の公開範囲で表示します。失効した閲覧承認は戻りません。",
}


async def change_publication(settings, action):
    if not window.confirm(action + "を確定しますか？\n" + PUBLICATION_CONFIRMATIONS[action]):
        return
    await request(
        "documents/" + settings["id"] + "/publication", "POST", dict(action=action, expected=settings["sequence"])
    )
    await navigate("編集・承認")
    state["message"] = action + "を反映しました。"


async def withdraw_submission(doc):
    try:
        await request(
            "documents/" + doc["document"] + "/withdrawal", "POST", {"expected": doc["settings"]["sequence"]}
        )
    except (StaleDecision, ResourceUnavailable) as _:
        doc["actions_stale"] = True
        try:
            await navigate("編集・承認")
        except Exception:
            render()
            raise
        state["message"] = "申請状態または操作権限が変わりました。最新の承認状況を表示しました。"
        return
    await navigate("編集・承認")
    state["message"] = "公開申請を取り下げました。"


async def vote(accept):
    doc = state["view"]
    reason = None if accept else value("vote-reason").strip()
    if not accept and not reason:
        document.getElementById("vote-reason").focus()
        raise ValueError("差し戻し理由を入力してください。")
    try:
        await request(
            "documents/" + doc["document"] + "/votes",
            "POST",
            {
                "revision": doc["id"],
                "accept": accept,
                "expected": doc["settings"]["sequence"],
                "reason": reason,
                **selected_stage(doc["progress"], "publication-stage"),
            },
        )
    except (StaleDecision, ResourceUnavailable) as exc:
        doc["progress"]["can_vote"] = False
        try:
            await navigate("編集・承認")
        except Exception:
            render()
            raise
        state["message"] = (
            "承認権限が変わりました。最新の承認状況を表示しました。"
            if isinstance(exc, ResourceUnavailable)
            else "他の担当者が更新しました。最新の承認状況を表示しました。"
        )
        return
    await navigate("編集・承認")


async def fetch_file(key, name, work, revision=None):
    return await fetch_attachment(request, key, name, work, revision)


async def download(key, name, work, revision=None):
    try:
        await transfer_attachment(
            request, notify, save_attachment, key, name, work, revision, unavailable=ResourceUnavailable
        )
    except ResourceUnavailable as exc:
        raise ResourceUnavailable(UNAVAILABLE) from exc


def draw_inline_links(kind, text, doc, work, selected=None):
    parts = list(reader_ranges(text, doc.get("attachments", []), external_href)) if kind != "code" else []
    if not any(link_kind for _, link_kind, _, _ in parts):
        return False

    def render():
        for label, link_kind, target, (first, last) in parts:
            start, end = (max(first, selected[0]), min(last, selected[1])) if selected else (0, 0)
            quoted = start == first and end == last
            bounds = (start - first, end - first) if start < end else None
            if not link_kind:
                draw_evidence([("span", label)], bounds)
                continue
            pieces, selection = link_label_projection(label, None if quoted else bounds)
            display = "".join(value for _, value in pieces)

            def label_content():
                draw_evidence(pieces, selection)

            if link_kind == "external":
                with t.a(
                    href=target,
                    target="_blank",
                    rel="noopener noreferrer",
                    **({"data_reader_quote": True} if quoted else {}),
                ):
                    label_content()
            elif work:
                button(
                    display,
                    download,
                    doc["document"],
                    target,
                    work,
                    doc.get("id"),
                    style="attachment-link",
                    render_label=label_content,
                )
            else:
                reader_attachment_button(
                    target, doc, inline_label=display, quoted=quoted, render_label=label_content
                )

    with ExitStack() as stack:
        for tag in kind.split("_"):
            if tag != "span":
                stack.enter_context(getattr(t, tag)())
        render()
    return True


def draw_body_pieces(pieces, bounds, doc, work):
    draw_evidence(
        pieces, bounds, render=lambda kind, text, selected: draw_inline_links(kind, text, doc, work, selected)
    )


def draw_body_section(section, excerpt, doc, work):
    for tag, entries, source in source_blocks(section["text"]):
        if tag == "table":
            with t.div(classes="table-scroll", tabindex="0"), t.table():
                for j, (row, raw) in enumerate(zip(entries, source, strict=True)):
                    with t.tr():
                        for cell, bounds in zip(row, table_quotes(raw, excerpt), strict=True):
                            with t.td() if j else t.th(scope="col"):
                                draw_body_pieces(cell, bounds, doc, work)
            continue
        with getattr(t, tag)():
            if tag in ("ol", "ul"):
                for pieces, raw in zip(entries, source, strict=True):
                    with t.li(data_list_kind=list_kind(raw)):
                        draw_body_pieces(pieces, structured_quote(raw, excerpt, tag), doc, work)
            elif tag == "pre":
                draw_evidence(entries, structured_quote(source, excerpt, tag))
            else:
                draw_body_pieces(entries, structured_quote(source, excerpt, tag), doc, work)


def content(doc, work=False, *, show_attachments=True, show_revision=True, show_title=True, scope="reader"):
    if work and show_title and doc["title"]:
        t.h2(doc["title"])
    if doc.get("metadata"):
        t.p(" · ".join(doc["metadata"].values()))
    if show_revision and doc.get("id"):
        t.small(f"第{doc['number']}版 · {doc['created'][:10]}")
    for i, section in enumerate(doc["sections"], 1):
        targeted = not work and i == doc.get("section_index")
        attrs = {"id": f"read-section-{i}", "tabindex": "-1"} if not work else {}
        with t.section(classes="reader-section citation-selected" if targeted else "reader-section", **attrs):
            numbered_heading(i, section["heading"])
            if targeted:
                t.p("引用した節", classes="badge")
            excerpt = state.get("reader_excerpt") if targeted else None
            reference = state.get("reader_native") if targeted else None
            if doc.get("office") and i > len(doc["sections"]) - doc["office"]["count"]:
                t.pre(section["text"], classes="office-excerpt")
                continue
            if book := doc.get("spreadsheet"):
                tables = {table["id"]: table for table in book["tables"]}
                shown, pos = set(), 0
                charts = {chart["id"]: chart for chart in book.get("chart_views", [])}
                for start, end, identifier, is_chart in all_locations(section["text"]):
                    draw_body_section({"text": section["text"][pos:start]}, excerpt, doc, work)
                    if is_chart and identifier in charts:
                        draw_chart(book, charts[identifier], scope, reference=reference)
                    elif identifier in tables:
                        draw_table(tables[identifier], book, scope, reference=reference)
                        shown.add(identifier)
                    pos = end
                draw_body_section({"text": section["text"][pos:]}, excerpt, doc, work)
                for ref in book["placements"]:
                    if ref["section"] == i and ref["table"] not in shown:
                        draw_table(tables[ref["table"]], book, scope, reference=reference)
            else:
                draw_body_section(section, excerpt, doc, work)
    if not work and scope == "reader" and doc.get("spreadsheet") and doc.get("id"):
        Export(doc, save_attachment).controls()
    office_ui.document_controls(doc, save_attachment, work, scope)
    if show_attachments:
        attachment_list(doc, work)


def reader_attachment_button(name, doc, *, inline_label=None, quoted=False, render_label=None):
    def click(event):
        event.preventDefault()
        trigger = event.currentTarget
        feedback = [
            item
            for item in trigger.closest(".reading-layout").querySelectorAll("[data-reader-attachment]")
            if str(item.dataset.readerAttachment) == name
        ]
        asyncio.ensure_future(perform(fetch_and_show, (trigger, feedback), trigger, keep_view=True))

    async def fetch_and_show(trigger, feedback):
        def show(phase, message):
            for item in feedback:
                item.dataset.fileTransfer = phase
                item.textContent = message
                item.hidden = False
                alias = item.previousElementSibling
                if alias != trigger:
                    alias.disabled = phase == "loading"
                    if phase == "loading":
                        alias.setAttribute("aria-busy", "true")
                    else:
                        alias.removeAttribute("aria-busy")

            if not inline_label and (side := trigger.closest(".reading-side")):
                bounds = trigger.getBoundingClientRect()
                limit = min(window.innerHeight, side.getBoundingClientRect().bottom)
                status = trigger.nextElementSibling
                if bounds.bottom > 0 and bounds.top < limit and status.getBoundingClientRect().bottom > limit:
                    status.scrollIntoView(False)

        show("loading", "取得中…")
        try:
            await download(doc["document"], name, False, doc["id"])
        except ResourceUnavailable:
            show("unavailable", UNAVAILABLE)
            raise
        except Exception:
            show("failed", "取得できませんでした。ボタンから再試行できます。")
            raise
        show("started", "ダウンロードを開始しました。")
        file_receipt(trigger, name)

    attrs = {
        "classes": "attachment-link" if inline_label else "",
        "on_click": click,
        **({"data_reader_quote": True} if quoted else {}),
    }
    edit_button(inline_label or "添付 · " + name, t, render_label=render_label, **attrs)
    t.small(
        classes="reader-file-status",
        data_reader_attachment=name,
        data_file_transfer="idle",
        hidden=True,
        aria_hidden="true",
    )


def attachment_list(doc, work=False):
    if doc["attachments"]:
        t.h3("添付ファイル")
    details = {item["name"]: item for item in doc.get("attachment_details", [])}
    for name in doc["attachments"]:
        with t.div(classes="reader-file"):
            if item := details.get(name):
                t.p(f"{item['media_type']} · {item['size']:,} バイト", classes="reader-file-meta muted")
            if work:
                button("添付 · " + name, download, doc["document"], name, work, doc.get("id"))
            else:
                reader_attachment_button(name, doc, render_label=lambda: file_label(name, item))


def conditions():
    return {
        "viewers": selected("viewers"),
        "steps": route_value("step-order"),
        "access_steps": route_value("access-order"),
        "auto_values": selected("auto-values"),
        "request_access": bool(document.getElementById("read-mode") and value("read-mode") == "申請制"),
    }


def condition_summary(doc):
    configured = any(doc.get(k) for k in ("viewers", "steps", "access_steps", "auto_values", "request_access"))
    return "文書の公開条件・閲覧範囲　" + ("設定済み" if configured else "上位設定を継承")


def clear_approval_preview(_event=None):
    if target := document.getElementById("approval-preview-result"):
        target.replaceChildren()


def update_summary(event):
    event.currentTarget.querySelector("summary").textContent = condition_summary(conditions())
    clear_approval_preview()


async def try_approval_route():
    doc = state["view"]["settings"]
    proposed = conditions()
    applicant = value("approval-preview-applicant")
    clear_approval_preview()
    result = await request(
        "documents/" + doc["id"] + "/approval-preview",
        "POST",
        {"applicant": applicant, "settings": {"project": doc["project"], "expected": doc["sequence"], **proposed}},
    )
    if proposed != conditions() or applicant != value("approval-preview-applicant"):
        notify("入力が変わりました。再度試行してください。")
        return
    target = document.getElementById("approval-preview-result")
    labels = {
        "admin": "管理者",
        "project_leader": "所有プロジェクトのリーダー",
        "department": "上位部署のリーダー",
        "provider": "所有プロジェクトのメンバー",
        **{group["id"]: group["name"] + "のリーダー" for group in state["groups"]},
    }

    def line(label, steps):
        if steps and steps[0].startswith("plan:"):
            node = document.createElement("p")
            node.textContent = label + "："
            target.appendChild(node)
            diagram = document.createElement("div")
            diagram.className = "approval-graph"
            target.appendChild(diagram)
            graph_cards(diagram, [parse_stage(step, "plan:") for step in steps], labels)
            return
        node = document.createElement("p")
        node.textContent = (
            label
            + "："
            + (
                " → ".join(labels.get(step, step.removeprefix("person/")) for step in steps)
                if steps
                else "承認段階なし"
            )
        )
        target.appendChild(node)

    for key, label in (("saved", "現在の設定"), ("candidate", "次回申請（未保存の条件）")):
        route = result[key]
        line(label + "・公開", route["publication"])
        line(label + "・閲覧", route["access"])
        for name in ("publication_blocked", "access_blocked"):
            if route.get(name):
                block = document.createElement("p")
                block.className = "error"
                block.textContent = "承認できる担当者がいない段階：" + "、".join(route[name])
                target.appendChild(block)
        node = document.createElement("p")
        node.textContent = (
            label
            + "・申請者の範囲："
            + ("対象外" if not route["audience"] else "編集者" if route["editor"] else "閲覧対象者")
        )
        target.appendChild(node)
        node = document.createElement("p")
        node.textContent = label + "・閲覧方式：" + ("申請制" if route["requires_access"] else "直接閲覧")
        target.appendChild(node)
    for key, label in (("pending_publication", "進行中の公開申請"), ("pending_access", "進行中の閲覧申請")):
        if pending := result[key]:
            line(label + "（" + pending["status"] + "）", pending["steps"])
        else:
            node = document.createElement("p")
            node.textContent = label + "：なし"
            target.appendChild(node)
    notify("試行結果を表示しました。設定、承認、申請は変更していません。")


def approval_preview_controls():
    def try_route(event):
        clear_approval_preview()
        if validation(event.currentTarget.parentElement) and validation(
            document.getElementById("document-settings")
        ):
            asyncio.ensure_future(perform(try_approval_route, (), event.currentTarget, keep_view=True))

    with t.details(on_input=clear_approval_preview):
        t.summary("承認経路の試行")
        field(
            "approval-preview-applicant",
            "試行する申請者ID",
            state["me"]["subject"],
            count_characters=True,
            disabled=not state["me"]["admin"],
        )
        t.p("現在の設定と未保存の条件を比べます。申請者本人または管理者が試行できます。")
        view_button("保存せず承認経路を試行", t, on_click=try_route)
        t.div(id="approval-preview-result", role="status")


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
        paused_id = settings_doc["published"] if settings_doc.get("paused") else None
        if doc.get("id"):
            with t.div(classes="publication-workspace"):
                with t.section(classes="panel", aria_label="申請版の内容"):
                    render_comparison(doc)
                    with t.div(classes="proposal-content"):
                        content(doc, True, show_title=False)
                with t.aside(classes="panel", aria_label="承認状況"):
                    progress_heading(doc.get("progress"))
                    if progress := doc.get("progress"):
                        if doc["id"] == paused_id and progress["status"] == "公開済み":
                            progress = {**progress, "status": "公開済み（掲載停止中）"}
                        draw_progress(progress)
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
                    if (
                        doc["author"] == state["me"]["subject"]
                        and doc["status"] == "承認待ち"
                        and doc.get("editable")
                        and not doc.get("actions_stale")
                    ):
                        button("公開申請を取り下げる", withdraw_submission, doc)
                    if doc.get("progress", {}).get("can_vote") and not doc.get("actions_stale"):
                        stage_selection(
                            doc["progress"], "publication-stage", {g["id"]: g["name"] for g in state["groups"]}
                        )
                        field("vote-reason", "差戻し理由", count_characters=True)
                        t.small("差し戻す場合だけ入力してください。")
                        t.p(
                            "差し戻し理由を入力してください。",
                            id="validation-for-vote-reason",
                            classes="required",
                            hidden=True,
                            data_inline_validation="true",
                            data_required_hint="差し戻し理由を入力してください。",
                        )
                        with t.div(classes="vote-actions"):
                            button(
                                "この版を承認",
                                vote,
                                True,
                                style="primary",
                                render_label=lambda: face("check", "この版を承認"),
                            )
                            button(
                                "差し戻す",
                                vote,
                                False,
                                validate_inline="vote-reason",
                                preserve_on_error=True,
                                render_label=lambda: face("undo", "差し戻す"),
                            )
        if not doc.get("editable", True):
            return
        if settings_doc["published"]:
            button("公開履歴を確認", show_versions, settings_doc["id"])
            for version in state.get("versions") or []:
                label = "現行" if version["current"] else "公開履歴"
                if not version["current"] and version["id"] == paused_id:
                    label = "掲載停止中（再公開の対象）"
                t.p(
                    f"第{version['number']}版　"
                    + label
                    + "　"
                    + version["title"]
                    + "　"
                    + (version["reason"] or "改訂理由なし")
                )
                button("この公開版の内容を確認", show_archived_version, settings_doc["id"], version["id"])
            archived = state.get("history_detail")
            if archived and archived["document"] == settings_doc["id"]:
                with t.section(aria_label="公開履歴の固定版", data_archive_revision=archived["id"]):
                    t.h3("公開履歴の固定版（編集・再計算なし）")
                    content(archived, work=True, show_attachments=False, scope="archive")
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
        intake = doc.get("intake", {})
        native = saved.get("spreadsheet") if saved else doc.get("spreadsheet")
        editor_attrs = {"data_dirty": "true"} if intake else {}
        rich = RichEditor()
        with t.div(
            classes="editor-workspace", on_input=preview, on_change=refresh_cover, data_edit="true", **editor_attrs
        ):
            with t.div(classes="editor-header"):
                switcher(rich, preview)
                with t.div(classes="save-group"):
                    button(
                        "下書きを保存",
                        keep_personal,
                        validate="[data-edit]",
                        style="save-draft",
                        render_label=lambda: face("save", "下書きを保存"),
                    )
                    if saved:
                        with t.span(classes="draft-saved"):
                            face("check", "保存済み")
                    t.span("未保存", classes="draft-unsaved")
                submission_controls(doc)
            with t.div(id="editor-layout", classes="editor-layout"):
                with t.div(id="editor-paper", classes="editor-paper", on_input=update_editor):
                    rich_controls(rich)
                    with t.div(classes="editor-title"):
                        field(
                            "title",
                            "文書名",
                            saved.get("title") or intake.get("title", doc["title"]),
                            required=TITLE_REQUIRED,
                            maxlength=TITLE_MAX,
                            count_characters=True,
                        )
                    with t.div(classes="draft-source"):
                        t.pre(id="draft-code", aria_hidden="true")
                        field(
                            "body",
                            "本文（各節を「## 見出し」で開始）",
                            saved.get("text")
                            or intake.get("body")
                            or source_with_markers(office_ui.editable_sections(doc), native)
                            or "## 概要\n",
                            True,
                            required=BODY_REQUIRED,
                        )
                draft_preview(preview, doc)
                auxiliary()
            office_ui.Office(doc, save_attachment, state.get("history_detail"), OFFICE_LIMITS)
            native_controls(
                settings_doc["id"],
                native,
                rich,
                address("編集・承認", settings_doc["id"]),
                state["me"].get("native_spreadsheets", False),
            )
            with t.div(classes="draft-settings panel", on_input=update_editor):
                tags = [(g["id"], g["name"]) for g in state["groups"] if g["kind"] not in ("部署", "プロジェクト")]
                metadata = (
                    saved.get("metadata") if saved.get("metadata") is not None else list(doc.get("metadata", {}))
                )
                choices("doc-metadata", "文書のメタデータ", tags, metadata, multi=True)
                if tags:
                    edit_button("本文から分類候補を選択", t, on_click=suggest_metadata)
                    t.p(id="suggestion-result", role="status")
                names = (
                    [item["name"] for item in saved["attachments"]]
                    if "attachments" in saved
                    else doc["attachments"]
                )
                choices("keep-files", "引き継ぐ添付", [(name, name) for name in names], names, multi=True)
                draw_imported_files(intake)
                t.label("追加する添付", for_="files")
                t.input(type="file", id="files", multiple=True)
                cover_picker(doc, saved)
                field("revision-reason", "改訂理由", saved.get("reason") or "", count_characters=True)
                t.p("下書きは自分だけに保存され、公開版や承認中の版は変わりません。")
                link("入力を中止", state.get("board_return") or address(state["page"]), style="cancel")
        if not doc.get("can_configure"):
            return
        with t.details(id="document-settings", data_edit="true", on_input=update_summary):
            t.summary(condition_summary(settings_doc))
            restrictions(settings_doc)
            button("条件を更新", settings, validate=True, cancel=True)
        approval_preview_controls()
        return
    if state["projects"]:
        pending_create = {}
        with t.details(classes="panel create", data_edit="true", on_change=update_destination):
            with t.summary():
                face("plus", "文書を作成")
            with t.div(classes="intake-layout"):
                with t.div(classes="new-document panel"):
                    choices(
                        "project", "プロジェクト", [(g["id"], g["name"]) for g in state["projects"]], required=True
                    )
                    with t.details(on_input=update_summary):
                        t.summary(condition_summary({}))
                        restrictions({})
                    blank_options(create_doc, pending_create)
                import_form(prepare_import, sections, pending_create)
    pending = [row for row in state["docs"] if (row.get("progress") or {}).get("can_vote")]
    others = [row for row in state["docs"] if row not in pending]
    page = state.get("section_page")
    if page:
        section_pager("編集・承認", page)
    pending_count = page["pending_total"] if page else len(pending)
    other_count = page["total"] - pending_count if page else len(others)
    for heading, rows, count in (
        ("自分が担当する公開承認", pending, pending_count),
        ("作業版と公開承認の履歴", others, other_count),
    ):
        if rows:
            t.h2(f"{heading}（{count}件）")
        for row in rows:
            with t.div(classes="entry", data_stage=(row.get("progress") or {}).get("status", "未執筆")):
                glyph = "review" if rows is pending else "doc"
                link(row["title"], address("編集・承認", row["id"]), style="actionlink", glyph=glyph)
                t.small(progress_summary(row.get("progress")), classes="badge")
    if not state["docs"]:
        t.p("担当する作業版はまだありません。")
        link("執筆の手順を確認", address("操作ガイド", role="執筆する人"))


GROUP_DICTIONARY_FIELDS = (("aliases", "別名"), ("keywords", "判定語"), ("exclusions", "除外語"))


def group_dictionary_allowed(kind):
    return state["me"]["admin"] and kind not in ("部署", "プロジェクト")


def show_group_dictionary(_event):
    panel = document.getElementById("group-dictionary")
    if panel:
        enabled = group_dictionary_allowed(value("kind"))
        panel.hidden = not enabled
        for field_key, _label in GROUP_DICTIONARY_FIELDS:
            document.getElementById(field_key).disabled = not enabled


def new_parent_options(kind):
    return eligible_parents(state["groups"], kind, state["me"])


def group_kind_changed(event):
    show_group_dictionary(event)
    parent = document.getElementById("parent")
    previous = str(parent.value)
    parent.replaceChildren()
    choices = [("", "指定なし"), *new_parent_options(value("kind"))]
    for key, label in choices:
        option = document.createElement("option")
        option.value = key
        option.textContent = label
        parent.appendChild(option)
    parent.value = previous if previous in dict(choices) else ""
    if previous and not parent.value:
        document.getElementById(
            "parent-hint"
        ).textContent = "種別が変わったため、以前の上位組織の選択を解除しました。"
    else:
        document.getElementById("parent-hint").textContent = "選択できる上位組織だけを表示します。"


def group_input_validation(existing):
    errors = {}
    me = state["me"]
    if message := leader_error(words("leaders"), me):
        errors["leaders"] = message
    if not existing and (parent := value("parent")) and parent not in dict(new_parent_options(value("kind"))):
        errors["parent"] = "選択できる上位組織を指定してください。"
    return validation(document.getElementById("group-settings"), errors)


async def save_group(existing):
    key = existing.get("id", "")
    payload = {
        "kind": existing["kind"] if key else value("kind"),
        "name": value("name"),
        "parent": existing["parent"] if key else value("parent") or None,
        "leaders": words("leaders"),
        "members": words("members"),
        "viewers": selected("viewers"),
        "steps": route_value("step-order"),
        "access_steps": route_value("access-order"),
        "auto_values": selected("auto-values"),
        "expected": existing.get("generation", 0),
    }
    if group_dictionary_allowed(payload["kind"]):
        payload.update({key: words(key) for key, _label in GROUP_DICTIONARY_FIELDS})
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
    try:
        await request("organization-changes", "POST", {"change": command, "receipt": impact["receipt"]})
    except StaleDecision:
        state["change_preview"] = None
        try:
            state["change_preview"] = (command, await request("organization-changes/preview", "POST", command))
        except Exception:
            render()
            raise
        state["message"] = "影響範囲が変わりました。最新の内容を確認してから確定してください。"
        return
    except ResourceUnavailable:
        state["change_preview"] = None
        try:
            await navigate("組織")
        except Exception:
            render()
            raise
        state["message"] = "管理権限を確認してください。"
        return
    await navigate("組織")
    state["message"] = "管理変更を記録しました。"


def change_destination(event):
    if event.target.id != "change-action":
        return
    field = document.getElementById("change-parent")
    moving = str(event.target.value) == "移管"
    field.parentElement.hidden = not moving
    field.disabled = not moving
    field.required = moving
    if not moving:
        field.dispatchEvent(Event.new("input", bubbles_options()))


def change_controls():
    if item := state.get("change_preview"):
        command, impact = item
        with t.div(classes="panel organization-change-confirmation"):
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
                for key, label in (
                    ("reviews", "担当する公開審査"),
                    ("pending", "関連する閲覧申請のID"),
                    ("grants", "再評価する承認済み閲覧権"),
                    ("admin_possible", "Cognito管理者属性が未確認の審査候補"),
                ):
                    rows = impact.get(key)
                    t.p(f"{label} 未確認" if rows is None else f"{label} {len(rows)}件　" + "、".join(rows))
                t.p("操作中の管理者：" + (impact.get("admin_retained") or "未確認") + " は利用を継続します。")
            else:
                t.p(f"設定・規程からの参照 {impact['references']}件")
            style = "danger" if command["action"] in ("削除", "利用停止") else ""
            button("変更を確定", commit_admin_change, style=style)
            button("変更を取り消す", navigate, "組織")
        return
    with t.details(classes="panel", data_edit="true", on_change=change_destination):
        t.summary("組織と管理権限の変更")
        choices(
            "change-action", "変更内容", [(v, v) for v in ("移管", "削除", "付与", "剥奪", "利用停止")], "移管"
        )
        field("change-target", "対象の組織IDまたは利用者ID", "", required=True)
        destinations = [(g["id"], g["name"]) for g in state["groups"] if g["kind"] == "部署"]
        with t.div():
            choices("change-parent", "移管先部署", [("", "移管先を選択"), *destinations], "", required=True)
        button("影響範囲を確認", preview_admin_change, validate=True, cancel=True)


def membership_table(rows):
    with t.div(classes="table-scroll"), t.table():
        t.caption("所属一覧")
        with t.thead(), t.tr():
            for label in ("所属区分", "所属先", "氏名", "表示名", "利用者ID", "役割", "利用状態"):
                t.th(label, scope="col")
        with t.tbody():
            for row in rows:
                with t.tr():
                    for field_name in (
                        "membership",
                        "source",
                        "name",
                        "display_name",
                        "subject",
                        "role",
                        "status",
                    ):
                        t.td(row.get(field_name) or "未登録")


async def load_profile():
    state["profile"] = await request("profile")


async def load_profile_contact():
    profile = state["profile"]
    profile.pop("verified_contact", None)
    profile.pop("contact_status", None)
    previous = document.getElementById("profile-contact-value")
    if previous:
        previous.textContent = "連絡先：確認中"
    try:
        state["profile"] = await request("profile?contact=true")
    except Exception:
        if previous:
            previous.textContent = "連絡先：未確認"
        raise
    state["dirty"] = False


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
        button("自分のプロフィールを確認", load_profile, element_id="profile-open")
        if profile := state.get("profile"):
            button("確認済みの連絡先を確認", load_profile_contact, element_id="profile-contact")
            if "contact_status" in profile:
                t.p(
                    "連絡先：" + (profile.get("verified_contact") or "未確認"),
                    classes="muted",
                    id="profile-contact-value",
                )
            with t.div(classes="panel", data_edit="true", id="profile-editor"):
                field("my-name", "自分の氏名", profile["name"], count_characters=True)
                field("my-display", "自分の表示名", profile["display_name"], count_characters=True)
                button("プロフィールを保存", save_profile, profile, validate=True, cancel=True, style="primary")
        create_label = "部署・プロジェクト・属性値を作成" if state["me"]["admin"] else "部署・プロジェクトを作成"
        with t.div(classes="entry"):
            t.strong(f"表示できる部署・プロジェクト・属性値　{len(state['groups'])}件")
            button(create_label, choose_group, {}, style="primary")
        if state["me"]["admin"]:
            change_controls()
            with t.details(classes="panel", data_edit="true", data_collapse_on_cancel="true"):
                t.summary("利用者を招待")
                field(
                    "invite-email", "メールアドレス", "", required=True, input_mode="email", count_characters=True
                )
                field("invite-name", "氏名", "", required=True, count_characters=True)
                field("invite-display_name", "表示名", "", required=True, count_characters=True)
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
    with t.div(classes="panel", data_edit="true", id="group-settings"):
        kinds = [
            (entry["id"], entry["label"])
            for entry in state["fields"]
            if state["me"]["admin"] or entry["id"] in ("部署", "プロジェクト")
        ]
        kind = group.get("kind") or (kinds[0][0] if kinds else "")
        existing = bool(group.get("id"))
        with t.div(on_change=group_kind_changed):
            choices("kind", "組織の種別", kinds, kind, required=True, disabled=existing)
        field("name", "名称", group.get("name", ""), required=True)
        if state["me"]["admin"]:
            allowed = group_dictionary_allowed(kind)
            with t.details(id="group-dictionary", hidden=not allowed):
                t.summary("分類候補の辞書（部署・プロジェクトを除く）")
                for key, label in GROUP_DICTIONARY_FIELDS:
                    field(
                        key,
                        label + "（1行に1語）",
                        "\n".join(group.get(key, [])),
                        True,
                        line_unit="語",
                        disabled=not allowed,
                    )
        parent = group.get("parent")
        parents = new_parent_options(kind)
        if existing and parent and parent not in dict(parents):
            parents.append((parent, dict(group_options()).get(parent, "現在の上位組織")))
        choices("parent", "上位の部署・属性値", parents, parent, optional=True, disabled=existing)
        t.p(
            "種別と上位組織は作成時に確定します。組織の移管は管理変更から行います。"
            if existing
            else "選択できる上位組織だけを表示します。",
            id="parent-hint",
            classes="muted",
        )
        field(
            "leaders",
            "リーダーの利用者ID（1行に1人）",
            "\n".join(group.get("leaders", [state["me"]["subject"]])),
            True,
            required=True,
            line_unit="人",
        )
        field(
            "members",
            "メンバーの利用者ID（1行に1人）",
            "\n".join(group.get("members", [])),
            True,
            line_unit="人",
        )
        with t.details(on_input=update_summary):
            t.summary(condition_summary(group))
            restrictions(group, False)
        button(
            "保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True
        )
