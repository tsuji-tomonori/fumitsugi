"""Excelブック内で評価する関数とシリアル日付。既存の文継式の仕様とは分ける。"""

import calendar
import re
from datetime import date, timedelta
from decimal import ROUND_DOWN, ROUND_HALF_UP, ROUND_UP, Decimal
from math import floor
from statistics import median, stdev

from packages.model.src import spreadsheet_functions as shared
from packages.model.src.spreadsheet_formula import FormulaLimit, fault

EXTRA = {
    "SUMPRODUCT": (1, 255),
    "MAXIFS": (3, 255),
    "MINIFS": (3, 255),
    "XMATCH": (2, 4),
    "IFNA": (2, 2),
    "TEXTJOIN": (3, 254),
    "TEXTSPLIT": (2, 6),
    "TEXTBEFORE": (2, 6),
    "TEXTAFTER": (2, 6),
    "SUBSTITUTE": (3, 4),
    "FIND": (2, 3),
    "EOMONTH": (2, 2),
    "WORKDAY": (2, 3),
    "NETWORKDAYS": (2, 3),
    "MEDIAN": (1, 255),
    "STDEV.S": (1, 255),
    "PMT": (3, 5),
    "NPV": (2, 255),
    "IRR": (1, 2),
    "FILTER": (2, 3),
    "SORT": (1, 4),
    "SORTBY": (2, 255),
    "UNIQUE": (1, 3),
    "SEQUENCE": (1, 4),
    "TRANSPOSE": (1, 1),
    "LET": (3, 253),
    "LAMBDA": (1, 254),
    "SINGLE": (1, 1),
    "ANCHORARRAY": (1, 1),
}
MAX_ARRAY = 20000
MAX_TEXT = 32767


def specifications():
    return {key: tuple(spec[-2:]) for key, spec in shared.FUNCTIONS.items()} | EXTRA


def number(value):
    n = Decimal(str(value))
    if not n.is_finite() or abs(n.adjusted()) > 308:
        fault("#NUM!", "数値の範囲外です。")
    return "number", n


def string(value):
    if len(value) > MAX_TEXT:
        fault("#VALUE!", "文字数の上限です。")
    return "text", value


def array(rows, *, visible=None, subtotal=None):
    if not rows or not rows[0]:
        fault("#CALC!", "空配列です。")
    if len(rows) * len(rows[0]) > 250000 or any(len(row) != len(rows[0]) for row in rows):
        raise FormulaLimit("配列の形と上限を確認してください。")
    flat = [v for row in rows for v in row]
    return "range", {
        "matrix": rows,
        "anchors": [range(i * len(row), (i + 1) * len(row)) for i, row in enumerate(rows)],
        "unique": flat,
        "subtotal_visible": flat if visible is None else visible,
        "subtotal_all": flat if subtotal is None else subtotal,
    }


def cartesian(rows, columns):
    if not rows or not columns or rows * columns > MAX_ARRAY:
        raise FormulaLimit("配列の展開先が上限を超えます。")


def to_serial(day, since1904):
    if since1904:
        return (day - date(1904, 1, 1)).days
    return (day - date(1899, 12, 31)).days + (day >= date(1900, 3, 1))


def from_serial(value, since1904):
    if not since1904 and 0 <= value < 1:
        return "1900-01-00"
    if int(value) == 60 and not since1904:
        return "1900-02-29"
    base = date(1904, 1, 1) if since1904 else date(1899, 12, 31)
    return (base + timedelta(days=int(value) - (not since1904 and int(value) > 60))).isoformat()


def date_number(value, since1904):
    if value < 0 or value >= (2957004 if since1904 else 2958466):
        fault("#NUM!", "ブックの日付方式の範囲外です。")
    return int(value)


