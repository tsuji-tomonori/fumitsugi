"""承認の段階IDと依存関係を、入力と試行結果の両方で表示する。"""

import json
import re

from components.controls import dom_button, edit_button, remove_button, view_button
from editor_contract import FORM_FIELDS
from js import Event, Object, document
from puepy import t

FIELDS = (
    ("id", "段階ID", ""),
    ("assignee", "承認担当（役割・組織IDまたは person/利用者ID）", ""),
    ("after", "先行段階ID（空欄は開始段階）", ""),
    ("when_any", "適用する所属・役職ID（いずれか）", ""),
    ("unless_any", "省略する所属・役職ID（いずれか）", ""),
)


class GraphInputError(ValueError):
    def __init__(self, index, field, message):
        super().__init__(message)
        self.index = index
        self.field = field


def graph_spec(name):
    return FORM_FIELDS["graph-" + name]


def graph_attrs(name):
    spec = graph_spec(name)
    required = spec["required"]
    attrs = {"required": required, "aria_required": "true" if required else "false"}
    if spec["maximum"] is not None:
        # 文字数を切り詰めず、入力を保持して訂正できるようにする。
        attrs["data_max_characters"] = spec["maximum"]
    return attrs


def graph_label(name, label, key=None):
    with t.label(**({"for_": key} if key else {})):
        if graph_spec(name)["required"]:
            t.span("* ", classes="required", title="必須", aria_hidden="true")
        t.span(label, data_graph_label="true")


def layers(stages):
    ids = set()
    for index, stage in enumerate(stages):
        if stage["id"] in ids:
            raise GraphInputError(index, "id", "段階IDが重複しています。")
        ids.add(stage["id"])
    for index, stage in enumerate(stages):
        if not set(stage["after"]) <= ids:
            raise GraphInputError(index, "after", "存在しない先行段階があります。")
    seen = set()
    result = []
    while len(seen) < len(stages):
        ready = [s for s in stages if s["id"] not in seen and set(s["after"]) <= seen]
        if not ready:
            index = next(index for index, stage in enumerate(stages) if stage["id"] not in seen)
            raise GraphInputError(index, "after", "循環しているか、到達できない段階があります。")
        result.append(ready)
        seen.update(s["id"] for s in ready)
    return result


def explain(stages, roles, groups):
    maximum = FORM_FIELDS["step-order"]["maximum_items"]
    if len(stages) > maximum:
        raise GraphInputError(maximum, "id", f"{maximum}段階以内にしてください。")
    for index, stage in enumerate(stages):
        if not re.fullmatch(graph_spec("id")["pattern"], stage["id"]):
            raise GraphInputError(
                index, "id", "段階IDは英数字・ハイフン・アンダースコア24文字以内で入力してください。"
            )
        actor = stage["assignee"]
        maximum = graph_spec("assignee")["maximum"]
        if len(actor) > maximum:
            raise GraphInputError(index, "assignee", f"承認担当は{maximum}文字以内で指定してください。")
        if actor not in roles and not (actor.startswith("person/") and actor[7:].strip()):
            raise GraphInputError(
                index,
                "assignee",
                "不明な承認担当があります。役割・組織IDまたは登録された利用者を指定してください。",
            )
        for field in ("after", "when_any", "unless_any"):
            maximum = graph_spec(field)["maximum_items"]
            if len(stage[field]) > maximum:
                raise GraphInputError(
                    index, field, f"先行段階・適用条件・省略条件はそれぞれ{maximum}個以内にしてください。"
                )
        if len(stage["after"]) != len(set(stage["after"])):
            raise GraphInputError(index, "after", "同じ先行段階を複数指定できません。")
        for field in ("when_any", "unless_any"):
            if not set(stage[field]) <= groups:
                raise GraphInputError(index, field, "適用・省略条件に不明な所属・役職IDがあります。")
        when, unless = set(stage["when_any"]), set(stage["unless_any"])
        if when and not when - unless:
            raise GraphInputError(index, "unless_any", "適用条件が成立しません。")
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
            card = dom_button("view", document) if editable else document.createElement("div")
            card.className = "approval-graph-node"
            if editable:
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
        rows = document.getElementById(key + "-graph-rows").querySelectorAll("fieldset:not([hidden])")
        mode.setCustomValidity("")
        for row in rows:
            for control in row.querySelectorAll("input"):
                control.setCustomValidity("")
        error.textContent = ""
        if mode.value != "graph":
            return
        try:
            explain(draft, roles, set(groups))
            graph_cards(target, draft, roles, editable=True, group_names=groups)
        except GraphInputError as exc:
            control = rows.item(exc.index).querySelector('[data-graph-field="' + exc.field + '"]')
            control.setCustomValidity(str(exc))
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
            node.querySelector("[data-graph-label]").textContent = label + "（段階" + str(index + 1) + "）"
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
        maximum = FORM_FIELDS["step-order"]["maximum_items"]
        if len(graph_draft(key)) >= maximum:
            document.getElementById(key + "-graph-error").textContent = f"{maximum}段階以内にしてください。"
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
        view_button(
            "担当・条件に指定できるID",
            t,
            on_click=reveal_ids,
            aria_expanded="false",
            aria_controls=key + "-known-ids",
        )
        with t.div(id=key + "-known-ids", classes="muted", hidden=True):
            t.p(before)
            t.p("条件のID：" + "、".join(name + " (" + identifier + ")" for identifier, name in groups.items()))
        with t.fieldset(id=key + "-graph-template", hidden=True):
            for name, label, _initial in FIELDS:
                graph_label(name, label)
                t.input(data_graph_field=name, disabled=True, **graph_attrs(name))
            remove_button("この段階を削除", t, data_remove_graph="true", disabled=True)
        with t.div(id=key + "-graph-rows", on_input=refresh, on_click=remove, data_next_row=str(len(stages))):
            for index, stage in enumerate(stages):
                with t.fieldset():
                    for name, label, _initial in FIELDS:
                        k = f"{key}-{index}-{name}"
                        graph_label(name, label + f"（段階{index + 1}）", k)
                        t.input(
                            id=k,
                            data_graph_field=name,
                            value=stage[name] if name in ("id", "assignee") else " ".join(stage[name]),
                            **graph_attrs(name),
                        )
                    remove_button("この段階を削除", t, data_remove_graph="true")
        edit_button("承認段階を追加", t, id=key + "-add-stage", on_click=add)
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
                        view_button(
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
                            t,
                            data_stage_id=stage["id"],
                            classes="approval-graph-node",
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
