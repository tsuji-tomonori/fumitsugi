"""本番feature flagを変えず、隔離したnative表計算の実ブラウザー証跡を作る。"""

import json
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from contextlib import ExitStack, contextmanager
from hashlib import sha256
from pathlib import Path
from urllib.request import ProxyHandler, build_opener

from packages.tools.build_frontend import (
    DIST,
    SHARED_CHART,
    SHARED_DISPLAY,
    SHARED_EXPORT,
    SHARED_FORMULA,
    SHARED_FUNCTIONS,
    SHARED_IMPORT,
    SHARED_LAYOUT,
    SHARED_LIMITS,
    SHARED_PIVOT,
    SHARED_RULES,
    SHARED_TABLES,
    SHARED_WORKBOOK,
    inventory,
)
from packages.tools.ci import native_perf_receipt as perf
from packages.tools.ci import native_travel_receipt as travel
from packages.tools.ci.input_observations import capture_native
from packages.tools.ci.native_guide_index import CAPTURE, DIRECTORY, MAP, hashes
from packages.tools.ci.native_guide_index import check as check_guide
from packages.tools.ci.native_print_evidence import DIRECTORY as PRINT_DIRECTORY
from packages.tools.ci.native_print_evidence import hashes as print_hashes

REPORT = Path("build/evidence/native-spreadsheet-browser.json")
SCRIPT = Path("tests/e2e/native_tables.cjs")
CAPABILITY = "native-spreadsheet-187-206"
GRID_SCRIPT = Path("tests/e2e/native_grid189.cjs")
PORTAL = Path("tests/e2e/portal.cjs")
LIFECYCLE = Path("tests/e2e/lifecycle.cjs")
TRAVEL_SCRIPT = Path("tests/e2e/native_travel206.cjs")
TRAVEL_RUNNER = Path("tests/e2e/native_travel_runner.cjs")
TRAVEL_RECEIPT = Path("packages/tools/ci/native_travel_receipt.py")
TRAVEL_CASES = travel.CASES
TRAVEL_OBSERVATIONS = {
    "scope": "independent parent and disjoint values",
    "device": "PC and Chromium emulation; no physical device",
    "workflow": "conversion, edit, derivation, draft, reject and resubmit, approval, archive, citation, immediate, revocation",
    "numeric": "reader amount and pivot one line; current citation exact text selection",
}
EMPHASIS_SCRIPT = Path("tests/e2e/native_emphasis188.cjs")
EMPHASIS_RUNNER = Path("tests/e2e/native_emphasis188_runner.cjs")
EMPHASIS_WIDTHS = (1280, 320)
EMPHASIS_CASES = [f"emphasis-{width}" for width in EMPHASIS_WIDTHS]
EMPHASIS_OBSERVATIONS = {
    "display": "explicit markdown emphasis; raw old literal/formula/numeric; format undo/copy/reset",
    "storage": "draft/reopen/publish/same-revision reader",
    "print": "actual PDF both widths with raw literal and formula",
}
PERF_SCRIPT = Path("tests/e2e/native_perf205.cjs")
PERF_RUNNER = Path("tests/e2e/native_perf_runner.cjs")
PERF_CASES = [f"perf-{width}" for width in perf.WIDTHS]
PERF_OBSERVATIONS = {
    "capacity": "1000x20/3000 stored cells/999 formulas/1 pivot/1 chart/402986 normalized bytes",
    "recovery": "queue abort/current-input kept; changed queued input rejected; request abort/response loss/HTTP 504 before and after commit/idempotent retry; save concurrent edit retained",
}
EXPORT_SCRIPT = Path("tests/e2e/native_export204.cjs")
EXPORT_RUNNER = Path("tests/e2e/native_export_runner.cjs")
EXPORT_FIXTURE = Path("tests/e2e/native_export_fixture.json")
EXPORT_CASES = ["export-1280", "export-320"]
EXPORT_OBSERVATIONS = {
    "export": "visible-range/columns; xlsx-formulas/styles/merge/values; CSV utf8/cp932/injection; pivot values/SVG",
    "print": "actual Chromium PDF multi-page/repeated Japanese header/long text/merge/no hidden",
    "security": "fresh same-revision no-store GET before export; stale/revoked no output; no writes",
}
IMPORT_SCRIPT = Path("tests/e2e/native_import203.cjs")
IMPORT_RUNNER = Path("tests/e2e/native_import_runner.cjs")
IMPORT_FIXTURE = Path("tests/e2e/native_import_fixture.json")
IMPORT_CASES = ["import-1280", "import-320"]
IMPORT_OBSERVATIONS = {
    "preview": "xlsx-sheet/range/typed-values/date/style/borders/merge/width/formula/cache/loss-confirm; utf8/cp932-csv/typed/literal",
    "storage": "corrupt/cancel no-write; attachments retained; draft/pending-old/approved-reader/revoked403",
}
SHEETS_SCRIPT = Path("tests/e2e/native_sheets202.cjs")
SHEETS_RUNNER = Path("tests/e2e/native_sheets_runner.cjs")
SHEETS_CASES = ["sheets-1280", "sheets-320"]
SHEETS_OBSERVATIONS = {
    "layout": "tabs/add/rename/duplicate/move/hide/show/delete-cancel/initial/selection",
    "reference": "cross-cell/named-formula/rename/recalculation/pivot/source-delete-rejection",
    "chart": "cross-sheet-pivot/named-range; SVG22/20; two-persisted-ids; reader-table",
    "storage": "draft/pending-old/approval-new/reader-tabs/revoked403",
}
RULES_SCRIPT = Path("tests/e2e/native_rules201.cjs")
RULES_RUNNER = Path("tests/e2e/native_rules_runner.cjs")
RULES_CASES = ["rules-1280", "rules-320"]
RULES_OBSERVATIONS = {
    "validation": "0/1/99/100/blank; rejection keeps input; warning accepted",
    "format": "base restored; color/icon/bar; protection atomic paste/delete/replace",
    "storage": "explicit unlock/relock; draft/reopen; approval immutable old; new reader; revoked403",
}
EVIDENCE_SCRIPT = Path("tests/e2e/native_evidence200.cjs")
EVIDENCE_RUNNER = Path("tests/e2e/native_evidence_runner.cjs")
EVIDENCE_MODEL = Path("packages/backend/src/native_evidence.py")
EVIDENCE_CASES = ["evidence-1280", "evidence-320"]
EVIDENCE_OBSERVATIONS = {
    "citation": "cell/formatted; pivot/source-range; chart/series; exact-focus; chat-retained",
    "visibility": "same-named-docs; hidden exclusion; pending old/approved new; stale404; revoked404",
}
REVIEW_SCRIPT = Path("tests/e2e/native_review199.cjs")
REVIEW_RUNNER = Path("tests/e2e/native_review_runner.cjs")
REVIEW_MODEL = Path("packages/backend/src/native_review.py")
REVIEW_CASES = ["review-1280", "review-320"]
REVIEW_OBSERVATIONS = {
    "review": "same-value-formula-diff; clock; error-publish422/draft-kept; rejection/second-approved; immutable-archive",
    "storage": "reader-old404; editor-history-only; revoked403/unpublished404",
}
CHART_SCRIPT = Path("tests/e2e/native_chart198.cjs")
CHART_CASES = ["chart-1280", "chart-320"]
CHART_OBSERVATIONS = {
    "chart": "seven-SVG-types; keyboard-mark/title; series3500→4000; table-and-alt; move/duplicate/delete/resize; invalid-width/axis",
    "storage": "body/draft/reopen/PC-320-publication/print/synthetic-reader-filter; originals/previous-version",
}
PIVOT_SCRIPT = Path("tests/e2e/native_pivot197.cjs")
PIVOT_CASES = ["pivot-1280", "pivot-320"]
PIVOT_OBSERVATIONS = {
    "pivot": "sum3500-count2-average1750; month; collapse; zero-rows; output-collision; visible-filter; source-deleted-retained/undo",
    "storage": "draft/reopen/PC-320-publication/reader-temporary-no-write; immutable-source",
}
DATA_SCRIPT = Path("tests/e2e/native_data196.cjs")
DATA_CASES = ["data-table-1280", "data-table-320"]
DATA_OBSERVATIONS = {
    "data": "named-range; stable-typed-sort; AND-filter/count; SUM6500/SUBTOTAL3500; hidden109; append/formula/style",
    "storage": "draft/reopen/publish; temporary-reader/filter/sort/no-write; duplicate-header-rejected",
    "readerNumeric": "typed nowrap; explicit wrap/vertical/text retained; actual narrow scroll and text selection before/after redraw",
}
FUNCTION_SCRIPT = Path("tests/e2e/native_functions195.cjs")
FUNCTION_CASES = ["functions-1280", "functions-320"]
FUNCTION_OBSERVATIONS = {
    "catalog": "41-identifiers; Japanese-purpose/argument/example; SUMIFS3500/XLOOKUP-fallback; lazy/shape-error",
    "storage": "recorded-UTC/JST; immutable-draft/publication/read; revoked403",
}
FORMULA_SCRIPT = Path("tests/e2e/native_formula194.cjs")
FORMULA_CASES = ["formula-1280", "formula-320"]
FORMULA_OBSERVATIONS = {
    "calculation": "relative/absolute; DAG; range; cycle; REF; cut/axis; pending/limit",
    "storage": "managed-cache422; error-publication422/draft-kept/corrected; draft/reopen/publish/read; revoked403; downgrade409/safe-restore",
}
GUIDE_GAP_SCRIPT = Path("tests/e2e/native_guide_gaps100.cjs")
GUIDE_ATOMIC_FIXTURE = Path("tests/e2e/native_atomic_fixture100.py")
JOINT_SCRIPT = Path("tests/e2e/native_joint100.cjs")
JOINT_CASES = ["joint-off-reads-old", "joint-off-rejects-legacy", "joint-off-finishes-existing-stages"]
GUIDE_GAP_CASES = [
    "placement-duplicate-move-delete",
    "foreign-reference-before-save",
    "formula-structure-protected",
    "atomic-object-write-retry",
    "managed-table-removal-readback",
]
BATCH_SCRIPT = Path("tests/e2e/native_batch193.cjs")
BATCH_CASES = ["batch-1280", "batch-320"]
BATCH_OBSERVATIONS = {
    "batch": "clipboard/TSV; literal; transpose/cut/format/paste/clear; fill-handle; search/replace/undo/redo; invalid-atomic",
    "storage": "typed-values/draft/reopen/publish; revoked403; old-version-new-revision",
}
FORMAT_SCRIPT = Path("tests/e2e/native_format192.cjs")
FORMAT_CASES = ["format-1280", "format-320"]
FORMAT_OBSERVATIONS = {
    "display": "percent/currency/zero/text/date/time; raw-entry; mixed/partial/copy/reset",
    "storage": "typed-values/draft/reopen/reader/print; revoked403; old-version-new-revision",
}
MERGE_SCRIPT = Path("tests/e2e/native_merge191.cjs")
MERGE_CASES = ["merge-1280", "merge-320"]
MERGE_OBSERVATIONS = {
    "selection": "rectangle/anchor/keyboard/touch; cancel/explicit-discard/undo/redo; overlap-rejected",
    "edges": "inner-hidden/outer-edited/restored; pixel-color; print-media",
    "storage": "inline/preview/draft/reopen/publish; revoked403; old-version-new-revision",
}
BORDER_SCRIPT = Path("tests/e2e/native_borders190.cjs")
BORDER_CASES = ["border-1280", "border-320"]
BORDER_OBSERVATIONS = {
    "edges": "shared-single; neighbor-eraser/undo/redo; pen",
    "draw": "CSS/SVG; pixel-color at 100/125-percent; print-media",
    "storage": "body/preview/draft/reopen/publish; revoked403; old-version-new-revision",
}
GRID_CASES = [
    "grid-1280",
    "grid-390",
    "grid-320",
    "grid-permission-revoked",
    "grid-restore-old-version",
    "grid-input-bounds-1280",
    "grid-input-bounds-390",
]
CASES = [
    "select-convert",
    "cancel",
    "undo",
    "source-visual",
    "markdown-export",
    "personal-save",
    "personal-conflict-keeps-input",
    "publication-conflict-keeps-input",
    "reader-native-table",
]
SAFE_ENV = ("PATH", "NODE_PATH", "PLAYWRIGHT_BROWSERS_PATH", "HOME", "LANG", "LC_ALL", "TZ")


