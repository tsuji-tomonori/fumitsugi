"""表内のシート配置は安定IDで保存し、旧形式の読み取りを変えない。"""

import copy
import unicodedata

if __package__:
    from . import spreadsheet_limits as limits
else:
    import spreadsheet_limits as limits

MAX_SHEETS = limits.SHEETS
MAX_REMOVED = 100


def name_key(name):
    return unicodedata.normalize("NFC", name.strip()).casefold()


def visible(table):
    return [s for s in table["sheets"] if not s.get("hidden")]


def sheet(table, identifier):
    return next((s for s in table["sheets"] if s["id"] == identifier), None)


def validate(table):
    if table.get("layout_version") is None:
        if (
            table.get("initial_sheet")
            or table.get("removed_sheets")
            or any(s.get("hidden") for s in table["sheets"])
        ):
            raise ValueError("シート配置の形式を確認してください。")
        return
    if type(table["layout_version"]) is not int or table["layout_version"] != 1:
        raise ValueError("シート配置の形式が不明です。")
    names = [name_key(s["name"]) for s in table["sheets"]]
    ids = [s["id"] for s in table["sheets"]]
    removed = table.get("removed_sheets", [])
    if (
        not 1 <= len(ids) <= MAX_SHEETS
        or len(ids) != len(set(ids))
        or any(not n for n in names)
        or len(names) != len(set(names))
    ):
        raise ValueError("シート名は重複しない1〜200文字、シート数は1〜10件です。")
    if len(removed) > MAX_REMOVED or len(set(removed)) != len(removed) or set(ids) & set(removed):
        raise ValueError("削除したシートIDは再利用できません。")
    if table.get("initial_sheet") not in {s["id"] for s in visible(table)}:
        raise ValueError("本文には可視のシートを一つ選択してください。")


def active(table):
    changed = copy.deepcopy(table)
    if changed.get("layout_version") is None:
        changed.update(layout_version=1, initial_sheet=changed["sheets"][0]["id"])
    return changed


def require_sheet(table, identifier):
    found = sheet(table, identifier)
    if found is None:
        raise ValueError("対象のシートが見つかりません。")
    return found


def checked_name(table, name, identifier=None):
    name = name.strip()
    if (
        not name
        or len(name) > 200
        or any(s["id"] != identifier and name_key(name) == name_key(s["name"]) for s in table["sheets"])
    ):
        raise ValueError("重複しない1〜200文字のシート名を入力してください。")
    return name


def add(table, identifier, name, rows=10, columns=5):
    changed = active(table)
    if not 1 <= rows <= limits.ROWS or not 1 <= columns <= limits.COLUMNS:
        raise ValueError("行列数を確認してください。")
    changed["sheets"].append(
        {
            "id": identifier,
            "name": checked_name(changed, name),
            "rows": [{"id": f"r{i + 1}"} for i in range(rows)],
            "columns": [{"id": f"c{i + 1}"} for i in range(columns)],
            "cells": [],
        }
    )
    validate(changed)
    return changed


def rename(table, identifier, name):
    changed = active(table)
    require_sheet(changed, identifier)["name"] = checked_name(changed, name, identifier)
    validate(changed)
    return changed


def duplicate(table, identifier, new_id, name):
    changed = active(table)
    old = require_sheet(changed, identifier)
    new = copy.deepcopy(old)
    new.update(id=new_id, name=checked_name(changed, name))
    new.pop("hidden", None)
    changed["sheets"].insert(changed["sheets"].index(old) + 1, new)
    validate(changed)
    return changed


def move(table, identifier, direction):
    changed = active(table)
    items = changed["sheets"]
    pos = items.index(require_sheet(changed, identifier))
    dst = pos + direction
    if 0 <= dst < len(items):
        items[pos], items[dst] = items[dst], items[pos]
    validate(changed)
    return changed


def hide(table, identifier, hidden):
    changed = active(table)
    current = require_sheet(changed, identifier)
    if hidden:
        current["hidden"] = True
    else:
        current.pop("hidden", None)
    if not visible(changed):
        raise ValueError("最後の可視シートは非表示にできません。")
    if hidden and changed["initial_sheet"] == identifier:
        changed["initial_sheet"] = visible(changed)[0]["id"]
    validate(changed)
    return changed


def initial(table, identifier):
    changed = active(table)
    changed["initial_sheet"] = identifier
    validate(changed)
    return changed


def delete(table, identifier):
    changed = active(table)
    current = require_sheet(changed, identifier)
    changed["sheets"].remove(current)
    if not visible(changed):
        raise ValueError("最後の可視シートは削除できません。")
    if changed["initial_sheet"] == identifier:
        changed["initial_sheet"] = visible(changed)[0]["id"]
    changed.setdefault("removed_sheets", []).append(identifier)
    validate(changed)
    return changed


def transition(before, after):
    if before.get("layout_version") is None:
        return
    if after is None or after.get("layout_version") != 1:
        raise ValueError("シート対応の編集画面で最新版を再取得してください。")
    old = {s["id"] for s in before["sheets"]}
    new = {s["id"] for s in after["sheets"]}
    removed = set(after.get("removed_sheets", []))
    if not old - new <= removed or not set(before.get("removed_sheets", [])) <= removed:
        raise ValueError("旧クライアントによるシートの消失を拒否しました。")
