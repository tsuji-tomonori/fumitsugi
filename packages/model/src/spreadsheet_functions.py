"""関数候補の正本と型付き引数の評価。同じ定義をUIの説明にも使う。

文字の照合はUnicodeコードポイント順・大文字小文字を無視し、日付は実在日付を比較する。
範囲のエラーは伝播し、範囲長を暗黙に切り詰めない。動的配列や外部参照を生成しない。
時計関数は版に保存されたUTC計算時点を日本時間に変換し、読取時の時計にはアクセスしない。
"""

import re
from datetime import date, datetime, time, timedelta, timezone
from decimal import ROUND_DOWN, ROUND_HALF_UP, ROUND_UP, Decimal, DecimalException

# 分類、用途、引数、入力例、最小・最大引数数。検索の対応照合方式も説明に含める。
FUNCTIONS = {
    "SUM": ("集計", "数値の合計", "数値・範囲, …", "SUM(A1:A3)", 1, 255),
    "AVERAGE": ("集計", "数値の平均（空集合は#DIV/0!）", "数値・範囲, …", "AVERAGE(A1:A3)", 1, 255),
    "MIN": ("集計", "最小の数値", "数値・範囲, …", "MIN(A1:A3)", 1, 255),
    "MAX": ("集計", "最大の数値", "数値・範囲, …", "MAX(A1:A3)", 1, 255),
    "COUNT": ("集計", "数値の個数", "数値・範囲, …", "COUNT(A1:A3)", 1, 255),
    "COUNTA": ("集計", "空欄以外の個数（空文字も含む）", "値・範囲, …", "COUNTA(A1:A3)", 1, 255),
    "COUNTBLANK": ("集計", "空欄と空文字の個数", "範囲", "COUNTBLANK(A1:A3)", 1, 1),
    "ROUND": ("丸め", "四捨五入（負数は絶対値基準）", "数値, 桁数", "ROUND(1.25,1)", 2, 2),
    "ROUNDUP": ("丸め", "ゼロから離れる方向に丸め", "数値, 桁数", "ROUNDUP(1.21,1)", 2, 2),
    "ROUNDDOWN": ("丸め", "ゼロへ近づく方向に丸め", "数値, 桁数", "ROUNDDOWN(1.29,1)", 2, 2),
    "ABS": ("丸め", "絶対値", "数値", "ABS(-12)", 1, 1),
    "SUBTOTAL": (
        "集計",
        "小計（1〜11、101〜111は非表示行除外、入れ子小計を除外）",
        "集計番号, 範囲, …",
        "SUBTOTAL(109,A1:A3)",
        2,
        255,
    ),
    "IF": ("条件", "条件により一方だけ評価", "条件, 真の場合, [偽の場合]", 'IF(A1>0,"有","無")', 2, 3),
    "IFS": ("条件", "最初に成立した条件を評価", "条件, 値, …", 'IFS(A1>0,"正",TRUE,"その他")', 2, 254),
    "IFERROR": (
        "条件",
        "通常の計算エラーを代替（循環・資源超過は隠さない）",
        "式, 代替値",
        "IFERROR(1/0,0)",
        2,
        2,
    ),
    "AND": ("条件", "すべて真", "条件, …", "AND(TRUE,A1>0)", 1, 255),
    "OR": ("条件", "いずれか真", "条件, …", "OR(FALSE,A1>0)", 1, 255),
    "NOT": ("条件", "真偽を反転", "条件", "NOT(TRUE)", 1, 1),
    "SUMIF": ("条件集計", "一条件で合計", "条件範囲, 条件, [合計範囲]", 'SUMIF(A2:A4,"営業",E2:E4)', 2, 3),
    "SUMIFS": ("条件集計", "複数条件で合計", "合計範囲, 条件範囲, 条件, …", 'SUMIFS(E2:E4,A2:A4,"営業")', 3, 255),
    "COUNTIF": ("条件集計", "一条件で件数", "条件範囲, 条件", 'COUNTIF(A2:A4,"営業")', 2, 2),
    "COUNTIFS": ("条件集計", "複数条件で件数", "条件範囲, 条件, …", 'COUNTIFS(A2:A4,"営業")', 2, 254),
    "AVERAGEIF": ("条件集計", "一条件で平均", "条件範囲, 条件, [平均範囲]", 'AVERAGEIF(A2:A4,"営業",E2:E4)', 2, 3),
    "AVERAGEIFS": (
        "条件集計",
        "複数条件で平均",
        "平均範囲, 条件範囲, 条件, …",
        'AVERAGEIFS(E2:E4,A2:A4,"営業")',
        3,
        255,
    ),
    "XLOOKUP": (
        "検索",
        "一列/一行検索。完全一致0・近似±1・ワイルドカード2、検索方向±1",
        "検索値, 検索範囲, 戻り範囲, [不一致値, 照合方式, 検索方向]",
        'XLOOKUP("未登録",A2:A4,E2:E4,"なし")',
        3,
        6,
    ),
    "VLOOKUP": (
        "検索",
        "先頭列で検索。FALSE完全一致、TRUE昇順近似",
        "検索値, 表, 列番号, [近似]",
        "VLOOKUP(A1,A2:C4,3,FALSE)",
        3,
        4,
    ),
    "INDEX": ("検索", "範囲内の一つの値（1始まり）", "範囲, 行番号, [列番号]", "INDEX(A1:C3,2,3)", 2, 3),
    "MATCH": (
        "検索",
        "一列/一行の位置。0完全一致（ワイルドカード可）、1昇順近似、-1降順近似",
        "検索値, 範囲, [照合方式]",
        "MATCH(A1,A2:A4,0)",
        2,
        3,
    ),
    "LEFT": ("文字列", "左から指定文字数", "文字列, [文字数]", 'LEFT("日本語",2)', 1, 2),
    "RIGHT": ("文字列", "右から指定文字数", "文字列, [文字数]", 'RIGHT("日本語",2)', 1, 2),
    "MID": ("文字列", "1始まりの位置から文字数分", "文字列, 開始位置, 文字数", 'MID("日本語",2,1)', 3, 3),
    "LEN": ("文字列", "Unicodeコードポイント数", "文字列", 'LEN("日本語")', 1, 1),
    "TRIM": ("文字列", "前後と連続する空白を整える", "文字列", 'TRIM(" A  B ")', 1, 1),
    "CONCAT": ("文字列", "文字列・範囲を連結", "値・範囲, …", 'CONCAT("A","B")', 1, 255),
    "TEXT": (
        "文字列",
        "書式付き文字列。0、#,##0、0.0%、円、yyyy-mm-dd、hh:mmなど許可書式",
        "値, 書式",
        'TEXT(0.125,"0.0%")',
        2,
        2,
    ),
    "DATE": ("日付", "年・月・日から実在日付を生成", "年, 月, 日", "DATE(2024,2,29)", 3, 3),
    "YEAR": ("日付", "日付/日時から年", "日付・日時", "YEAR(DATE(2024,2,29))", 1, 1),
    "MONTH": ("日付", "日付/日時から月", "日付・日時", "MONTH(DATE(2024,2,29))", 1, 1),
    "DAY": ("日付", "日付/日時から日", "日付・日時", "DAY(DATE(2024,2,29))", 1, 1),
    "TODAY": ("日付", "記録された計算時点の日本日付", "引数なし", "TODAY()", 0, 0),
    "NOW": ("日付", "記録された計算時点の日本日時", "引数なし", "NOW()", 0, 0),
}
NOT_FOUND = object()