def fingerprint(files):
    return sha256("\n".join(f"{name} {value}" for name, value in sorted(files.items())).encode()).hexdigest()


def check_emphasis_measurements(rows, widths=EMPHASIS_WIDTHS, printed=None):
    """実幅・元文字列・表示値・同一公開版と実PDFの全件対応を厳格に照合する。"""
    import re

    keys = {
        "case",
        "width",
        "id",
        "revision",
        "printRevision",
        "marked",
        "literal",
        "formulaRaw",
        "print",
        "pdf",
        "save",
        "publish",
        "intent",
        "sourceKept",
        "raw",
        "rendered",
        "printed",
        "pdfSha",
        "pdfTextSha",
    }
    raw = {"marked": "前**重要**後", "literal": "**通常値**", "numeric": 12.5, "formula": "前**重要**後"}
    rendered = {
        "marked": "前重要後",
        "literal": "**通常値**",
        "numeric": "12.5",
        "formula": "前**重要**後",
        "highlight": "確認",
        "combined": "同時",
    }
    if type(rows) is not list or len(rows) != len(widths):
        raise ValueError("部分強調の幅別実測が不足・余剰です。")
    documents, revisions = set(), set()
    for row, width in zip(rows, widths, strict=True):
        if (
            type(row) is not dict
            or set(row) != keys
            or type(row["width"]) is not int
            or row["width"] != width
            or row["case"] != f"emphasis-{width}"
            or not isinstance(row["id"], str)
            or not re.fullmatch(r"[a-f0-9]{32}/[A-Za-z0-9_-]{1,64}", row["id"])
            or not isinstance(row["revision"], str)
            or not re.fullmatch(r"[a-f0-9]{32}", row["revision"])
            or row["printRevision"] != row["revision"]
            or any(
                row[key] is not True for key in ("marked", "literal", "formulaRaw", "print", "pdf", "sourceKept")
            )
            or type(row["save"]) is not int
            or row["save"] != 200
            or type(row["publish"]) is not int
            or row["publish"] != 201
            or row["intent"] != "fumitsugi:markdown-emphasis:v1"
            or row["raw"] != raw
            or type(row["raw"]["numeric"]) is not float
            or row["rendered"] != rendered
            or row["printed"] != rendered
            or any(
                not isinstance(row[key], str) or not re.fullmatch(r"[a-f0-9]{64}", row[key])
                for key in ("pdfSha", "pdfTextSha")
            )
        ):
            raise ValueError("部分強調の元文字列・表示・保存・印刷実測が不一致です。")
        document = row["id"].split("/")[0]
        if document in documents or row["revision"] in revisions:
            raise ValueError("部分強調の別幅実測を重複した版で代用できません。")
        documents.add(document)
        revisions.add(row["revision"])
        if printed is not None and (
            printed.get(f"emphasis-print-{width}.pdf") != row["pdfSha"]
            or printed.get(f"emphasis-print-{width}.txt") != row["pdfTextSha"]
        ):
            raise ValueError("部分強調の実PDF・抽出原本と幅別観測が不一致です。")