def business_days(ctx, name, args, serial):
    since = ctx.since1904
    holidays = {date_number(ctx.numeric(x), since) for x in shared.flatten(args[2:]) if x[0] != "blank"}

    def weekday(s):
        return (s + (4 if since else -2)) % 7 < 5

    def count(lo, hi):
        span = hi - lo + 1
        weeks, left = divmod(span, 7)
        ctx.spend(1 + len(holidays))
        days = weeks * 5 + sum(weekday(i) for i in range(lo, lo + left))
        return days - sum(lo <= i <= hi and weekday(i) for i in holidays)

    if name == "NETWORKDAYS":
        end = date_number(ctx.numeric(args[1]), since)
        return number(count(serial, end) if serial <= end else -count(end, serial))
    shift = floor(ctx.numeric(args[1]))
    if not shift:
        return number(serial)
    step = 1 if shift > 0 else -1
    remaining = date_number(abs(shift), since)
    lo = remaining
    hi = 2 * (remaining + len(holidays) + 2)
    while lo < hi:
        mid = (lo + hi) // 2
        worked = count(serial + 1, serial + mid) if step > 0 else count(serial - mid, serial - 1)
        if worked < remaining:
            lo = mid + 1
        else:
            hi = mid
    return number(date_number(serial + lo * step, since))


def calendar_function(ctx, name, args):
    since = ctx.since1904
    if name == "DATE":
        year, month, day = map(ctx.numeric, args)
        if year < 0 or year >= 10000:
            fault("#NUM!", "年の範囲外です。")
        year = int(year) + (1900 if year < 1900 else 0)
        shift, m = divmod(int(month) - 1, 12)
        year += shift
        if not (1904 if since else 1900) <= year <= 9999:
            fault("#NUM!", "月の範囲外です。")
        result = to_serial(date(year, m + 1, 1), since) + int(day) - 1
        return number(date_number(result, since))
    serial = date_number(ctx.numeric(args[0]), since)
    if name in ("WORKDAY", "NETWORKDAYS"):
        return business_days(ctx, name, args, serial)
    year, month, day = map(int, from_serial(serial, since).split("-"))
    if name == "EOMONTH":
        shift, m = divmod(month - 1 + int(ctx.numeric(args[1])), 12)
        y = year + shift
        if not 1900 <= y <= 9999:
            fault("#NUM!", "月末が範囲外です。")
        month_end = date(y, m + 1, calendar.monthrange(y, m + 1)[1])
        return number(to_serial(month_end, False) - (1462 if since else 0))
    return number({"YEAR": year, "MONTH": month, "DAY": day}[name])


def rounded(value, places, method):
    quant = int(places)
    if quant >= -value.as_tuple().exponent:
        return value
    if quant < -308:
        if value and method == "ROUNDUP":
            fault("#NUM!", "丸め結果が数値の範囲を超えます。")
        return Decimal(0)
    mode = {"ROUND": ROUND_HALF_UP, "ROUNDUP": ROUND_UP, "ROUNDDOWN": ROUND_DOWN}[method]
    return value.quantize(Decimal(1).scaleb(-quant), rounding=mode)


def formatted(ctx, item, spec):
    fmt = ctx.string(spec).lower()
    padded = re.fullmatch(r"(0{1,30})(?:\.(0{1,30}))?(%)?", fmt)
    if padded:
        amount = ctx.numeric(item)
        suffix = padded[3] or ""
        places = len(padded[2] or "")
        value = rounded(amount * (100 if suffix else 1), places, "ROUND")
        text = format(abs(value), f".{places}f")
        sign = "-" if value < 0 else ""
        return string(sign + text.zfill(len(padded[1]) + places + int(places > 0)) + suffix)
    date_spec = re.fullmatch(r"yyyy([/年-]?)(mm?)([/月-]?)(dd?)(日?)", fmt)
    time_spec = re.fullmatch(r"(\[h\]|hh?):mm(:ss)?", fmt)
    if not date_spec and not time_spec:
        return shared.text_format(ctx, item, spec)
    serial = ctx.numeric(item)
    if serial < 0 and not ctx.since1904 or abs(serial) >= (2957004 if ctx.since1904 else 2958466):
        fault("#VALUE!", "指定された値を日付・時刻にできません。")
    sign = "-" if serial < 0 else ""
    value = abs(serial)
    if date_spec:
        year, month, day = map(int, from_serial(value, ctx.since1904).split("-"))
        return string(
            sign
            + f"{year:04}"
            + date_spec[1]
            + str(month).zfill(len(date_spec[2]))
            + date_spec[3]
            + str(day).zfill(len(date_spec[4]))
            + date_spec[5]
        )
    return string(sign + time_text(value, time_spec))