def fail(ctx, detail, code="#VALUE!"):
    ctx.problem(code, detail)


def truth(ctx, item):
    kind, value = item
    if kind == "boolean":
        return value
    if kind == "blank":
        return False
    if kind == "number":
        return value != 0
    fail(ctx, "条件には真偽値または数値を指定してください。")


def integer(ctx, item, minimum, maximum):
    value = ctx.numeric(item)
    if value != int(value) or not minimum <= value <= maximum:
        fail(ctx, "整数の引数が許可範囲外です。")
    return int(value)


def flatten(args, which="unique"):
    return [item for kind, value in args for item in (value[which] if kind == "range" else [(kind, value)])]


def matrix(item):
    return item[1]["matrix"] if item[0] == "range" else [[item]]


def vector(ctx, item):
    rows = matrix(item)
    if len(rows) == 1:
        return rows[0]
    if len(rows[0]) == 1:
        return [row[0] for row in rows]
    fail(ctx, "一行または一列の範囲を指定してください。")


def same(ctx, a, b):
    if a[0] != b[0]:
        return False
    if a[0] == "text":
        return a[1].casefold() == b[1].casefold()
    if a[0] == "number":
        return ctx.numeric(a) == ctx.numeric(b)
    if a[0] in ("date", "time", "datetime"):
        parser = {"date": date.fromisoformat, "time": time.fromisoformat, "datetime": datetime.fromisoformat}[a[0]]
        return parser(a[1]) == parser(b[1])
    return a[1] == b[1]


