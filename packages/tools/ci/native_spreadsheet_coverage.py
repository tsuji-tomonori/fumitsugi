"""表計算有効の隔離Chromium内のPythonを、従来の無効版計測と別に計測する。"""

import argparse
import json
import os
import re
import subprocess
import tempfile
import time
import tomllib
from hashlib import sha256
from pathlib import Path

from packages.tools.build_frontend import DIST, SHARED_MODELS, inventory
from packages.tools.ci import browser_coverage, native_perf_receipt, native_travel_receipt
from packages.tools.ci import native_spreadsheet_browser as native
from packages.tools.testing.frontend_coverage_report import combine, verify_checkout

REPORT = Path("build/evidence/native-spreadsheet-coverage.json")
BASE = {
    "base-editor",
    "base-reader",
    "grid-1280",
    "grid-390",
    "grid-320",
    "grid-permission-restore",
    "guide-gaps-editor",
    "guide-gaps-reader",
    "guide-managed-delete-readback",
}


def family(name, *, second_reload=False, reader_reload=False):
    phases = {f"{name}-{width}-{phase}" for width in (1280, 320) for phase in ("edited", "final")}
    phases.add(f"{name}-1280-reader")
    if second_reload:
        phases.add(f"{name}-1280-saved")
    if reader_reload:
        phases.add(f"{name}-1280-reader-reloaded")
    return phases


# Trace each half in its own browser run; both halves still execute the full
# business journey and independently validate all 18 observations.
TRAVEL_SEGMENTS = {
    "before": native_travel_receipt.STAGES[:8],
    "after": native_travel_receipt.STAGES[8:],
}
TRAVEL_STAGES = {
    f"{case}-{segment}": {case + "-" + (device if phase == "device" else phase) for phase in phases}
    for case, device in zip(native_travel_receipt.CASES, ("pc-focus", "touch-ime"), strict=True)
    for segment, phases in TRAVEL_SEGMENTS.items()
}
PHASES = {
    **TRAVEL_STAGES,
    "base": BASE,
    "bounds": {"grid-input-bounds-1280", "grid-input-bounds-390", "grid-paste-bounds-1280"},
    "border": family("border"),
    "merge": family("merge"),
    "format": family("format"),
    "batch": family("batch", second_reload=True),
    "formula": family("formula", second_reload=True),
    "functions": family("functions", second_reload=True, reader_reload=True),
    **{
        f"perf-{width}-{operation}": {f"perf-{width}-{phase}" for phase in phases}
        for width in native_perf_receipt.WIDTHS
        for operation, phases in (
            ("input", ("queue", "input")),
            ("derived", ("derived",)),
            ("recovery", ("retry", "concurrent")),
        )
    },
    **{
        f"export-{width}": {
            f"export-{width}-{phase}" for phase in ("preview", "formats", "print", "chart", "stale", "revoked")
        }
        for width in (1280, 320)
    },
    **{
        f"import-{width}": {
            f"import-{width}-{phase}"
            for phase in ("corrupt", "preview", "accepted", "csv-cancel", "submitted", "reader")
        }
        for width in (1280, 320)
    },
    **{
        f"sheets-{width}": {
            f"sheets-{width}-{phase}"
            for phase in ("add", "reference", "layout", "pivot", "recalc", "chart", "submitted", "reader")
        }
        for width in (1280, 320)
    },
    **{
        f"rules-{width}": {
            f"rules-{width}-{phase}"
            for phase in (
                "validation",
                "warn",
                "format",
                "protected",
                "unlocked",
                "save-refused",
                "submitted",
                "reader",
            )
        }
        for width in (1280, 320)
    },
    **{
        f"evidence-{width}": {
            f"evidence-{width}-{phase}" for phase in ("cell", "chart", "pivot", "stale", "revoked")
        }
        for width in (1280, 320)
    },
    **{
        f"review-{width}": {
            f"review-{width}-{phase}" for phase in ("submitted", "rejected", "approved", "archive")
        }
        for width in (1280, 320)
    },
    "chart": {
        f"chart-{width}-{phase}"
        for width in (1280, 320)
        for phase in ("edited", "reader", "reader-reloaded", "final")
    },
    "pivot": {
        f"pivot-{width}-{phase}"
        for width in (1280, 320)
        for phase in ("edited", "reader", "reader-reloaded", "source-restore", "final")
    },
    "data": {
        f"data-{width}-{phase}"
        for width in (1280, 320)
        for phase in ("edited", "reader", "reader-reloaded", "final")
    },
}
# Each runner has its own isolated DB and Chromium. Keep the three explicit groups
# balanced by the historical independent stage timings, not by reducing scope.
PARTS = {
    "a": {
        "base",
        "bounds",
        "pivot",
        "chart",
        "rules-1280",
        "review-1280",
        "evidence-1280",
        "sheets-1280",
        "import-1280",
        "export-1280",
        "travel-parent-before",
        "travel-parent-after",
    },
    "b": {
        "border",
        "merge",
        "format",
        "batch",
        "formula",
        "functions",
        "data",
        "rules-320",
        "review-320",
        "evidence-320",
        "sheets-320",
        "import-320",
        "export-320",
        "travel-independent-before",
        "travel-independent-after",
    },
    "c": {
        f"perf-{width}-{operation}"
        for width in native_perf_receipt.WIDTHS
        for operation in ("input", "derived", "recovery")
    },
}


def partition(part=None):
    if (
        set(PARTS) != {"a", "b", "c"}
        or not all(PARTS.values())
        or set.union(*PARTS.values()) != PHASES.keys()
        or len(set.union(*PARTS.values())) != sum(map(len, PARTS.values()))
        or len(set.union(*PHASES.values())) != sum(map(len, PHASES.values()))
        or part is not None
        and part not in PARTS
    ):
        raise ValueError("表計算の分割工程に欠落・重複または不正な局面があります。")
    return set(PHASES) if part is None else PARTS[part]


OBSERVATIONS = {
    "base": {"capability", "guideGapCases", "gridCases", "cases", "http", "gridObservations"},
    **{
        name: {name + "Cases", name + "Observations"} for name in ("border", "merge", "format", "batch", "formula")
    },
}
OBSERVATIONS["functions"] = {"functionCases", "functionObservations"}
OBSERVATIONS["data"] = {"dataCases", "dataObservations"}
OBSERVATIONS["pivot"] = {"pivotCases", "pivotObservations"}
OBSERVATIONS["chart"] = {"chartCases", "chartObservations", "chartPresentation"}
for width in (1280, 320):
    OBSERVATIONS[f"review-{width}"] = {"reviewCases", "reviewObservations", "reviewBrowser"}
    OBSERVATIONS[f"export-{width}"] = {"exportCases", "exportObservations", "exportBrowser"}
    OBSERVATIONS[f"import-{width}"] = {"importCases", "importObservations", "importBrowser"}
    OBSERVATIONS[f"sheets-{width}"] = {"sheetCases", "sheetObservations", "sheetBrowser"}
    OBSERVATIONS[f"rules-{width}"] = {"rulesCases", "rulesObservations", "rulesBrowser"}
    OBSERVATIONS[f"evidence-{width}"] = {"evidenceCases", "evidenceObservations", "evidenceBrowser"}
PERF_TRACE_SCOPE = "instrumented-not-production-p95"
TRAVEL_RAW_KEYS = {"journeyMeasurements", "journeyTraceSegment"}
for stage in TRAVEL_STAGES:
    OBSERVATIONS[stage] = {"journeyCases", "journeyObservations", "journeyBrowser"} | TRAVEL_RAW_KEYS
PERF_RAW_KEYS = {"perfTraceMeasurements", "perfTimingScope", "perfTraceOperation"}
for width in native_perf_receipt.WIDTHS:
    for operation in ("input", "derived", "recovery"):
        OBSERVATIONS[f"perf-{width}-{operation}"] = {
            "perfCases",
            "perfObservations",
            "perfBrowser",
        } | PERF_RAW_KEYS
