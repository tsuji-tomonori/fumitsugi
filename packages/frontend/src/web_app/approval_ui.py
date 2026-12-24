"""承認の段階IDと依存関係を、入力と試行結果の両方で表示する。"""

import json
import re

from js import Event, Object, document
from puepy import t

FIELDS = (
    ("id", "段階ID", ""),
    ("assignee", "承認担当（役割・組織IDまたは person/利用者ID）", ""),
    ("after", "先行段階ID（空欄は開始段階）", ""),
    ("when_any", "適用する所属・役職ID（いずれか）", ""),
    ("unless_any", "省略する所属・役職ID（いずれか）", ""),
)


def layers(stages):
    ids = {stage["id"] for stage in stages}
    if len(ids) != len(stages):
        raise ValueError("段階IDが重複しています。")
    if any(not set(stage["after"]) <= ids for stage in stages):
        raise ValueError("存在しない先行段階があります。")
    seen = set()
    result = []
    while len(seen) < len(stages):
        ready = [s for s in stages if s["id"] not in seen and set(s["after"]) <= seen]
        if not ready:
            raise ValueError("循環しているか、到達できない段階があります。")
        result.append(ready)
        seen.update(s["id"] for s in ready)
    return result


def explain(stages, roles, groups):
    for stage in stages:
        if not re.fullmatch(r"[A-Za-z0-9_-]{1,24}", stage["id"]):
            raise ValueError("段階IDは英数字・ハイフン・アンダースコア24文字以内で入力してください。")
        actor = stage["assignee"]
        if actor not in roles and not (actor.startswith("person/") and actor[7:].strip()):
            raise ValueError("不明な承認担当があります。役割・組織IDまたは登録された利用者を指定してください。")
        if len(actor) > 200:
            raise ValueError("承認担当は200文字以内で指定してください。")
        if len(stage["after"]) != len(set(stage["after"])):
            raise ValueError("同じ先行段階を複数指定できません。")
        when, unless = set(stage["when_any"]), set(stage["unless_any"])
        if not when | unless <= groups:
            raise ValueError("適用・省略条件に不明な所属・役職IDがあります。")
        if when and not when - unless:
            raise ValueError("適用条件が成立しません。")
        if any(len(stage[key]) > 32 for key in ("after", "when_any", "unless_any")):
            raise ValueError("先行段階・適用条件・省略条件はそれぞれ32個以内にしてください。")
    if len(stages) > 32:
        raise ValueError("32段階以内にしてください。")
    return layers(stages)


def parts(value):
    return [part for part in re.split(r"[\s,]+", value.strip()) if part]


def parse_stage(value, prefix):
    return json.loads(value.removeprefix(prefix))


def stage_aliases(stages, groups):
    """APIの完全IDは操作値に残し、表示だけを階層名と段階IDにする。"""
    namespaces = {}
    result = {}
    for stage in stages:
        namespace, slash, local = stage["id"].rpartition("/")
        if not slash:
            result[stage["id"]] = stage["id"]
            continue
        if namespace not in namespaces:
            namespaces[namespace] = (
                "全体" if namespace == "workflow" else groups.get(namespace, "設定" + str(len(namespaces) + 1))
            )
        result[stage["id"]] = namespaces[namespace] + " / " + local
    return result


def graph_cards(target, stages, labels, *, editable=False, group_names=None):
    """同じ深さは並列配置し、先行IDを各枠に明示する。"""
    target.replaceChildren()
    if not stages:
        target.textContent = "承認段階なし"
        return
    group_names = labels if group_names is None else group_names
    aliases = stage_aliases(stages, group_names)
    for index, layer in enumerate(layers(stages)):
        if index:
            arrow = document.createElement("p")
            arrow.textContent = "↓ 先行段階がすべて完了すると進む"
            arrow.className = "approval-graph-arrow"
            target.appendChild(arrow)
        lane = document.createElement("div")
        lane.className = "approval-graph-lane"
        lane.setAttribute("role", "group")
        lane.setAttribute("aria-label", "並列段階" if len(layer) > 1 else "承認段階")
        if len(layer) > 1:
            caption = document.createElement("p")
            caption.className = "approval-graph-caption"
            caption.textContent = f"並列：{len(layer)}段階"
            target.appendChild(caption)
        target.appendChild(lane)
        for stage in layer:
            card = document.createElement("button" if editable else "div")
            card.className = "approval-graph-node"
            if editable:
                card.type = "button"
                card.dataset.stageId = stage["id"]
            card.textContent = (
                aliases[stage["id"]]
                + "　"
                + stage.get("label", labels.get(stage.get("assignee"), stage.get("assignee", "")))
                + (
                    "\n先行：" + "、".join(aliases.get(p, p) for p in stage["after"])
                    if stage["after"]
                    else "\n開始"
                )
            )
            if "status" in stage:
                card.textContent += "\n" + stage["status"]
                if stage.get("can_vote"):
                    card.textContent += "（あなたが判断可能）"
            if stage.get("when_any"):
                card.textContent += "\n条件：" + "、".join(group_names.get(g, g) for g in stage["when_any"])
            if stage.get("unless_any"):
                card.textContent += "\n省略：" + "、".join(group_names.get(g, g) for g in stage["unless_any"])
            lane.appendChild(card)