def comparison(ctx, a, b):
    if a[0] != b[0] or a[0] not in ("number", "text", "date", "time", "datetime"):
        return None
    left, right = a[1], b[1]
    if a[0] == "number":
        left, right = ctx.numeric(a), ctx.numeric(b)
    elif a[0] == "text":
        left, right = left.casefold(), right.casefold()
    else:
        parser = {"date": date.fromisoformat, "time": time.fromisoformat, "datetime": datetime.fromisoformat}[a[0]]
        left, right = parser(left), parser(right)
    return (left > right) - (left < right)


def wildcard(ctx, text, pattern):
    # バックトラックする正規表現を使わず、各遷移を資源上限で数える。
    tokens = []
    chars = iter(pattern.casefold())
    for char in chars:
        if char == "~":
            char = next(chars, "~")
            tokens.append(("literal", char))
        else:
            tokens.append(("star" if char == "*" else "one" if char == "?" else "literal", char))
    text = text.casefold()
    i = j = 0
    star = -1
    checkpoint = 0
    while i < len(text):
        ctx.spend()
        if j < len(tokens) and (tokens[j][0] == "one" or tokens[j] == ("literal", text[i])):
            i += 1
            j += 1
        elif j < len(tokens) and tokens[j][0] == "star":
            star = j
            checkpoint = i
            j += 1
        elif star >= 0:
            checkpoint += 1
            i = checkpoint
            j = star + 1
        else:
            return False
    return all(kind == "star" for kind, _ in tokens[j:])


def criterion(ctx, item, wanted):
    if wanted[0] != "text":
        return same(ctx, item, wanted)
    text = wanted[1]
    match = re.match(r"^(<=|>=|<>|=|<|>)(.*)$", text, re.S)
    op, target = match.groups() if match else ("=", text)
    if item[0] == "blank" and target == "":
        equal = True
        order = 0
    elif item[0] == "number" and re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)", target):
        value = ("number", Decimal(target))
        equal = same(ctx, item, value)
        order = comparison(ctx, item, value)
    elif item[0] == "boolean" and target.upper() in ("TRUE", "FALSE"):
        equal = item[1] == (target.upper() == "TRUE")
        order = None
    elif item[0] == "text":
        equal = (
            wildcard(ctx, item[1], target)
            if op in ("=", "<>") and any(c in target for c in "*?~")
            else same(ctx, item, ("text", target))
        )
        order = comparison(ctx, item, ("text", target))
    elif item[0] in ("date", "time", "datetime"):
        try:
            order = comparison(ctx, item, (item[0], target))
            equal = order == 0
        except ValueError:
            equal, order = False, None
    else:
        equal = False
        order = None
    if op in ("=", "<>"):
        return equal if op == "=" else not equal
    if order is None:
        return False
    return {"<": order < 0, "<=": order <= 0, ">": order > 0, ">=": order >= 0}[op]