def time_text(value, time_spec):
    total = int((value * 86400).to_integral_value(rounding=ROUND_HALF_UP))
    hours = total // 3600
    hour = str(hours) if time_spec[1] == "[h]" else str(hours % 24).zfill(len(time_spec[1]))
    seconds = f":{total % 60:02}" if time_spec[2] else ""
    return hour + f":{total // 60 % 60:02}" + seconds


def offset(ctx, item, minimum):
    raw = ctx.numeric(item)
    if raw < minimum:
        fault("#VALUE!", "文字の位置・長さを確認してください。")
    return min(MAX_TEXT + 1, int(raw))


def substring(ctx, name, args):
    text = ctx.string(args[0])
    if name == "TRIM":
        return string(re.sub("[ 　]+", lambda m: m[0][0], text.strip(" 　")))
    if name == "MID":
        start = offset(ctx, args[1], 1) - 1
        return string(text[start : start + offset(ctx, args[2], 0)])
    count = offset(ctx, args[1], 0) if len(args) > 1 else 1
    return string(text[:count] if name == "LEFT" else text[-count:] if count else "")


def text_function(ctx, name, args):
    source, delimiter = map(ctx.string, args[:2])
    if name == "TEXTJOIN":
        ignore = shared.truth(ctx, args[1])
        pieces: list[str] = []
        length = 0
        for item in shared.flatten(args[2:]):
            s = ctx.string(item)
            if s or not ignore:
                length += len(s) + (len(source) if pieces else 0)
                if length > MAX_TEXT:
                    fault("#VALUE!", "連結後の文字数上限です。")
                pieces.append(s)
        return string(source.join(pieces))
    if name == "FIND":
        start = offset(ctx, args[2], 1) if len(args) > 2 else 1
        index = delimiter.find(source, start - 1)
        if index < 0:
            fault("#VALUE!", "対象文字がありません。")
        return number(index + 1)
    if name == "SUBSTITUTE":
        target = ctx.string(args[2])
        if not delimiter:
            return string(source)
        if len(args) == 4:
            index = offset(ctx, args[3], 1)
            parts = source.split(delimiter, index)
            return string(delimiter.join(parts[:-1]) + target + parts[-1] if len(parts) > index else source)
        if len(source) + source.count(delimiter) * (len(target) - len(delimiter)) > MAX_TEXT:
            fault("#VALUE!", "置換後の文字数上限です。")
        return string(source.replace(delimiter, target))
    if not delimiter:
        fault("#VALUE!", "区切りを指定してください。")
    if name == "TEXTSPLIT":
        row_separator = ctx.string(args[2]) if len(args) > 2 else ""
        ignore = len(args) > 3 and shared.truth(ctx, args[3])
        if len(args) > 4 and ctx.numeric(args[4]):
            raise FormulaLimit("大文字小文字を区別しない分割は未検証です。")
        rows = [
            [string(v) for v in line.split(delimiter) if v or not ignore]
            for line in (source.split(row_separator) if row_separator else [source])
        ]
        width = max(map(len, rows))
        cartesian(len(rows), width)
        fill = args[5] if len(args) > 5 else ("error", "#N/A")
        return array([r + [fill] * (width - len(r)) for r in rows])
    instance = shared.integer(ctx, args[2], -MAX_TEXT, MAX_TEXT) if len(args) > 2 else 1
    if not instance:
        fault("#VALUE!", "出現順に0は使えません。")
    folded = len(args) > 3 and ctx.numeric(args[3]) == 1
    match_end = len(args) > 4 and shared.truth(ctx, args[4])
    hay, needle = (source.lower(), delimiter.lower()) if folded else (source, delimiter)
    pieces = hay.split(needle)
    n = instance if instance > 0 else len(pieces) + instance
    if n <= 0 or n >= len(pieces):
        if match_end and n in (0, len(pieces)):
            return string(source if (n > 0) == (name == "TEXTBEFORE") else "")
        if len(args) > 5:
            return args[5]
        fault("#N/A", "区切りが見つかりません。")
    at = len(needle.join(pieces[:n]))
    return string(source[:at] if name == "TEXTBEFORE" else source[at + len(delimiter) :])


