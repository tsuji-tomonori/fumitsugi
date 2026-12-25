"""公開文書の閲覧位置を保ったまま使う質問パネル。"""

import asyncio

from editor import inline, unique_quote
from js import document, window
from navigation import address
from puepy import t
from session import ResponseDeadline, current_access, request
from ui import button, field, state, visit

MAX_TURNS = 12
DEADLINE = "回答が時間内に届きませんでした。質問を残したまま再試行できます。"


def reader_feedback(text, *, error=False):
    """質問のそばに案内し、必要なときだけ開いている質問パネルの中を移動する。"""
    notice = document.querySelector("#reader-panel-ai [data-reader-answer-feedback]")
    if not notice:
        return
    notice.textContent = text
    notice.setAttribute("data-answer-error", str(error).lower())
    if text and (drawer := notice.closest("dialog[open]")):
        bounds = drawer.getBoundingClientRect()
        ask = notice.parentElement.querySelector(".reader-ask").getBoundingClientRect()
        overflow = notice.getBoundingClientRect().bottom - bounds.bottom + 8
        if ask.top < bounds.bottom and ask.bottom > bounds.top and overflow > 0:
            drawer.scrollTop += overflow


async def ask_reader(doc):
    question = state.get("reader_question", "").strip()
    previous_scroll = window.scrollY
    drawer = state.get("reader_drawer")
    data = {"query": question}
    if state.get("reader_scope") != "all":
        data["document"] = doc["document"]
    reader_feedback("回答を待っています…")
    try:
        result = await asyncio.wait_for(request("answers", "POST", data), timeout=25)
        current_access()
    except (TimeoutError, ResponseDeadline) as exc:
        reader_feedback(DEADLINE, error=True)
        raise ValueError(DEADLINE) from exc
    except Exception:
        reader_feedback("")
        raise
    reader_feedback("")
    rows = state.setdefault("reader_turns", [])
    scope = doc["title"] if "document" in data else "閲覧できるすべての公開文書"
    rows.append({"question": question, "scope": scope, "result": result})
    del rows[:-MAX_TURNS]
    state.update(reader_question="", reader_latest=True)
    if not drawer:
        state["restore_scroll"] = previous_scroll
    elif not state.get("reader_drawer") and (returned := drawer.get("returned")):
        state["reader_resume"] = returned


async def select_citation(result, hit, source=None):
    target = address(
        "文書",
        hit["document"],
        revision=hit["revision"],
        section=hit["section"],
        **({"source": source} if source else {}),
    )
    if not await visit(target, citation=True):
        for turn in state.get("reader_turns", ()):
            if turn["result"] is result:
                turn["result"] = None
        state.update(message="引用した版を参照できません。別の版への切り替えは行いません。", error=True)
        return
    state.pop("reader_drawer", None)
    view = state["view"]
    if ref := hit.get("native"):
        state["reader_native"] = ref
    else:
        section = view["sections"][hit["section"] - 1]
        if result and unique_quote(section["text"], result["answer"]):
            state["reader_excerpt"] = result["answer"]


def panel_toggle(event):
    if not event.target.closest("#reader-drawer"):
        state["reader_panel_open"] = bool(event.target.open)


def keep_question(event):
    state["reader_question"] = str(event.target.value)


def select_scope(event):
    state["reader_scope"] = str(event.target.value)


def reader_panel(doc):
    with t.details(
        id="reader-panel-ai",
        classes="panel reader-ai",
        open=state.get("reader_panel_open", False),
        on_toggle=panel_toggle,
    ):
        t.summary("文継 AI")
        with t.div(classes="reader-conversation", aria_label="文継 AIの会話", aria_live="polite"):
            for turn in state.get("reader_turns", ()):
                with t.div(classes="reader-turn"):
                    t.small(turn["scope"])
                    t.p(turn["question"], classes="reader-question")
                    if not (result := turn.get("result")):
                        t.p("引用した版を参照できません。", role="status")
                        continue
                    t.h3("回答" if result["citations"] else "根拠不足")
                    if result["citations"]:
                        with t.p():
                            draw_evidence(inline(result["answer"]), None)
                    else:
                        t.p(result["answer"])
                    for hit in result["citations"]:
                        t.p(f"参照元：{hit['title']} · 第{hit['number']}版 · §{hit['section']} {hit['heading']}")
                        if ref := hit.get("native"):
                            t.p(
                                "引用箇所："
                                + (ref.get("range") or "グラフ数値表")
                                + (
                                    " · 元表 " + (ref.get("source_sheet_name") or "") + " " + ref["source_range"]
                                    if ref.get("source_range")
                                    else ""
                                )
                            )
                        button("引用した版と節を開く", select_citation, result, hit)
        t.label("検索範囲", for_="reader-scope")
        with t.select(id="reader-scope", on_change=select_scope):
            all_documents = state.get("reader_scope") == "all"
            t.option("この文書 · " + doc["title"], value="document", selected=not all_documents)
            t.option("閲覧できるすべての公開文書", value="all", selected=all_documents)
        with t.div(on_input=keep_question):
            field(
                "reader-question",
                "質問を入力",
                state.get("reader_question", ""),
                True,
                required=True,
                count_characters=True,
            )
            t.p(
                "質問を入力してください。",
                id="validation-for-reader-question",
                classes="required",
                hidden=True,
                role="status",
                data_inline_validation="true",
                data_required_hint="質問を入力してください。",
            )
            button("質問する", ask_reader, doc, style="reader-ask", validate_inline="reader-question")
            t.p(classes="reader-answer-feedback", data_reader_answer_feedback=True, aria_hidden="true")


def draw_evidence(pieces, bounds, render=None):
    length = sum(len(text) for _, text in pieces)
    start, end = bounds if bounds and 0 <= bounds[0] < bounds[1] <= length else (-1, -1)
    position = 0
    for kind, text in pieces:
        lead, last = max(0, start - position), min(len(text), end - position)
        selected = (lead, last) if start >= 0 and lead < last else None
        if render and render(kind, text, selected):
            pass
        elif not selected:
            if kind == "strong_mark":
                with t.strong():
                    t.mark(text)
            else:
                getattr(t, kind)(text)
        else:
            wrapper = "strong" if kind == "strong_mark" else kind
            flank = t.mark if kind == "strong_mark" else t.span
            with getattr(t, wrapper)():
                if lead:
                    flank(text[:lead])
                t.mark(text[lead:last], data_reader_quote=True, tabindex="-1")
                if last < len(text):
                    flank(text[last:])
        position += len(text)
