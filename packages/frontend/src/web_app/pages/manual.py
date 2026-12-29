"""権限別の操作案内。

入出力：配布された記事、許可された手順とURLから索引や個別の操作を表示する。
副作用：端末の履歴に検索条件を残し、選択された業務画面へ移動する。
"""

import asyncio
import json
from pathlib import Path

from components.controls import view_button
from components.ui import link, perform, state, visit
from routing.navigation import address, decode
from runtime.articles import articles, matches, quick_start, related
from runtime.guide import PUBLIC_GUIDES

CATALOG = json.loads(Path("manual.json").read_text(encoding="utf-8"))


def preview(t, page, key, mode):
    path = f"/guide-pages/{key}-{mode}.html"
    with t.figure(classes="guide-preview"):
        t.iframe(
            title=page + "の操作例（閲覧専用）",
            src=path + "#preview",
            sandbox="",
            inert=True,
            tabindex="-1",
            loading="lazy",
            referrerpolicy="no-referrer",
        )
        with t.figcaption():
            t.span("赤枠が操作する箇所です。")
            t.a("画面全体を見る", href=path, target="_blank", rel="noopener noreferrer")


def login_help(t):
    with t.details(classes="login-guide"):
        t.summary("ログイン前の操作ガイド")
        for key, (cid, text) in PUBLIC_GUIDES.items():
            with t.section(id="guide-" + cid):
                t.h2("ログインする" if key == "100-login" else "ログインが必要なとき")
                t.p(text)
                t.small(cid)
                for mode in ("light", "dark"):
                    path = f"/guide-pages/{key}-{mode}.html"
                    with t.div(classes="guide-" + mode):
                        t.a("操作箇所を見る", href=path + "#preview", target="_blank", rel="noopener noreferrer")
                        t.span("　")
                        t.a("画面全体を見る", href=path, target="_blank", rel="noopener noreferrer")


def originals(t, page, key, *, example=False):
    for mode in ("light", "dark"):
        prefix = f"/guide-images/{key}-{mode}"
        with t.div(classes="guide-shot guide-" + mode):
            if example:
                preview(t, page, key, mode)
            with t.a(href=prefix + "-original.png", target="_blank", rel="noopener"):
                t.img(src=prefix + "-original.png", alt=page + "の実画面を原寸表示", loading="lazy")
            with t.details():
                t.summary("赤枠で操作箇所を見る")
                t.img(src=prefix + "-marked.png", alt=page + "の操作箇所", loading="lazy")


def article_link(cid, title, term):
    link(title + " · " + cid, address("操作ガイド", article=cid, term=term), data_article_id=cid)


def show_operations(t, key):
    for control, step, result in CATALOG["procedures"].get(key, ()):
        with t.div(data_control=control):
            t.p(step)
            t.p(result)


def article(t, rows, cid, term):
    link("記事の一覧に戻る", address("操作ガイド", term=term), style="manual-back")
    if cid not in rows:
        t.p("この記事を表示できません。利用できる手順を一覧から選んでください。", role="status")
        return
    row = rows[cid]
    with t.article(id="guide-" + cid, classes="manual-article"):
        t.small("操作ガイド　" + cid)
        t.h2(row["steps"][0]["title"])
        for n, step in enumerate(row["steps"], 1):
            page = step["page"]
            with t.section(data_instruction=step["key"]):
                if len(row["steps"]) > 1:
                    t.h3(f"{n}　" + step["title"])
                t.strong("前提")
                t.p(step["role"] + "として「" + page + "」を開けることを確認します。")
                t.strong("操作")
                t.p(step["instruction"])
                if step["operation"]:
                    with t.div(data_procedure=step["key"]):
                        t.strong("関連する操作と結果")
                        show_operations(t, step["key"])
                originals(t, page, step["key"], example=True)
                link(page + "で操作する", address(page), style="actionlink", data_manual_target=page)
        t.strong("操作後の確認")
        t.p(row["result"], classes="manual-result")
        if others := related(rows, cid):
            t.h3("関連する手順")
            with t.ul():
                for other in others:
                    with t.li():
                        article_link(other, rows[other]["steps"][0]["title"], term)


def directory(t, document, rows, term):
    def search(event):
        if event.type == "keydown" and (event.key != "Enter" or event.isComposing):
            return
        event.preventDefault()
        query = str(document.getElementById("manual-search").value).strip()[:80]
        asyncio.ensure_future(perform(visit, (address("操作ガイド", term=query),)))

    with t.section(classes="manual-search", aria_label="記事を探す"):
        t.label("操作や条件IDで記事を探す", for_="manual-search")
        with t.div(classes="row"):
            t.input(
                id="manual-search",
                type="search",
                value=term,
                maxlength=80,
                on_keydown=search,
                placeholder="例　閲覧申請、PUB-001",
            )
            view_button("記事を検索", t, on_click=search)
            if term:
                link("検索条件を解除", address("操作ガイド"))
        hits = matches(rows, term)
        with t.details(open=bool(term)):
            t.summary(f"該当する記事　{len(hits)}件" if term else f"条件別の記事をすべて見る　{len(hits)}件")
            if not hits:
                t.p("条件に合う記事がありません。別の語句で検索してください。", role="status")
            with t.ul(classes="manual-list"):
                for cid in hits:
                    with t.li():
                        article_link(cid, rows[cid]["steps"][0]["title"], term)


def guides(t, document, visible, screens):
    params = decode(state["url"])[2]
    term = params.get("term", "")[:80]
    rows = articles(CATALOG, visible)
    if cid := params.get("article"):
        article(t, rows, cid, term)
        return
    directory(t, document, rows, term)
    with t.section(aria_label="利用できる画面"):
        t.h2("画面から探す")
        with t.div(classes="row manual-screens"):
            for page in screens:
                link(page, address(page), data_manual_screen=page)
    with t.section(aria_label="クイックスタート"):
        t.h2("役割ごとのはじめ方")
        with t.div(classes="manual-start"):
            for role, starts in quick_start(rows, visible):
                with t.div():
                    t.h3(role + "の手順")
                    with t.ol():
                        for cid, title in starts:
                            with t.li():
                                article_link(cid, title, term)
    with t.details(classes="panel", id="manual-operations"):
        t.summary("操作名から手順と結果を確認する")
        for role, steps in visible.items():
            for page, key, _ in steps:
                if actions := CATALOG["procedures"].get(key):
                    with t.details(classes="panel", data_procedure=key):
                        labels = "・".join(dict.fromkeys(row[0] for row in actions))
                        t.summary(role + "／" + page + "　" + labels)
                        show_operations(t, key)
                        link(page + "を開く", address(page))
    t.h2("画面を見ながら操作する")
    for role, steps in visible.items():
        with t.details(classes="panel", open=role == state.get("guide_role")):
            t.summary(role)
            with t.ol():
                for page, key, text in steps:
                    with t.li(data_step=key):
                        t.p(text)
                        originals(t, page, key)
                        link(page + "を開く", address(page))