def aggregates(ctx, name, values):
    if name == "COUNTA":
        return "number", sum(kind != "blank" for kind, _ in values)
    if name == "COUNTBLANK":
        return "number", sum(kind == "blank" or kind == "text" and value == "" for kind, value in values)
    numbers = [ctx.numeric(item) for item in values if item[0] == "number"]
    if name == "COUNT":
        return "number", len(numbers)
    if name == "SUM":
        return "number", sum(numbers, Decimal(0))
    if not numbers:
        fail(
            ctx,
            "数値の範囲を指定してください。",
            "#DIV/0!" if name in ("AVERAGE", "STDEV.S", "STDEV.P", "VAR.S", "VAR.P") else "#VALUE!",
        )
    if name == "MIN":
        return "number", min(numbers)
    if name == "MAX":
        return "number", max(numbers)
    if name == "AVERAGE":
        return "number", sum(numbers) / len(numbers)
    if name == "PRODUCT":
        value = Decimal(1)
        for number in numbers:
            value *= number
        return "number", value
    count = len(numbers) - (1 if name.endswith(".S") else 0)
    if count < 1:
        fail(ctx, "標本の数値が不足しています。", "#DIV/0!")
    mean = sum(numbers) / len(numbers)
    variance = sum((value - mean) ** 2 for value in numbers) / count
    return "number", variance.sqrt() if name.startswith("STDEV") else variance


def conditional(ctx, name, args):
    if name in ("SUMIF", "AVERAGEIF", "COUNTIF"):
        pairs = [(args[0], args[1])]
        target = args[2] if len(args) == 3 else args[0]
    elif name == "COUNTIFS":
        if len(args) % 2:
            fail(ctx, "条件範囲と条件を対にしてください。")
        pairs = list(zip(args[::2], args[1::2], strict=True))
        target = args[0]
    else:
        if len(args) % 2 == 0:
            fail(ctx, "条件範囲と条件を対にしてください。")
        target = args[0]
        pairs = list(zip(args[1::2], args[2::2], strict=True))
    data = matrix(target)
    shape = len(data), len(data[0])
    criteria = []
    for item, wanted in pairs:
        rows = matrix(item)
        if (len(rows), len(rows[0])) != shape or wanted[0] == "range":
            fail(ctx, "条件範囲と対象範囲の行列数が一致しません。")
        criteria.append((rows, wanted))
    anchors = target[1]["anchors"] if target[0] == "range" else [[(0, 0)]]
    matched, seen = [], set()
    for i, row in enumerate(data):
        for j, value in enumerate(row):
            ctx.spend(len(criteria))
            pos = anchors[i][j]
            if pos not in seen and all(criterion(ctx, rows[i][j], wanted) for rows, wanted in criteria):
                matched.append(value)
                seen.add(pos)
    if name.startswith("COUNT"):
        return "number", len(matched)
    return aggregates(ctx, "SUM" if name.startswith("SUM") else "AVERAGE", matched)


def lookup_index(ctx, needle, values, mode, direction=1, ordered=False):
    positions = list(range(len(values)))
    if direction == -1:
        positions.reverse()
    if ordered and mode in (-1, 1):
        comparison_values = [comparison(ctx, a, b) for a, b in zip(values, values[1:])]
        if any(c is None or (c > 0 if mode == -1 else c < 0) for c in comparison_values):
            fail(ctx, "近似検索の範囲が指定順で並んでいません。")
    best = None
    for index in positions:
        ctx.spend()
        value = values[index]
        if mode == 2:
            if needle[0] == "text" and value[0] == "text" and wildcard(ctx, value[1], needle[1]):
                return index
        elif same(ctx, needle, value):
            return index
        elif mode in (-1, 1):
            order = comparison(ctx, value, needle)
            if order is None or order != mode:
                continue
            if best is None or comparison(ctx, value, values[best]) == -mode:
                best = index
    return best