def check_chart_presentation(rows):
    """編集・公開画面の全幅、明暗、焦点、表示域を実測結果で照合する。"""
    expected = [
        (width, mode, view)
        for widths in ((1280, 768), (320, 390))
        for view in ("editing", "published")
        for width in widths
        for mode in ("light", "dark")
    ]
    error = "グラフ表示の幅・テーマ・コントラスト・焦点が不一致です。"
    if not isinstance(rows, list) or len(rows) != len(expected):
        raise ValueError(error)
    for row, (width, mode, view) in zip(rows, expected, strict=True):
        if (
            not isinstance(row, dict)
            or set(row)
            != {
                "width",
                "mode",
                "view",
                "textContrast",
                "focusContrast",
                "focusWidth",
                "fit",
                "svgFits",
                "fullLabel",
                "fold",
            }
            or type(row["width"]) is not int
            or (row["width"], row["mode"], row["view"]) != (width, mode, view)
            or any(row[key] is not True for key in ("fit", "svgFits", "fullLabel", "fold"))
            or any(
                type(row[key]) not in (int, float) or not minimum <= row[key] <= maximum
                for key, minimum, maximum in (
                    ("textContrast", 4.5, 21),
                    ("focusContrast", 3, 21),
                    ("focusWidth", 2, 20),
                )
            )
        ):
            raise ValueError(error)