OBSERVATIONS["bounds"] = {"gridCases", "gridObservations"}
COMMON = {"browser", "externalRequests", "pageErrors"}
# Validated formula input must reach the real write, not merely be read. Export must
# reach the field-specific failure in the no-consent branch before any download.
FORMULA_COMMIT = 'self.grid.write(text, kind="formula")'
EXPORT_ACK_REJECTION = 'input_error(self.node("ack"), "プレビューの変換内容を確認し、同意してください。")'
ANCHORS = {
    "base-editor": {
        "Markdown表の変換": ("native_table_ui.py", "text = replace_table(source(), candidate, table)"),
        "変換取消": ("native_table_ui.py", 'message("変換を取り消しました。本文を変更していません。")'),
        "操作を戻す": ("native_table_ui.py", "save_state(text, data, remember=False)"),
    },
    "border": {
        "罫線の確定": (
            "native_grid_ui.py",
            'self.grid.borders(mode, self.pen_value() if mode != "none" else None)',
        )
    },
    "merge": {"結合の確定": ("native_grid_ui.py", "self.grid.merge(mode, center, confirmed=True)")},
    "format": {"書式の確定": ("native_grid_ui.py", "self.grid.format(self.format_patch())")},
    "batch": {"TSVの値貼付": ("native_grid_ui.py", 'self.grid.paste_range(data, "values")')},
    "formula": {
        "数式の確定": (
            "native_grid_ui.py",
            FORMULA_COMMIT,
        )
    },
    "data": {
        "明細の並べ替え": (
            "native_data_ui.py",
            'self.current_grid().sort_named(self.selected()["id"], keys, temporary=self.temporary)',
        ),
        "明細行の追加": ("native_data_ui.py", 'self.current_grid().append_named(self.selected()["id"])'),
        "明細の絞り込み": (
            "native_data_ui.py",
            'self.current_grid().filter_named(item["id"], cond, temporary=self.temporary)',
        ),
    },
    "chart": {
        "グラフの確定": ("native_chart_ui.py", 'self.status("グラフを反映しました。")'),
        "SVG図形の描画": ("native_chart_ui.py", 'svg_node(node, "title", {}, label)'),
        "元データを集計": (
            "spreadsheet_chart.py",
            'return {"items": items, "series": chart["series"], "warnings": sorted(set(issues))}',
        ),
    },
    "pivot": {
        "集計の確定": ("native_pivot_ui.py", "self.grid().save_pivot(config)"),
        "根拠明細の集計": ("spreadsheet_pivot.py", 'included.append(sheet["rows"][r]["id"])'),
    },
    "functions": {
        "関数の確定": (
            "native_grid_ui.py",
            FORMULA_COMMIT,
        ),
        "関数の評価": ("spreadsheet_functions.py", "spec = FUNCTIONS[name]"),
    },
}


# draw_tableの通常セル値を実際に描画する分岐。装飾文字列用helperのspanは別の観測位置。
PUBLIC_CELL_DRAW = "                                        t.span(text)"
# 集計scopeが同じ場合も異なる場合も、確定したピボット行列をグラフへ渡す位置。
PIVOT_SOURCE_SHEET = 'candidate["source_sheet"] = source["id"]'
PIVOT_CHART_ROWS = 'return field_ids, result["headers"], matrix'

TRAVEL_ANCHORS = {
    "markdown-convert": {
        "Markdown候補を作成": ("native_table_ui.py", "table = from_markdown(doc, name, candidate, numbers)"),
        "変換を確定": ("native_table_ui.py", "text = replace_table(source(), candidate, table)"),
    },
    "borders": {
        "罫線を確定": (
            "native_grid_ui.py",
            'self.grid.borders(mode, self.pen_value() if mode != "none" else None)',
        )
    },
    "merge-title": {
        "結合セルを保存": ("native_merges.py", 'result.setdefault("merges", []).append(record_for(result, rect))')
    },
    "formula-copy": {
        "式を確定": ("native_grid_ui.py", FORMULA_COMMIT),
        "相対参照の連続入力": (
            "native_grid.py",
            "changed = native_batch.fill(self.sheet, self.bounds, direction, count, series)",
        ),
    },
    "pivot-preview": {
        "根拠明細を集計": ("spreadsheet_pivot.py", 'included.append(sheet["rows"][r]["id"])'),
        "集計を保存": ("native_pivot_ui.py", "self.grid().save_pivot(config)"),
    },
    "chart-preview": {
        "グラフの実プレビュー": ("native_chart_ui.py", 'raw_chart(self.node("preview"), self.book(), chart)'),
        "グラフを保存": ("native_chart_ui.py", "self.save(text, result)"),
    },
    "personal-draft": {
        "個人下書きを実保存": ("pages/workspace.py", 'saved = await personal_request(settings["id"], body)')
    },
    "initial-published": {
        "公開表の描画": ("native_table_ui.py", PUBLIC_CELL_DRAW),
        "実グラフの描画": ("native_chart_ui.py", "t.title(label, xmlns=SVG)"),
    },
    "pc-focus": {
        "セル選択をフォーカス": ("native_grid_ui.py", "event.target.focus()"),
        "変更した入力を確定": ("native_grid_ui.py", "self.grid.write(text, kind=kind)"),
    },
    "touch-ime": {
        "セルのタッチ選択": ("native_grid_ui.py", "event.target.focus()"),
        "IME変換中の確定を回避": ("native_grid_ui.py", "if self.composing or event.isComposing:"),
    },
    "pending-old": {
        "公開表の描画": ("native_table_ui.py", PUBLIC_CELL_DRAW),
        "実グラフの描画": ("native_chart_ui.py", "t.title(label, xmlns=SVG)"),
    },
    "reject-diff": {
        "承認差分を描画": (
            "components/publication_review.py",
            'with t.details(data_native_change=change["kind"]):',
        ),
        "差し戻し確定": ("pages/workspace.py", 'reason = None if accept else value("vote-reason").strip()'),
    },
    "rejected-old": {
        "公開表の描画": ("native_table_ui.py", PUBLIC_CELL_DRAW),
        "実グラフの描画": ("native_chart_ui.py", "t.title(label, xmlns=SVG)"),
    },
    "approve-diff": {
        "承認差分を描画": (
            "components/publication_review.py",
            'with t.details(data_native_change=change["kind"]):',
        ),
        "承認確定": ("pages/workspace.py", 'reason = None if accept else value("vote-reason").strip()'),
    },
    "updated-published": {
        "公開表の描画": ("native_table_ui.py", PUBLIC_CELL_DRAW),
        "実グラフの描画": ("native_chart_ui.py", "t.title(label, xmlns=SVG)"),
    },
    "search-current": {"公開版検索結果を実表示": ("components/shell.py", "show_options(items + found, message)")},
    "exact-citation": {
        "実引用版へ遷移": ("actions/reader_ai.py", "if not await visit(target, citation=True)"),
        "引用セルを強調": ("actions/reader_ai.py", 'state["reader_native"] = ref'),
    },
    "pivot-citation": {"AIから総計を引用": ("actions/reader_ai.py", 'state["reader_native"] = ref')},
    "pivot-search": {
        "検索結果を文書別に表示": ("components/ui.py", 'grouped.setdefault(hit["document"], hit)'),
        "検索から総計を引用": ("actions/reader_ai.py", 'state["reader_native"] = ref'),
    },
    "old-archive": {
        "固定旧版履歴を取得": (
            "pages/workspace.py",
            'state["history_detail"] = await request("documents/" + key + "/versions/" + revision)',
        )
    },
    "immediate-published": {"公開表の描画": ("native_table_ui.py", PUBLIC_CELL_DRAW)},
}


