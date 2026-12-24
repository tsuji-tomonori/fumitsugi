from editor_contract import FORM_FIELDS
from js import Event, document
from puepy import t
from session import request
from ui import bubbles_options, button, choices, field, navigate, state, value, words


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


async def prepare(rule):
    candidates = {}
    for check in rule["checks"]:
        candidates[check] = await request("search", "POST", {"query": check})
    state.update(view=rule, result=None, candidates=candidates)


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
    state["result"] = await request("rules/" + rule["id"] + "/reviews", "POST", {"facts": facts})
    state["view"] = None
    state["dirty"] = False


async def replay():
    state["result"] = await request("reviews/" + value("review-id"))
    state["view"] = None
    state["dirty"] = False


def verdict(result):
    with t.div(classes="panel"):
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
        with t.div(data_edit="true"):
            for i, check in enumerate(rule["checks"]):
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
                    )
                    for j, h in enumerate(hits):
                        with t.details():
                            t.summary(f"{h['title']} · {h['heading']}")
                            t.p(h["text"])
                    field(f"quote-{i}", "判断に使う原文の引用", count_characters=True, conditional=True)
                    choices(
                        f"truth-{i}",
                        "レビュー担当者の確認",
                        [("?", "根拠不足"), ("yes", "適合"), ("no", "不適合")],
                        "?",
                    )
            button("判定を確定", evaluate, rule, style="primary", validate=True, cancel=True)
        return
    with t.details(classes="panel", data_edit="true", data_collapse_on_cancel="true"):
        t.summary("レビュー規程を提案")
        field("rule-title", "規程名", required=True)
        choices(
            "rule-project", "担当プロジェクト", [(g["id"], g["name"]) for g in state["projects"]], required=True
        )
        field("checks", "満たすべき観点（1行に1件）", multiline=True, required=True, line_unit="件")
        button("承認を依頼", propose, style="primary", validate=True, cancel=True)
    with t.details(classes="panel"):
        t.summary("過去の判定を再現")
        field("review-id", "レビューID", required=True)
        button("再現する", replay, validate=True)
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