def check_report(
    report, source, files, checkout=Path("."), *, guide_directory=DIRECTORY, print_directory=PRINT_DIRECTORY
):
    """通常ブラウザーの分母を変更せず、同一ソースと配布物の能力別実測だけを認める。"""
    import re

    if (
        report["source"] != source
        or report["distribution"] != fingerprint(files)
        or report["script"] != sha256((checkout / SCRIPT).read_bytes()).hexdigest()
        or report["capability"] != CAPABILITY
        or report.get("nativeLifecycle") != "verified"
        or report.get("portal") != sha256((checkout / PORTAL).read_bytes()).hexdigest()
        or report.get("lifecycle") != sha256((checkout / LIFECYCLE).read_bytes()).hexdigest()
        or report["journeyCases"] != TRAVEL_CASES
        or report["journeyObservations"] != TRAVEL_OBSERVATIONS
        or report["journeyBrowser"] != report["browser"]
        or report["journey_script"] != sha256((checkout / TRAVEL_SCRIPT).read_bytes()).hexdigest()
        or report["journey_runner"] != sha256((checkout / TRAVEL_RUNNER).read_bytes()).hexdigest()
        or report["journey_fixture"] != sha256((checkout / travel.FIXTURE).read_bytes()).hexdigest()
        or report["journey_receipt"] != sha256((checkout / TRAVEL_RECEIPT).read_bytes()).hexdigest()
        or report.get("emphasisCases") != EMPHASIS_CASES
        or report.get("emphasisObservations") != EMPHASIS_OBSERVATIONS
        or report.get("emphasisBrowser") != report["browser"]
        or report.get("emphasis_script") != sha256((checkout / EMPHASIS_SCRIPT).read_bytes()).hexdigest()
        or report.get("emphasis_runner") != sha256((checkout / EMPHASIS_RUNNER).read_bytes()).hexdigest()
        or report["perfCases"] != PERF_CASES
        or report["perfObservations"] != PERF_OBSERVATIONS
        or report["perfBrowser"] != report["browser"]
        or report["perf_script"] != sha256((checkout / PERF_SCRIPT).read_bytes()).hexdigest()
        or report["perf_runner"] != sha256((checkout / PERF_RUNNER).read_bytes()).hexdigest()
        or report["perf_fixture"] != sha256((checkout / perf.FIXTURE).read_bytes()).hexdigest()
        or report["perf_contract"] != sha256((checkout / perf.CONTRACT).read_bytes()).hexdigest()
        or report["perf_model"] != sha256((checkout / SHARED_LIMITS).read_bytes()).hexdigest()
        or files.get(SHARED_LIMITS.name) != report["perf_model"]
        or report["exportCases"] != EXPORT_CASES
        or report["exportObservations"] != EXPORT_OBSERVATIONS
        or report["exportBrowser"] != report["browser"]
        or report["export_script"] != sha256((checkout / EXPORT_SCRIPT).read_bytes()).hexdigest()
        or report["export_runner"] != sha256((checkout / EXPORT_RUNNER).read_bytes()).hexdigest()
        or report["export_fixture"] != sha256((checkout / EXPORT_FIXTURE).read_bytes()).hexdigest()
        or report["export_model"] != sha256((checkout / SHARED_EXPORT).read_bytes()).hexdigest()
        or files.get(SHARED_EXPORT.name) != report["export_model"]
        or report["importCases"] != IMPORT_CASES
        or report["importObservations"] != IMPORT_OBSERVATIONS
        or report["importBrowser"] != report["browser"]
        or report["import_script"] != sha256((checkout / IMPORT_SCRIPT).read_bytes()).hexdigest()
        or report["import_runner"] != sha256((checkout / IMPORT_RUNNER).read_bytes()).hexdigest()
        or report["import_fixture"] != sha256((checkout / IMPORT_FIXTURE).read_bytes()).hexdigest()
        or report["import_model"] != sha256((checkout / SHARED_IMPORT).read_bytes()).hexdigest()
        or files.get(SHARED_IMPORT.name) != report["import_model"]
        or report["sheetCases"] != SHEETS_CASES
        or report["sheetObservations"] != SHEETS_OBSERVATIONS
        or report["sheetBrowser"] != report["browser"]
        or report["sheets_script"] != sha256((checkout / SHEETS_SCRIPT).read_bytes()).hexdigest()
        or report["sheets_runner"] != sha256((checkout / SHEETS_RUNNER).read_bytes()).hexdigest()
        or report["layout_model"] != sha256((checkout / SHARED_LAYOUT).read_bytes()).hexdigest()
        or files.get(SHARED_LAYOUT.name) != report["layout_model"]
        or report["workbook_model"] != sha256((checkout / SHARED_WORKBOOK).read_bytes()).hexdigest()
        or files.get(SHARED_WORKBOOK.name) != report["workbook_model"]
        or report["rulesCases"] != RULES_CASES
        or report["rulesObservations"] != RULES_OBSERVATIONS
        or report["rulesBrowser"] != report["browser"]
        or report["rules_script"] != sha256((checkout / RULES_SCRIPT).read_bytes()).hexdigest()
        or report["rules_runner"] != sha256((checkout / RULES_RUNNER).read_bytes()).hexdigest()
        or report["rules_model"] != sha256((checkout / SHARED_RULES).read_bytes()).hexdigest()
        or files.get(SHARED_RULES.name) != report["rules_model"]
        or report["evidenceCases"] != EVIDENCE_CASES
        or report["evidenceObservations"] != EVIDENCE_OBSERVATIONS
        or report["evidenceBrowser"] != report["browser"]
        or report["evidence_script"] != sha256((checkout / EVIDENCE_SCRIPT).read_bytes()).hexdigest()
        or report["evidence_runner"] != sha256((checkout / EVIDENCE_RUNNER).read_bytes()).hexdigest()
        or report["evidence_model"] != sha256((checkout / EVIDENCE_MODEL).read_bytes()).hexdigest()
        or report["display_model"] != sha256((checkout / SHARED_DISPLAY).read_bytes()).hexdigest()
        or files.get(SHARED_DISPLAY.name) != report["display_model"]
        or report["reviewCases"] != REVIEW_CASES
        or report["reviewObservations"] != REVIEW_OBSERVATIONS
        or report["reviewBrowser"] != report["browser"]
        or report["review_script"] != sha256((checkout / REVIEW_SCRIPT).read_bytes()).hexdigest()
        or report["review_runner"] != sha256((checkout / REVIEW_RUNNER).read_bytes()).hexdigest()
        or report["review_model"] != sha256((checkout / REVIEW_MODEL).read_bytes()).hexdigest()
        or report["chartCases"] != CHART_CASES
        or report["chartObservations"] != CHART_OBSERVATIONS
        or report["chart_script"] != sha256((checkout / CHART_SCRIPT).read_bytes()).hexdigest()
        or report["chart_model"] != sha256((checkout / SHARED_CHART).read_bytes()).hexdigest()
        or files.get(SHARED_CHART.name) != report["chart_model"]
        or report["pivotCases"] != PIVOT_CASES
        or report["pivotObservations"] != PIVOT_OBSERVATIONS
        or report["pivot_script"] != sha256((checkout / PIVOT_SCRIPT).read_bytes()).hexdigest()
        or report["pivot_model"] != sha256((checkout / SHARED_PIVOT).read_bytes()).hexdigest()
        or files.get(SHARED_PIVOT.name) != report["pivot_model"]
        or report["dataCases"] != DATA_CASES
        or report["dataObservations"] != DATA_OBSERVATIONS
        or report["data_script"] != sha256((checkout / DATA_SCRIPT).read_bytes()).hexdigest()
        or report["data_model"] != sha256((checkout / SHARED_TABLES).read_bytes()).hexdigest()
        or files.get(SHARED_TABLES.name) != report["data_model"]
        or report["functionCases"] != FUNCTION_CASES
        or report["functionObservations"] != FUNCTION_OBSERVATIONS
        or report["function_script"] != sha256((checkout / FUNCTION_SCRIPT).read_bytes()).hexdigest()
        or report["function_model"] != sha256((checkout / SHARED_FUNCTIONS).read_bytes()).hexdigest()
        or files.get(SHARED_FUNCTIONS.name) != report["function_model"]
        or report["formulaCases"] != FORMULA_CASES
        or report["formulaObservations"] != FORMULA_OBSERVATIONS
        or report["formula_script"] != sha256((checkout / FORMULA_SCRIPT).read_bytes()).hexdigest()
        or report["formula_model"] != sha256((checkout / SHARED_FORMULA).read_bytes()).hexdigest()
        or files.get(SHARED_FORMULA.name) != report["formula_model"]
        or report["guideGapCases"] != GUIDE_GAP_CASES
        or report["jointCases"] != JOINT_CASES
        or report["joint_script"] != sha256((checkout / JOINT_SCRIPT).read_bytes()).hexdigest()
        or type(report["jointExternalRequests"]) is not int
        or report["jointExternalRequests"] != 0
        or type(report["jointPageErrors"]) is not int
        or report["jointPageErrors"] != 0
        or report["guide_gap_script"] != sha256((checkout / GUIDE_GAP_SCRIPT).read_bytes()).hexdigest()
        or report["guide_atomic_fixture"] != sha256((checkout / GUIDE_ATOMIC_FIXTURE).read_bytes()).hexdigest()
        or report["batchCases"] != BATCH_CASES
        or report["batchObservations"] != BATCH_OBSERVATIONS
        or report["batch_script"] != sha256((checkout / BATCH_SCRIPT).read_bytes()).hexdigest()
        or report["formatCases"] != FORMAT_CASES
        or report["formatObservations"] != FORMAT_OBSERVATIONS
        or report["format_script"] != sha256((checkout / FORMAT_SCRIPT).read_bytes()).hexdigest()
        or report["mergeCases"] != MERGE_CASES
        or report["mergeObservations"] != MERGE_OBSERVATIONS
        or report["merge_script"] != sha256((checkout / MERGE_SCRIPT).read_bytes()).hexdigest()
        or report["borderCases"] != BORDER_CASES
        or report["borderObservations"] != BORDER_OBSERVATIONS
        or report["border_script"] != sha256((checkout / BORDER_SCRIPT).read_bytes()).hexdigest()
        or report["gridCases"] != GRID_CASES
        or report["gridObservations"]
        != {
            "touchHandles": "both-ends-CDP",
            "ime": "trusted-composition-start-and-Enter; synthetic-insertText-end",
            "inlineEditor": "1280/390/320; literal/IME/cancel/pending/no-write/revoked/expand-position",
            "pasteBounds": "5000 sparse/5002 reject; 5000 dense bytes reject; 100000/100001 input bytes; atomic/readback",
            "revokedWrite": 403,
            "restore": "new-version-same-table-and-body",
        }
        or report["grid_script"] != sha256((checkout / GRID_SCRIPT).read_bytes()).hexdigest()
        or report["scope"] != "isolated-synthetic-only"
        or report["feature_flag"] != "on-for-fixture"
        or not re.fullmatch(r"Chromium [0-9]+(?:\.[0-9]+)+", report["browser"])
        or report["cases"] != CASES
        or report["http"] != {"personalSaved": 200, "personalConflict": 409, "publicationConflict": 409}
        or type(report["externalRequests"]) is not int
        or report["externalRequests"] != 0
        or type(report["pageErrors"]) is not int
        or report["pageErrors"] != 0
    ):
        raise ValueError("ネイティブ表計算の検証元・能力・ブラウザー実測が一致しません。")
    check_chart_presentation(report.get("chartPresentation"))
    travel.check_measurements(report["journeyMeasurements"], checkout)
    perf.check(report, checkout)
    check_guide(report, source, guide_directory, checkout)
    printed = print_hashes(print_directory)
    if report["print_artifacts"] != printed:
        raise ValueError("隔離印刷のPDFと抽出内容のhashが一致しません。")
    check_emphasis_measurements(report.get("emphasisMeasurements"), printed=printed)