def finance(ctx, name, args):
    if name == "PMT":
        rate, nper, pv = map(ctx.numeric, args[:3])
        fv = ctx.numeric(args[3]) if len(args) > 3 else Decimal(0)
        due = int(len(args) > 4 and ctx.numeric(args[4]) != 0)
        if nper == 0:
            fault("#NUM!", "期間が0です。")
        if rate == 0:
            return number(-(pv + fv) / nper)
        factor = (1 + rate) ** nper
        return number(-(pv * factor + fv) * rate / ((1 + rate * due) * (factor - 1)))
    cash = [ctx.numeric(x) for x in shared.flatten(args[1:] if name == "NPV" else args[:1]) if x[0] == "number"]
    if name == "NPV":
        rate = ctx.numeric(args[0])
        if rate == -1:
            fault("#DIV/0!", "割引率を確認してください。")
        return number(sum(c / (1 + rate) ** i for i, c in enumerate(cash, 1)))
    if not cash or min(cash) >= 0 or max(cash) <= 0:
        fault("#NUM!", "正負の収支が必要です。")
    rate = ctx.numeric(args[1]) if len(args) > 1 else Decimal("0.1")
    for _ in range(20):
        ctx.spend(len(cash))
        if rate <= -1:
            break
        values = [c / (1 + rate) ** i for i, c in enumerate(cash)]
        derivative = -sum(i * v for i, v in enumerate(values)) / (1 + rate)
        if not derivative:
            break
        delta = sum(values) / derivative
        rate -= delta
        if abs(delta) < Decimal("1e-10"):
            return number(rate)
    fault("#NUM!", "内部収益率が収束しません。")


def transpose(rows):
    return [list(row) for row in zip(*rows, strict=True)]


def sort_key(item):
    kind, value = item
    return (
        {"number": 0, "text": 1, "boolean": 2, "error": 3, "blank": 4}.get(kind, 5),
        value.casefold() if kind == "text" else value,
    )


def dynamic(ctx, name, args):
    def integer(i, default):
        return shared.integer(ctx, args[i], -MAX_ARRAY, MAX_ARRAY) if i < len(args) else default

    if name == "SEQUENCE":
        rows, cols = integer(0, 1), integer(1, 1)
        if min(rows, cols) < 1:
            fault("#VALUE!", "行列数は正の整数です。")
        cartesian(rows, cols)
        first = ctx.numeric(args[2]) if len(args) > 2 else Decimal(1)
        step = ctx.numeric(args[3]) if len(args) > 3 else Decimal(1)
        ctx.spend(rows * cols)
        return array([[number(first + (r * cols + c) * step) for c in range(cols)] for r in range(rows)])
    rows = shared.matrix(args[0])
    cartesian(len(rows), len(rows[0]))
    if name == "TRANSPOSE":
        return array(transpose(rows))
    if name == "FILTER":
        tests = shared.matrix(args[1])
        by_col = len(tests) == 1 and len(tests[0]) > 1
        source = transpose(rows) if by_col else rows
        conditions = shared.vector(ctx, args[1]) or []
        if len(source) != len(conditions):
            fault("#VALUE!", "抽出条件とデータの長さが違います。")
        result = [row for row, flag in zip(source, conditions, strict=True) if shared.truth(ctx, flag)]
        if not result and len(args) > 2:
            return args[2]
        return array(transpose(result) if by_col else result)
    if name == "SORTBY":
        order = list(range(len(rows)))
        for i in reversed(range(1, len(args), 2)):
            keys = shared.vector(ctx, args[i]) or []
            direction = integer(i + 1, 1)
            if len(keys) != len(rows) or abs(direction) != 1:
                fault("#VALUE!", "並べ替えの方向か範囲が不正です。")
            sort_values = [sort_key(k) for k in keys]
            order.sort(key=sort_values.__getitem__, reverse=direction < 0)
        return array([rows[i] for i in order])
    by_col = bool(integer(3 if name == "SORT" else 1, 0))
    data = transpose(rows) if by_col else rows
    if name == "SORT":
        index, direction = integer(1, 1) - 1, integer(2, 1)
        if not 0 <= index < len(data[0]) or abs(direction) != 1:
            fault("#VALUE!", "並べ替えの方向か列を確認してください。")
        result = sorted(data, key=lambda row: sort_key(row[index]), reverse=direction < 0)
    else:
        once = bool(integer(2, 0))
        groups: dict[tuple, list | None] = {}
        for row in data:
            key = tuple(map(sort_key, row))
            if key in groups:
                if once:
                    groups[key] = None
            else:
                groups[key] = row
        result = [v for v in groups.values() if v is not None]
    return array(transpose(result) if by_col else result)


