"""Excelで変更したセル、条件、抽出結果と集計を再取込して照合する。"""

from packages.model.src import office_print, office_rules
from packages.model.src.office_workspace import book_analysis, opened
from tests.office_fixtures import edit


def bounds(book):
    def accepts(cell, value):
        try:
            edit(opened(book.pkg.raw, "xlsx"), "cell", cell, value, type="number")
        except ValueError as e:
            if "入力規則" not in str(e):
                raise
            return False
        return True

    return [accepts("C4", n) for n in (0, 1, 90, 91)] + [accepts("C3", 99)]


def filtering(book):
    def state(b):
        return [len(b.projection("明細", "A1:A6")), int(b.projection("明細", "E6")[0][0])]

    normal = state(book)
    selected = edit(book, "filter", "旅費明細", "営業", filter="value", column=1)
    sales = state(selected)
    return [normal, sales, state(edit(selected, "filter", "旅費明細", filter="all"))]


def totals(book):
    def results(b):
        return [int(amount) for label, amount in b.projection("集計", "A3:B18") if label == "総計"]

    before = results(book)
    return [before, results(edit(book, "cell", "C4", 3, type="number"))]


def diagnostics(book):
    info = book_analysis(book, "売上", {"kind": "diagnose", "target": "A3"})
    return [s.removeprefix("ウォッチ　") for s in info["source"].splitlines() if s.startswith("ウォッチ　")]


def inspect(book):
    rules = book("rules")
    style = rules.view("明細", "A1")["rows"][0][0]["style"]
    conditions = office_rules.Rules(rules, "明細")
    page = book("print")
    return dict(
        style=[style.get(k) for k in ("b", "i", "wrap", "vertical", "diagonal")],
        rulesAfter=conditions.view("A3"),
        stop=[rule.get("stopIfTrue", "0") for _, rule in conditions.formats if rule.get("type") == "expression"],
        allowed=bounds(book("rows")),
        filters=filtering(book("rows")),
        caches=[totals(book(k)) for k in ("append", "trim")],
        leftMM=[
            round(office_print.settings(page.pkg.trees[part])["left"] * 25.4 / 72, 2)
            for part in page.sheets.values()
        ],
        monitors=diagnostics(book("analysis")),
    )
