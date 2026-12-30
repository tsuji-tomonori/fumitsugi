"""接続先や計算式を開示せず、外部依存と保存済みの数値を確認する。"""

import re
from datetime import date, timedelta

from packages.model.src.office_book import Book, as_value, positions
from packages.model.src.office_formula import BLANK
from packages.model.src.office_package import external_formula, guard, local

SHEET = re.compile(r"xl/worksheets/sheet[0-9]+\.xml")
PROHIBITED = re.compile(r"(?i)vba|activex|macrosheet|embedding|oleobject|signature|customui|control")
FEATURES = {
    "外部ブック": "保存値だけを確認できます。リンク先の更新・再出力はできません。",
    "接続": "接続先と資格情報は読み出しません。自動更新・編集・再出力を停止します。",
    "Power Query": "M の実行・編集・再出力はできません。ローカル表を使って手動で置き換えられます。",
    "データモデル": "Power Pivot・DAX の実行・編集・再出力はできません。バイナリ内部の定義は未検証です。",
    "関係": "Power Pivot のテーブル間の関連付けは更新できません。",
    "メジャー": "DAX の評価や式の編集はできません。",
    "外部集計": "外部データを使用するピボットの更新・再出力を停止します。",
    "アドイン": "ソルバーなどの実行・編集・再出力はできません。",
    "外部参照式": "式を評価せず、保存値のみ確認できます。",
}


def updated(tree):
    if tree is not None:
        for name in ("refreshedDateIso", "refreshedDate", "lastRefresh", "lastRefreshTime"):
            text = tree.get(name, "")
            if re.fullmatch(r"\d{4}-\d\d-\d\d(?:T\d\d:\d\d:\d\d(?:\.\d{1,7})?(?:Z|[+-]\d\d:\d\d)?)?", text):
                return text
            if re.fullmatch(r"[0-9]{1,7}(?:\.\d{1,12})?", text) and 61 <= float(text) < 2958466:
                return (date(1899, 12, 30) + timedelta(days=float(text))).isoformat()
    return "記録なし"


def consumers(pkg):
    reverse: dict[str, set[str]] = {}
    for name, links in pkg.links.items():
        for _, part in links.values():
            if part and name and name != pkg.main:
                reverse.setdefault(part, set()).add(name)
    return reverse


def destinations(reverse, part):
    paths = {part}
    for _ in range(3):
        paths.update({p for name in paths for p in reverse.get(name, ())})
    return sorted(p for p in paths if SHEET.fullmatch(p))


def definitions(pkg):
    if not pkg.xlsx:
        return
    reverse = consumers(pkg)
    outputs: dict[str, set[str]] = {}
    for part, tree in pkg.trees.items():
        for node in tree.iter("{*}queryTable", "{*}cacheSource"):
            if key := node.get("connectionId"):
                outputs.setdefault(key, set()).update(destinations(reverse, part))
    for part, tree in pkg.trees.items():
        if not pkg.locked:
            break
        guard(pkg.start)
        kind = local(tree)
        to = destinations(reverse, part)
        if kind == "DataMashup":
            yield "Power Query", to, tree
        for item in tree.iter("{*}connection", "{*}queryTable"):
            if (key := item.get("id")) and key in outputs:
                to = sorted(outputs[key])
            yield "接続" if local(item) == "connection" else "クエリ", to, item
            if any("mashup" in v.casefold() for node in item.iter("*") for v in node.attrib.values()):
                yield "Power Query", to, item
        for tag, label in (
            ("modelTable", "データモデル"),
            ("modelRelationship", "関係"),
            ("measure", "メジャー"),
            ("externalReference", "外部ブック"),
        ):
            if next(tree.iter("{*}" + tag), None) is not None:
                yield label, to, tree
        if kind == "pivotCacheDefinition" and tree.find('{*}cacheSource[@type="external"]') is not None:
            yield "外部集計", to, tree
        if kind in {"worksheet", "workbook", "table"}:
            for formula in tree.iter("{*}f", "{*}definedName", "{*}calculatedColumnFormula"):
                text = formula.text or ""
                if external_formula(text):
                    ref = formula.getparent().get("r", "")
                    target = [part + "!" + ref] if to and re.fullmatch("[A-Z]{1,3}[0-9]{1,7}", ref) else to
                    if re.search(r"(?i)\.xlam?|solver", text):
                        yield "アドイン", target, tree
                    elif re.search(r"(?i)CUBE\w*\(", text):
                        yield "外部集計", target, tree
                    elif "[" in text and "!" in text:
                        yield "外部ブック", target, tree
                    else:
                        yield "外部参照式", target, tree


def explain(pkg, dependencies):
    seen = set()
    result = []
    for label, to, item in definitions(pkg):
        key = label, tuple(to), updated(item)
        if key in seen:
            continue
        seen.add(key)
        result.append(
            dict(
                kind=label,
                affects=FEATURES.get(label, "外部から更新する表"),
                destinations=to,
                refresh="更新停止" + ("（起動時更新あり）" if item.get("refreshOnLoad") in {"true", "1"} else ""),
                last=key[-1],
            )
        )
        if len(result) == 100:
            break
    for row in dependencies:
        if not any(row["kind"] == x["kind"] for x in result):
            result.append(row)
    for row in result:
        if row["kind"] in FEATURES:
            row["affects"] = FEATURES[row["kind"]]
    return result[:100]


def sample(pkg, report, sheet, area):
    if not pkg.xlsx or not pkg.locked:
        return
    if not any(i["kind"] in FEATURES for i in report["dependencies"]):
        return
    if pkg.protected or any(PROHIBITED.search(name + " " + kind) for name, kind in pkg.types.items()):
        return
    report["sample"] = []
    report["guidance"] = (
        "原本は端末で保管してください。文継には保存・再出力できません。"
        "保存値の範囲を指定して再確認すると、数値と真偽値だけを表示します。"
        "差し替えは接続のない別ブックで「ローカル表を差し替え」を使ってください。"
    )
    if not area:
        return
    book = Book(pkg)
    if not sheet or not sheet.isdecimal() or not 1 <= int(sheet) <= len(book.sheets):
        raise ValueError("左端からのシート番号を指定してください。")
    selected = list(book.sheets)[int(sheet) - 1]
    for row in positions(area, 100):
        for ref in row:
            key = selected, ref
            value = book.values.get(key, BLANK)
            if (
                not book.hidden_position(key)
                and value[0] in {"number", "boolean"}
                and book.format_code(key) != ";;;"
            ):
                report["sample"].append({"ref": ref, "value": as_value(value)})
