"""可視の宛先表から指定行と指定列だけを差し込み値に変換する。"""

import csv
import re
from datetime import date
from decimal import Decimal
from io import StringIO

from packages.model.src import office_book as excel
from packages.model.src import spreadsheet_export as native
from packages.model.src.office_create import bounds
from packages.model.src.office_elements import choice
from packages.model.src.office_package import guard

SOURCES = {
    "csv": "CSVファイル",
    "xlsx": "Excelファイル",
    "native": "公開中の文継の表",
    "published": "公開中のExcel配布版",
}
ORDER = {"asc": "昇順", "desc": "降順"}
DUPLICATES = {"keep": "同じ値の行も残す", "first": "重複の先頭だけを残す", "stop": "重複があれば中止"}
FORMATS = {
    "文字": "文字",
    "郵便": "郵便番号",
    "日付": "年月日",
    "金額": "円",
    "敬称": "空欄のときは指定した敬称",
    "条件": "値で分岐",
}
MAX_ROWS = 500
MAX_COLS = 50
MAX_OUTPUT = 100


def csv_rows(data, encoding):
    if not 0 < len(data) <= 500000:
        raise ValueError("CSVは500,000バイト以内で用意してください。")
    try:
        source = data.decode(choice(encoding, {"utf-8-sig", "cp932"}))
        reader = csv.reader(StringIO(source, newline=""), strict=True)
        rows: list[list[str]] = []
        for row in reader:
            if len(rows) > MAX_ROWS or len(row) > MAX_COLS:
                raise ValueError("CSVの行と列を減らしてください。")
            rows.append(row)
    except (csv.Error, UnicodeError) as exc:
        raise ValueError("CSVの文字コード、区切り文字と引用符を確認してください。") from exc
    return rows


def excel_rows(book, opts):
    sheet = opts.get("sheet")
    area = opts["area"]
    if not sheet or book.pkg.unknown or book.pkg.locked:
        raise ValueError("検査済みのブックと表示シート名を指定してください。")
    r1, _, _, _ = bounds(area, 5000)
    if (sheet, r1) in book.hidden:
        raise ValueError("先頭の列見出し行を表示してください。")
    book.projection(sheet, area)
    rows = []
    for line in excel.positions(area):
        row = []
        for ref in line:
            key = sheet, ref
            if book.hidden_position(key):
                continue
            item = book.calc.cache.get(key, book.calc.values.get(key, excel.BLANK))
            if item[0] == "error":
                raise ValueError("宛先の表に計算エラーがあります。")
            label = excel.display(item, book.format_code(key), book.since1904)
            row.append(label)
        if row:
            rows.append(row)
        guard(book.pkg.start)
    return rows


def select_by_name(items, name):
    matches = [item for item in items if name in {item["id"], item["name"]}]
    if len(matches) != 1:
        raise ValueError("表とシートの名前または識別子を一意に指定してください。")
    return matches[0]


def native_rows(book, opts):
    table = select_by_name(book["tables"], opts["table"])
    sheet = select_by_name([s for s in table["sheets"] if not s.get("hidden")], opts["sheet"])
    first, _, _, _ = bounds(opts["area"], 5000)
    output = native.projection(book, table["id"], sheet["id"], opts["area"], preserve_formulas=False)
    if output["rows"][0] != first - 1 or output["merges"]:
        raise ValueError("列見出し行を表示し、結合のない表を選択してください。")
    rows = []
    for r in range(len(output["rows"])):
        row = []
        for col in range(len(output["columns"])):
            item = output["cells"].get((r, col), {})
            if item.get("input", {}).get("kind") == "error":
                raise ValueError("宛先の表に計算エラーがあります。")
            row.append(native.display(item))
        rows.append(row)
    return rows


def table(rows):
    if not 2 <= len(rows) <= MAX_ROWS + 1 or not 1 <= len(rows[0]) <= MAX_COLS:
        raise ValueError("列名の行と1〜500件、50列以内のデータを選択してください。")
    names = [s.strip() for s in rows[0]]
    if len(set(names)) != len(names) or any(not re.fullmatch(r"[^=|\r\n\t]{1,80}", v) for v in names):
        raise ValueError("空欄・重複・記号を含む列名を見直してください。")
    data = {}
    size = 0
    for i, row in enumerate(rows[1:], 1):
        if len(row) != len(names):
            raise ValueError("データ行の列数を先頭行に合わせてください。")
        size += sum(len(s) for s in row)
        if size > 500000 or any(len(v) > 4000 or re.search(r"[\x00-\x1f]", v) for v in row):
            raise ValueError("データを50万文字以内に絞り、改行や長いセルを除いてください。")
        data[i] = dict(zip(names, row, strict=True))
    return names, data