def expected_anchors(phase):
    if phase.startswith("travel-"):
        return TRAVEL_ANCHORS[phase.split("-", 2)[2]]
    if phase.startswith("perf-"):
        if phase.endswith("-queue"):
            return {
                "計算中断時に入力保持": (
                    "native_grid_ui.py",
                    'self.message("計算を中断しました。入力を保持しています。再試行できます。")',
                ),
                "旧入力の競合時に新入力保持": (
                    "native_grid_ui.py",
                    'raise ValueError("計算前に入力が変わりました。新しい入力を保持しています。再試行してください。")',
                ),
            }
        if phase.endswith("-input"):
            return {
                "実セル入力を確定": ("native_grid_ui.py", "self.grid.write(text, kind=kind)"),
                "更新値を既存DOMへ反映": (
                    "native_grid_ui.py",
                    "self.rendered_values[pos] = (element, item, derived)",
                ),
            }
        if phase.endswith("-derived"):
            return {
                "更新グラフを実描画": (
                    "native_grid_ui.py",
                    'self.chart_preview(node("grid-live-charts"), self.grid.table)',
                )
            }
        if phase.endswith("-retry"):
            return {
                "同じ要求IDの再送": (
                    "pages/workspace.py",
                    'if candidate == {k: v for k, v in prior.items() if k not in ("generation", "retry_id")}:',
                )
            }
        if phase.endswith("-concurrent"):
            return {
                "保存応答中の次の変更を保持": (
                    "pages/workspace.py",
                    'notify("下書きは保存されました。保存中に変更した入力は未保存のままこの画面に保持しています。")',
                )
            }
    if phase.startswith("export-"):
        if phase.endswith("-preview"):
            return {
                "公開版の再照会": ("apis/session.py", 'options["cache"] = "no-store"'),
                "非表示・未選択範囲を除外": (
                    "spreadsheet_export.py",
                    "rows, cols = visible_coords(sheet, bounds, columns)",
                ),
                "同意のない出力を拒否": (
                    "native_export_ui.py",
                    EXPORT_ACK_REJECTION,
                ),
            }
        if phase.endswith("-formats"):
            return {
                "Excelの原本バイトを生成": ("spreadsheet_export.py", "return stream.getvalue()"),
                "CSV式注入を保護": ("spreadsheet_export.py", 'return "\'" + raw'),
                "CSV文字コードを適用": (
                    "spreadsheet_export.py",
                    'return target.getvalue().encode(encoding, errors="strict")',
                ),
            }
        if phase.endswith("-print"):
            return {
                "改ページの見出しを繰り返す": ("spreadsheet_export.py", "body.insert(0, 0)"),
                "実ブラウザー印刷を開始": ("native_export_ui.py", "window.print()"),
            }
        if phase.endswith("-chart"):
            return {
                "画像原本を生成": ("spreadsheet_export.py", 'elt(root, "title", text=chart["title"])'),
                "実SVGのZIP格納": ("native_export_ui.py", 'zip_.writestr(f"chart-{i}.svg", svg_bytes(chart))'),
            }
        if phase.endswith("-stale"):
            return {
                "旧版を再照会": ("apis/session.py", 'options["cache"] = "no-store"'),
                "旧版の出力を拒否": (
                    "native_export_ui.py",
                    'self.status(str(exc) or "取得できません。文書を開き直してください。")',
                ),
            }
        if phase.endswith("-revoked"):
            return {
                "失効時を再照会": ("apis/session.py", 'options["cache"] = "no-store"'),
                "再読込後の出力を拒否": (
                    "native_export_ui.py",
                    'self.status(str(exc) or "取得できません。文書を開き直してください。")',
                ),
            }
    if phase.startswith("import-"):
        if phase.endswith("-corrupt"):
            return {
                "破損ファイルの拒否": (
                    "native_import_ui.py",
                    'self.status(str(exc) or "ファイルを解析できません。")',
                )
            }
        if phase.endswith("-preview"):
            return {
                "実Excelの値と損失の変換": ("spreadsheet_import.py", "return candidate(sheet, issues, blocked)"),
                "全セルの値をプレビュー": (
                    "native_import_ui.py",
                    'self.node("preview").textContent = "\\n".join(lines)',
                ),
            }
        if phase.endswith("-accepted"):
            return {
                "未同意で変換を拒否": (
                    "spreadsheet_import.py",
                    'raise ValueError("未対応項目と値の変換を確認し、同意または中止してください。")',
                ),
                "同意後に新しい表を挿入": ("native_import_ui.py", "self.insert(table)"),
            }
        if phase.endswith("-csv-cancel"):
            return {
                "CSVの型と値を確定": ("spreadsheet_import.py", "return candidate(sheet, issues)"),
                "取消時の原本保持": (
                    "native_import_ui.py",
                    'self.status("取り込みを取り消しました。本文と添付は変更していません。")',
                ),
            }
        if phase.endswith("-submitted"):
            return {
                "取込表の容量上限": ("native_table_ui.py", "check_workbook_size(placed)"),
                "公開申請を実行": (
                    "pages/workspace.py",
                    'notify("公開申請中…" if state["view"].get("publication_plan") else "即時公開中…")',
                ),
            }
        if phase.endswith("-reader"):
            return {
                "承認済み表の表示": (
                    "native_table_ui.py",
                    'with t.div(classes="table-scroll native-table", tabindex="0", data_native_table=table["id"]):',
                )
            }
    if phase.startswith("sheets-"):
        if phase.endswith("-add"):
            return {
                "シートを追加": (
                    "native_grid.py",
                    "self.replace_layout(layout_engine.add(self.table, identifier, name, rows, columns), identifier)",
                ),
                "シート配置を初期化": (
                    "spreadsheet_layout.py",
                    'changed.update(layout_version=1, initial_sheet=changed["sheets"][0]["id"])',
                ),
            }
        if phase.endswith("-reference"):
            return {
                "名前付き範囲参照": (
                    "native_grid_ui.py",
                    'text = engine.qualified_address(source["name"], target, True)',
                ),
                "別シートの範囲を評価": (
                    "spreadsheet_workbook.py",
                    'return calc.evaluate(("range", formula.address(r1, c1), formula.address(r2, c2)))',
                ),
                "改名した数式参照を更新": (
                    "native_grid.py",
                    "changed = layout_engine.rename(self.table, identifier, name)",
                ),
            }
        if phase.endswith("-layout"):
            return {
                "シートを表示・非表示": (
                    "native_grid_ui.py",
                    'self.grid.sheet_hide(not self.grid.sheet.get("hidden"))',
                ),
                "削除確認の実操作": (
                    "native_grid_ui.py",
                    'self.grid.sheet_delete(self.chart_refs(self.grid.table["id"], self.sheet_removal))',
                ),
                "初期表示シートを選択": (
                    "native_grid.py",
                    "self.replace_layout(layout_engine.initial(self.table, identifier), identifier)",
                ),
            }
        if phase.endswith("-pivot"):
            return {
                "範囲外の参照を拒否": (
                    "native_pivot_ui.py",
                    'raise ValueError("集計元シートの範囲を確認してください。")',
                ),
                "別シートを集計元に設定": ("native_pivot_ui.py", PIVOT_SOURCE_SHEET),
                "集計定義を確定": ("native_pivot_ui.py", "self.grid().save_pivot(config)"),
            }
        if phase.endswith("-recalc"):
            return {
                "参照中のシート削除を拒否": (
                    "native_grid.py",
                    'raise ValueError("集計元のシートは参照するピボットを変更してから削除してください。")',
                ),
                "別シートの式を再計算": ("spreadsheet_workbook.py", 'calc.cells[pos]["result"] = results[pos]'),
            }
        if phase.endswith("-chart"):
            return {
                "異なるシートのピボットを描画": (
                    "spreadsheet_chart.py",
                    PIVOT_CHART_ROWS,
                ),
                "名前付き明細をグラフへ接続": (
                    "spreadsheet_chart.py",
                    'rect = data.table(sheet, chart["named"])["range"] if chart.get("named") else chart["range"]',
                ),
                "グラフの実値を取得": ("native_chart_ui.py", 'append(parent, "h4", chart["title"])'),
                "グラフを本文に確定": ("native_chart_ui.py", "self.save(text, result)"),
            }
        if phase.endswith("-submitted"):
            return {
                "全シート版を公開申請": (
                    "pages/workspace.py",
                    'notify("公開申請中…" if state["view"].get("publication_plan") else "即時公開中…")',
                ),
                "本文内シート切替を描画": (
                    "native_inline_ui.py",
                    'tabs = append(block, "div", aria_label="表のシートタブ",',
                ),
            }
        if phase.endswith("-reader"):
            return {
                "公開版シート切替": (
                    "native_table_ui.py",
                    'pane.hidden = str(pane.getAttribute("data-reader-sheet-view")) != identifier',
                )
            }
    if phase.startswith("rules-"):
        if phase.endswith("-validation"):
            return {
                "違反候補の検査": ("native_grid.py", "rule_engine.check_edit(self.sheet, sheet, attempted)"),
                "実入力位置を照合": ("spreadsheet_rules.py", "changed.add(data.cell_address(rm[r], cm[c]))"),
            }
        if phase.endswith("-warn"):
            return {
                "入力規則を設定": ("native_rule_ui.py", "saved = self.grid().rule_set(group, config, current)"),
                "警告の表示文生成": ("spreadsheet_rules.py", 'return "、".join('),
            }
        if phase.endswith("-format"):
            return {
                "条件書式の描画": (
                    "native_grid_ui.py",
                    "append_decorations(cell, overlay.get((ar, ac), {}), add)",
                ),
                "データバーの算定": (
                    "spreadsheet_rules.py",
                    'target["bar"] = round(abs(value["value"]) * 100 / maximum, 2) if maximum else 0',
                ),
            }
        if phase.endswith("-protected"):
            return {
                "保護セルを含む操作を拒否": (
                    "native_grid.py",
                    'raise ValueError("保護セルを含む操作は実行できません。解除してから操作してください。")',
                )
            }
        if phase.endswith("-unlocked"):
            return {
                "明示的な解除操作": (
                    "native_rule_ui.py",
                    'self.grid().rule_remove(self.group(), text("existing"))',
                ),
                "解除履歴を保存": ("native_grid.py", 'target.setdefault("removed_rules", []).append(identifier)'),
            }
        if phase.endswith("-save-refused"):
            return {
                "作業版の保存要求": (
                    "pages/workspace.py",
                    'saved = await request("documents/" + key + "/personal-draft", "PUT", body)',
                ),
                "保存時の応答を確認": ("apis/session.py", 'message = (await response.json())["detail"]'),
            }
        if phase.endswith("-submitted"):
            return {
                "作業版の規則を再描画": ("native_inline_ui.py", "overlay = rule_engine.appearance(sheet)"),
                "公開申請の実行": (
                    "pages/workspace.py",
                    'notify("公開申請中…" if state["view"].get("publication_plan") else "即時公開中…")',
                ),
            }
        if phase.endswith("-reader"):
            return {
                "公開版の条件書式描画": ("native_table_ui.py", "draw_decorations(overlay.get((ar, ac), {}))"),
                "公開版のデータバー算定": (
                    "spreadsheet_rules.py",
                    'target["bar"] = round(abs(value["value"]) * 100 / maximum, 2) if maximum else 0',
                ),
            }
    if phase.startswith("evidence-"):
        if phase.endswith("-cell"):
            return {
                "セル根拠の引用": ("actions/reader_ai.py", 'state["reader_native"] = ref'),
                "通貨書式を適用": (
                    "spreadsheet_display.py",
                    'result = {"JPY": "¥", "USD": "$", "EUR": "€", "GBP": "£"}[parts[1]] + result',
                ),
                "セルの描画": ("native_table_ui.py", PUBLIC_CELL_DRAW),
            }
        if phase.endswith("-chart"):
            return {
                "グラフ根拠の引用": ("actions/reader_ai.py", 'state["reader_native"] = ref'),
                "系列値の描画": ("native_chart_ui.py", 't.td("欠測" if value is None else str(value), **quote)'),
            }
        if phase.endswith("-pivot"):
            return {
                "集計根拠の引用": ("actions/reader_ai.py", 'state["reader_native"] = ref'),
                "根拠明細の集計": ("spreadsheet_pivot.py", 'included.append(sheet["rows"][r]["id"])'),
            }
        if phase.endswith(("-stale", "-revoked")):
            return {
                "旧版引用を拒否": (
                    "actions/reader_ai.py",
                    'state.update(message="引用した版を参照できません。別の版への切り替えは行いません。", error=True)',
                ),
                "失効スニペットを消去": ("runtime/reader_state.py", "turn.update(result=None, unavailable=True)"),
            }
    if phase.startswith("review-"):
        if phase.endswith("-submitted"):
            return {
                "数式の確定": (
                    "native_grid_ui.py",
                    FORMULA_COMMIT,
                ),
                "公開申請の実行": (
                    "pages/workspace.py",
                    'notify("公開申請中…" if state["view"].get("publication_plan") else "即時公開中…")',
                ),
            }
        if phase.endswith(("-rejected", "-approved")):
            return {
                "表計算差分を確認": (
                    "components/publication_review.py",
                    'with t.details(data_native_change=change["kind"]):',
                ),
                "承認・差戻し操作": (
                    "pages/workspace.py",
                    'reason = None if accept else value("vote-reason").strip()',
                ),
            }
        if phase.endswith("-archive"):
            return {
                "固定公開版履歴の実取得": (
                    "pages/workspace.py",
                    'state["history_detail"] = await request("documents/" + key + "/versions/" + revision)',
                )
            }
    if phase == "base-editor":
        return ANCHORS[phase]
    if phase.endswith("-edited"):
        return ANCHORS[phase.split("-")[0]]
    if phase.startswith("grid-input-bounds"):
        return {"行列の境界操作": ("native_grid_ui.py", "self.grid.structure(axis, action)")}
    if phase == "grid-paste-bounds-1280":
        return {
            "TSVの値貼付": ("native_grid_ui.py", 'self.grid.paste_range(data, "values")'),
            "容量超過を拒否": ("native_batch.py", 'raise ValueError("貼り付けるデータは100KB以内です。")'),
            "入力範囲超過を拒否": ("native_batch.py", 'raise ValueError("貼り付ける行列数の上限です。")'),
        }
    if phase.startswith("grid-"):
        return {
            "セル入力の確定": (
                "native_grid_ui.py",
                "self.grid.write(text, kind=kind)",
            )
        }
    if phase == "guide-gaps-editor":
        return {
            "表配置の削除": (
                "native_table_ui.py",
                'save_state(*change_table(source(), current, str(element("native-existing").value), "delete"))',
            )
        }
    if phase.startswith("data-") and phase.endswith("-reader"):
        return {
            "閲覧時のみ並べ替え": (
                "native_data_ui.py",
                'self.current_grid().sort_named(self.selected()["id"], keys, temporary=self.temporary)',
            ),
            "一時表示の再描画": ("native_table_ui.py", 'body = append(target, "tbody")'),
        }
    if phase.startswith("pivot-") and phase.endswith("-source-restore"):
        return {"操作の復元": ("native_grid_ui.py", "self.grid.undo()")}
    if phase.startswith("pivot-") and phase.endswith("-reader"):
        return {
            "閲覧時のみ絞り込み解除": ("spreadsheet_data_table.py", 'item["filters"] = []'),
            "根拠明細の集計": ("spreadsheet_pivot.py", 'included.append(sheet["rows"][r]["id"])'),
        }
    if phase.startswith("chart-") and phase.endswith("-reader"):
        return {
            "閲覧時のみ絞り込み": (
                "native_data_ui.py",
                'self.current_grid().filter_named(item["id"], cond, temporary=self.temporary)',
            ),
            "SVG図形の描画": ("native_chart_ui.py", 'svg_node(node, "title", {}, label)'),
        }
    if "-reader" in phase or phase == "guide-managed-delete-readback":
        return {"公開表の描画": ("native_table_ui.py", PUBLIC_CELL_DRAW)}
    return {}


