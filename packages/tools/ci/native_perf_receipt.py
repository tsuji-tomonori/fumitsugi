"""合法な表の実操作時間を算出し、初期候補や計測器付き時間と混同しない。"""

import json
import math
import re
from pathlib import Path

from packages.model.src.spreadsheet_limits import capacity

FIXTURE = Path("tests/e2e/native_perf_fixture.json")
CONTRACT = Path("tests/e2e/native_perf_contract.json")
WIDTHS = (1280, 768)
SCOPE = "normal-uninstrumented-legal-fixture"
CLOCK = "Chromium performance.now: commit click to dependent DOM and next animation frame"


def p95(values, count):
    """実サンプルをそのままnearest-rankで集計し、欠測・非有限・負値を拒否する。"""
    if (
        type(values) is not list
        or len(values) != count
        or any(type(value) not in (int, float) or not math.isfinite(value) or value <= 0 for value in values)
    ):
        raise ValueError("表計算の実時間が不足または不正です。")
    return sorted(values)[math.ceil(count * 0.95) - 1]


def contract(checkout=Path(".")):
    """実測母集団を固定fixtureと共通保存・計算上限の正本へ結ぶ。"""
    from packages.backend.src.spreadsheet import Workbook
    from packages.model.src import spreadsheet_limits as limits

    fixture = json.loads((checkout / FIXTURE).read_text())
    workbook = Workbook.model_validate(fixture)
    if len(fixture["tables"]) != 1 or len(fixture["tables"][0]["sheets"]) != 1:
        raise ValueError("表計算性能試験の固定表が不一致です。")
    sheet = fixture["tables"][0]["sheets"][0]
    caps = capacity()
    legal = {
        "rows": len(sheet["rows"]),
        "columns": len(sheet["columns"]),
        "storedCells": len(sheet["cells"]),
        "normalizedBytes": len(workbook.model_dump_json().encode("utf-8")),
    }
    if (
        not 1 <= legal["rows"] <= caps["rows"]
        or not 1 <= legal["columns"] <= caps["columns"]
        or legal["storedCells"] > caps["cells"]
        or legal["normalizedBytes"] > caps["workbook_bytes"]
    ):
        raise ValueError("表計算性能試験の固定表が保存上限を超えています。")
    formulas = {(cell["row"], cell["column"]): cell["formula"] for cell in sheet["cells"] if cell.get("formula")}
    if (
        (legal["rows"], legal["columns"]) != (limits.CANDIDATE_ROWS, limits.CANDIDATE_COLUMNS)
        or formulas != {(f"r{n}", "c3"): f"=B{n}*2" for n in range(2, limits.CANDIDATE_ROWS + 1)}
        or len(sheet.get("pivot_views", [])) != 1
        or len(fixture.get("chart_views", [])) != 1
        or fixture["chart_views"][0]["pivot"] != sheet["pivot_views"][0]["id"]
    ):
        raise ValueError("表計算性能試験の行列・式・集計・グラフが不一致です。")
    expected = {
        "scope": SCOPE,
        "clock": CLOCK,
        "candidate": {
            "rows": limits.CANDIDATE_ROWS,
            "columns": limits.CANDIDATE_COLUMNS,
            "admissible": True,
            "reason": "空欄を含む1,000行×20列。実セル3,000個、明細999行の式、部署別集計と棒グラフを保存。",
        },
        "legal_fixture": legal,
        "samples": limits.PERF_SAMPLES,
        "warmup": limits.PERF_WARMUP,
        "inputTarget": limits.CANDIDATE_INPUT_P95_MS,
        "derivedTarget": limits.CANDIDATE_DERIVED_P95_MS,
    }
    browser_contract = json.loads((checkout / CONTRACT).read_text())
    source_contract = {
        "samples": expected["samples"],
        "warmup": expected["warmup"],
        "inputTarget": expected["inputTarget"],
        "derivedTarget": expected["derivedTarget"],
        "originalRows": expected["candidate"]["rows"],
        "originalColumns": expected["candidate"]["columns"],
        **expected["legal_fixture"],
    }
    if (
        not isinstance(browser_contract, dict)
        or set(browser_contract) != set(source_contract)
        or any(
            type(browser_contract[key]) is not int or browser_contract[key] != value
            for key, value in source_contract.items()
        )
    ):
        raise ValueError("表計算性能試験のブラウザー契約と正本が不一致です。")
    return expected


def check_perf_measurements(measured, cases, browser, checkout=Path("."), *, operation=None):
    """通常版と分離したtrace版の生時間をそれぞれ再計算する。幅の省略は明示的な単一stageに限る。"""
    return _measurements(contract(checkout), measured, cases, browser, operation=operation)