def lookup(ctx, name, args):
    if name == "INDEX":
        rows = matrix(args[0])
        row = integer(ctx, args[1], 1, len(rows)) - 1
        col = integer(ctx, args[2], 1, len(rows[0])) - 1 if len(args) == 3 else 0
        return rows[row][col]
    if name == "VLOOKUP":
        rows = matrix(args[1])
        col = integer(ctx, args[2], 1, len(rows[0])) - 1
        approx = truth(ctx, args[3]) if len(args) > 3 else True
        mode = -1 if approx else 2 if args[0][0] == "text" and any(c in args[0][1] for c in "*?~") else 0
        index = lookup_index(ctx, args[0], [r[0] for r in rows], mode, ordered=approx)
        if index is None:
            fail(ctx, "一致する検索値がありません。", "#N/A")
        return rows[index][col]
    values = vector(ctx, args[1])
    if name == "MATCH":
        mode = integer(ctx, args[2], -1, 1) if len(args) > 2 else 1
        actual = 2 if mode == 0 and args[0][0] == "text" else -mode if mode else 0
        index = lookup_index(ctx, args[0], values, actual, ordered=mode != 0)
        if index is None:
            fail(ctx, "一致する検索値がありません。", "#N/A")
        return "number", index + 1
    returns = vector(ctx, args[2])
    if len(returns) != len(values):
        fail(ctx, "検索範囲と戻り範囲の長さが一致しません。")
    mode = integer(ctx, args[4], -1, 2) if len(args) > 4 else 0
    direction = integer(ctx, args[5], -1, 1) if len(args) > 5 else 1
    if direction == 0:
        fail(ctx, "検索方向は1または-1です。")
    index = lookup_index(ctx, args[0], values, mode, direction)
    if index is None:
        if len(args) > 3:
            return args[3]
        fail(ctx, "一致する検索値がありません。", "#N/A")
    return returns[index]


def text_format(ctx, item, spec):
    kind, value = item
    fmt = ctx.string(spec)
    if kind == "number":
        match = re.fullmatch(r"(¥?)(#,##)?0(?:\.(0{1,6}))?(%)?", fmt)
        if not match:
            fail(ctx, "TEXTの数値書式は許可された0、#,##0、0.0%、円等を指定してください。")
        currency, group, decimals, percent = match.groups()
        places = len(decimals or "")
        number = ctx.numeric(item) * (100 if percent else 1)
        magnitude = abs(number).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
        return "text", ("-" if number < 0 else "") + currency + format(
            magnitude, f"{',' if group else ''}.{places}f"
        ) + (percent or "")
    if kind in ("date", "datetime", "time"):
        if fmt == "yyyy-mm-dd" and kind != "time":
            parsed = date.fromisoformat(value) if kind == "date" else datetime.fromisoformat(value).date()
            return "text", parsed.isoformat()
        if fmt == "hh:mm" and kind != "date":
            return "text", value.split("T")[-1][:5]
    fail(ctx, "TEXTの値と書式が一致しません。")


def text_functions(ctx, name, args):
    if name == "CONCAT":
        value = "".join(ctx.string(item) for item in flatten(args))
        if len(value) > 8000:
            ctx.limit("連結結果が8,000文字を超えました。")
        return "text", value
    if name == "TEXT":
        return text_format(ctx, args[0], args[1])
    text = ctx.string(args[0])
    if name == "LEN":
        return "number", len(text)
    if name == "TRIM":
        return "text", " ".join(text.split())
    if name == "MID":
        start = integer(ctx, args[1], 1, 8001) - 1
        count = integer(ctx, args[2], 0, 8000)
        return "text", text[start : start + count]
    count = integer(ctx, args[1], 0, 8000) if len(args) > 1 else 1
    return "text", text[:count] if name == "LEFT" else text[-count:] if count else ""


def date_functions(ctx, name, args):
    if name in ("TODAY", "NOW"):
        recorded = ctx.sheet.get("calculation_at")
        if not recorded or ctx.sheet.get("calculation_zone") != "Asia/Tokyo":
            fail(ctx, "版に計算時点と時刻帯が記録されていません。")
        try:
            value = datetime.fromisoformat(recorded.replace("Z", "+00:00")).astimezone(
                timezone(timedelta(hours=9))
            )
        except ValueError:
            fail(ctx, "計算時点の形式を確認してください。")
        return (
            ("date", value.date().isoformat())
            if name == "TODAY"
            else ("datetime", value.replace(tzinfo=None).isoformat(timespec="seconds"))
        )
    if name == "DATE":
        try:
            value = date(
                integer(ctx, args[0], 1, 9999), integer(ctx, args[1], 1, 12), integer(ctx, args[2], 1, 31)
            )
        except ValueError:
            fail(ctx, "実在する年月日を指定してください。")
        return "date", value.isoformat()
    kind, value = args[0]
    if kind not in ("date", "datetime"):
        fail(ctx, "日付または日時を指定してください。")
    parsed = date.fromisoformat(value[:10])
    return "number", {"YEAR": parsed.year, "MONTH": parsed.month, "DAY": parsed.day}[name]