def check_anchors(phase, receipt, checkout, sources=None):
    if sources is None:
        sources = {}
    expected = expected_anchors(phase)
    if receipt["flow_trace"].keys() != expected.keys():
        raise ValueError(f"表計算の操作位置が不足: {phase}")
    for label, (name, fragment) in expected.items():
        path = receipt["source_inventory"][name]["source"]
        key = (receipt["sha"], path)
        if key not in sources:
            sources[key] = subprocess.check_output(
                ["git", "-C", str(checkout), "show", f"{receipt['sha']}:{path}"], text=True
            ).splitlines()
        lines = sources[key]
        positions = [index for index, line in enumerate(lines, 1) if fragment in line]
        record = receipt["flow_trace"][label]
        if (
            len(positions) != 1
            or record != {"source": path, "line": positions[0]}
            or positions[0] not in receipt["files"][name]["executed_lines"]
        ):
            raise ValueError(f"表計算の操作位置が未実行: {phase} {label}")


def verdict(report, limits):
    """既存の必須下限で診断し、単体・全体ゲートの代用にしない。"""
    return {
        metric: {
            **counts,
            "minimum_percent": limits[metric],
            "status": (
                "対象位置なし"
                if not counts["total"]
                else "合格"
                if counts["covered"] * 100 >= counts["total"] * limits[metric]
                else "未達"
            ),
        }
        for metric, counts in report["totals"].items()
    }


def native_sources(report, receipts, limits):
    """表計算専用ソースを全配布分母から別掲する。未実行の位置・除外根拠を失わない。"""
    names = {
        name
        for name, entry in report["source_inventory"].items()
        if any(part.startswith("native_") for part in Path(name).parts) or Path(entry["source"]) in SHARED_MODELS
    }
    if not names or not {path.name for path in SHARED_MODELS} <= names:
        raise ValueError("表計算専用のソース在庫が不足です。")
    details = {}
    totals = {metric: {"covered": 0, "total": 0} for metric in ("line", "branch")}
    for name in sorted(names):
        rows = [receipt["files"][name] for receipt in receipts]
        counts = report["files"][name]
        missing_lines = set.intersection(*(set(row["missing_lines"]) for row in rows))
        missing_arcs = set.intersection(*(set(map(tuple, row["missing_branches"])) for row in rows))
        if (
            len(missing_lines) != counts["line"]["total"] - counts["line"]["covered"]
            or len(missing_arcs) != counts["branch"]["total"] - counts["branch"]["covered"]
        ):
            raise ValueError(f"表計算専用の未実行位置と集計が不一致です: {name}")
        details[name] = {
            "source": report["source_inventory"][name],
            "counts": counts,
            "missing_lines": sorted(missing_lines),
            "missing_branches": [list(pair) for pair in sorted(missing_arcs)],
            "excluded_lines": rows[0]["excluded_lines"],
            "verdict": verdict({"totals": counts}, limits),
        }
        for metric in totals:
            for key in ("covered", "total"):
                totals[metric][key] += counts[metric][key]
    return {
        "scope": "native_ 配布正本と共有表計算modelの全量（通常OFFとの位置和集合には使わない）",
        "files": details,
        "totals": totals,
        "verdict": verdict({"totals": totals}, limits),
    }