def free_port():
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


@contextmanager
def server_at(env, logfile):
    port = env["FUMITSUGI_TEST_PORT"]
    with logfile.open("w", encoding="utf-8") as log:
        server = subprocess.Popen([sys.executable, "-m", "tests.e2e.server"], env=env, stdout=log, stderr=log)
        try:
            opener = build_opener(ProxyHandler({}))
            for _ in range(100):
                if server.poll() is not None:
                    raise RuntimeError("検証用のサーバーが終了しました。")
                try:
                    with opener.open(f"http://127.0.0.1:{port}/", timeout=0.4) as response:
                        if response.status == 200:
                            break
                except OSError:
                    time.sleep(0.1)
            else:
                raise RuntimeError("検証用のサーバーが応答しません。")
            yield
        finally:
            if server.poll() is None:
                server.terminate()
                try:
                    server.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    server.kill()
                    server.wait()


def check_base_capability(observations):
    """通常版・計測版の元観測能力世代を後から上書きせず検証する。"""
    if observations.get("capability") != CAPABILITY:
        raise ValueError("表計算の計測元の能力世代が不一致です。")


def observed_cases(script, env):
    command = ["node", str(script)]
    if script in (PORTAL, TRAVEL_RUNNER):
        command = ["node", str(PORTAL), "--native-lifecycle" if script == PORTAL else "--native-travel"]
    result = subprocess.run(
        command,
        env=env | {"FUMITSUGI_BROWSER_PYTHON": sys.executable},
        capture_output=True,
        text=True,
        timeout=180,
    )
    if result.returncode:
        raise RuntimeError(result.stderr)
    return json.loads(result.stdout.splitlines()[-1])