def _measurements(expected, measured, cases, browser, *, operation=None):
    if not isinstance(browser, str) or not re.fullmatch(r"Chromium [0-9]+(?:\.[0-9]+){3}", browser):
        raise ValueError("表計算性能試験のブラウザー版が不正です。")
    if operation not in (None, "input", "derived", "recovery"):
        raise ValueError("表計算性能試験の計測範囲が不一致です。")
    operations = ("input", "derived") if operation is None else () if operation == "recovery" else (operation,)
    widths = tuple(width for width in WIDTHS if f"perf-{width}" in cases)
    if (
        not widths
        or cases != [f"perf-{width}" for width in widths]
        or operation is not None
        and len(widths) != 1
        or type(measured) is not list
        or len(measured) != len(widths)
    ):
        raise ValueError("表計算性能試験の実ブラウザー幅が不足しています。")
    allow = {
        "case",
        "width",
        "height",
        "candidateOriginalAdmissible",
        "rows",
        "columns",
        "storedCells",
        "normalizedBytes",
        "browser",
        "cpu",
        "parallelism",
    }
    allow.update(name for kind in operations for name in (kind, kind + "P95"))
    allow.add("thresholdMetWithinLegalFixture" if operation is None else "operation")
    if operation in (None, "recovery"):
        allow.add("timeoutRecovery")
    for width, receipt in zip(widths, measured, strict=True):
        legal = expected["legal_fixture"]
        if (
            not isinstance(receipt, dict)
            or set(receipt) != allow
            or receipt["case"] != f"perf-{width}"
            or type(receipt["width"]) is not int
            or receipt["width"] != width
            or type(receipt["height"]) is not int
            or receipt["height"] != (1000 if width == 1280 else 1024)
            or receipt["browser"] != browser.removeprefix("Chromium ")
            or not isinstance(receipt["cpu"], str)
            or receipt["cpu"].strip().lower() in ("", "unknown")
            or not re.fullmatch(r"[A-Za-z0-9 ()@._+:/,-]{1,160}", receipt["cpu"])
            or re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", receipt["cpu"])
            or type(receipt["parallelism"]) is not int
            or not 1 <= receipt["parallelism"] <= 1024
            or any(type(receipt[name]) is not int or receipt[name] != value for name, value in legal.items())
        ):
            raise ValueError("表計算性能試験の幅・fixture・CPU・配布環境が不一致です。")
        if operation in (None, "recovery"):
            # Compare canonical JSON as well as structure: bool/float must not pass as integer.
            expected_recovery = {
                "before": {"status": 504, "generation": None},
                "after": {"status": 504, "generation": 1},
                "retryAttempts": 7,
                "retryStatus": 200,
                "finalGeneration": 1,
            }
            if json.dumps(receipt["timeoutRecovery"], sort_keys=True) != json.dumps(
                expected_recovery, sort_keys=True
            ):
                raise ValueError("表計算のHTTP 504復帰・確定世代の実観測が不一致です。")
        statistics = {kind: p95(receipt[kind], expected["samples"]) for kind in operations}
        if (
            any(
                type(receipt[kind + "P95"]) not in (int, float) or receipt[kind + "P95"] != measured_p95
                for kind, measured_p95 in statistics.items()
            )
            or type(receipt["candidateOriginalAdmissible"]) is not bool
            or receipt["candidateOriginalAdmissible"] != expected["candidate"]["admissible"]
        ):
            raise ValueError("表計算性能試験のp95・判定が実サンプルと不一致です。")
        if operation is None:
            if type(receipt["thresholdMetWithinLegalFixture"]) is not bool or receipt[
                "thresholdMetWithinLegalFixture"
            ] != (
                statistics["input"] <= expected["inputTarget"]
                and statistics["derived"] <= expected["derivedTarget"]
            ):
                raise ValueError("表計算性能試験のp95・判定が実サンプルと不一致です。")
        elif receipt["operation"] != operation:
            raise ValueError("表計算性能試験の計測範囲が不一致です。")
    return measured


def check(report, checkout=Path(".")):
    """通常実測30回×2操作×2幅を再計算。未達は失敗値のまま保持する。"""
    return _check(contract(checkout), report)


def _check(expected, report):
    if report.get("perfContract") != expected:
        raise ValueError("表計算性能試験の母集団・閾値・時計が不一致です。")
    return _measurements(
        expected, report["perfMeasurements"], [f"perf-{width}" for width in WIDTHS], report["browser"]
    )


def stage_checker(checkout, baseline):
    """一回の集約で固定表と通常版を検証し、各計測工程の生時間は個別に照合する。"""
    expected = contract(checkout)
    if baseline is not None:
        _check(expected, baseline)

    def check_trace(measured, case, browser, operation):
        return _measurements(expected, measured, [case], browser, operation=operation)

    return check_trace


def require_targets(report, checkout=Path(".")):
    """計測器なしの試験で両幅の応答時間を検査する。"""
    for row in check(report, checkout):
        if not row["thresholdMetWithinLegalFixture"]:
            raise ValueError(
                f"表計算の応答時間が基準を超過しました。幅{row['width']}、"
                f"入力{row['inputP95']:.1f}ms、集計とグラフ{row['derivedP95']:.1f}ms"
            )


def markdown(report, checkout=Path(".")):
    """合法な表の実測値と候補未適格・目標未達を別々に表示する。"""
    expected = contract(checkout)
    measured = _check(expected, report)
    lines = [
        "",
        "### 表計算の応答時間（隔離Chromium・計測器なし）",
        expected["candidate"]["reason"] + f"正規化後{expected['legal_fixture']['normalizedBytes']:,}バイト。",
        "",
        "| 幅 | 入力p95(ms) | 派生p95(ms) | 入力目標 | 派生目標 |",
        "| --- | ---: | ---: | --- | --- |",
    ]
    for row in measured:
        input_result = "達成" if row["inputP95"] <= expected["inputTarget"] else "未達"
        derived_result = "達成" if row["derivedP95"] <= expected["derivedTarget"] else "未達"
        lines.append(
            f"| {row['width']} | {row['inputP95']:.1f} | {row['derivedP95']:.1f} | "
            f"{input_result} ({expected['inputTarget']}ms) | {derived_result} ({expected['derivedTarget']}ms) |"
        )
    lines.extend(
        [
            "",
            "3回の準備後、各幅・各処理30回の実時間からnearest-rank p95を算出。"
            "PC幅とタッチ操作のタブレット相当幅を同じChromiumで測定。実機は未測定。",
        ]
    )
    return lines