def expected_observations(stage, baseline):
    """同一の通常版の観測結果を、計測だけ分割した工程へ重複なく配る。"""
    desired = COMMON | OBSERVATIONS[stage]
    if stage.startswith("perf-"):
        desired = desired - PERF_RAW_KEYS
    if stage.startswith("travel-"):
        desired = desired - TRAVEL_RAW_KEYS
    values = {name: baseline[name] for name in desired}
    if stage.startswith("travel-"):
        if (
            baseline["journeyCases"] != native_travel_receipt.CASES
            or baseline["journeyBrowser"] != baseline["browser"]
        ):
            raise ValueError("長い旅費業務の通常版が不一致です。")
        values["journeyCases"] = [stage.rsplit("-", 1)[0]]
    if stage.startswith("perf-"):
        if (
            baseline["perfCases"] != [f"perf-{width}" for width in native_perf_receipt.WIDTHS]
            or baseline["perfBrowser"] != baseline["browser"]
        ):
            raise ValueError("通常版の表計算性能・ブラウザーが不一致です。")
        values["perfCases"] = [stage.rsplit("-", 1)[0]]

    if stage.startswith("export-"):
        if baseline["exportCases"] != native.EXPORT_CASES or baseline["exportBrowser"] != baseline["browser"]:
            raise ValueError("通常版の表出力・ブラウザーが不一致です。")
        values["exportCases"] = [stage]
    if stage.startswith("import-"):
        if baseline["importCases"] != native.IMPORT_CASES or baseline["importBrowser"] != baseline["browser"]:
            raise ValueError("通常版の表取込・ブラウザーが不一致です。")
        values["importCases"] = [stage]
    if stage.startswith("sheets-"):
        if baseline["sheetCases"] != native.SHEETS_CASES or baseline["sheetBrowser"] != baseline["browser"]:
            raise ValueError("通常版の複数シート・ブラウザーが不一致です。")
        values["sheetCases"] = [stage]
    if stage.startswith("rules-"):
        if baseline["rulesCases"] != native.RULES_CASES or baseline["rulesBrowser"] != baseline["browser"]:
            raise ValueError("通常版の入力規則・ブラウザーが不一致です。")
        values["rulesCases"] = [stage]
    if stage.startswith("evidence-"):
        if (
            baseline["evidenceCases"] != native.EVIDENCE_CASES
            or baseline["evidenceBrowser"] != baseline["browser"]
        ):
            raise ValueError("通常版の根拠引用とブラウザーが不一致です。")
        values["evidenceCases"] = [stage]
    if stage.startswith("review-"):
        if baseline["reviewCases"] != native.REVIEW_CASES or baseline["reviewBrowser"] != baseline["browser"]:
            raise ValueError("通常版の承認審査・ブラウザーが不一致です。")
        values["reviewCases"] = [stage]
    if stage in ("base", "bounds"):
        cases = baseline["gridCases"]
        observations = baseline["gridObservations"]
        if cases != native.GRID_CASES or "pasteBounds" not in observations:
            raise ValueError("通常版の行列・貼付境界が不足しています。")
        is_bounds = stage == "bounds"
        values["gridCases"] = [case for case in cases if case.startswith("grid-input-bounds-") == is_bounds]
        values["gridObservations"] = {
            name: value for name, value in observations.items() if (name == "pasteBounds") == is_bounds
        }
    return values


def stage_receipts(stages, source, files, checkout, baseline, required):
    if set(stages) != required:
        raise ValueError("表計算計測の工程が不足または重複しています。")
    all_receipts = []
    journey_documents = set()
    sources = {}
    for stage, row in stages.items():
        desired = COMMON | OBSERVATIONS[stage]
        if (
            set(row) != {"stage", "observations", "receipts"}
            or row["stage"] != stage
            or set(row["receipts"]) != PHASES[stage]
            or set(row["observations"]) != desired
            or row["observations"]["externalRequests"] != 0
            or row["observations"]["pageErrors"] != 0
        ):
            raise ValueError(f"表計算計測の工程・通常版との実操作比較が不一致です: {stage}")
        comparable = row["observations"]
        if stage == "chart":
            native.check_chart_presentation(comparable["chartPresentation"])
        if stage == "base":
            native.check_base_capability(comparable)
        if stage.startswith("travel-"):
            case, segment = stage.rsplit("-", 1)
            if comparable["journeyCases"] != [case] or comparable["journeyTraceSegment"] != segment:
                raise ValueError("旅費業務計測の工程が不一致です。")
            native_travel_receipt.check_measurements(comparable["journeyMeasurements"], checkout, cases=[case])
            document = comparable["journeyMeasurements"][0]["document"]
            if document in journey_documents:
                raise ValueError("旅費業務の独立計測で同じ文書を再使用しています。")
            journey_documents.add(document)
            if baseline is not None:
                native_travel_receipt.check_measurements(baseline["journeyMeasurements"], checkout)
            # Each run has separate random ids; both receipts independently verify
            # the same fixed arithmetic and exact same-run document/version edges.
            comparable = {key: value for key, value in comparable.items() if key not in TRAVEL_RAW_KEYS}
        if stage.startswith("perf-"):
            case, operation = stage.rsplit("-", 1)
            if (
                comparable["perfCases"] != [case]
                or comparable["perfTimingScope"] != PERF_TRACE_SCOPE
                or comparable["perfTraceOperation"] != operation
            ):
                raise ValueError("表計算性能の計測器付き時間の範囲が不一致です。")
            native_perf_receipt.check_perf_measurements(
                comparable["perfTraceMeasurements"], [case], comparable["browser"], checkout, operation=operation
            )
            if baseline is not None:
                # Raw time belongs to the independent observation. Only the same actual fixture,
                # operation family and browser are compared; no timing proxy or threshold waiver.
                native_perf_receipt.check(baseline, checkout)
            comparable = {key: value for key, value in comparable.items() if key not in PERF_RAW_KEYS}
        if baseline is not None and comparable != expected_observations(stage, baseline):
            raise ValueError(f"表計算計測の工程・通常版との実操作比較が不一致です: {stage}")
        for phase, receipt in row["receipts"].items():
            if (
                receipt.get("workflow") != "native-spreadsheet"
                or receipt.get("scope") != "native-on / " + phase
                or receipt.get("feature_flag") != "on-for-fixture"
                or receipt.get("feature_flag_observed") is not True
                or receipt.get("production_gate") != "not evaluated"
                or receipt["sha"] != source["sha"]
                or receipt["distribution"] != native.fingerprint(files)
                or receipt["browser"] != row["observations"]["browser"].removeprefix("Chromium ")
                or any(files.get(name) != entry["sha256"] for name, entry in receipt["source_inventory"].items())
            ):
                raise ValueError(f"表計算計測の版・有効状態・配布元が不一致です: {phase}")
            check_anchors(phase, receipt, checkout, sources)
            all_receipts.append(receipt)
    return all_receipts