def graph_draft(key):
    rows = document.getElementById(key + "-graph-rows").querySelectorAll("fieldset:not([hidden])")
    values = []
    for row in rows:
        stage = {}
        for name, _label, _initial in FIELDS:
            raw = str(row.querySelector('[data-graph-field="' + name + '"]').value).strip()
            stage[name] = raw if name in ("id", "assignee") else parts(raw)
        values.append(stage)
    return values


def serial_value(key):
    return [line.strip() for line in str(document.getElementById(key).value).splitlines() if line.strip()]


def route_value(key):
    mode = document.getElementById(key + "-mode")
    if mode and mode.value == "graph":
        return graph_draft(key)
    return serial_value(key)


def editor(key, title, entries, roles, groups, sequential, state):
    """既存順次入力を保ったまま、明示的なモード選択で並列図を編集する。"""
    enabled = state["me"].get("approval_graph_enabled", False)

    graph = bool(entries and entries[0].startswith("stage:"))
    stages = [parse_stage(item, "stage:") for item in entries] if graph else []
    if not enabled and not graph:
        sequential(entries)
        return
    if not enabled:
        # 古い版・無効化中に設定を勝手に空へ変換しない。
        t.p("並列承認は現在設定できません。保存済みの経路は変更しません。")
        t.textarea("\n".join(entries), id=key, hidden=True, disabled=True)
        with t.ol(classes="stages", aria_label=title):
            for stage in stages:
                t.li(stage["id"] + "：" + roles.get(stage["assignee"], stage["assignee"]))
        return

    def refresh(_event=None):
        mode = document.getElementById(key + "-mode")
        draft = graph_draft(key)
        target = document.getElementById(key + "-diagram")
        error = document.getElementById(key + "-graph-error")
        mode.setCustomValidity("")
        error.textContent = ""
        if mode.value != "graph":
            return
        try:
            explain(draft, roles, set(groups))
            graph_cards(target, draft, roles, editable=True, group_names=groups)
        except ValueError as exc:
            mode.setCustomValidity(str(exc))
            target.replaceChildren()
            error.textContent = str(exc)

    def insert(stage):
        panel = document.getElementById(key + "-graph-rows")
        row = document.getElementById(key + "-graph-template").cloneNode(True)
        row.removeAttribute("id")
        row.hidden = False
        index = int(panel.dataset.nextRow)
        panel.dataset.nextRow = str(index + 1)
        for name, label, _initial in FIELDS:
            control = row.querySelector('[data-graph-field="' + name + '"]')
            control.id = f"{key}-{index}-{name}"
            control.disabled = False
            control.value = stage.get(name, "") if name in ("id", "assignee") else " ".join(stage.get(name, []))
            node = control.previousElementSibling
            node.setAttribute("for", control.id)
            node.textContent = label + "（段階" + str(index + 1) + "）"
        row.querySelector("button").disabled = False
        panel.appendChild(row)
        return row

    def changed():
        refresh()
        target = document.getElementById(key + "-graph-rows")
        state["dirty"] = True
        if panel := target.closest("[data-edit]"):
            panel.setAttribute("data-dirty", "true")
        # 変更前の試行結果を破棄し、設定の概要を更新する。
        options = Object.new()
        options.bubbles = True
        target.dispatchEvent(Event.new("input", options))

    def add(_event):
        if len(graph_draft(key)) >= 32:
            document.getElementById(key + "-graph-error").textContent = "32段階以内にしてください。"
            return
        known = {stage["id"] for stage in graph_draft(key)}
        stage_id = next(f"s{n}" for n in range(1, 65) if f"s{n}" not in known)
        row = insert({"id": stage_id, "assignee": "admin"})
        changed()
        row.querySelector("input").focus()

    def remove(event):
        button = event.target.closest("button[data-remove-graph]")
        if button:
            button.closest("fieldset").remove()
            changed()
            document.getElementById(key + "-add-stage").focus()

    def select_card(event):
        card = event.target.closest("button[data-stage-id]")
        if card:
            for row in document.getElementById(key + "-graph-rows").querySelectorAll("fieldset:not([hidden])"):
                control = row.querySelector('[data-graph-field="id"]')
                if control.value == card.dataset.stageId:
                    control.focus()
                    break

    def switch(_event):
        mode = document.getElementById(key + "-mode")
        active = mode.value == "graph"
        pane = document.getElementById(key + "-graph-editor")
        old = document.getElementById(key + "-sequential")
        if active and pane.dataset.converted == "no":
            prior = None
            for n, role in enumerate(serial_value(key), 1):
                current = f"s{n}"
                insert({"id": current, "assignee": role, "after": [prior] if prior else []})
                prior = current
            pane.dataset.converted = "yes"
        old.hidden = active
        pane.hidden = not active
        for node in old.querySelectorAll("input,textarea,select,button"):
            node.disabled = active
        for node in pane.querySelectorAll("fieldset:not([hidden]) input,fieldset:not([hidden]) button"):
            node.disabled = not active
        changed()

    def reveal_ids(event):
        panel = document.getElementById(key + "-known-ids")
        panel.hidden = not panel.hidden
        event.currentTarget.setAttribute("aria-expanded", "false" if panel.hidden else "true")

    t.label(title + "の方式", for_=key + "-mode")
    with t.select(id=key + "-mode", on_input=switch):
        t.option("順次承認", value="serial", selected=not graph)
        t.option("並列・条件分岐", value="graph", selected=graph)
    with t.div(id=key + "-sequential", hidden=graph):
        sequential([] if graph else entries)
    with t.div(id=key + "-graph-editor", hidden=not graph, data_converted="yes" if graph else "no"):
        t.p("同じ先行段階を持つ担当は並列に判断できます。合流する段階には先行IDをすべて指定します。")
        before = "既知の担当：" + "、".join(name + " (" + identifier + ")" for identifier, name in roles.items())
        t.button(
            "担当・条件に指定できるID",
            type="button",
            on_click=reveal_ids,
            aria_expanded="false",
            aria_controls=key + "-known-ids",
        )
        with t.div(id=key + "-known-ids", classes="muted", hidden=True):
            t.p(before)
            t.p("条件のID：" + "、".join(name + " (" + identifier + ")" for identifier, name in groups.items()))
        with t.fieldset(id=key + "-graph-template", hidden=True):
            for name, label, _initial in FIELDS:
                t.label(label)
                t.input(data_graph_field=name, disabled=True)
            t.button("この段階を削除", type="button", data_remove_graph="true", disabled=True)
        with t.div(id=key + "-graph-rows", on_input=refresh, on_click=remove, data_next_row=str(len(stages))):
            for index, stage in enumerate(stages):
                with t.fieldset():
                    for name, label, _initial in FIELDS:
                        k = f"{key}-{index}-{name}"
                        t.label(label + f"（段階{index + 1}）", for_=k)
                        t.input(
                            id=k,
                            data_graph_field=name,
                            value=stage[name] if name in ("id", "assignee") else " ".join(stage[name]),
                        )
                    t.button("この段階を削除", type="button", data_remove_graph="true")
        t.button("承認段階を追加", id=key + "-add-stage", on_click=add, type="button")
        t.p("", id=key + "-graph-error", role="status", classes="error")
        # PuePy の初期表示では同じ図を宣言的に描き、編集時は DOM に反映する。
        with t.div(id=key + "-diagram", on_click=select_card, classes="approval-graph", aria_label=title + "の図"):
            for index, layer in enumerate(layers(stages)):
                if index:
                    t.p("↓ 先行段階がすべて完了すると進む", classes="approval-graph-arrow")
                if len(layer) > 1:
                    t.p(f"並列：{len(layer)}段階", classes="approval-graph-caption")
                with t.div(classes="approval-graph-lane", role="group", aria_label="承認段階"):
                    for stage in layer:
                        t.button(
                            stage["id"]
                            + "　"
                            + roles.get(stage["assignee"], stage["assignee"])
                            + ("\n先行：" + "、".join(stage["after"]) if stage["after"] else "\n開始")
                            + (
                                "\n条件：" + "、".join(groups.get(g, g) for g in stage["when_any"])
                                if stage["when_any"]
                                else ""
                            )
                            + (
                                "\n省略：" + "、".join(groups.get(g, g) for g in stage["unless_any"])
                                if stage["unless_any"]
                                else ""
                            ),
                            data_stage_id=stage["id"],
                            classes="approval-graph-node",
                            type="button",
                        )


def selected_stage(item, key):
    """段階IDを明示する。順次承認のHTTP要求には追加しない。"""
    if any("id" in stage for stage in item["stages"]):
        stage_id = str(document.getElementById(key).value)
        if stage_id not in {stage["id"] for stage in item["stages"] if stage.get("can_vote")}:
            raise ValueError("担当する承認段階を選択してください。")
        return {"stage_id": stage_id}
    return {}


def stage_selection(item, key, groups):
    if any("id" in stage for stage in item["stages"]):
        aliases = stage_aliases(item["stages"], groups)
        with t.label(for_=key):
            t.span("判断する承認段階")
            t.span(" *", classes="required")
        with t.select(id=key, required=True):
            t.option("指定なし", value="")
            for stage in item["stages"]:
                if stage.get("can_vote"):
                    t.option(stage["label"] + "（" + aliases[stage["id"]] + "）", value=stage["id"])
