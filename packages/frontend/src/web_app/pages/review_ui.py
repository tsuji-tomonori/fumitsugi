from apis.session import ResourceUnavailable, request
from components.ui import bubbles_options, button, choices, field, navigate, state, value, words
from editor_contract import FORM_FIELDS
from js import Event, document
from puepy import t


async def propose():
    await request(
        "rules",
        "POST",
        {"title": value("rule-title"), "project": value("rule-project"), "checks": words("checks")},
    )
    await navigate("レビュー")


async def approve(key):
    await request("rules/" + key + "/approve", "POST", {})
    await navigate("レビュー")


async def load_candidates(rule):
    candidates = {}
    for check in rule["checks"]:
        candidates[check] = await request("search", "POST", {"query": check})
    return candidates


async def prepare(rule):
    state.update(view=rule, result=None, candidates=await load_candidates(rule), fact_draft=[])


async def refresh_candidates(rule):
    # 新しい取得結果が確認できるまでは旧候補を見せず、選択は引き継がない。
    clear_denied_candidates(rule)
    state["candidates"] = await load_candidates(rule)


def clear_denied_candidates(rule):
    # 認可または公開版の不一致を確認した後は、以前取得した候補本文を表示し続けない。
    state["fact_draft"] = [
        {"quote": value(f"quote-{i}"), "truth": value(f"truth-{i}")} for i, _check in enumerate(rule["checks"])
    ]
    state["candidates"] = {check: [] for check in rule["checks"]}
    for node in document.querySelectorAll("[data-review-candidate]"):
        node.remove()
    for i, _check in enumerate(rule["checks"]):
        source = document.getElementById(f"source-{i}")
        source.replaceChildren()
        empty = document.createElement("option")
        empty.value = ""
        empty.textContent = "根拠の候補を再取得してください"
        source.appendChild(empty)


async def evaluate(rule):
    facts = []
    for i, check in enumerate(rule["checks"]):
        holds = value(f"truth-{i}")
        if holds == "?":
            continue
        key = value(f"source-{i}")
        if not key:
            raise ValueError(check + " の根拠を選択してください。")
        source = state["candidates"][check][int(key)]
        facts.append(
            {
                "check": check,
                "holds": holds == "yes",
                "quote": value(f"quote-{i}"),
                "document": source["document"],
                "revision": source["revision"],
                "section": source["section"],
            }
        )
    try:
        state["result"] = await request("rules/" + rule["id"] + "/reviews", "POST", {"facts": facts})
    except ResourceUnavailable:
        clear_denied_candidates(rule)
        raise
    state["view"] = None
    state["dirty"] = False
    state["fact_draft"] = []


async def replay():
    # 新たな取得で拒否された場合、以前の判定結果を取得成功のように残さない。
    state["result"] = None
    if previous := document.getElementById("review-result"):
        previous.remove()
    state["result"] = await request("reviews/" + value("review-id"))
    state["view"] = None
    state["dirty"] = False


def verdict(result):
    with t.div(classes="panel", id="review-result"):
        t.h2(result["verdict"])
        t.p("レビューID　" + result["id"])
        for row in result["trace"]:
            t.strong(row["check"])
            t.small("　観点ID " + row["criterion_id"])
            if fact := row["evidence"]:
                t.p(
                    ("適合" if fact["holds"] else "不適合")
                    + f" · §{fact['section']} {fact['heading']}\n"
                    + fact["quote"],
                    classes="quote",
                )
                t.small(f"文書 {fact['document']} ／ 版 {fact['revision']}")
            else:
                t.p("確認済みの根拠がありません。")


def fact_requirement(event, index):
    if event.target.id != f"truth-{index}":
        return
    selected = value(f"truth-{index}") in ("yes", "no")
    source = document.getElementById(f"source-{index}")
    quote = document.getElementById(f"quote-{index}")
    if selected:
        quote.setAttribute("data-max-characters", FORM_FIELDS["quote"]["maximum"])
    else:
        quote.removeAttribute("data-max-characters")
    for key, control in (("source", source), ("quote", quote)):
        required = selected and FORM_FIELDS[key]["request_required"]
        control.required = required
        label = control.labels.item(0)
        marker = label.querySelector(".required")
        if required and not marker:
            marker = document.createElement("span")
            marker.className = "required"
            marker.title = "必須"
            marker.setAttribute("aria-hidden", "true")
            marker.textContent = "* "
            label.prepend(marker)
        elif not required and marker:
            marker.remove()
        if not required:
            control.dispatchEvent(Event.new("input", bubbles_options()))


def reviews():
    if result := state["result"]:
        verdict(result)
    if rule := state["view"]:
        t.h2(rule["title"])
        dirty = {"data_dirty": "true"} if state["dirty"] else {}
        draft = state.get("fact_draft") or []
        with t.div(data_edit="true", **dirty):
            button("根拠の候補を再取得", refresh_candidates, rule, preserve_on_error=True)
            for i, check in enumerate(rule["checks"]):
                entered = draft[i] if i < len(draft) else {"quote": "", "truth": "?"}
                required = entered["truth"] in ("yes", "no")
                with t.div(classes="panel", on_change=lambda e, n=i: fact_requirement(e, n)):
                    t.h3(check)
                    hits = state["candidates"][check]
                    choices(
                        f"source-{i}",
                        "参照する節",
                        [
                            (str(j), f"{h['title']} · 第{h['number']}版 §{h['section']}")
                            for j, h in enumerate(hits)
                        ],
                        optional=True,
                        required=required,
                    )
                    for j, h in enumerate(hits):
                        with t.details(data_review_candidate="true"):
                            t.summary(f"{h['title']} · {h['heading']}")
                            t.p(h["text"])
                    field(
                        f"quote-{i}",
                        "判断に使う原文の引用",
                        entered["quote"],
                        count_characters=True,
                        conditional=True,
                        required=required,
                        maxlength=FORM_FIELDS["quote"]["maximum"] if required else None,
                    )
                    choices(
                        f"truth-{i}",
                        "レビュー担当者の確認",
                        [("?", "根拠不足"), ("yes", "適合"), ("no", "不適合")],
                        entered["truth"],
                    )
            button(
                "判定を確定", evaluate, rule, style="primary", validate=True, cancel=True, preserve_on_error=True
            )
        return
    with t.details(classes="panel", data_edit="true", data_collapse_on_cancel="true"):
        t.summary("レビュー規程を提案")
        field("rule-title", "規程名", required=True, count_characters=True)
        choices(
            "rule-project", "担当プロジェクト", [(g["id"], g["name"]) for g in state["projects"]], required=True
        )
        field("checks", "満たすべき観点（1行に1件）", multiline=True, required=True, line_unit="件")
        button("承認を依頼", propose, style="primary", validate=True, cancel=True, preserve_on_error=True)
    with t.details(classes="panel"):
        t.summary("過去の判定を再現")
        field("review-id", "レビューID", required=True)
        button("再現する", replay, validate=True, preserve_on_error=True)
    for rule in state["rules"]:
        with t.div(classes="entry"):
            t.strong(rule["title"])
            project = next((g for g in state["projects"] if g["id"] == rule["project"]), {})
            if state["me"]["subject"] not in project.get("leaders", []):
                continue
            if rule["approved_by"]:
                button("観点を確認", prepare, rule)
            elif rule["author"] != state["me"]["subject"]:
                button("規程を承認", approve, rule["id"], style="primary")
