"""本文と表の編集画面が共有する、表示中の版と未確定入力の参照境界。"""

import json

from js import document
from native_tables import collect
from puepy import t
from spreadsheet_import import normalized_book_bytes
from spreadsheet_limits import WORKBOOK_BYTES


def element(key):
    return document.getElementById(key)


def form_book():
    box = element("native-book")
    return json.loads(str(box.value)) if box else None


def pending():
    return document.querySelector("[data-native-editing]") is not None


def submission_data(source, doc):
    if pending():
        raise ValueError("編集中のセルを確定または取り消してください。")
    result = collect(source, form_book(), doc) if element("native-book") else None
    if result and normalized_book_bytes(result[1]) > WORKBOOK_BYTES:
        raise ValueError(
            f"表計算データは{WORKBOOK_BYTES // 1000} KB以内にしてください。未保存の入力は保持しています。"
        )
    return result


def lookup(identifier):
    return next((table for table in (form_book() or {}).get("tables", []) if table["id"] == identifier), None)


def required_label(key, label):
    """追加機能の操作時だけ必須になる欄を、通常の本文保存とは独立に示す。"""
    with t.label(for_=key):
        t.span("* ", classes="required", title="必須", aria_hidden="true")
        t.span(label)


def input_error(node, message):
    node.setAttribute("aria-invalid", "true")
    node.focus()
    raise ValueError(message)


def action_text(node, label, maximum, *, trim=False):
    """入力を切らずに検査し、誤りのある欄へ戻す。本文全体の保存条件には含めない。"""
    raw = str(node.value)
    value = raw.strip() if trim else raw
    if not value.strip():
        input_error(node, f"{label}を入力してください。")
    if len(value) > maximum:
        input_error(node, f"{label}は{maximum}文字以内で入力してください。")
    node.removeAttribute("aria-invalid")
    return value


def checked_input(node, validate):
    """正本の検査を再利用し、判断できる項目の誤りだけをその欄に結び付ける。"""
    try:
        result = validate()
    except ValueError as error:
        input_error(node, str(error))
    node.removeAttribute("aria-invalid")
    return result
