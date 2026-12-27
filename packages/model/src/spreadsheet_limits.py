"""表計算の保存・計算・取込上限の単一正本。候補性能値は実測の合否と区別する。"""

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
# 1秒の再計算p95目標と30秒のAPI実行制限とは別の、確定停止用の協調的な上限。
FORMULA_SECONDS = 5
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
        "formula_seconds": FORMULA_SECONDS,
        "formula_references": FORMULA_REFERENCES,
        "formulas": FORMULAS,
        "pivot_output": PIVOT_OUTPUT,
        "chart_points": CHART_POINTS,
        "import_file": IMPORT_FILE,
        "import_expanded": IMPORT_EXPANDED,
        "import_parts": IMPORT_PARTS,
        "import_ratio": IMPORT_RATIO,
    }