def run(source, output=REPORT):
    before = inventory(DIST)
    with tempfile.TemporaryDirectory(prefix="native-spreadsheet-browser-") as temp:
        root = Path(temp)
        env = {name: os.environ[name] for name in SAFE_ENV if name in os.environ} | {
            "FUMITSUGI_TEST_PORT": str(free_port()),
            "FUMITSUGI_NATIVE_SPREADSHEETS": "1",
            "FUMITSUGI_NATIVE_GUIDE_DIR": str(root / "native-guides"),
            "FUMITSUGI_NATIVE_GUIDE_ATOMIC": "1",
            "FUMITSUGI_EXPORT_PDF_DIR": str(root / "native-print"),
            "AWS_EC2_METADATA_DISABLED": "true",
            "AWS_CONFIG_FILE": str(root / "no-aws-config"),
            "AWS_SHARED_CREDENTIALS_FILE": str(root / "no-aws-credentials"),
            "WIKI_DB": str(root / "fixture.sqlite"),
            "WIKI_OBJECTS": str(root / "objects"),
        }
        with server_at(env, root / "server.log"):
            env["NODE_V8_COVERAGE"] = str(root / "input-ranges")
            observed = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "base"})
            check_base_capability(observed)
            advanced = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "advanced"})
            if observed["browser"] != advanced["browser"]:
                raise ValueError("同じ隔離工程で異なるブラウザーが使われました。")
            observed |= advanced
            formula = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "formula"})
            if observed["browser"] != formula["browser"]:
                raise ValueError("数式の隔離工程で異なるブラウザーが使われました。")
            observed |= formula
            functions = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "functions"})
            if observed["browser"] != functions["browser"]:
                raise ValueError("関数の隔離工程で異なるブラウザーが使われました。")
            observed |= functions
            data = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "data"})
            if observed["browser"] != data["browser"]:
                raise ValueError("明細テーブルの隔離工程で異なるブラウザーが使われました。")
            observed |= data
            pivot = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "pivot"})
            if observed["browser"] != pivot["browser"]:
                raise ValueError("ピボット集計の隔離工程で異なるブラウザーが使われました。")
            observed |= pivot
            chart = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "chart"})
            check_chart_presentation(chart.get("chartPresentation"))
            if observed["browser"] != chart["browser"]:
                raise ValueError("グラフの隔離工程で異なるブラウザーが使われました。")
            observed |= chart
            review = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "review"})
            if observed["browser"] != review["browser"]:
                raise ValueError("公開審査の隔離工程で異なるブラウザーが使われました。")
            observed |= review
            evidence = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "evidence"})
            if observed["browser"] != evidence["browser"]:
                raise ValueError("引用の隔離工程で異なるブラウザーが使われました。")
            observed |= evidence
            rules = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "rules"})
            if observed["browser"] != rules["browser"]:
                raise ValueError("入力規則の隔離工程で異なるブラウザーが使われました。")
            observed |= rules
            sheets = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "sheets"})
            if observed["browser"] != sheets["browser"]:
                raise ValueError("シートの隔離工程で異なるブラウザーが使われました。")
            observed |= sheets
            imported = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "import"})
            if observed["browser"] != imported["browser"]:
                raise ValueError("ファイル取込みの隔離工程で異なるブラウザーが使われました。")
            observed |= imported
            exported = observed_cases(SCRIPT, env | {"FUMITSUGI_NATIVE_STAGE": "export"})
            if observed["browser"] != exported["browser"]:
                raise ValueError("公開表出力の隔離工程で異なるブラウザーが使われました。")
            observed |= exported
            observed["input_ranges"] = capture_native(Path(env.pop("NODE_V8_COVERAGE")), Path("."))
            emphasis_measures, emphasis_cases = [], []
            for width in EMPHASIS_WIDTHS:
                emphasized = observed_cases(EMPHASIS_RUNNER, env | {"FUMITSUGI_EMPHASIS_WIDTH": str(width)})
                if (
                    emphasized["emphasisBrowser"] != observed["browser"]
                    or emphasized["emphasisCases"] != [f"emphasis-{width}"]
                    or emphasized["emphasisObservations"] != EMPHASIS_OBSERVATIONS
                    or type(emphasized["externalRequests"]) is not int
                    or emphasized["externalRequests"] != 0
                    or type(emphasized["pageErrors"]) is not int
                    or emphasized["pageErrors"] != 0
                ):
                    raise ValueError("部分強調の幅・観測・配布元が一致しません。")
                check_emphasis_measurements(emphasized["emphasisMeasurements"], widths=(width,))
                emphasis_measures.extend(emphasized["emphasisMeasurements"])
                emphasis_cases.extend(emphasized["emphasisCases"])
            observed |= {
                "emphasisCases": emphasis_cases,
                "emphasisMeasurements": emphasis_measures,
                "emphasisObservations": EMPHASIS_OBSERVATIONS,
                "emphasisBrowser": observed["browser"],
            }
            measurements, cases = [], []
            for width in perf.WIDTHS:
                measured = observed_cases(PERF_RUNNER, env | {"FUMITSUGI_NATIVE_PERF_WIDTH": str(width)})
                if (
                    measured["perfBrowser"] != observed["browser"]
                    or measured["perfCases"] != [f"perf-{width}"]
                    or measured["perfObservations"] != PERF_OBSERVATIONS
                    or measured["externalRequests"] != 0
                    or measured["pageErrors"] != 0
                ):
                    raise ValueError("性能測定の幅・観測・配布元が一致しません。")
                perf.check_perf_measurements(
                    measured["perfMeasurements"], measured["perfCases"], measured["perfBrowser"]
                )
                measurements.extend(measured["perfMeasurements"])
                cases.extend(measured["perfCases"])
            observed |= {
                "perfCases": cases,
                "perfObservations": PERF_OBSERVATIONS,
                "perfBrowser": observed["browser"],
                "perfContract": perf.contract(),
                "perfMeasurements": measurements,
            }
            lifecycle = observed_cases(PORTAL, env)
            if lifecycle != {"browser": observed["browser"], "nativeLifecycle": "verified"}:
                raise ValueError("本番と同じ表計算の公開・失効検査の配布元または結果が不一致です。")
            observed |= lifecycle
            journey_measures, journey_cases = [], []
            for case in TRAVEL_CASES:
                journey = observed_cases(
                    TRAVEL_RUNNER, env | {"FUMITSUGI_NATIVE_TRAVEL_CASE": case.removeprefix("travel-")}
                )
                if (
                    journey["journeyBrowser"] != observed["browser"]
                    or journey["journeyCases"] != [case]
                    or journey["journeyObservations"] != TRAVEL_OBSERVATIONS
                    or journey["externalRequests"] != 0
                    or journey["pageErrors"] != 0
                ):
                    raise ValueError("旅費業務のシナリオ・観測・配布元が一致しません。")
                journey_measures.extend(journey["journeyMeasurements"])
                journey_cases.extend(journey["journeyCases"])
            travel.check_measurements(journey_measures)
            observed |= {
                "journeyCases": journey_cases,
                "journeyMeasurements": journey_measures,
                "journeyObservations": TRAVEL_OBSERVATIONS,
                "journeyBrowser": observed["browser"],
            }
            check_base_capability(observed)
        # 共同OFFは同じソース・別の合成DBの隔離工程。通常の180秒制限を延ばさない。
        joint = env | {
            "WIKI_DB": str(root / "joint.sqlite"),
            "WIKI_OBJECTS": str(root / "joint-objects"),
            "FUMITSUGI_NATIVE_GUIDE_ATOMIC": "0",
        }
        on = joint | {
            "FUMITSUGI_TEST_PORT": str(free_port()),
            "FUMITSUGI_APPROVAL_GRAPH_ENABLED": "1",
            "FUMITSUGI_NATIVE_SPREADSHEETS": "1",
        }
        with ExitStack() as stages:
            stages.enter_context(server_at(on, root / "joint-on.log"))
            off = joint | {
                "FUMITSUGI_TEST_PORT": str(free_port()),
                "FUMITSUGI_APPROVAL_GRAPH_ENABLED": "0",
                "FUMITSUGI_NATIVE_SPREADSHEETS": "0",
            }
            stages.enter_context(server_at(off, root / "joint-off.log"))
            observed |= observed_cases(
                JOINT_SCRIPT,
                joint
                | {
                    "FUMITSUGI_JOINT_ON_PORT": on["FUMITSUGI_TEST_PORT"],
                    "FUMITSUGI_JOINT_OFF_PORT": off["FUMITSUGI_TEST_PORT"],
                },
            )
        guide_images = hashes(root / "native-guides")
        if DIRECTORY.exists():
            raise ValueError("既存の隔離操作案内の証跡は上書きしません。")
        shutil.copytree(root / "native-guides", DIRECTORY)
        printed = print_hashes(root / "native-print")
        if PRINT_DIRECTORY.exists():
            raise ValueError("既存の隔離印刷の証跡を上書きしません。")
        shutil.copytree(root / "native-print", PRINT_DIRECTORY)
    if inventory(DIST) != before:
        raise ValueError("配布資材が検証中に変更されました。")
    report = observed | {
        "source": source,
        "input_attempt": int(os.environ.get("GITHUB_RUN_ATTEMPT", "1")),
        "distribution": fingerprint(before),
        "script": sha256(SCRIPT.read_bytes()).hexdigest(),
        "grid_script": sha256(GRID_SCRIPT.read_bytes()).hexdigest(),
        "guide_gap_script": sha256(GUIDE_GAP_SCRIPT.read_bytes()).hexdigest(),
        "guide_atomic_fixture": sha256(GUIDE_ATOMIC_FIXTURE.read_bytes()).hexdigest(),
        "joint_script": sha256(JOINT_SCRIPT.read_bytes()).hexdigest(),
        "border_script": sha256(BORDER_SCRIPT.read_bytes()).hexdigest(),
        "merge_script": sha256(MERGE_SCRIPT.read_bytes()).hexdigest(),
        "format_script": sha256(FORMAT_SCRIPT.read_bytes()).hexdigest(),
        "batch_script": sha256(BATCH_SCRIPT.read_bytes()).hexdigest(),
        "formula_script": sha256(FORMULA_SCRIPT.read_bytes()).hexdigest(),
        "formula_model": sha256(SHARED_FORMULA.read_bytes()).hexdigest(),
        "function_script": sha256(FUNCTION_SCRIPT.read_bytes()).hexdigest(),
        "function_model": sha256(SHARED_FUNCTIONS.read_bytes()).hexdigest(),
        "data_script": sha256(DATA_SCRIPT.read_bytes()).hexdigest(),
        "data_model": sha256(SHARED_TABLES.read_bytes()).hexdigest(),
        "pivot_script": sha256(PIVOT_SCRIPT.read_bytes()).hexdigest(),
        "pivot_model": sha256(SHARED_PIVOT.read_bytes()).hexdigest(),
        "chart_script": sha256(CHART_SCRIPT.read_bytes()).hexdigest(),
        "chart_model": sha256(SHARED_CHART.read_bytes()).hexdigest(),
        "review_script": sha256(REVIEW_SCRIPT.read_bytes()).hexdigest(),
        "review_runner": sha256(REVIEW_RUNNER.read_bytes()).hexdigest(),
        "review_model": sha256(REVIEW_MODEL.read_bytes()).hexdigest(),
        "evidence_script": sha256(EVIDENCE_SCRIPT.read_bytes()).hexdigest(),
        "evidence_runner": sha256(EVIDENCE_RUNNER.read_bytes()).hexdigest(),
        "evidence_model": sha256(EVIDENCE_MODEL.read_bytes()).hexdigest(),
        "display_model": sha256(SHARED_DISPLAY.read_bytes()).hexdigest(),
        "rules_script": sha256(RULES_SCRIPT.read_bytes()).hexdigest(),
        "rules_runner": sha256(RULES_RUNNER.read_bytes()).hexdigest(),
        "rules_model": sha256(SHARED_RULES.read_bytes()).hexdigest(),
        "sheets_script": sha256(SHEETS_SCRIPT.read_bytes()).hexdigest(),
        "sheets_runner": sha256(SHEETS_RUNNER.read_bytes()).hexdigest(),
        "layout_model": sha256(SHARED_LAYOUT.read_bytes()).hexdigest(),
        "workbook_model": sha256(SHARED_WORKBOOK.read_bytes()).hexdigest(),
        "import_script": sha256(IMPORT_SCRIPT.read_bytes()).hexdigest(),
        "import_runner": sha256(IMPORT_RUNNER.read_bytes()).hexdigest(),
        "import_fixture": sha256(IMPORT_FIXTURE.read_bytes()).hexdigest(),
        "import_model": sha256(SHARED_IMPORT.read_bytes()).hexdigest(),
        "portal": sha256(PORTAL.read_bytes()).hexdigest(),
        "lifecycle": sha256(LIFECYCLE.read_bytes()).hexdigest(),
        "journey_script": sha256(TRAVEL_SCRIPT.read_bytes()).hexdigest(),
        "journey_runner": sha256(TRAVEL_RUNNER.read_bytes()).hexdigest(),
        "journey_fixture": sha256(travel.FIXTURE.read_bytes()).hexdigest(),
        "journey_receipt": sha256(TRAVEL_RECEIPT.read_bytes()).hexdigest(),
        "perf_script": sha256(PERF_SCRIPT.read_bytes()).hexdigest(),
        "perf_runner": sha256(PERF_RUNNER.read_bytes()).hexdigest(),
        "perf_fixture": sha256(perf.FIXTURE.read_bytes()).hexdigest(),
        "perf_contract": sha256(perf.CONTRACT.read_bytes()).hexdigest(),
        "perf_model": sha256(SHARED_LIMITS.read_bytes()).hexdigest(),
        "export_script": sha256(EXPORT_SCRIPT.read_bytes()).hexdigest(),
        "export_runner": sha256(EXPORT_RUNNER.read_bytes()).hexdigest(),
        "export_fixture": sha256(EXPORT_FIXTURE.read_bytes()).hexdigest(),
        "export_model": sha256(SHARED_EXPORT.read_bytes()).hexdigest(),
        "emphasis_script": sha256(EMPHASIS_SCRIPT.read_bytes()).hexdigest(),
        "emphasis_runner": sha256(EMPHASIS_RUNNER.read_bytes()).hexdigest(),
        "scope": "isolated-synthetic-only",
        "feature_flag": "on-for-fixture",
        "guide_images": guide_images,
        "print_artifacts": printed,
        "guide_map": sha256(MAP.read_bytes()).hexdigest(),
        "guide_capture": sha256(CAPTURE.read_bytes()).hexdigest(),
    }
    check_report(report, source, before)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    perf.require_targets(report)
    return report


