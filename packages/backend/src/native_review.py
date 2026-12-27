"""承認する表の版に含まれる差分と、公開に必要な検証を明示する。"""

import hashlib
import json
import re

from packages.backend.src.errors import require
from packages.model.src import spreadsheet_chart as charts
from packages.model.src import spreadsheet_data_table as data
from packages.model.src import spreadsheet_pivot as pivots
from packages.model.src import spreadsheet_rules as rules


def named(items, key="id"):
    return {item[key]: item for item in items}


def cell_ref(sheet, key):
    row, column = data.indices(sheet)
    return data.cell_address(row[key[0]], column[key[1]])


def cell_values(sheet):
    return {(c["row"], c["column"]): c for c in sheet.get("cells", [])}


def compare(before, after):
    """承認者がすでに閲覧できる二版から、表・セル・配置の変更を独立に列挙する。"""
    before, after = before or {}, after or {}
    changes = []

    def record_change(kind, label, old, new):
        if old != new:
            changes.append({"kind": kind, "target": label, "before": old, "after": new})

    old_tables, new_tables = named(before.get("tables", [])), named(after.get("tables", []))
    for identifier in sorted(old_tables.keys() | new_tables.keys()):
        old, new = old_tables.get(identifier), new_tables.get(identifier)
        if old is None or new is None:
            record_change("表", (new or old)["name"], old, new)
            continue
        label = old["name"] if old["name"] == new["name"] else old["name"] + " → " + new["name"]
        record_change("表名", label, old["name"], new["name"])
        record_change("シート順・表示", label, [s["id"] for s in old["sheets"]], [s["id"] for s in new["sheets"]])
        record_change("本文の初期シート", label, old.get("initial_sheet"), new.get("initial_sheet"))
        old_sheets, new_sheets = named(old["sheets"]), named(new["sheets"])
        for sid in sorted(old_sheets.keys() | new_sheets.keys()):
            a, b = old_sheets.get(sid), new_sheets.get(sid)
            key = label + " / " + (b or a)["name"]
            if a is None or b is None:
                record_change("シート", key, a, b)
                continue
            record_change("シート名", key, a["name"], b["name"])
            record_change("シート非表示", key, a.get("hidden", False), b.get("hidden", False))
            for field, kind in (
                ("rows", "行"),
                ("columns", "列"),
                ("merges", "結合"),
                ("data_tables", "明細条件"),
                ("validation_rules", "入力規則"),
                ("format_rules", "条件書式"),
                ("protections", "セル保護"),
                ("removed_rules", "解除した規則"),
                ("pivot_views", "ピボット条件"),
                ("pivots", "旧集計"),
                ("charts", "旧グラフ"),
                ("calculation_version", "計算形式"),
                ("calculation_at", "計算時点"),
                ("calculation_zone", "時刻帯"),
            ):
                record_change(kind, key, a.get(field), b.get(field))
            aa, bb = cell_values(a), cell_values(b)
            for pos in sorted(aa.keys() | bb.keys()):
                prior, next_ = aa.get(pos), bb.get(pos)
                old_pos = cell_ref(a, pos) if prior is not None else ""
                new_pos = cell_ref(b, pos) if next_ is not None else ""
                if prior != next_ or old_pos != new_pos:
                    target = key + " / " + (old_pos + " → " + new_pos if old_pos != new_pos else old_pos)
                    record_change(
                        "セル",
                        target,
                        ({"位置": old_pos, **prior} if prior is not None else None),
                        ({"位置": new_pos, **next_} if next_ is not None else None),
                    )

            def pivot_results(sheet, table):
                results = {}
                for pid, result in pivots.observations(sheet, table)[0].items():
                    results[pid] = (
                        {"error": result["error"]}
                        if result["error"]
                        else {
                            "headers": result["headers"],
                            "matrix": [
                                [{k: v for k, v in item.items() if k != "rows"} for item in row]
                                for row in result["matrix"]
                            ],
                            "included": len(result["included"]),
                            "total": result["total"],
                        }
                    )
                return results

            ap, bp = pivot_results(a, old), pivot_results(b, new)
            for pivot in sorted(ap.keys() | bp.keys()):
                record_change("ピボット結果", key + " / " + pivot, ap.get(pivot), bp.get(pivot))
    record_change("本文の表配置", "本文", before.get("placements", []), after.get("placements", []))
    record_change(
        "本文のグラフ配置", "本文", before.get("chart_placements", []), after.get("chart_placements", [])
    )
    old_charts, new_charts = named(before.get("chart_views", [])), named(after.get("chart_views", []))
    for identifier in sorted(old_charts.keys() | new_charts.keys()):
        a, b = old_charts.get(identifier), new_charts.get(identifier)
        label = (b or a)["title"]
        record_change("グラフ設定", label, a, b)

        def series(book, chart):
            result = charts.observation(book, chart)
            return {"error": result.get("error"), "items": result.get("items"), "warnings": result.get("warnings")}

        record_change("グラフ系列", label, series(before, a) if a else None, series(after, b) if b else None)
    return changes


