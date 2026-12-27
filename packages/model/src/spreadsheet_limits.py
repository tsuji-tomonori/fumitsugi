"""表計算の保存・計算・取込上限の単一正本。候補性能値は実測の合否と区別する。"""

import copy
import json

ROWS = 1000
COLUMNS = 100
CELLS = 5000
CELL_TEXT = 8000
WORKBOOK_BYTES = 500_000
PASTE_BYTES = 100_000
TABLES = 20
SHEETS = 10
MERGES = 100
FORMULA_TEXT = 2000
FORMULA_TOKENS = 512
FORMULA_DEPTH = 48
FORMULA_OPERATIONS = 100_000
FORMULA_REFERENCES = 5000
FORMULAS = 1000
PIVOT_OUTPUT = 5000
CHART_POINTS = 1000
IMPORT_FILE = 5_000_000
IMPORT_EXPANDED = 12_000_000
IMPORT_PARTS = 512
IMPORT_RATIO = 250

# Issue #205 初期案。実測を伴わず達成とみなさない。
PERF_SAMPLES = 30
PERF_WARMUP = 3
CANDIDATE_ROWS = 1000
CANDIDATE_COLUMNS = 20
CANDIDATE_INPUT_P95_MS = 100
CANDIDATE_DERIVED_P95_MS = 1000


def capacity():
    return {
        "rows": ROWS,
        "columns": COLUMNS,
        "cells": CELLS,
        "cell_text": CELL_TEXT,
        "workbook_bytes": WORKBOOK_BYTES,
        "paste_bytes": PASTE_BYTES,
        "tables": TABLES,
        "sheets": SHEETS,
        "merges": MERGES,
        "formula_text": FORMULA_TEXT,
        "formula_tokens": FORMULA_TOKENS,
        "formula_depth": FORMULA_DEPTH,
        "formula_operations": FORMULA_OPERATIONS,
        "formula_references": FORMULA_REFERENCES,
        "formulas": FORMULAS,
        "pivot_output": PIVOT_OUTPUT,
        "chart_points": CHART_POINTS,
        "import_file": IMPORT_FILE,
        "import_expanded": IMPORT_EXPANDED,
        "import_parts": IMPORT_PARTS,
        "import_ratio": IMPORT_RATIO,
    }


def normalized_book_bytes(book):
    """保存既定値を含めた既存表と取込表のUTF-8バイト見積。保存側も厳密に再検証する。"""
    normal = copy.deepcopy(book)
    for chart in normal.get("chart_views", []):
        for key in ("range", "named", "pivot", "x_min", "x_max", "y_min", "y_max"):
            chart.setdefault(key, None)
        for key, default in (
            ("orientation", "columns"),
            ("scope", "all"),
            ("x_label", ""),
            ("y_label", ""),
            ("unit", ""),
            ("legend", True),
            ("labels", True),
            ("width", 640),
            ("height", 360),
        ):
            chart.setdefault(key, default)
    for table in normal["tables"]:
        for sheet in table["sheets"]:
            for axis in ("rows", "columns"):
                sheet[axis] = [{"size": None, "frozen": False, **v} for v in sheet[axis]]
            for key in ("merges", "pivots", "charts"):
                sheet.setdefault(key, [])
            for cell in sheet["cells"]:
                for key in ("formula", "result", "style"):
                    cell.setdefault(key, None)
                if cell["style"] is not None:
                    cell["style"] = {
                        "number_format": None,
                        "alignment": None,
                        "background": None,
                        "foreground": None,
                        "bold": False,
                        "borders": {},
                        **cell["style"],
                    }
    return len(json.dumps(normal, ensure_ascii=False, separators=(",", ":")).encode())
