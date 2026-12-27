"""セル値を変えずに表示と書式を独立して扱う。任意のCSS・計算式は実行しない。"""

import copy
import re
from datetime import date, datetime, time

if __package__:
    from packages.model.src.spreadsheet_display import FORMAT, MARKDOWN_EMPHASIS, display, raw_text

    from .editor import markdown_emphasis_runs
else:
    from editor import markdown_emphasis_runs
    from spreadsheet_display import FORMAT, MARKDOWN_EMPHASIS, display, raw_text

__all__ = [
    "FORMAT",
    "MARKDOWN_EMPHASIS",
    "marked_text_runs",
    "markdown_cell_intent",
    "append_marked_runs",
    "display",
    "raw_text",
    "validate_style",
    "edit_kind",
    "typed_special",
    "InputValueError",
    "css_style",
    "reader_number_no_wrap",
]

FIELDS = {
    "font": ("sans", "serif", "mono"),
    "font_size": range(8, 41),
    "bold": (True, False),
    "italic": (True, False),
    "underline": (True, False),
    "strikethrough": (True, False),
    "foreground": None,
    "background": None,
    "alignment": ("left", "center", "right"),
    "vertical": ("top", "middle", "bottom"),
    "indent": range(0, 11),
    "wrap": (True, False),
    "orientation": ("horizontal", "vertical", "rotated"),
    "number_format": None,
    "negative": ("minus", "parentheses"),
    "zero": ("zero", "blank", "dash"),
}
COLOR = re.compile(r"#[0-9a-fA-F]{6}")
FONTS = {"sans": "sans-serif", "serif": "serif", "mono": "monospace"}


class InputValueError(ValueError):
    """入力値そのものの属性が正本契約に反する。"""


def validate_style(patch):
    for field, value in patch.items():
        if field not in FIELDS:
            raise ValueError("書式項目を確認してください。")
        choices = FIELDS[field]
        if value is None:
            continue
        if (
            field in ("foreground", "background")
            and (not isinstance(value, str) or not COLOR.fullmatch(value))
            or field == "number_format"
            and (not isinstance(value, str) or value != MARKDOWN_EMPHASIS and not FORMAT.fullmatch(value))
            or choices is not None
            and value not in choices
            or isinstance(choices, range)
            and type(value) is not int
            or field in ("bold", "italic", "underline", "strikethrough", "wrap")
            and type(value) is not bool
        ):
            raise ValueError("書式の値を確認してください。")
    return copy.deepcopy(patch)


def markdown_cell_intent(cell):
    """通常入力や数式結果に対し、文字列の見た目だけで強調意図を推測しない。"""
    return (cell.get("style") or {}).get("number_format") == MARKDOWN_EMPHASIS


def marked_text_runs(cell):
    if not markdown_cell_intent(cell) or cell.get("formula"):
        return []
    value = cell.get("input") or {}
    return markdown_emphasis_runs(value["value"]) if value.get("kind") == "text" else []


def append_marked_runs(parent, runs, append):
    """既知tagのみ。ユーザー文字列はtextContentによって表示する。"""
    for kind, text in runs:
        if kind == "strong_mark":
            append(append(parent, "mark", data_native_emphasis="mark"), "strong", text)
        elif kind == "mark":
            append(parent, "mark", text, data_native_emphasis="mark")
        else:
            append(parent, kind, text)


def reader_number_no_wrap(cell, derived=None):
    """既定の横書き数値だけを一行表示する。保存済みの書式は変更しない。"""
    style = cell.get("style") or {}
    if style.get("wrap") is not None or (style.get("orientation") or "horizontal") != "horizontal":
        return False
    value = derived if derived is not None else cell.get("result") or cell.get("input") or {}
    return value.get("kind") == "number" and value.get("value") is not None and not value.get("empty")


def edit_kind(cell):
    kind = (cell.get("input") or {}).get("kind")
    return kind if kind in ("number", "date", "time", "datetime", "boolean", "error") else "text"


def typed_special(text, kind):
    if not text:
        return {"kind": "blank", "value": None}
    if kind == "date":
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", text):
            raise ValueError("日付はYYYY-MM-DDで入力してください。")
        date.fromisoformat(text)
    elif kind == "time":
        if not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?", text):
            raise ValueError("時刻はHH:MM[:SS]で入力してください。")
        time.fromisoformat(text)
    elif kind == "datetime":
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?", text):
            raise ValueError("日時はYYYY-MM-DDTHH:MM[:SS]で入力してください。")
        datetime.fromisoformat(text)
    elif kind == "boolean":
        if text not in ("True", "False"):
            raise ValueError("真偽値はTrueまたはFalseで入力してください。")
        return {"kind": "boolean", "value": text == "True"}
    elif kind != "error":
        raise ValueError("入力型を確認してください。")
    return {"kind": kind, "value": text}


def css_style(style):
    style = style or {}
    values = []
    for field, prop in (
        ("alignment", "text-align"),
        ("vertical", "vertical-align"),
        ("foreground", "color"),
        ("background", "background-color"),
    ):
        value = style.get(field)
        if value is not None and (
            value in (FIELDS[field] or ()) or isinstance(value, str) and COLOR.fullmatch(value)
        ):
            values.append(f"{prop}:{value}")
    if font := FONTS.get(style.get("font")):
        values.append(f"font-family:{font}")
    if type(size := style.get("font_size")) is int and size in FIELDS["font_size"]:
        values.append(f"font-size:{size}px")
    if style.get("bold"):
        values.append("font-weight:bold")
    if style.get("italic"):
        values.append("font-style:italic")
    decoration = [
        label for key, label in (("underline", "underline"), ("strikethrough", "line-through")) if style.get(key)
    ]
    if decoration:
        values.append("text-decoration:" + " ".join(decoration))
    if type(indent := style.get("indent")) is int and indent in FIELDS["indent"]:
        values.append(f"text-indent:{indent}em")
    if style.get("wrap") is not None:
        values.append("white-space:pre-wrap" if style["wrap"] else "white-space:pre")
    if style.get("orientation") == "vertical":
        values.append("writing-mode:vertical-rl;text-orientation:upright")
    elif style.get("orientation") == "rotated":
        values.append("writing-mode:vertical-rl;text-orientation:sideways")
    return ";".join(values)