def selection(data, opts):
    names = data[1].keys()
    chosen = opts.get("records", "*").strip()
    if chosen == "*":
        selected = list(data)
    else:
        selected = [int(s) for s in chosen.split(",")]
        if len(set(selected)) != len(selected) or any(i not in data for i in selected):
            raise ValueError("実在する明細番号を重複なく指定してください。")
    for option in ("where", "sort", "unique"):
        if opts.get(option) and opts[option] not in names:
            raise ValueError("絞り込み、並べ替え、重複確認に使う列名を確認してください。")
    if column := opts.get("where"):
        selected = [i for i in selected if data[i][column] == opts.get("equals", "")]
    if order := opts.get("sort"):
        selected.sort(key=lambda i: data[i][order], reverse=choice(opts.get("order", "asc"), ORDER) == "desc")
    duplicate = choice(opts.get("duplicates", "keep"), DUPLICATES)
    found = set()
    matches = []
    skipped = []
    unique = opts.get("unique")
    for i in selected:
        record = data[i]
        key = (record[unique],) if unique else tuple(record.values())
        if key in found:
            skipped.append(i)
            if duplicate == "stop":
                raise ValueError("宛先に重複があります。明細番号を絞ってください。")
            if duplicate == "first":
                continue
        found.add(key)
        matches.append(i)
    if not 1 <= len(matches) <= MAX_OUTPUT:
        raise ValueError("出力対象を1〜100件に絞ってください。")
    return matches, skipped


def mapping(value, fields, names):
    rules = {}
    for row in value.splitlines():
        if not row.strip():
            continue
        field, sep, spec = row.partition("=")
        field = field.strip()
        if not sep or field in rules or field not in fields:
            raise ValueError("ひな形の項目名と列名を1行に1組、重複なく指定してください。")
        pieces = [v.strip() for v in spec.split("|")]
        col = pieces[0]
        fmt = choice(pieces[1], FORMATS) if len(pieces) > 1 else "文字"
        args = pieces[2:]
        if col not in names or len(args) != (3 if fmt == "条件" else 1 if fmt == "敬称" else 0):
            raise ValueError("列名と表示方法、条件の一致値・一致時・その他の指定を確認してください。")
        rules[field] = col, fmt, args
    for field in fields:
        if field not in rules:
            if field not in names:
                raise ValueError("対応する列を指定してください。 " + field)
            rules[field] = (field, "文字", [])
    return rules


def formatted(value, fmt, args):
    if fmt == "条件":
        return args[1] if value == args[0] else args[2]
    if fmt == "敬称":
        return value.strip() or args[0]
    if not value.strip() or fmt == "文字":
        return value
    if fmt == "郵便":
        digits = value.strip().removeprefix("〒").replace("-", "")
        if not re.fullmatch("[0-9]{1,7}", digits):
            raise ValueError("郵便番号の桁を確認してください。")
        padded = digits.zfill(7)
        return padded[:3] + "-" + padded[3:]
    if fmt == "金額":
        text = value.strip().lstrip("¥￥").removesuffix("円")
        if not re.fullmatch(r"-?(?:\d{1,15}|\d{1,3}(?:,\d{3}){1,4})(?:\.\d{1,2})?", text):
            raise ValueError("金額は小数点以下2桁までの数値を指定してください。")
        amount = Decimal(text.replace(",", ""))
        digits = 0 if amount == int(amount) else 2
        return format(amount, ",." + str(digits) + "f") + "円"
    try:
        day = date.fromisoformat(value.strip().replace("/", "-"))
    except ValueError as exc:
        raise ValueError("日付は年-月-日の形式で指定してください。") from exc
    return f"{day.year}年{day.month}月{day.day}日"


def values(row, rules):
    return {name: formatted(row[col], fmt, args) for name, (col, fmt, args) in rules.items()}