if __name__ == "__main__":
    from packages.tools.ci.provenance import identity

    result = run(identity())
    print(
        f"ネイティブ表計算専用の隔離Chromium試験 {len(result['cases']) + len(result['guideGapCases']) + len(result['jointCases']) + len(result['gridCases']) + len(result['borderCases']) + len(result['mergeCases']) + len(result['formatCases']) + len(result['batchCases']) + len(result['formulaCases']) + len(result['functionCases']) + len(result['dataCases']) + len(result['pivotCases']) + len(result['chartCases']) + len(result['reviewCases']) + len(result['evidenceCases']) + len(result['rulesCases']) + len(result['sheetCases']) + len(result['importCases']) + len(result['exportCases']) + len(result['emphasisCases']) + len(result['perfCases']) + len(result['journeyCases'])}/{len(CASES) + len(GUIDE_GAP_CASES) + len(JOINT_CASES) + len(GRID_CASES) + len(BORDER_CASES) + len(MERGE_CASES) + len(FORMAT_CASES) + len(BATCH_CASES) + len(FORMULA_CASES) + len(FUNCTION_CASES) + len(DATA_CASES) + len(PIVOT_CASES) + len(CHART_CASES) + len(REVIEW_CASES) + len(EVIDENCE_CASES) + len(RULES_CASES) + len(SHEETS_CASES) + len(IMPORT_CASES) + len(EXPORT_CASES) + len(EMPHASIS_CASES) + len(PERF_CASES) + len(TRAVEL_CASES)} 成功。本番の状態は同一版の配備記録で照合。"
    )
    print("\n".join(perf.markdown(result)))
    print("\n### 独立した旅費業務の実測結果")
    for row in result["journeyMeasurements"]:
        device = "Chromiumタッチ模擬（実機ではない）" if row["touchEmulated"] else "PC Chromium"
        print(
            f"- {row['case']} ({row['width']}px・{device})："
            f"{row['old']['total']:,} → {row['new']['total']:,}円、"
            f"{len(row['stages'])}局面。旧版・承認・実描画・引用・失効を確認。"
        )
