"""保存したセルの型と値から公開表示を生成する共通正本。"""

import re
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal, localcontext

# 文字列の表示意図。数値書式FORMATには含めず、旧readerも値の原文を返す。
MARKDOWN_EMPHASIS = "fumitsugi:markdown-emphasis:v1"

FORMAT = re.compile(
    r"(?:standard|text|integer|decimal:[0-6]|group:[0-6]|percent:[0-6]|currency:(?:JPY|USD|EUR|GBP):[0-6]|date|time|datetime)"
)


def raw_text(cell):
    value = (cell.get("result") or cell.get("input") or {}).get("value")
    return "" if value is None else str(value)


def display(cell):
    data = cell.get("result") or cell.get("input") or {"kind": "blank", "value": None}
    value = data["value"]
    style = cell.get("style") or {}
    code = style.get("number_format") or "standard"
    if value is None:
        return ""
    if data["kind"] == "number":
        if value == 0:
            mode = style.get("zero")
            if mode in ("blank", "dash"):
                return "" if mode == "blank" else "—"
        if not FORMAT.fullmatch(code) or code in ("standard", "text", "date", "time", "datetime"):
            return raw_text(cell)
        parts = code.split(":")
        decimals = int(parts[-1]) if len(parts) > 1 else 0
        with localcontext() as ctx:
            ctx.prec = 40
            numeric = Decimal(str(value))
            magnitude = abs(numeric) * (100 if parts[0] == "percent" else 1)
            magnitude = magnitude.quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)
        grouping = "," if parts[0] in ("group", "currency") else ""
        result = format(magnitude, f"{grouping}.{decimals}f")
        if parts[0] == "percent":
            result += "%"
        elif parts[0] == "currency":
            result = {"JPY": "¥", "USD": "$", "EUR": "€", "GBP": "£"}[parts[1]] + result
        if numeric < 0:
            return f"({result})" if style.get("negative") == "parentheses" else "-" + result
        return result
    if data["kind"] in ("date", "time", "datetime") and code in ("date", "time", "datetime"):
        if data["kind"] == "datetime":
            parsed = datetime.fromisoformat(value)
            return {
                "date": parsed.date().isoformat(),
                "time": parsed.time().isoformat(),
                "datetime": parsed.isoformat(sep=" "),
            }[code]
    # 文字列・先頭ゼロ・長い識別番号、旧未知書式、日付と時刻の型は加工しない。
    return raw_text(cell)