def extra(ctx, name, args):
    if name in {"ROUND", "ROUNDUP", "ROUNDDOWN"}:
        return number(rounded(ctx.numeric(args[0]), ctx.numeric(args[1]), name))
    if name == "TEXT":
        return formatted(ctx, args[0], args[1])
    if name in {"LEFT", "RIGHT", "MID", "TRIM"}:
        return substring(ctx, name, args)
    if name in {"SEQUENCE", "TRANSPOSE", "FILTER", "SORT", "SORTBY", "UNIQUE"}:
        return dynamic(ctx, name, args)
    if name in {"DATE", "YEAR", "MONTH", "DAY", "EOMONTH", "WORKDAY", "NETWORKDAYS"}:
        return calendar_function(ctx, name, args)
    if name in {"PMT", "NPV", "IRR"}:
        return finance(ctx, name, args)
    if name.startswith("TEXT") or name in {"SUBSTITUTE", "FIND"}:
        return text_function(ctx, name, args)
    if name in {"MEDIAN", "STDEV.S"}:
        values = [ctx.numeric(v) for v in shared.flatten(args) if v[0] == "number"]
        if not values or (name == "STDEV.S" and len(values) < 2):
            fault("#DIV/0!" if name == "STDEV.S" else "#NUM!", "数値が不足しています。")
        return number((median if name == "MEDIAN" else stdev)(values))
    if name == "SUMPRODUCT":
        columns = [shared.flatten([arg]) for arg in args]
        if len({(len(shared.matrix(x)), len(shared.matrix(x)[0])) for x in args}) != 1:
            fault("#VALUE!", "積和の範囲が異なります。")
        total = Decimal(0)
        for row in zip(*columns, strict=True):
            product = Decimal(1)
            for v in row:
                product *= ctx.numeric(v) if v[0] == "number" else 0
            total += product
        return number(total)
    raise FormulaLimit("未検証の関数です。")


EXCEL_2019_ERRORS = frozenset(
    "FILTER SORT SORTBY UNIQUE SEQUENCE LET LAMBDA XLOOKUP XMATCH TEXTAFTER TEXTBEFORE TEXTSPLIT".split()
)
VERSION_NOTICE = (
    "Excel 2019 の実測で #NAME? になりました。式は保持します。値だけを共有するときは配布用を選んでください。"
)


def formula_note(name, supported):
    if not supported:
        return "文継での計算は未検証です。値に置き換えず Excel で確認してください。"
    if name in {"TODAY", "NOW"}:
        return "揮発性関数です。文継では再計算と承認を止めます。検査 #462 AC-03"
    if name in {"LET", "LAMBDA"}:
        number = 3
    elif name in {"FILTER", "SORT", "SORTBY", "UNIQUE", "SEQUENCE", "TRANSPOSE", "ANCHORARRAY", "SINGLE"}:
        number = 2
    else:
        number = 1
    detail = VERSION_NOTICE if name in EXCEL_2019_ERRORS else "引数の組合せによっては未検証です。"
    return f"{detail} 検査 #463 AC-{number:02d}"