def publication_problems(book):
    """公開の判定に使う未計算・エラー・参照切れ。下書き保存には使用しない。"""
    problems = []
    for table in (book or {}).get("tables", []):
        for sheet in table["sheets"]:
            label = table["name"] + " / " + sheet["name"]
            problems.extend(
                label + " " + v["cell"] + " " + v["message"]
                for v in rules.violations(sheet)
                if v["mode"] == "reject"
            )
            for cell in sheet["cells"]:
                if not cell.get("formula"):
                    if cell["input"]["kind"] == "error":
                        problems.append(
                            label
                            + " "
                            + cell_ref(sheet, (cell["row"], cell["column"]))
                            + " "
                            + str(cell["input"]["value"])
                        )
                    continue
                target = label + " " + cell_ref(sheet, (cell["row"], cell["column"]))
                if sheet.get("calculation_version") != 1 or cell.get("result") is None:
                    problems.append(target + " 未検証の数式")
                elif cell["result"]["kind"] == "error":
                    problems.append(target + " " + str(cell["result"]["value"]))
            # 旧集計と旧グラフは実結果が未保証なので、新規公開では再構成を要求する。
            if sheet.get("pivots") or sheet.get("charts"):
                problems.append(label + " 未検証の旧集計または旧グラフ")
            for identifier, result in pivots.observations(sheet, table)[0].items():
                if result.get("error"):
                    problems.append(label + " 集計 " + identifier + " " + result["error"])
                elif any(v["kind"] == "error" for row in result["matrix"] for v in row):
                    problems.append(label + " 集計 " + identifier + " 計算エラー")
    for chart in (book or {}).get("chart_views", []):
        result = charts.observation(book, chart)
        if result.get("error"):
            problems.append(chart["title"] + " " + result["error"])
    return problems


def require_publishable(book):
    problems = publication_problems(book)
    if problems:
        detail = "、".join(problems[:20]) + (f"、ほか{len(problems) - 20}件" if len(problems) > 20 else "")
        require(False, 422, "表計算を修正してから申請・公開してください: " + detail)


def derivation_digest(book, *, version):
    """版に保存した値、時刻、集計・図の派生結果を順序固定で指紋化する。"""
    legacy = version == 1
    payload = {"tables": [], "charts": []}
    if not legacy:
        payload["version"] = version
    for table in book["tables"]:
        for sheet in table["sheets"]:
            cells = [
                {"row": c["row"], "column": c["column"], "result": c["result"]}
                for c in sheet["cells"]
                if c.get("formula")
            ]
            payload["tables"].append(
                {
                    "table": table["id"],
                    "sheet": sheet["id"],
                    "calculation_version": sheet.get("calculation_version"),
                    "calculation_at": sheet.get("calculation_at"),
                    "calculation_zone": sheet.get("calculation_zone"),
                    "results": sorted(cells, key=lambda c: (c["row"], c["column"])),
                    "pivots": pivots.observations(sheet, table, legacy_labels=legacy)[0],
                }
            )
    for chart in book.get("chart_views", []):
        payload["charts"].append(
            {"chart": chart["id"], "result": charts.observation(book, chart, legacy_labels=legacy)}
        )
    return hashlib.sha256(
        json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def derivation_v1(book):
    return derivation_digest(book, version=1)


def derivation_v2(book):
    return derivation_digest(book, version=2)


DERIVATIONS = {1: derivation_v1, 2: derivation_v2}
CURRENT_DERIVATION = 2


def derivation_receipt(book):
    return {"version": CURRENT_DERIVATION, "digest": DERIVATIONS[CURRENT_DERIVATION](book)}


def verify_derivation(book, body, revision, *, required=False):
    """未知方式・版不一致・再構成結果の変化は現在の版に振替えず拒否する。"""
    marker = revision.get("native_derivation")
    stored = body.get("native_derivation")
    if marker is None and stored is None:
        require(not required or book is None, 409, "旧申請の派生結果を再検証して再提出してください。")
        return
    require(
        book is not None
        and type(marker) is dict
        and set(marker) == {"version", "digest"}
        and type(stored) is dict
        and type(stored.get("version")) is int
        and type(stored.get("digest")) is str
        and marker == stored,
        409,
        "派生結果の版証跡が一致しません。",
    )
    version = marker["version"]
    require(type(version) is int and version in DERIVATIONS, 409, "この版の派生計算方式を復元できません。")
    digest = marker["digest"]
    require(
        type(digest) is str
        and re.fullmatch(r"[0-9a-f]{64}", digest) is not None
        and DERIVATIONS[version](book) == digest,
        409,
        "保存した版の派生結果が一致しません。",
    )
