"""本文と表の編集画面が共有する、表示中の版と未確定入力の参照境界。"""

import json

from js import document
from native_tables import collect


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
    return collect(source, form_book(), doc) if element("native-book") else None


def lookup(identifier):
    return next((table for table in (form_book() or {}).get("tables", []) if table["id"] == identifier), None)
