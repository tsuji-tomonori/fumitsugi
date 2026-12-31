import json

from components.visuals import avatar, icon
from js import Intl
from puepy import t


def common_context(removed, added):
    if len(removed) != 1 or len(added) != 1 or not (segmenter := getattr(Intl, "Segmenter", None)):
        return "", ""
    segmenter = segmenter.new("ja")
    before, after = (
        tuple(str(part.segment) for part in segmenter.segment(lines[0])) for lines in (removed, added)
    )
    start = 0
    for left, right in zip(before, after):
        if left != right:
            break
        start += 1
    end = 0
    for left, right in zip(reversed(before[start:]), reversed(after[start:])):
        if left != right:
            break
        end += 1
    return "".join(before[:start]), "".join(before[-end:]) if end else ""


def render_side(lines, label, tag, head, tail):
    with t.div():
        t.h3(label[0], aria_label=label)
        for line in lines:
            with t.p():
                t(head)
                changed = line[len(head) : len(line) - len(tail)]
                if changed:
                    getattr(t, tag)(changed)
                t(tail)
        if not lines:
            t.p("なし")


def native_text(kind, item):
    if item is None:
        return "なし"
    if kind == "セル":

        def value(value):
            return "なし" if value is None else json.dumps(value, ensure_ascii=False, sort_keys=True)

        return "\n".join(
            (
                "セル番地：" + item.get("位置", ""),
                "入力：" + value(item.get("input")),
                "数式：" + (item.get("formula") or "なし"),
                "計算結果：" + value(item.get("result")),
                "書式・罫線：" + value(item.get("style")),
            )
        )
    return json.dumps(item, ensure_ascii=False, sort_keys=True, indent=2)


def affected_section(doc, change):
    lines = [line for line in change["added"] if line.strip()]
    if not lines:
        return ""
    matches = [
        section["heading"]
        for section in doc["sections"]
        if all(line in section["text"].splitlines() for line in lines)
    ]
    return matches[0] if len(matches) == 1 else ""


def progress_heading(item):
    stages = (item or {}).get("stages", [])
    with t.div(classes="approval-title"):
        t.h2("承認状況")
        if stages:
            count = sum(stage["status"] == "承認済み" for stage in stages)
            t.strong(f"{count} / {len(stages)}")
    if stages:
        t.progress(value=count, max=len(stages), aria_label="承認された段階数")


def render_comparison(doc):
    t.h2(doc["title"], classes="proposal-title")
    with t.div(classes="proposal-author"):
        avatar(doc["author"], 44)
        t.strong(doc["author"])
        t.span("公開承認を申請" if doc["status"] == "承認待ち" else doc["status"])
    details = doc.get("publication_comparison")
    if not details or details["proposed"] != doc["id"]:
        return
    with t.section(classes="publication-comparison", aria_label="公開承認の差分"):
        t.h2("公開承認の差分", classes="sr-only")
        if details["reason"]:
            t.p(details["reason"], role="status")
            return
        old = f"現行 第{details['base_number']}版" if details["base"] else "現行公開版なし"
        t.p(f"{old} → 申請 第{doc['number']}版", classes="comparison-versions")
        if not details["changes"]:
            t.p("文書名・本文に差分はありません。")
        for change in details["changes"]:
            removed, added = change["removed"], change["added"]
            head, tail = common_context(removed, added)
            with t.div(classes="changed-section"):
                t.strong("変更箇所")
                if heading := affected_section(doc, change):
                    icon("right", 18)
                    t.strong(heading)
            with t.div(classes="publication-change"):
                render_side(removed, "− 削除", "del", head, tail)
                render_side(added, "＋ 追加", "ins", head, tail)
        native = details.get("spreadsheet_changes", [])
        if native:
            t.h3("表計算・集計・グラフの差分")
            for change in native:
                with t.details(data_native_change=change["kind"]):
                    t.summary(change["kind"] + "：" + change["target"])
                    with t.div(classes="publication-change"):
                        for key, label, tag in (("before", "変更前", "del"), ("after", "変更後", "ins")):
                            with t.div():
                                t.h4(label)
                                t.pre(
                                    native_text(change["kind"], change[key]),
                                    data_native_change_side=key,
                                )