FUNCTION_INDEX = "https://support.microsoft.com/en-us/excel/excel-functions-by-category"
CATEGORIES = {
    "互換性": (
        "BETADIST BETAINV BINOMDIST CHIDIST CHIINV CHITEST CONCATENATE CONFIDENCE COVAR CRITBINOM "
        "EXPONDIST FDIST FINV FLOOR FORECAST FTEST GAMMADIST GAMMAINV HYPGEOMDIST LOGINV LOGNORMDIST "
        "MODE NEGBINOMDIST NORMDIST NORMINV NORMSDIST NORMSINV PERCENTILE PERCENTRANK POISSON QUARTILE "
        "RANK STDEV STDEVP TDIST TINV TTEST VAR VARP WEIBULL ZTEST"
    ),
    "キューブ": ("CUBEKPIMEMBER CUBEMEMBER CUBEMEMBERPROPERTY CUBERANKEDMEMBER CUBESET CUBESETCOUNT CUBEVALUE"),
    "データベース": ("DAVERAGE DCOUNT DCOUNTA DGET DMAX DMIN DPRODUCT DSTDEV DSTDEVP DSUM DVAR DVARP"),
    "日付と時刻": (
        "DATE DATEDIF DATEVALUE DAY DAYS DAYS360 EDATE EOMONTH HOUR ISOWEEKNUM MINUTE MONTH NETWORKDAYS "
        "NETWORKDAYS.INTL NOW SECOND TIME TIMEVALUE TODAY WEEKDAY WEEKNUM WORKDAY WORKDAY.INTL YEAR "
        "YEARFRAC"
    ),
    "ドット": (
        ".GetFieldNames .GetFields .GetFieldValues .HasField .RemoveFields .SetEntityText .SetFields "
        ".SetIcon .SetNumberFormat"
    ),
    "エンジニアリング": (
        "BESSELI BESSELJ BESSELK BESSELY BIN2DEC BIN2HEX BIN2OCT BITAND BITLSHIFT BITOR BITRSHIFT BITXOR "
        "COMPLEX CONVERT DEC2BIN DEC2HEX DEC2OCT DELTA ERF ERF.PRECISE ERFC ERFC.PRECISE GESTEP HEX2BIN "
        "HEX2DEC HEX2OCT IMABS IMAGINARY IMARGUMENT IMCONJUGATE IMCOS IMCOSH IMCOT IMCSC IMCSCH IMDIV "
        "IMEXP IMLN IMLOG10 IMLOG2 IMPOWER IMPRODUCT IMREAL IMSEC IMSECH IMSIN IMSINH IMSQRT IMSUB IMSUM "
        "IMTAN OCT2BIN OCT2DEC OCT2HEX"
    ),
    "財務": (
        "ACCRINT ACCRINTM AMORDEGRC AMORLINC COUPDAYBS COUPDAYS COUPDAYSNC COUPNCD COUPNUM COUPPCD "
        "CUMIPMT CUMPRINC DB DDB DISC DOLLARDE DOLLARFR DURATION EFFECT FV FVSCHEDULE INTRATE IPMT IRR "
        "ISPMT MDURATION MIRR NOMINAL NPER NPV ODDFPRICE ODDFYIELD ODDLPRICE ODDLYIELD PDURATION PMT "
        "PPMT PRICE PRICEDISC PRICEMAT PV RATE RECEIVED RRI SLN SYD TBILLEQ TBILLPRICE TBILLYIELD VDB "
        "XIRR XNPV YIELD YIELDDISC YIELDMAT"
    ),
    "情報": (
        "CELL ERROR.TYPE INFO ISBLANK ISERR ISERROR ISEVEN ISFORMULA ISLOGICAL ISNA ISNONTEXT ISNUMBER "
        "ISODD ISOMITTED ISREF ISTEXT N NA SHEET SHEETS STOCKHISTORY TYPE"
    ),
    "論理": (
        "AND BYCOL BYROW FALSE IF IFERROR IFNA IFS LAMBDA LET MAKEARRAY MAP NOT OR REDUCE SCAN SWITCH TRUE XOR"
    ),
    "検索と参照": (
        "ADDRESS AREAS CHOOSE CHOOSECOLS CHOOSEROWS COLUMN COLUMNS DROP ENTITY EXPAND FIELDVALUE FILTER "
        "FORMULATEXT GETPIVOTDATA GROUPBY HLOOKUP HSTACK HYPERLINK IMAGE INDEX INDIRECT LOOKUP MATCH "
        "OFFSET PIVOTBY ROW ROWS RTD SORT SORTBY TAKE TOCOL TOROW TRANSPOSE TRIMRANGE UNIQUE VLOOKUP "
        "VSTACK WRAPCOLS WRAPROWS XLOOKUP XMATCH"
    ),
    "数学と三角": (
        "ABS ACOS ACOSH ACOT ACOTH AGGREGATE ARABIC ASIN ASINH ATAN ATAN2 ATANH BASE CEILING "
        "CEILING.MATH CEILING.PRECISE COMBIN COMBINA COS COSH COT COTH CSC CSCH DECIMAL DEGREES EVEN EXP "
        "FACT FACTDOUBLE FLOOR FLOOR.MATH FLOOR.PRECISE GCD INT ISO.CEILING LCM LET LN LOG LOG10 MDETERM "
        "MINVERSE MMULT MOD MROUND MULTINOMIAL MUNIT ODD PERCENTOF PI POWER PRODUCT QUOTIENT RADIANS "
        "RAND RANDARRAY RANDBETWEEN ROMAN ROUND ROUNDDOWN ROUNDUP SEC SECH SERIESSUM SEQUENCE SIGN SIN "
        "SINH SQRT SQRTPI SUBTOTAL SUM SUMIF SUMIFS SUMPRODUCT SUMSQ SUMX2MY2 SUMX2PY2 SUMXMY2 TAN TANH "
        "TRUNC"
    ),
    "統計": (
        "AVEDEV AVERAGE AVERAGEA AVERAGEIF AVERAGEIFS BETA.DIST BETA.INV BINOM.DIST BINOM.DIST.RANGE "
        "BINOM.INV CHISQ.DIST CHISQ.DIST.RT CHISQ.INV CHISQ.INV.RT CHISQ.TEST CONFIDENCE.NORM "
        "CONFIDENCE.T CORREL COUNT COUNTA COUNTBLANK COUNTIF COUNTIFS COVARIANCE.P COVARIANCE.S DEVSQ "
        "EXPON.DIST F.DIST F.DIST.RT F.INV F.INV.RT F.TEST FISHER FISHERINV FORECAST FORECAST.ETS "
        "FORECAST.ETS.CONFINT FORECAST.ETS.SEASONALITY FORECAST.ETS.STAT FORECAST.LINEAR FREQUENCY GAMMA "
        "GAMMA.DIST GAMMA.INV GAMMALN GAMMALN.PRECISE GAUSS GEOMEAN GROWTH HARMEAN HYPGEOM.DIST "
        "INTERCEPT KURT LARGE LINEST LOGEST LOGNORM.DIST LOGNORM.INV MAX MAXA MAXIFS MEDIAN MIN MINA "
        "MINIFS MODE.MULT MODE.SNGL NEGBINOM.DIST NORM.DIST NORM.INV NORM.S.DIST NORM.S.INV PEARSON "
        "PERCENTILE.EXC PERCENTILE.INC PERCENTRANK.EXC PERCENTRANK.INC PERMUT PERMUTATIONA PHI "
        "POISSON.DIST PROB QUARTILE.EXC QUARTILE.INC RANK.AVG RANK.EQ RSQ SKEW SKEW.P SLOPE SMALL "
        "STANDARDIZE STDEV.P STDEV.S STDEVA STDEVPA STEYX T.DIST T.DIST.2T T.DIST.RT T.INV T.INV.2T "
        "T.TEST TREND TRIMMEAN VAR.P VAR.S VARA VARPA WEIBULL.DIST Z.TEST"
    ),
    "文字列": (
        "ASC ARRAYTOTEXT BAHTTEXT CHAR CLEAN CODE CONCAT CONCATENATE DBCS DETECTLANGUAGE DOLLAR EXACT "
        "FIND FINDB FIXED FORMATNUMBER LEFT LEFTB LEN LENB LOWER MID MIDB NUMBERVALUE PHONETIC PROPER "
        "REGEXEXTRACT REGEXREPLACE REGEXTEST REPLACE REPLACEB REPT RIGHT RIGHTB SEARCH SEARCHB "
        "SUBSTITUTE T TEXT TEXTAFTER TEXTBEFORE TEXTJOIN TEXTSPLIT TRANSLATE TRIM UNICHAR UNICODE UPPER "
        "VALUE VALUETOTEXT"
    ),
    "アドイン": ("CALL EUROCONVERT REGISTER.ID"),
    "Web": ("ENCODEURL FILTERXML WEBSERVICE"),
}
