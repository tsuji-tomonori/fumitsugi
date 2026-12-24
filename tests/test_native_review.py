"""公開する対象の式・集計・グラフを、値だけでなく固定版の差分として検証する。"""

import copy

from packages.backend.src.errors import Problem
from packages.backend.src.native_review import compare, publication_problems, verify_derivation
from packages.backend.src.spreadsheet import Workbook
from tests.test_native_spreadsheets import managed_workbook, workbook


def test_native_review_cell_formula_style_and_graph_diff():
    """同額の式だけの変更、セルの罫線、版配置、ピボット設定とグラフ系列変化を列挙する。"""
    before = Workbook.model_validate(managed_workbook("a" * 32)).model_dump()
    after = Workbook.model_validate(managed_workbook("a" * 32, 3000)).model_dump()
    sheet = after["tables"][0]["sheets"][0]
    sheet["cells"][2]["formula"] = "=A2*500+A2*500"
    sheet["cells"][0]["style"]["bold"] = False
    sheet["rows"][0]["size"] = 45
    after["chart_views"][0]["title"] = "改訂グラフ"
    after["chart_placements"][0]["section"] = 2
    changes = compare(before, after)
    categories = {c["kind"] for c in changes}
    assert {"セル", "行", "ピボット結果", "グラフ系列", "グラフ設定", "本文のグラフ配置"} <= categories
    assert any(
        c["kind"] == "セル"
        and c["target"].endswith("B2")
        and c["before"]["formula"] == "=A2*1000"
        and c["after"]["formula"] == "=A2*500+A2*500"
        for c in changes
    )
    assert compare(before, copy.deepcopy(before)) == []
    assert compare(None, before)
    assert compare(before, None)
    removed = copy.deepcopy(before)
    removed["tables"][0]["sheets"] = []
    assert any(c["kind"] == "シート" for c in compare(before, removed))


def test_native_review_publish_boundary_and_missing_cells(expected_error):
    """固定版の旧式・セルエラー・集計エラー・グラフ参照切れを公開前だけ拒否する。"""
    valid = Workbook.model_validate(managed_workbook("a" * 32)).model_dump()
    assert publication_problems(valid) == []
    verify_derivation(valid, {}, {})  # 記録以前の公開版だけは読取互換。
    with expected_error(Problem):
        verify_derivation(valid, {}, {}, required=True)
    verify_derivation(None, {}, {}, required=True)
    legacy = workbook("a" * 32, 999)
    assert any("未検証の数式" in e for e in publication_problems(legacy))
    assert any("未検証の旧集計" in e for e in publication_problems(legacy))
    invalid = copy.deepcopy(valid)
    sheet = invalid["tables"][0]["sheets"][0]
    sheet["cells"][2]["result"] = {"kind": "error", "value": "#REF!"}
    sheet["cells"][0]["input"] = {"kind": "error", "value": "#VALUE!"}
    invalid["chart_views"][0]["pivot"] = "missing"
    assert any("#REF!" in e for e in publication_problems(invalid))
    assert any("#VALUE!" in e for e in publication_problems(invalid))
    assert any("計算エラー" in e for e in publication_problems(invalid))
    assert any("元のピボット" in e for e in publication_problems(invalid))
    broken = copy.deepcopy(valid)
    broken["tables"][0]["sheets"][0]["pivot_views"][0]["destination"]["row"] = "missing"
    assert any("開始セル" in e for e in publication_problems(broken))