def summarize(stages, source, files, checkout, baseline, normal, *, baseline_digest=None):
    if (
        set(stages) != PHASES.keys()
        or baseline is not None
        and (
            baseline["source"] != source
            or baseline["distribution"] != (baseline_digest or native.fingerprint(files))
        )
    ):
        raise ValueError("表計算計測の工程または通常版が不一致です。")
    all_receipts = stage_receipts(stages, source, files, checkout, baseline, partition())
    native_only = combine(all_receipts)
    verify_checkout(native_only, checkout=checkout)
    normal_only = browser_coverage.check_report(normal, source["sha"], files, checkout)
    combined = combine([*normal["receipts"].values(), *all_receipts])
    verify_checkout(combined, checkout=checkout)
    limits = tomllib.loads((checkout / "pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    return {
        "native": native_only,
        "native_sources": native_sources(native_only, all_receipts, limits),
        "normal": normal_only,
        "union": combined,
        "verdict": {
            name: verdict(report, limits)
            for name, report in (("native", native_only), ("normal", normal_only), ("union", combined))
        },
        "scope": "native ON isolated only; normal native OFF; position union; not CPython or production gate",
        "perf_trace_scope": PERF_TRACE_SCOPE,
    }


def check_report(bundle, source, files, checkout, baseline, normal):
    if set(bundle) != {"source", "stages", "report"} or bundle["source"] != source:
        raise ValueError("表計算計測の実行元が不一致です。")
    current = summarize(bundle["stages"], source, files, checkout, baseline, normal)
    if current != bundle["report"]:
        raise ValueError("表計算計測の集計が実行位置と不一致です。")
    return current


def collect(wheels, part=None):
    """本番構成を変更せず、通常版と別DB・別objects・独立portで同じ実UIを操作する。"""
    selected = partition(part)
    lock = json.loads((DIST / browser_coverage.LOCK).read_text())
    fixed_wheels = browser_coverage.prepare_wheels(wheels, lock)
    started = time.monotonic_ns()
    timings = {}
    with tempfile.TemporaryDirectory(prefix="native-coverage-") as directory:
        root = Path(directory)
        env = {key: os.environ[key] for key in native.SAFE_ENV if key in os.environ} | {
            "FUMITSUGI_TEST_PORT": str(native.free_port()),
            "FUMITSUGI_NATIVE_SPREADSHEETS": "1",
            "FUMITSUGI_NATIVE_GUIDE_ATOMIC": "1",
            "FUMITSUGI_NATIVE_COVERAGE_WHEELS": str(wheels.resolve()),
            "AWS_EC2_METADATA_DISABLED": "true",
            "AWS_CONFIG_FILE": str(root / "no-cloud-config"),
            "AWS_SHARED_CREDENTIALS_FILE": str(root / "no-cloud-credentials"),
            "WIKI_DB": str(root / "fixture.sqlite"),
            "WIKI_OBJECTS": str(root / "objects"),
        }
        stages = {}
        with native.server_at(env, root / "server.log"):
            for stage in PHASES:
                if stage not in selected:
                    continue
                output = root / (stage + ".json")
                stage_start = time.monotonic_ns()
                review = stage.startswith("review-")
                evidence = stage.startswith("evidence-")
                rules = stage.startswith("rules-")
                sheets = stage.startswith("sheets-")
                imported = stage.startswith("import-")
                exported = stage.startswith("export-")
                performance = stage.startswith("perf-")
                travel = stage.startswith("travel-")
                observed = native.observed_cases(
                    native.REVIEW_RUNNER
                    if review
                    else native.EVIDENCE_RUNNER
                    if evidence
                    else native.RULES_RUNNER
                    if rules
                    else native.SHEETS_RUNNER
                    if sheets
                    else native.IMPORT_RUNNER
                    if imported
                    else native.EXPORT_RUNNER
                    if exported
                    else native.TRAVEL_RUNNER
                    if travel
                    else native.PERF_RUNNER
                    if performance
                    else native.SCRIPT,
                    env
                    | {
                        "FUMITSUGI_NATIVE_STAGE": stage,
                        "FUMITSUGI_NATIVE_COVERAGE_OUTPUT": str(output),
                        **(
                            {
                                "FUMITSUGI_NATIVE_TRAVEL_CASE": stage.rsplit("-", 1)[0].removeprefix("travel-"),
                                "FUMITSUGI_NATIVE_TRAVEL_SEGMENT": stage.rsplit("-", 1)[1],
                            }
                            if travel
                            else {}
                        ),
                        **({"FUMITSUGI_NATIVE_REVIEW_WIDTH": stage.removeprefix("review-")} if review else {}),
                        **(
                            {
                                "FUMITSUGI_NATIVE_PERF_WIDTH": stage.split("-")[1],
                                "FUMITSUGI_NATIVE_PERF_PHASE": stage.rsplit("-", 1)[1],
                            }
                            if performance
                            else {}
                        ),
                        **({"FUMITSUGI_NATIVE_EXPORT_WIDTH": stage.removeprefix("export-")} if exported else {}),
                        **({"FUMITSUGI_NATIVE_IMPORT_WIDTH": stage.removeprefix("import-")} if imported else {}),
                        **({"FUMITSUGI_NATIVE_SHEETS_WIDTH": stage.removeprefix("sheets-")} if sheets else {}),
                        **({"FUMITSUGI_NATIVE_RULES_WIDTH": stage.removeprefix("rules-")} if rules else {}),
                        **(
                            {"FUMITSUGI_NATIVE_EVIDENCE_WIDTH": stage.removeprefix("evidence-")}
                            if evidence
                            else {}
                        ),
                    },
                )
                row = json.loads(output.read_text())
                if row["observations"] != observed:
                    raise ValueError("表計算計測の操作結果が独立して保存した結果と不一致です。")
                stages[stage] = row
                timings[stage] = (time.monotonic_ns() - stage_start) // 1_000_000
        return stages, {
            "stages": timings,
            "wall_ms": (time.monotonic_ns() - started) // 1_000_000,
            "wheels": fixed_wheels,
        }


def producer(distribution, attempt):
    """成功した配布jobの成果物ID・digest・試行を別の計測jobと結び付ける。"""
    if (
        type(attempt) is not int
        or attempt < 1
        or set(distribution) != {"artifact", "digest", "attempt"}
        or not re.fullmatch(r"[1-9][0-9]*", str(distribution["artifact"]))
        or not re.fullmatch(r"(?:sha256:)?[0-9a-f]{64}", distribution["digest"])
        or not re.fullmatch(r"[1-9][0-9]*", str(distribution["attempt"]))
        or int(distribution["attempt"]) > attempt
    ):
        raise ValueError("表計算計測の配布生成元・試行が不正です。")
    return {
        "artifact": str(distribution["artifact"]),
        "digest": distribution["digest"],
        "attempt": int(distribution["attempt"]),
    }


def inputs(distribution_root, source):
    """検証済みの配布manifest・二つの普通版の実測入力を再採用する。"""
    files = {
        "distribution": distribution_root / "distribution.json",
        "frontend": distribution_root / "build/frontend.json",
        "native": distribution_root / native.REPORT,
        "normal": distribution_root / browser_coverage.REPORT,
        "lock": distribution_root / "build/verified-site" / browser_coverage.LOCK,
    }
    raw = {name: path.read_bytes() for name, path in files.items()}
    manifest, frontend, baseline, normal, lock = (
        json.loads(raw[key]) for key in ("distribution", "frontend", "native", "normal", "lock")
    )
    hashes = {name: sha256(data).hexdigest() for name, data in raw.items()}
    if manifest["source"] != source or frontend["sha"] != source["sha"] or baseline["source"] != source:
        raise ValueError("表計算計測の配布入力が別の検証元です。")
    for name in ("frontend", "native", "normal", "lock"):
        if manifest["files"].get(files[name].relative_to(distribution_root).as_posix()) != hashes[name]:
            raise ValueError(f"表計算計測の配布入力が改変されています: {name}")
    return frontend["files"], baseline, normal, lock, hashes


def check_timing(timing, lock, required=None):
    if (
        set(timing) != {"stages", "wall_ms", "wheels"}
        or timing["stages"].keys() != (partition() if required is None else required)
        or type(timing["wall_ms"]) is not int
        or timing["wall_ms"] < 1
        or any(type(value) is not int or value < 1 for value in timing["stages"].values())
        or sum(timing["stages"].values()) > timing["wall_ms"]
        or timing["wheels"].keys() != set(browser_coverage.WHEEL_NAMES)
    ):
        raise ValueError("表計算計測の実行時間または工程が不正です。")
    for name, entry in timing["wheels"].items():
        expected = lock["packages"][name]
        if (
            set(entry) != {"file", "sha256", "cache_hit"}
            or entry["file"] != expected["file_name"]
            or entry["sha256"] != expected["sha256"]
            or type(entry["cache_hit"]) is not bool
        ):
            raise ValueError("表計算計測の固定依存が不一致です。")


def sealed(stages, timing, source, checkout, distribution_root, distribution, attempt):
    files, baseline, normal, lock, hashes = inputs(distribution_root, source)
    check_timing(timing, lock)
    report = summarize(stages, source, files, checkout, baseline, normal)
    return {
        "source": source,
        "attempt": attempt,
        "distribution_producer": producer(distribution, attempt),
        "inputs_sha256": hashes,
        "timing": timing,
        "measurements": {"source": source, "stages": stages, "report": report},
    }


def check_sealed(record, source, checkout, distribution_root, distribution, attempt):
    if type(record.get("attempt")) is not int or record["attempt"] != attempt:
        raise ValueError("表計算計測の試行が不一致です。")
    expected = sealed(
        record["measurements"]["stages"],
        record["timing"],
        source,
        checkout,
        distribution_root,
        distribution,
        attempt,
    )
    if record != expected:
        raise ValueError("表計算計測の生成元・元データ・集計結果が不一致です。")
    return expected["measurements"]["report"]


def core_inputs(distribution_root, source):
    """通常ONの生成を待たず、coreの確定配布・通常OFF・固定wheelを封印する。"""
    manifest = distribution_root / "distribution-core.json"
    paths = {
        "distribution": manifest,
        "frontend": distribution_root / "build/frontend.json",
        "normal": distribution_root / browser_coverage.REPORT,
        "lock": distribution_root / "build/verified-site" / browser_coverage.LOCK,
    }
    raw = {name: path.read_bytes() for name, path in paths.items()}
    contents = {name: json.loads(data) for name, data in raw.items()}
    hashes = {name: sha256(data).hexdigest() for name, data in raw.items()}
    manifest = contents["distribution"]
    frontend = contents["frontend"]
    if manifest["source"] != source or frontend["sha"] != source["sha"]:
        raise ValueError("表計算計測の配布入力が別の検証元です。")
    for name in ("frontend", "normal", "lock"):
        if manifest["files"].get(paths[name].relative_to(distribution_root).as_posix()) != hashes[name]:
            raise ValueError(f"表計算計測の配布入力が改変されています: {name}")
    return frontend["files"], contents["normal"], contents["lock"], hashes


def baseline_input(root, core, source):
    """独立した通常ONの製品射影をcore配布と照合し、試行に紐付く元データを確定する。"""
    from packages.tools.ci.native_distribution import product_files

    core_files, _, _, hashes = core
    paths = {
        "distribution": root / "distribution.json",
        "core": root / "distribution-core.json",
        "native": root / native.REPORT,
        "frontend": root / "build/frontend.json",
        "normal": root / browser_coverage.REPORT,
        "lock": root / "build/verified-site" / browser_coverage.LOCK,
    }
    raw = {name: path.read_bytes() for name, path in paths.items()}
    digests = {name: sha256(data).hexdigest() for name, data in raw.items()}
    manifest = json.loads(raw["distribution"])
    baseline = json.loads(raw["native"])
    digest = native.fingerprint(product_files(core_files))
    if manifest["source"] != source or baseline["source"] != source or baseline["distribution"] != digest:
        raise ValueError("通常ONとcore製品版が不一致です。")
    for name in ("core", "frontend", "normal", "lock"):
        if digests[name] != hashes["distribution" if name == "core" else name]:
            raise ValueError(f"coreと統合版が不一致: {name}")
    for name in ("core", "native", "frontend", "normal", "lock"):
        if manifest["files"].get(paths[name].relative_to(root).as_posix()) != digests[name]:
            raise ValueError(f"統合版の表計算入力が改変: {name}")
    return baseline, digest, digests


def raw_sealed(stages, timing, source, checkout, distribution_root, distribution, attempt):
    files, normal, lock, hashes = core_inputs(distribution_root, source)
    check_timing(timing, lock)
    report = summarize(stages, source, files, checkout, None, normal)
    return {
        "source": source,
        "attempt": attempt,
        "distribution_producer": producer(distribution, attempt),
        "inputs_sha256": hashes,
        "timing": timing,
        "measurements": {"source": source, "stages": stages, "report": report},
        "baseline_matched": False,
    }


def canonical_record(record):
    return (json.dumps(record, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode()


def read_canonical_record(path):
    data = path.read_bytes()
    record = json.loads(data)
    if data != canonical_record(record):
        raise ValueError("分割計測の元データが正規化された実測原本と一致しません。")
    return record


def current_producer(distribution, attempt, distribution_root):
    from packages.tools.ci.native_distribution import producer as exact_producer

    recorded = json.loads((distribution_root / "distribution-core.json").read_text())["attempt"]
    if type(attempt) is not int or attempt < 1 or type(recorded) is not int or recorded != attempt:
        raise ValueError("分割計測の配布元の試行が一致しません。")
    return exact_producer(distribution, attempt)


def part_inputs(root, source, origin, attempt):
    """撮影直後と通常計測後で同じ配布全量、固定wheel、生成元を要求する。"""
    from packages.tools.ci.core_capture import CAPTURE, PROOF, encoded
    from packages.tools.ci.native_distribution import producer as exact_producer

    if (root / CAPTURE).exists():
        raw = (root / CAPTURE).read_bytes()
        record = json.loads(raw)
        capture = exact_producer(origin, attempt)
        if encoded(record) != raw:
            raise ValueError("撮影の原本が正規形と異なります。")
    else:
        core = current_producer(origin, attempt, root)
        proof = json.loads((root / PROOF).read_bytes())
        record = proof["capture"]
        raw = encoded(record)
        capture = exact_producer(proof["producer"], attempt)
        if capture["artifact"] == core["artifact"] or capture["digest"].removeprefix("sha256:") == core[
            "digest"
        ].removeprefix("sha256:"):
            raise ValueError("撮影と通常配布の生成元が重複しています。")
    frontend = (root / "build/frontend.json").read_bytes()
    lock_name = (Path("build/verified-site") / browser_coverage.LOCK).as_posix()
    lock = (root / lock_name).read_bytes()
    hashes = {
        "capture": sha256(raw).hexdigest(),
        "frontend": sha256(frontend).hexdigest(),
        "lock": sha256(lock).hexdigest(),
    }
    site = json.loads(frontend)
    if (
        record["source"] != source
        or type(record["attempt"]) is not int
        or record["attempt"] != attempt
        or site["sha"] != source["sha"]
        or record["files"]["build/frontend.json"] != hashes["frontend"]
        or record["files"][lock_name] != hashes["lock"]
    ):
        raise ValueError("撮影と分割計測の実行元・配布入力が不一致です。")
    return site["files"], json.loads(lock), hashes, capture


def raw_part(part, stages, timing, source, checkout, distribution_root, distribution, attempt):
    required = partition(part)
    if part is None:
        raise ValueError("分割計測の工程名がありません。")
    files, lock, hashes, origin = part_inputs(distribution_root, source, distribution, attempt)
    check_timing(timing, lock, required)
    report = combine(stage_receipts(stages, source, files, checkout, None, required))
    verify_checkout(report, checkout=checkout)
    return {
        "part": part,
        "source": source,
        "attempt": attempt,
        "distribution_producer": origin,
        "inputs_sha256": hashes,
        "timing": timing,
        "stages": stages,
        "locations": report,
        "baseline_matched": False,
    }


def part_producers(producers, distribution, attempt):
    from packages.tools.ci.native_distribution import producer as exact_producer

    if set(producers) != PARTS.keys():
        raise ValueError("分割計測の生成元が不足しています。")
    selected = {key: exact_producer(value, attempt) for key, value in producers.items()}
    ids = {value["artifact"] for value in selected.values()}
    digests = {value["digest"].removeprefix("sha256:") for value in selected.values()}
    if (
        len(ids) != len(PARTS)
        or distribution["artifact"] in ids
        or len(digests) != len(PARTS)
        or distribution["digest"].removeprefix("sha256:") in digests
    ):
        raise ValueError("分割計測の生成元が重複しています。")
    return selected


def merge_parts(records, producers, source, checkout, distribution_root, distribution, attempt):
    partition()
    core = current_producer(distribution, attempt, distribution_root)
    origins = part_producers(producers, core, attempt)
    capture = part_inputs(distribution_root, source, distribution, attempt)[3]
    part_producers(producers, capture, attempt)
    if set(records) != PARTS.keys():
        raise ValueError("分割計測の工程原本が不足しています。")
    stages, timings, metadata = {}, {}, {}
    for part in sorted(PARTS):
        record = records[part]
        if not isinstance(record, dict) or record.get("part") != part:
            raise ValueError("分割計測の工程原本が不正です。")
        expected = raw_part(
            part, record["stages"], record["timing"], source, checkout, distribution_root, core, attempt
        )
        if record != expected:
            raise ValueError("分割計測の原本・実行元・計測位置が不一致です。")
        if set(stages) & record["stages"].keys():
            raise ValueError("分割計測の工程が重複しています。")
        stages.update(record["stages"])
        timings[part] = record["timing"]
        metadata[part] = {
            "producer": origins[part],
            "sha256": sha256(canonical_record(record)).hexdigest(),
            "timing": record["timing"],
        }
    # This is the sum of work across runners, not elapsed parallel wall time.
    timing = {
        "stages": {stage: duration for timing in timings.values() for stage, duration in timing["stages"].items()},
        "wall_ms": sum(timing["wall_ms"] for timing in timings.values()),
        "wheels": {
            name: entry | {"cache_hit": all(timing["wheels"][name]["cache_hit"] for timing in timings.values())}
            for name, entry in timings["a"]["wheels"].items()
        },
    }
    return raw_sealed(stages, timing, source, checkout, distribution_root, core, attempt) | {
        "parts": metadata,
        "timing_scope": "sum of runner work; not parallel elapsed wall time",
    }


def finalize_parts(record, producers, source, checkout, distribution_root, baseline_root, distribution, attempt):
    required = partition()
    if set(record.get("parts", {})) != PARTS.keys() or record.get("attempt") != attempt:
        raise ValueError("分割計測の生成元または試行が不一致です。")
    measured = record["measurements"]["stages"]
    if set(measured) != required:
        raise ValueError("分割計測の工程が不足または重複しています。")
    # Full raw stage receipts stay in one final artifact. Reconstruct all canonical
    # producer receipts without storing a second copy of all measured positions.
    records = {
        part: raw_part(
            part,
            {stage: measured[stage] for stage in stages},
            record["parts"][part]["timing"],
            source,
            checkout,
            distribution_root,
            distribution,
            attempt,
        )
        for part, stages in PARTS.items()
    }
    expected = merge_parts(records, producers, source, checkout, distribution_root, distribution, attempt)
    if record != expected:
        raise ValueError("分割計測の生成元・元データ・合成結果が不一致です。")
    base = {key: value for key, value in record.items() if key not in {"parts", "timing_scope"}}
    final = finalize_raw(base, source, checkout, distribution_root, baseline_root, distribution, attempt)
    return final | {"parts": expected["parts"], "timing_scope": expected["timing_scope"]}


def finalize_raw(record, source, checkout, distribution_root, baseline_root, distribution, attempt):
    """生計測から改変なく再集約し、通常ONの全操作比較を必須にする。"""
    if type(record.get("attempt")) is not int or record["attempt"] != attempt:
        raise ValueError("表計算計測の試行が不一致です。")
    stages = record["measurements"]["stages"]
    expected = raw_sealed(stages, record["timing"], source, checkout, distribution_root, distribution, attempt)
    if record != expected:
        raise ValueError("表計算計測の生成元・元データ・集計結果が不一致です。")
    core = core_inputs(distribution_root, source)
    files, normal, _, _ = core
    baseline, digest, baseline_hashes = baseline_input(baseline_root, core, source)
    report = summarize(stages, source, files, checkout, baseline, normal, baseline_digest=digest)
    if report != expected["measurements"]["report"]:
        raise ValueError("通常版の照合で実行位置が変更されました。")
    return expected | {"baseline_matched": True, "baseline_inputs_sha256": baseline_hashes}


def markdown(report):
    rows = [
        f"[実測の全位置・各局面と元データ]({REPORT.name})",
        "",
        "表計算有効・無効の実Pyodide計測と同一配布物での位置和集合。CPythonの単体・全体ゲートとは別です。",
        "表計算専用は全 native_ モジュールと共有表計算modelを一切除かず抽出します。",
        "計測器付き性能操作は各幅で入力30回・派生30回・再送回復を独立実行します。回復工程に時間測定値はなく、通常版p95とは合算しません。",
        "",
        "| 範囲 | 指標 | 実行 / 対象 | 実測 | 下限 | 判定 |",
        "| --- | --- | ---: | ---: | ---: | --- |",
    ]
    labels = {
        "native": "有効・全配布",
        "normal": "無効・全配布",
        "union": "全配布の位置和集合",
        "native_sources": "有効・表計算専用",
    }
    for name, result in (report["verdict"] | {"native_sources": report["native_sources"]["verdict"]}).items():
        for metric, row in result.items():
            value = row["covered"] * 100 / row["total"] if row["total"] else 0
            rows.append(
                f"| {labels[name]} | {metric} | {row['covered']}/{row['total']} | {value:.2f}％ | {row['minimum_percent']}％ | {row['status']} |"
            )
    rows += ["", "| 表計算専用ソース | C0 実行/対象 | C1 実行/対象 |", "| --- | ---: | ---: |"]
    for name, row in report["native_sources"]["files"].items():
        line, branch = (row["counts"][key] for key in ("line", "branch"))
        rows.append(f"| `{name}` | {line['covered']}/{line['total']} | {branch['covered']}/{branch['total']} |")
    return rows


def main():
    from packages.tools.ci.provenance import identity

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wheels", type=Path, nargs="?")
    parser.add_argument("--distribution", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=REPORT)
    parser.add_argument("--check-attempt", type=int)
    parser.add_argument("--baseline-distribution", type=Path)
    parser.add_argument("--final-output", type=Path)
    parser.add_argument("--collect-part", choices=sorted(PARTS))
    parser.add_argument("--merge-part-a", type=Path)
    parser.add_argument("--merge-part-b", type=Path)
    parser.add_argument("--merge-part-c", type=Path)
    args = parser.parse_args()
    source = identity()
    source_attempt = int(os.environ["GITHUB_RUN_ATTEMPT"])
    distribution = json.loads(os.environ["DISTRIBUTION_PRODUCER"])
    parts_env = os.environ.get("PART_PRODUCERS")
    parts_metadata = json.loads(parts_env) if parts_env is not None else None
    merging = any(getattr(args, f"merge_part_{part}") is not None for part in PARTS)
    if merging:
        if (
            any(getattr(args, f"merge_part_{part}") is None for part in PARTS)
            or args.collect_part is not None
            or args.check_attempt is not None
            or args.wheels is not None
            or parts_metadata is None
        ):
            parser.error("三つの分割原本と同一試行の生成元が必要です。")
        records = {part: read_canonical_record(getattr(args, f"merge_part_{part}")) for part in PARTS}
        record = merge_parts(
            records, parts_metadata, source, Path.cwd(), args.distribution, distribution, source_attempt
        )
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("xb") as out:
            out.write(canonical_record(record))
        print("三つの独立計測を欠落なく封印しました。通常ON照合は最終reportsで確認します。")
    elif args.check_attempt is not None:
        if args.collect_part is not None or args.check_attempt > source_attempt:
            raise ValueError("表計算計測の試行が不正です。")
        record = json.loads(args.output.read_text())
        if args.baseline_distribution is None or args.final_output is None:
            parser.error("最終照合には通常版と独立した最終証跡出力が必要です。")
        if "parts" in record or parts_metadata is not None:
            if parts_metadata is None or args.check_attempt != source_attempt:
                raise ValueError("分割計測の現在の生成元が不足です。")
            final = finalize_parts(
                record,
                parts_metadata,
                source,
                Path.cwd(),
                args.distribution,
                args.baseline_distribution,
                distribution,
                args.check_attempt,
            )
        else:
            final = finalize_raw(
                record,
                source,
                Path.cwd(),
                args.distribution,
                args.baseline_distribution,
                distribution,
                args.check_attempt,
            )
        args.final_output.parent.mkdir(parents=True, exist_ok=True)
        with args.final_output.open("xb") as out:
            out.write(canonical_record(final))
        print("\n".join(markdown(final["measurements"]["report"])))
    else:
        if args.wheels is None:
            parser.error("計測には固定wheelの保存先が必要です。")
        before = inventory(DIST)
        if args.collect_part is None:
            expected = core_inputs(args.distribution, source)[0]
        else:
            expected = part_inputs(args.distribution, source, distribution, source_attempt)[0]
        if before != expected:
            raise ValueError("表計算計測前の配布物が検証版と不一致です。")
        stages, timing = collect(args.wheels, args.collect_part)
        if inventory(DIST) != before:
            raise ValueError("表計算計測中に通常配布物が変更されました。")
        if args.collect_part is not None:
            record = raw_part(
                args.collect_part,
                stages,
                timing,
                source,
                Path.cwd(),
                args.distribution,
                distribution,
                source_attempt,
            )
        else:
            record = raw_sealed(
                stages, timing, source, Path.cwd(), args.distribution, distribution, source_attempt
            )
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("xb") as out:
            out.write(canonical_record(record))
        print("生計測の実行位置を封印しました。通常ONとの比較は未実施、最終reportsで確認します。")


if __name__ == "__main__":
    main()
