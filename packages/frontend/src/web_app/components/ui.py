import asyncio
import re
from urllib.parse import urlencode

from apis.session import ResourceUnavailable, ServiceUnavailable, request, store
from components.controls import dom_button, edit_button, operation
from components.reading import align_focus
from components.visuals import link_content, stage_cells
from editor_contract import FORM_FIELDS
from js import Event, Object, document, window
from puepy import Application, t
from routing.navigation import (
    access_detail_available,
    address,
    board_page,
    catalog_support,
    decode,
    document_page,
    legacy_catalog,
    menu,
    share_text,
    space_index,
    valid_detail,
)
from runtime.reader_state import clear_reader_chat, prune_reader_chat, public_revisions

app = Application()
browser = window
state = {
    "page": "文書",
    "groups": [],
    "docs": [],
    "rules": [],
    "view": None,
    "result": None,
    "busy": False,
    "message": "",
    "error": False,
    "config": {},
    "me": {},
    "query": "",
}


def render():
    app.mount("#app")


def value(key):
    return str(document.getElementById(key).value).strip()


def selected(key):
    return [str(item.value) for item in document.getElementById(key).selectedOptions]


def line_values(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def words(key):
    return line_values(value(key))


def notify(message, error=False):
    state.update(message=message, error=error)
    if status := document.querySelector("dialog[open] [data-operation-status]"):
        status.setAttribute("role", "alert" if error else "status")
        status.textContent = message
        status.hidden = not message
        return
    node = document.getElementById("operation-status")
    if node:
        node.setAttribute("role", "alert" if error else "status")
        node.textContent = message
        node.parentElement.hidden = not message
        node.parentElement.className = "notice error" if error else "notice"


def allow_leave():
    if state.get("dirty") and not window.confirm("保存していない入力を破棄して移動しますか？"):
        notify("入力内容を保持しました。編集を続けられます。")
        return False
    return True


def exceeded_line_limit(item):
    maximum = item.getAttribute("data-max-lines")
    exceeded = maximum and len(line_values(str(item.value))) > int(maximum)
    return int(maximum) if exceeded else None


def exceeded_line_length(item):
    maximum = item.getAttribute("data-max-line-length")
    if maximum and any(len(line) > int(maximum) for line in line_values(str(item.value))):
        return int(maximum)
    return None


def exceeded_character_limit(item):
    maximum = item.getAttribute("data-max-characters")
    if maximum and len(str(item.value).strip()) > int(maximum):
        return int(maximum)
    return None


def exceeded_selection_limit(item):
    maximum = item.getAttribute("data-max-selected")
    if maximum and item.selectedOptions.length > int(maximum):
        return int(maximum)
    return None


def repeated_lines(item):
    if item.getAttribute("data-unique-lines") == "true":
        lines = line_values(str(item.value))
        return len(set(lines)) != len(lines)
    return False


def invalid_field(item):
    """保存前と修正中に、必須入力と保存契約の形式を同じ条件で検査する。"""
    if item.matches(":disabled"):
        return False
    value = str(item.value).strip()
    pattern = item.getAttribute("data-input-pattern")
    return (
        not item.checkValidity()
        or (item.required and not value)
        or exceeded_line_limit(item) is not None
        or exceeded_line_length(item) is not None
        or exceeded_character_limit(item) is not None
        or exceeded_selection_limit(item) is not None
        or repeated_lines(item)
        or bool(value and pattern and re.search(str(pattern), value) is None)
    )


def field_error_id(item):
    return f"validation-for-{item.id}"


def field_description(item, *, invalid):
    """修正案内だけを付け外しし、既存の入力ガイドは残す。"""
    key = field_error_id(item)
    hints = [hint for hint in str(item.getAttribute("aria-describedby") or "").split() if hint != key]
    if invalid:
        item.setAttribute("aria-invalid", "true")
        hints.append(key)
    else:
        item.removeAttribute("aria-invalid")
    if hints:
        item.setAttribute("aria-describedby", " ".join(hints))
    else:
        item.removeAttribute("aria-describedby")


def inline_validation(item, *, show=False):
    hint = document.getElementById(field_error_id(item))
    if not hint or not hint.hasAttribute("data-inline-validation"):
        return True
    invalid = invalid_field(item)
    if show or not invalid:
        if default_hint := hint.getAttribute("data-required-hint"):
            maximum = exceeded_character_limit(item)
            hint.textContent = f"{maximum}文字以内で入力してください。" if maximum else default_hint
        hint.hidden = not invalid
        field_description(item, invalid=invalid)
    if show and invalid:
        item.focus()
    return not invalid


def mark_dirty(event):
    target = event.target
    if target.matches("input,textarea,select"):
        inline_validation(target)
    summary = document.getElementById("validation")
    if summary and not summary.hidden and target.matches("input,textarea,select") and not invalid_field(target):
        for item in summary.querySelectorAll("button"):
            if item.dataset.field == target.id:
                field_description(target, invalid=False)
                item.parentElement.remove()
        if not summary.querySelector("button"):
            summary.hidden = True
    if target.closest("[data-edit]") and target.matches("input,textarea,select"):
        state["dirty"] = True
        target.closest("[data-edit]").setAttribute("data-dirty", "true")


async def perform(fn, args, trigger=None, *, keep_view=False, preserve_on_error=False):
    if state["busy"]:
        return
    prior_url = state.get("url")
    prior_access = store.getItem("access")
    prior_height = window.scrollY
    anchor = None
    if preserve_on_error and prior_height and state.get("page") == "文書" and not state.get("view"):
        for link_node in document.querySelectorAll("article a"):
            bounds = link_node.getBoundingClientRect()
            if 0 <= bounds.top < window.innerHeight:
                anchor = (link_node, bounds.top)
                break
    restore_focus = (keep_view or preserve_on_error) and trigger and document.activeElement == trigger
    state.update(busy=True, error=False, scroll_before_notice=prior_height)
    if trigger:
        trigger.setAttribute("aria-busy", "true")
        trigger.disabled = True
    notify("処理中…")
    try:
        await fn(*args)
    except Exception as exc:
        if document.querySelector(".workspace") and store.getItem("access"):
            notify(str(exc), True)
            if anchor and prior_url == current_url() and anchor[0].isConnected:
                window.scrollBy(0, anchor[0].getBoundingClientRect().top - anchor[1])
            return
        if (
            preserve_on_error
            and prior_access == store.getItem("access")
            and prior_access
            and prior_url == current_url()
        ):
            notify(str(exc), True)
            return
        state.update(error=True, message=str(exc))
    finally:
        state["busy"] = False
        state.pop("scroll_before_notice", None)
        if trigger:
            trigger.disabled = False
            trigger.removeAttribute("aria-busy")
            if restore_focus and trigger.isConnected and document.activeElement in (trigger, document.body):
                options = Object.new()
                options.preventScroll = True
                trigger.focus(options)
    preserve_editor = state.pop("preserve_editor_after_save", False)
    if (keep_view or preserve_editor) and state.get("url") == prior_url and store.getItem("access"):
        return
    if state["message"] == "処理中…":
        state["message"] = ""
    inquiry = state.pop("inquiry_result_focus", None)
    on_inquiry_board = inquiry and trigger and state.get("url") == prior_url == current_url()
    focused = document.activeElement
    focus_audit = (
        state.pop("audit_result_focus", False)
        and trigger
        and (state.get("url") == prior_url == current_url() and focused in (trigger, document.body))
    )
    focus_outcome = on_inquiry_board and focused in (trigger, document.body)
    keep_focus_id = str(focused.id or "") if on_inquiry_board and not focus_outcome and focused else ""
    if trigger and trigger.id == "profile-open" and state.get("profile") and prior_url == current_url():
        keep_focus_id = "my-name" if focused in (trigger, document.body) else str(focused.id)
    render()
    if conversation := document.querySelector(".reader-conversation"):
        if state.pop("reader_latest", None):
            conversation.scrollTop = conversation.scrollHeight
        elif (index := state.pop("reader_selected_turn", None)) is not None:
            if turn := conversation.children.item(index):
                conversation.scrollTop = turn.offsetTop + turn.offsetHeight - conversation.clientHeight
    if state.get("url") != prior_url and (heading := document.querySelector("article h1")):
        heading.setAttribute("tabindex", "-1")
        heading.focus()
    if (section := state.pop("reader_focus", None)) and (
        target := document.getElementById(f"read-section-{section}")
    ):
        target.focus()
        viewport_top, viewport_bottom = align_focus(target)
        mark = target.querySelector("[data-reader-quote]")
        if mark:
            area = mark.getBoundingClientRect()
            if (
                mark.hasAttribute("data-native-citation")
                or area.top < viewport_top + 4
                or area.bottom > viewport_bottom - 4
            ):
                mark.focus()
                align_focus(mark)
    elif (restore := state.pop("restore_scroll", None)) is not None:
        window.scrollTo(0, restore)
        if href := state.pop("restore_list_link", None):
            for target in document.querySelectorAll("article a[href]"):
                if target.getAttribute("href") == href:
                    options = Object.new()
                    options.preventScroll = True
                    target.focus(options)
                    break
            else:
                if state["page"] == "操作履歴":
                    window.scrollTo(0, 0)
    elif state.pop("audit_search_focus", False) and (heading := document.getElementById("audit-search-result")):
        heading.focus()
    elif focus_audit and (heading := document.getElementById("audit-result-heading")):
        heading.focus()
    elif focus_outcome and (
        outcome := document.getElementById("inquiry-outcome-" + inquiry)
        or document.getElementById("task-board-heading")
    ):
        outcome.focus()
    elif keep_focus_id and (target := document.getElementById(keep_focus_id)) and not target.matches(":disabled"):
        target.focus()
    elif (
        state.get("url") == prior_url
        and prior_height
        and state.get("inquiries")
        and state.get("page") == "操作履歴"
    ):
        window.scrollTo(0, prior_height)


def focus_field(item):
    if item.id in ("title", "body") and (item.closest(".show-preview") or item.hidden):
        document.getElementById("edit-source").click()
    details = item.closest("details")
    while details:
        details.open = True
        details = details.parentElement.closest("details")
    item.focus()


def validation(container, extra=None):
    extra = extra or {}
    invalid = [
        item
        for item in container.querySelectorAll("input,textarea,select")
        if invalid_field(item) or str(item.id) in extra
    ]
    summary = document.getElementById("validation")
    for previous in summary.querySelectorAll("button[data-field]"):
        if item := document.getElementById(previous.dataset.field):
            field_description(item, invalid=False)
    summary.replaceChildren()
    if not invalid:
        summary.hidden = True
        return True
    summary.hidden = False
    summary.textContent = "次の項目を確認してください。"
    for item in invalid:
        row = document.createElement("div")
        link = dom_button("view", document)
        link.dataset.field = item.id
        link.textContent = (
            str(item.labels.item(0).textContent).replace("*", "").strip() if item.labels.length else item.id
        )
        hint = document.createElement("span")
        hint.id = field_error_id(item)
        hint.textContent = (
            "必須項目です。入力してください。"
            if item.required and not str(item.value).strip()
            else "入力内容を確認してください。"
        )
        if maximum := exceeded_line_limit(item):
            unit = item.getAttribute("data-line-unit")
            hint.textContent = f"{maximum}{unit}以内にしてください（1行に1{unit}）。"
        elif maximum := exceeded_line_length(item):
            hint.textContent = f"1行を{maximum}文字以内にしてください。"
        elif maximum := exceeded_selection_limit(item):
            hint.textContent = f"{maximum}件以内で選択してください。"
        elif repeated_lines(item):
            hint.textContent = "同じ項目を一度ずつ指定してください。"
        elif maximum := exceeded_character_limit(item):
            hint.textContent = f"{maximum}文字以内で入力してください。"
        if message := extra.get(str(item.id)):
            hint.textContent = message
        row.appendChild(link)
        row.appendChild(hint)
        summary.appendChild(row)
        field_description(item, invalid=True)
    focus_field(invalid[0])
    return False


def button(
    label,
    fn,
    *args,
    style="",
    element_id=None,
    validate=False,
    validate_inline=None,
    cancel=False,
    preserve_on_error=False,
    render_label=None,
):
    def click(event):
        event.preventDefault()
        scope = event.currentTarget.closest("[data-edit]")
        dirty = document.querySelectorAll("[data-dirty]")
        if any(node != scope for node in dirty) and not allow_leave():
            return
        if validate_inline and not inline_validation(document.getElementById(validate_inline), show=True):
            return
        if callable(validate):
            if not validate():
                return
        elif validate:
            container = (
                event.currentTarget.closest(validate)
                if isinstance(validate, str)
                else event.currentTarget.parentElement
            )
            if not container or not validation(container):
                return
        asyncio.ensure_future(perform(fn, args, event.currentTarget, preserve_on_error=preserve_on_error))

    operation(t, label, fn, click, style, element_id, render_label)
    if cancel:
        link("入力を中止", state.get("board_return") or address(state["page"]), style="cancel")


def close_empty_panel(panel):
    """未編集で中止したときは、そのパネルの入力エラーだけを消して見出しに戻す。"""
    summary = document.getElementById("validation")
    for previous in summary.querySelectorAll("button[data-field]"):
        if (item := document.getElementById(previous.dataset.field)) and panel.contains(item):
            field_description(item, invalid=False)
            previous.parentElement.remove()
    if not summary.querySelector("button"):
        summary.hidden = True
    panel.open = False
    panel.querySelector("summary").focus()


def link(label, href, *, current=False, style="", glyph=None, **attrs):
    def follow(event):
        if event.ctrlKey or event.metaKey or event.shiftKey or event.altKey:
            return
        event.preventDefault()
        if style == "cancel" and state.get("url") == href and event.currentTarget.closest("#profile-editor"):
            if not state["busy"] and allow_leave():
                state.update(profile=None, dirty=False)
                render()
                document.getElementById("profile-open").focus()
            return
        if state.get("url") == href and state.get("view") is None and not state.get("dirty"):
            if style == "cancel" and (panel := event.currentTarget.closest("details[data-collapse-on-cancel]")):
                close_empty_panel(panel)
                return
            if nav := document.getElementById("purpose"):
                nav.classList.remove("open")
                document.getElementById("nav-toggle").setAttribute("aria-expanded", "false")
            return
        if allow_leave():
            asyncio.ensure_future(perform(visit, (href,)))

    if not label or not label.strip():
        raise ValueError("リンク名がありません。")
    attrs.update(data_intent="view", aria_current="page" if current else "false")
    with t.a(href=href, on_click=follow, classes=style, **attrs):
        link_content(label, glyph)


def input_label(key, label, required):
    with t.label(for_=key):
        if required:
            t.span("* ", classes="required", title="必須", aria_hidden="true")
        t.span(label)


def field(
    key,
    label,
    initial="",
    multiline=False,
    *,
    required=False,
    maxlength=None,
    input_mode=None,
    line_unit=None,
    count_characters=False,
    disabled=False,
    conditional=False,
):
    if key.startswith("quote-"):
        contract_key = "quote"
    elif key.startswith("reply-"):
        contract_key = "inquiry-answer"
    elif key.startswith("reason-"):
        contract_key = "access-reason"
    else:
        contract_key = key
    spec = FORM_FIELDS.get(contract_key)
    if spec and not conditional:
        maxlength = spec["maximum"] or maxlength
        required = spec["required"]
    input_label(key, label, required)
    length_attr = "data_max_characters" if count_characters else "maxlength"
    attrs = {length_attr: maxlength} if maxlength is not None else {}
    if multiline:
        if line_unit and spec and spec["maximum_items"] is not None:
            attrs.update(data_max_lines=spec["maximum_items"], data_line_unit=line_unit)
            if (maximum_item := spec.get("maximum_item_length")) is not None:
                attrs["data_max_line_length"] = maximum_item
            if spec.get("unique_items"):
                attrs["data_unique_lines"] = "true"
        t.textarea(initial, id=key, required=required, disabled=disabled, **attrs)
    else:
        if spec and spec["pattern"]:
            attrs["data_input_pattern"] = spec["pattern"]
        if input_mode:
            attrs["inputmode"] = input_mode
        t.input(id=key, value=initial, required=required, disabled=disabled, **attrs)


def choices(key, label, options, current=None, multi=False, optional=False, required=False, disabled=False):
    attrs = {}
    if spec := FORM_FIELDS.get(key):
        required = spec["required"]
        if multi and (maximum := spec.get("maximum_items")) is not None:
            attrs["data_max_selected"] = maximum
    input_label(key, label, required)
    current = current if isinstance(current, list) else [current]
    with t.select(id=key, multiple=multi, required=required, disabled=disabled, **attrs):
        if optional:
            t.option("指定なし", value="", selected=not any(current))
        for val, name in options:
            t.option(name, value=val, selected=val in current)


def bubbles_options():
    options = Object.new()
    options.bubbles = True
    return options


def route_input(key, title, steps):
    from components.approval_ui import editor

    options = route_options(title)
    editor(
        key,
        title,
        steps,
        dict(options),
        {g["id"]: g["name"] for g in state["groups"]},
        lambda entries: sequential_input(key, title, entries, options),
        state,
    )


def route_options(title):
    options = [
        ("admin", "管理者"),
        ("project_leader", "所有プロジェクトのリーダー"),
        ("department", "上位部署のリーダー"),
        ("provider", "所有プロジェクトのメンバー"),
        *((g["id"], g["name"] + "のリーダー") for g in state["groups"] if g["kind"] in ("部署", "プロジェクト")),
    ]
    if title == "閲覧承認順":
        options.extend(
            ("delegate/" + g["id"], g["name"] + "の所属者は部署リーダー、その他は所有プロジェクトのリーダー")
            for g in state["groups"]
            if g["kind"] == "部署"
        )
    return options


def sequential_input(key, title, steps, options):
    choices(key + "-choice", title + "の担当", options)

    def append(event):
        target = document.getElementById(key)
        target.value = (str(target.value).strip() + "\n" + value(key + "-choice")).strip()
        state["dirty"] = True
        target.dispatchEvent(Event.new("input", bubbles_options()))

    edit_button("担当を末尾に追加", t, on_click=append)
    labels = dict(options)

    def show_order(event):
        listing = document.getElementById(key + "-stages")
        listing.replaceChildren()
        for stage in words(key):
            item = document.createElement("li")
            item.textContent = labels.get(stage, stage)
            listing.appendChild(item)

    with t.div(on_input=show_order):
        field(key, title + "（上から順に1行1段。個人は person/利用者ID）", "\n".join(steps), True, line_unit="段")
    with t.ol(id=key + "-stages", classes="stages", aria_label=title):
        for stage in steps:
            t.li(labels.get(stage, stage))


def progress_summary(item):
    if item is None:
        return "未執筆"
    if item["status"] == "承認待ち":
        if any("id" in stage for stage in item["stages"]):
            ready = [stage["label"] for stage in item["stages"] if stage["status"] == "承認待ち"]
            return "承認待ち（" + "、".join(ready) + "）"
        for index, stage in enumerate(item["stages"], 1):
            if stage["status"] == "承認待ち":
                return f"承認待ち（{index}/{len(item['stages'])}段階・{stage['label']}）"
    return item["status"]


def draw_progress(item, *, access_title=""):
    t.strong(progress_summary(item), classes="badge")
    if item.get("next_action"):
        details = [
            item["task_kind"],
            *(["現在の担当：" + item["assignee"]] if item["assignee"] else []),
            item["next_action"],
        ]
        t.p(" ／ ".join(details), classes="progress-caption")
    if item["stages"]:
        if any("id" in stage for stage in item["stages"]):
            from components.approval_ui import layers, stage_aliases

            aliases = stage_aliases(item["stages"], {g["id"]: g["name"] for g in state["groups"]})
            with t.div(classes="approval-graph", aria_label="並列承認の進捗"):
                for index, layer in enumerate(layers(item["stages"])):
                    if index:
                        t.p("↓ 先行段階がすべて完了すると進む", classes="approval-graph-arrow")
                    if len(layer) > 1:
                        t.p(f"並列：{len(layer)}段階", classes="approval-graph-caption")
                    with t.div(
                        classes="approval-graph-lane",
                        role="group",
                        aria_label="並列段階" if len(layer) > 1 else "承認段階",
                    ):
                        for stage in layer:
                            t.div(
                                aliases[stage["id"]]
                                + "　"
                                + stage["label"]
                                + "\n"
                                + stage["status"]
                                + ("（あなたが判断可能）" if stage["can_vote"] else "")
                                + (
                                    "\n先行：" + "、".join(aliases.get(p, p) for p in stage["after"])
                                    if stage["after"]
                                    else "\n開始"
                                )
                                + ("\n処理者：" + stage["actor"] if stage.get("actor") else ""),
                                classes="approval-graph-node",
                            )
            return
        attrs = {"classes": "access-stages", "aria_label": f"{access_title}の閲覧承認状況"} if access_title else {}
        with t.div(classes="table-scroll"), t.table(**attrs):
            with t.thead():
                with t.tr():
                    for label in ("順番", "承認担当", "状況", "処理者"):
                        t.th(label, scope="col")
            with t.tbody():
                for i, stage in enumerate(item["stages"], 1):
                    with t.tr(data_stage_status=stage["status"]):
                        stage_cells(i, stage, item.get("task_kind") == "公開承認")


def auto_values(settings):
    choices(
        "auto-values",
        "この階層の閲覧承認を省略する所属・役職",
        group_options(),
        settings.get("auto_values", []),
        multi=True,
    )


def group_options(kind=None):
    return [(g["id"], g["name"]) for g in state["groups"] if not kind or g["kind"] == kind]


def current_url():
    return str(window.location.hash)


def history_index(entry):
    return int(getattr(entry, "index", entry) or 0)


def record(href, replace=False):
    if href != current_url() or window.history.state is None:
        entry = Object.new()
        entry.index = state.get("index", 0) + (0 if replace else 1)
        entry.parent = state.get("board_return") or state.get("list_url") or address("文書")
        method = window.history.replaceState if replace else window.history.pushState
        method(entry, "", href)
        state["index"] = int(entry.index)
    state["url"] = href


async def document_hits(query):
    hits = await request("search", "POST", {"query": query})
    grouped = {}
    for hit in hits:
        grouped.setdefault(hit["document"], hit)
    return list(grouped.values())


async def public_document(key, params):
    suffix = "?revision=" + params["revision"] if "revision" in params else ""
    if params.get("source") == "検索":
        suffix += ("&" if suffix else "?") + "source=検索"
    try:
        view = await request("documents/" + key + suffix)
    except ResourceUnavailable as exc:
        if "revision" in params and str(exc) in ("この版を参照できません。", "対象の版がありません。"):
            raise ResourceUnavailable("この版の引用箇所を開けません。") from exc
        raise
    if "revision" in params or "section" in params:
        section = params.get("section", "")
        if (
            params.get("revision") != view["id"]
            or not section.isascii()
            or not section.isdecimal()
            or len(section) > 6
            or not 1 <= int(section) <= len(view["sections"])
        ):
            raise ResourceUnavailable("この版の引用箇所を開けません。")
        view["section_index"] = int(section)
    return view


async def visit(href, history=False, *, citation=False, recover_created=False):
    page, key, params = decode(href)
    page_before_clamp = None
    old_page, old_key, old_params = decode(state.get("url") or address("文書"))
    positions = state.setdefault("positions", {})
    if not old_key and (old_page in ("文書", "編集・承認") or old_params.get("board")) and state.get("url"):
        filters = document.querySelector(".filters")
        board_detail = old_page == "操作履歴" and old_params.get("board") and page in ("編集・承認", "閲覧申請")
        opened = href if key and (old_page == page and page in ("文書", "編集・承認") or board_detail) else None
        top = state.get("scroll_before_notice", window.scrollY) if opened else window.scrollY
        positions[state["url"]] = (top, bool(filters and filters.open), opened)
        if len(positions) > 25:
            del positions[next(iter(positions))]
    tag, query, shelf, space = (params.get(name, "") for name in ("tag", "q", "shelf", "space"))
    raw_number = params.get("p", "1")
    requested = max(1, int(raw_number)) if raw_number.isdecimal() and len(raw_number) <= 8 else 1
    catalog_list = page == "文書" and not key
    plain = catalog_list and not query and shelf not in ("お気に入り", "最近")
    hits = await document_hits(query) if catalog_list and query else []
    references = {hit["document"] for hit in hits}
    references.update(
        hit["document"]
        for turn in state.get("reader_turns", ())
        for hit in (turn.get("result") or {}).get("citations", ())
    )
    if old_page == "文書" and (previous_view := (state.get("view") or {}).get("document")):
        references.add(previous_view)
    options = [("references", ref) for ref in sorted(references)]
    if plain:
        options.extend((("number", requested), ("metadata", tag), ("space", space)))
    me, groups = await asyncio.gather(request("me?catalog=true"), request("groups"))
    supported = catalog_support(me)
    work = []
    section_page = None
    if supported:
        catalog = await request("catalog?" + urlencode(options))
        paged_view = me.get("catalog_views") is True
        if paged_view and not key and page in ("編集・承認", "閲覧状況"):
            section_page = await request(
                "catalog?"
                + urlencode({"view": "workspace" if page == "編集・承認" else "metrics", "number": requested})
            )
            if page == "編集・承認":
                work = section_page["rows"]
        elif page == "編集・承認":
            work = await request(
                "documents?workspace=true"
                + ("&document=" + key if key and valid_detail(page, key, params) else "")
            )
        elif page == "操作履歴" and params.get("board"):
            work = await request("documents?workspace=true")
    else:
        public, work = await asyncio.gather(request("documents"), request("documents?workspace=true"))
        catalog = legacy_catalog(me, groups, public, work, requested if plain else 0, tag, space, references)
    documents = catalog["permitted"]
    projects = [g for g in groups if g["kind"] == "プロジェクト" and g["is_member"]]
    if state.get("me", {}).get("subject") != me.get("subject"):
        positions.clear()
        clear_reader_chat(state)
    prune_reader_chat(state, documents)
    quoted = None
    if citation:
        try:
            if not valid_detail(page, key, params):
                raise ResourceUnavailable("この版の引用箇所を開けません。")
            quoted = await public_document(key, params)
        except ResourceUnavailable:
            shown = state.get("view") or {}
            active = (shown.get("document"), shown.get("id"))
            # 参照失敗を履歴に加えず、開いていた版を最新版へ差し替えない。
            if active != (key, params.get("revision")) and active in public_revisions(documents):
                return False
            href = address("文書")
            page, key, params = decode(href)
            # 旧版の拒否後に詳細用の参照情報を一覧行として使わない。
            tag = query = shelf = space = ""
            requested = 1
            plain = True
            if supported:
                catalog = await request("catalog?number=1")
            else:
                public, work = await asyncio.gather(request("documents"), request("documents?workspace=true"))
                catalog = legacy_catalog(me, groups, public, work, 1, "", "", set())
    state["me"] = me
    sections = menu(me, projects, [{}] if catalog["work"] else [], [{"can_view_metrics": catalog["metrics"]}])
    spaces = dict(
        sorted(
            ((g["id"], (g["name"], set())) for g in groups if g["id"] in catalog["spaces"]),
            key=lambda item: (item[1][0], item[0]),
        )
    )
    previous = state.get("url", "")
    next_page = dict(
        page=page,
        view=None,
        roster=None,
        change_preview=None,
        feed=None,
        feed_load_failed=False,
        bulletin=None,
        profile=None,
        personal=None,
        use_personal=False,
        versions=None,
        usage=None,
        audit_view=None,
        audit_filters={},
        audit_input={},
        audit_open=False,
        result=None,
        message="",
        query="",
        metadata_filter="",
        groups=groups,
        projects=projects,
        sections=sections,
        spaces=spaces,
        docs=[],
        catalog_page=None,
        section_page=section_page,
        dirty=False,
        number=1,
        guide_role=params.get("role", ""),
        denied=False,
        reader_excerpt=None,
        reader_native=None,
        reader_focus=None,
        restore_list_link=None,
    )
    if page not in [p for pages in sections.values() for p in pages]:
        next_page.update(denied=True, page=page or "画面が見つかりません")
    elif page == "文書" and not key:
        next_page.update(shelf=shelf, space=space, query=query, metadata_filter=tag)
        if plain:
            number = catalog["number"]
            next_page.update(docs=catalog["rows"], catalog_page=catalog, number=number)
        else:
            if shelf in ("お気に入り", "最近"):
                candidates = await request("shelf?kind=" + shelf)
            else:
                candidates = documents
            members = space_index(groups, candidates).get(space, ("", set()))[1]
            filtered = [
                row
                for row in candidates
                if (not tag or tag in row.get("metadata", {})) and (not space or row["id"] in members)
            ]
            next_page["docs"] = filtered
            if query:
                permitted = {
                    (row["id"], row["revision"])
                    for row in filtered
                    if row["revision"] and not row.get("requires_request")
                }
                next_page["result"] = [hit for hit in hits if (hit["document"], hit["revision"]) in permitted]
            rows = filtered if next_page["result"] is None else next_page["result"]
            number, _, _ = document_page(rows, requested)
            next_page["number"] = number
        if number < requested:
            page_before_clamp = href
            href = address("文書", tag=tag, q=query, p=number if number > 1 else None, shelf=shelf, space=space)
    elif page == "編集・承認":
        next_page["docs"] = work
    elif page == "公開通知":
        next_page["cursor"] = params.get("after", "")
        next_page["docs"] = await request("notices?" + urlencode(dict(after=next_page["cursor"], limit=11)))
        try:
            next_page["feed"] = await request("messages")
        except ServiceUnavailable:
            next_page["feed_load_failed"] = True
    elif page == "閲覧状況":
        next_page["docs"] = section_page["rows"] if section_page is not None else await request("documents")
    elif page == "レビュー":
        next_page["rules"] = await request("rules")
    elif page == "操作履歴":
        scope = params.get("scope", "self")
        if scope not in ("self", "organization") or scope == "organization" and not (me["admin"] or me["auditor"]):
            next_page.update(denied=True, history_rows=[], history_detail=None)
        else:
            next_page.update(
                history_rows=await request("activity?scope=" + scope),
                history_scope=scope,
                history_detail=None,
                inquiries=None,
            )
        if params.get("board") and not next_page["denied"]:
            raw_number = params.get("p", "1")
            requested = int(raw_number) if raw_number.isdecimal() and len(raw_number) < 8 else 1
            selection, pending = params["board"], params.get("pending") == "1"
            inquiries = await request("inquiry-threads")
            access_work = await request("access-requests")
            _, _, number, _ = board_page(inquiries, work, access_work, selection, requested, pending=pending)
            next_page.update(
                board=selection,
                board_pending=pending,
                inquiries=inquiries,
                review_work=work,
                access_work=access_work,
                number=number,
            )
            if number != requested:
                page_before_clamp = href
                href = address(
                    "操作履歴",
                    board=selection,
                    pending="1" if pending else None,
                    p=number if number > 1 else None,
                    scope=params.get("scope"),
                )
    elif page == "閲覧申請":
        next_page["requests"] = await request("access-requests")
    elif page in ("組織", "メタデータ・承認設定"):
        next_page["fields"] = await request("metadata")
        if page == "メタデータ・承認設定":
            next_page["policy"] = await request("approval-policy")
    if section_page is not None and section_page["number"] < requested:
        page_before_clamp = href
        href = address(page, p=section_page["number"] if section_page["number"] > 1 else None)
    if page_before_clamp is not None:
        position = positions.pop(page_before_clamp, None)
        next_page.update(restore_scroll=0, filters_open=position[1] if position else True)
    elif not key and (history or old_key) and href in positions and not next_page["denied"]:
        next_page["restore_scroll"], next_page["filters_open"], next_page["restore_list_link"] = positions[href]
    else:
        next_page["filters_open"] = True
    next_page["board_return"] = None
    next_page["work_return"] = None
    if key and page in ("閲覧申請", "編集・承認"):
        parent_url = (
            str(getattr(window.history.state, "parent", "") or "") if history or not previous else previous
        )
        parent_page, parent_key, details = decode(parent_url)
        if parent_page == "操作履歴" and details.get("board"):
            next_page["board_return"] = parent_url
        elif page == "編集・承認" and parent_page == "編集・承認" and not parent_key:
            next_page["work_return"] = parent_url

    async def load_detail(destination):
        if key and not destination["denied"]:
            if not valid_detail(page, key, params):
                destination["denied"] = True
            else:
                try:
                    if page == "閲覧申請":
                        task = next(
                            (
                                r
                                for r in destination["requests"]
                                if r["id"] == key and access_detail_available(r["status"])
                            ),
                            None,
                        )
                        destination["requests"] = [task] if task else []
                        if not task:
                            raise ValueError("この承認タスクを開けません。")
                    elif page == "編集・承認":
                        row = next((r for r in work if r["id"] == key), None)
                        if params.get("revision") and (not row or row.get("revision") != params["revision"]):
                            raise ValueError("この承認タスクを開けません。")
                        if not row:
                            raise ValueError("この作業版を開く権限がありません。")
                        if not row["revision"]:
                            destination["view"] = dict(
                                id=None,
                                title="",
                                sections=[],
                                attachments=[],
                                settings=row["settings"],
                                can_configure=row.get("can_configure", False),
                                publication_plan=row.get("publication_plan"),
                                publication_route=row.get("publication_route"),
                            )
                        else:
                            revision_arg = "&revision=" + params["revision"] if params.get("revision") else ""
                            view = await request("documents/" + key + "?workspace=true" + revision_arg)
                            if params.get("revision") and view.get("id") != params["revision"]:
                                raise ValueError("この承認タスクを開けません。")
                            destination["view"] = view
                        if destination["view"].get("editable", True):
                            destination["personal"] = (await request("documents/" + key + "/personal-draft"))[
                                "draft"
                            ]
                    else:
                        view = quoted if quoted is not None else await public_document(key, params)
                        destination["reader_focus"] = view.get("section_index")
                        destination["view"] = view
                except ValueError as exc:
                    if recover_created and isinstance(exc, ServiceUnavailable):
                        raise
                    destination.update(denied=True, message=str(exc), error=True)

    if recover_created:
        await load_detail(next_page)
        if next_page["denied"]:
            raise ResourceUnavailable("作成済みの文書を開けませんでした。")
    state.update(next_page)
    if params.get("board") and page == "操作履歴":
        state["list_url"] = href
    if page in ("文書", "編集・承認") and not key:
        state["list_url"] = href or address(page)
    elif key:
        parent = getattr(window.history.state, "parent", "") if history or not previous else previous
        parent_page, parent_key, _ = decode(str(parent or ""))
        state["list_url"] = next_page["work_return"] or (
            str(parent) if parent and parent_page in ("公開通知", "文書") and not parent_key else address("文書")
        )
    if history:
        if page_before_clamp is not None:
            window.history.replaceState(window.history.state, "", href)
        state.update(url=href, index=history_index(window.history.state))
    else:
        record(href or address("文書"), replace=not previous or page_before_clamp == previous)
    if not recover_created:
        await load_detail(state)
    return not state["denied"] and (not citation or quoted is not None)


async def copy_link(title, page, key, revision=None):
    params = {"revision": revision} if revision else {}
    text = share_text(str(window.location.origin), title, page, key, **params)
    await window.navigator.clipboard.writeText(text)
    state["message"] = (
        "✓ 文書名とリンクをコピーしました。" if page == "文書" else "✓ 承認タスクの件名とリンクをコピーしました。"
    )


async def navigate(page):
    target = (state.get("board_return") or state.get("work_return")) if page == state.get("page") else None
    await visit(target or address(page))


def section_pager(page, result):
    count = result["total"]
    number = result["number"]
    last = max(1, (count + 9) // 10)
    t.p(
        f"{count}件" + (f"　{number} / {last} ページ" if last > 1 else ""),
        classes="count",
        data_section_page=number,
    )
    if last > 1:
        with t.nav(aria_label="ページ送り", classes="row"):
            positions = sorted({1, last, number - 1, number, number + 1})
            for label, target in [("前へ", number - 1), *((str(n), n) for n in positions), ("次へ", number + 1)]:
                if 1 <= target <= last:
                    link(label, address(page, p=target), current=target == number and label.isdecimal())


async def open_doc(row, workspace=False, *, recover_created=False):
    await visit(address("編集・承認" if workspace else "文書", row["id"]), recover_created=recover_created)


def citation(hit):
    with t.div(classes="panel"):
        t.strong(hit["title"])
        t.p(f"第{hit['number']}版 · §{hit['section']} {hit['heading']}", classes="muted")
        t.p(hit["text"], classes="quote")
