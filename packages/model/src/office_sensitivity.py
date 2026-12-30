"""入力セルを上書きせずに1変数・2変数の計算結果を照合する。"""

from collections import ChainMap

from packages.model.src.office_create import address, bounds, coords
from packages.model.src.office_formula import BLANK, Calculator
from packages.model.src.office_package import guard


def isolated(book, values):
    return Calculator(
        list(book.sheets),
        ChainMap(dict(values), book.values),
        book.formulas,
        book.pkg.start,
        definitions=book.names,
        tables=book.tables,
        since1904=book.since1904,
        hidden=book.hidden,
        filtered=book.filtered,
    )


def calculate(book, trial, source):
    guard(book.pkg.start)
    result = trial.cell(source)
    book.calc.spend(trial.operations + 1)
    if any(pos in book.data_cells for pos in trial.dependents):
        raise ValueError("別のデータテーブルの結果を使う計算はできません。")
    if result[0] != "number":
        raise ValueError("数値を返す式を選択してください。")
    return result


def register(book, sheet, ref, node):
    r, c, r2, c2 = bounds(node.get("ref", ""), 1000)
    if min(r, c) < 2 or ref != address(r, c) or any(node.get(k) in {"1", "true"} for k in ("del1", "del2")):
        raise ValueError("データテーブルの起点または参照先が不正です。")
    rows = node.get("dtr") in {"1", "true"}
    both = node.get("dt2D") in {"1", "true"}
    first = address(*coords(node.get("r1", "")))
    second = address(*coords(node.get("r2", ""))) if both else ""
    if first == second or (len(book.data_cells) + (r2 - r + 1) * (c2 - c + 1) > 1000):
        raise ValueError("データテーブルの入力または結果セル数を確認してください。")
    for i in range(r, r2 + 1):
        for j in range(c, c2 + 1):
            key = sheet, address(i, j)
            if key in book.data_cells:
                raise ValueError("データテーブルが重なっています。")
            source = sheet, address(r - 1 if both or not rows else i, c - 1 if both or rows else j)
            variants = {(sheet, first): (sheet, address(r - 1, j) if both or rows else address(i, c - 1))}
            if both:
                variants[sheet, second] = sheet, address(i, c - 1)
            book.data_cells[key] = source, variants


def refresh(book):
    if not book.data_cells:
        return
    results = {}
    for key, (source, variants) in book.data_cells.items():
        if key in book.formulas or source not in book.formulas:
            raise ValueError("データテーブルの式を確認してください。")
        inputs = {k: book.values.get(v, BLANK) for k, v in variants.items()}
        if any(k in book.formulas or k in book.data_cells or v[0] != "number" for k, v in inputs.items()):
            raise ValueError("データテーブルの入力セルと見出しを確認してください。")
        trial = isolated(book, inputs)
        results[key] = calculate(book, trial, source)
        dependencies = {source, *variants, *variants.values(), *trial.dependents}
        book.calc.dependencies[key] = dependencies
        for precedent in dependencies:
            book.calc.dependents.setdefault(precedent, set()).add(key)
    book.calc.values.update(results)
    book.calc.cache.update(results)