def evaluate_function(ctx, name, nodes, depth):
    spec = FUNCTIONS[name]
    if not spec[-2] <= len(nodes) <= spec[-1]:
        fail(ctx, f"{name} の引数数を確認してください。")

    def evaluate(node):
        return ctx.evaluate(node, depth + 1)

    if name == "IF":
        return (
            evaluate(nodes[1])
            if truth(ctx, evaluate(nodes[0]))
            else evaluate(nodes[2])
            if len(nodes) == 3
            else ("boolean", False)
        )
    if name == "IFS":
        if len(nodes) % 2:
            fail(ctx, "条件と値を対にしてください。")
        for condition, value in zip(nodes[::2], nodes[1::2], strict=True):
            if truth(ctx, evaluate(condition)):
                return evaluate(value)
        fail(ctx, "成立する条件がありません。", "#N/A")
    if name == "IFERROR":
        try:
            return evaluate(nodes[0])
        except ctx.problem_type as error:
            if error.code == "#CYCLE!":
                raise
            return evaluate(nodes[1])
        except DecimalException:
            return evaluate(nodes[1])
    # XLOOKUPの不一致値は一致した時には評価しない。
    if name == "XLOOKUP" and len(nodes) > 3:
        args = [evaluate(node) if i != 3 else NOT_FOUND for i, node in enumerate(nodes)]
        result = lookup(ctx, name, args)
        if result is NOT_FOUND:
            return evaluate(nodes[3])
        return result
    args = [evaluate(node) for node in nodes]
    if name in ("SUM", "AVERAGE", "MIN", "MAX", "COUNT", "COUNTA", "COUNTBLANK"):
        return aggregates(ctx, name, flatten(args))
    if name == "SUBTOTAL":
        code = integer(ctx, args[0], 1, 111)
        operation = {
            1: "AVERAGE",
            2: "COUNT",
            3: "COUNTA",
            4: "MAX",
            5: "MIN",
            6: "PRODUCT",
            7: "STDEV.S",
            8: "STDEV.P",
            9: "SUM",
            10: "VAR.S",
            11: "VAR.P",
        }.get(code % 100)
        if not operation or 11 < code < 101:
            fail(ctx, "SUBTOTALの集計番号を確認してください。")
        return aggregates(ctx, operation, flatten(args[1:], "subtotal_visible" if code >= 101 else "subtotal_all"))
    if name in ("ROUND", "ROUNDUP", "ROUNDDOWN", "ABS"):
        value = ctx.numeric(args[0])
        if name == "ABS":
            return "number", abs(value)
        digits = integer(ctx, args[1], -15, 15)
        return "number", value.quantize(
            Decimal(1).scaleb(-digits),
            rounding={"ROUND": ROUND_HALF_UP, "ROUNDUP": ROUND_UP, "ROUNDDOWN": ROUND_DOWN}[name],
        )
    if name in ("AND", "OR", "NOT"):
        values = [truth(ctx, item) for item in flatten(args)]
        return "boolean", all(values) if name == "AND" else any(values) if name == "OR" else not values[0]
    if name in ("SUMIF", "SUMIFS", "COUNTIF", "COUNTIFS", "AVERAGEIF", "AVERAGEIFS"):
        return conditional(ctx, name, args)
    if name in ("XLOOKUP", "VLOOKUP", "INDEX", "MATCH"):
        return lookup(ctx, name, args)
    if name in ("LEFT", "RIGHT", "MID", "LEN", "TRIM", "CONCAT", "TEXT"):
        return text_functions(ctx, name, args)
    return date_functions(ctx, name, args)
