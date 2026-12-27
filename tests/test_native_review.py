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


def test_native_review_independent_boundaries(expected_error):
    """旧版と新版それぞれの集計・グラフの証跡、承認差分と旧比較元の現在権限を照合し、未公開・欠損・改変を拒む。"""
    import hashlib
    from types import SimpleNamespace

    from packages.backend.src import native_review, publication_review_data, spreadsheet
    from packages.frontend.src.web_app.native_grid import Grid
    from packages.frontend.src.web_app.native_tables import new_table
    from tests.test_native_rules import book as grid_book
    from tests.test_native_rules import validation, value
    from tests.test_native_spreadsheets import payload

    document = "a" * 32
    empty = {"format_version": 1, "document": document, "tables": [], "placements": []}
    assert native_review.derivation_receipt(empty) == {
        "version": 2,
        "digest": hashlib.sha256(b'{"charts":[],"tables":[],"version":2}').hexdigest(),
    }
    valid = Workbook.model_validate(managed_workbook(document, 2000)).model_dump()
    changed = Workbook.model_validate(managed_workbook(document, 4000)).model_dump()
    before = copy.deepcopy(valid)
    assert native_review.require_publishable(valid) is None
    assert valid == before
    proof = native_review.derivation_receipt(valid)
    assert proof["version"] == 2 and len(proof["digest"]) == 64
    # 旧版の型付き集計名で公開した原本は、その版の検証方式で照合する。
    old = {"version": 1, "digest": "327a6823d9e22cef6eb4bd0d016cf8efbce647e00fec339526146d87399886e7"}
    previous = {"native_derivation": old}
    assert native_review.verify_derivation(valid, previous, previous, required=True) is None
    assert native_review.derivation_v1(valid) != proof["digest"]
    with expected_error(Problem, match="派生結果が一致"):
        native_review.verify_derivation(changed, previous, previous, required=True)
    relabeled = {"native_derivation": {**old, "version": 2}}
    with expected_error(Problem, match="派生結果が一致"):
        native_review.verify_derivation(valid, relabeled, relabeled, required=True)
    assert native_review.derivation_receipt(copy.deepcopy(valid)) == proof
    assert native_review.derivation_receipt(changed) != proof
    reordered = copy.deepcopy(valid)
    reordered["tables"][0]["sheets"][0]["cells"].reverse()
    assert native_review.derivation_receipt(reordered) == proof
    marker = {"native_derivation": proof}
    assert native_review.verify_derivation(valid, marker, marker, required=True) is None
    for body, revision, reason in (
        ({}, marker, "版証跡が一致"),
        (marker, {}, "版証跡が一致"),
        (marker, {"native_derivation": {**proof, "digest": "f" * 64}}, "版証跡が一致"),
        (
            {"native_derivation": {**proof, "version": 999}},
            {"native_derivation": {**proof, "version": 999}},
            "計算方式",
        ),
        (
            {"native_derivation": {**proof, "version": True}},
            {"native_derivation": {**proof, "version": True}},
            "版証跡が一致",
        ),
        (
            {"native_derivation": {**proof, "digest": "bad"}},
            {"native_derivation": {**proof, "digest": "bad"}},
            "派生結果が一致",
        ),
        (
            {"native_derivation": {**proof, "digest": "f" * 64}},
            {"native_derivation": {**proof, "digest": "f" * 64}},
            "派生結果が一致",
        ),
    ):
        with expected_error(Problem, match=reason):
            native_review.verify_derivation(valid, body, revision, required=True)
    with expected_error(Problem, match="派生結果が一致"):
        native_review.verify_derivation(changed, marker, marker)
    with expected_error(Problem, match="版証跡が一致"):
        native_review.verify_derivation(None, marker, marker)

    # 同じ入力違反でも警告と申請拒否を分け、公開エラーの省略件数を独立に確認する。
    grid = Grid(new_table(document, "数量", 2, 2))
    grid.select(0, 0)
    grid.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 9)))
    assert any("A1" in problem for problem in native_review.publication_problems(grid_book(grid)))
    with expected_error(Problem, match="A1") as rejected:
        native_review.require_publishable(grid_book(grid))
    assert rejected.value.code == 422
    warning = copy.deepcopy(grid_book(grid))
    warning["tables"][0]["sheets"][0]["validation_rules"][0]["mode"] = "warn"
    assert native_review.publication_problems(warning) == []
    many = Grid(new_table(document, "異常一覧", 21, 1))
    many.sheet["cells"] = [
        {"row": row["id"], "column": many.sheet["columns"][0]["id"], "input": value("error", "#REF!")}
        for row in many.sheet["rows"]
    ]
    invalid = grid_book(many)
    assert len(native_review.publication_problems(invalid)) == 21
    with expected_error(Problem, match="ほか1件") as capped:
        native_review.require_publishable(invalid)
    assert capped.value.code == 422

    def edition(identifier, title, text, table=None):
        revision = {
            "id": identifier,
            "title": title,
            "status": "承認待ち",
            "number": 1 if identifier == "old" else 2,
        }
        body = {"sections": [{"heading": "手順", "text": text}]}
        if table is not None:
            content = payload({"id": document, "sequence": revision["number"]}, table)
            body["sections"][0]["text"] += "\n" + content["sections"][0]["text"]
            body["spreadsheet"] = table
            receipt = native_review.derivation_receipt(table)
            body["native_derivation"] = receipt
            revision.update(native_derivation=receipt, spreadsheet_digest=spreadsheet.digest(table))
        return revision, body

    old, old_body = edition("old", "精算", "5営業日以内", valid)
    new, new_body = edition("new", "精算", "3営業日以内", changed)
    originals = copy.deepcopy((old, old_body, new, new_body))
    observed = []

    def read(identifier):
        assert identifier == "old"
        observed.append(("body", identifier))
        return copy.deepcopy(old_body)

    def row(kind, identifier):
        assert kind == "rev" and identifier == "old"
        observed.append(("row", identifier))
        return old

    wiki = SimpleNamespace(visible=lambda _: True, row=row, objects=SimpleNamespace(read=read))
    doc = {"id": document, "published": "old", "draft": "new"}
    for unavailable in (doc | {"draft": "other"}, doc):
        candidate = new if unavailable["draft"] == "other" else new | {"status": "公開済み"}
        assert publication_review_data.comparison(wiki, unavailable, candidate, new_body) is None
    assert observed == []
    for inaccessible, candidate, visible in (
        (doc, new | {"comparison_base": "other"}, True),
        (doc, new, False),
        (doc | {"paused": True}, new, True),
    ):
        wiki.visible = lambda _, allowed=visible: allowed
        denied = publication_review_data.comparison(wiki, inaccessible, candidate, new_body)
        assert denied == {
            "base": None,
            "base_number": None,
            "proposed": "new",
            "reason": "現行公開版を閲覧できないため、比較できません。",
            "changes": [],
            "spreadsheet_changes": [],
        }
        assert observed == []
    wiki.visible = lambda _: True
    initial, initial_body = edition("new", "最初", "初版")
    first = publication_review_data.comparison(wiki, doc | {"published": None}, initial, initial_body)
    assert first == {
        "base": None,
        "base_number": None,
        "proposed": "new",
        "reason": None,
        "changes": [{"removed": [], "added": ["文書名：最初", "節：手順", "初版"]}],
        "spreadsheet_changes": [],
    }
    assert observed == []
    result = publication_review_data.comparison(wiki, doc, new, new_body)
    assert observed == [("row", "old"), ("body", "old")]
    assert (result["base"], result["base_number"], result["proposed"], result["reason"]) == ("old", 1, "new", None)
    assert result["changes"] == [{"removed": ["5営業日以内"], "added": ["3営業日以内"]}]
    diffs = result["spreadsheet_changes"]
    assert any(
        c["kind"] == "セル"
        and (c["before"].get("result") or {}).get("value") == 2000
        and (c["after"].get("result") or {}).get("value") == 4000
        for c in diffs
        if c["before"] and c["after"]
    )
    assert {"セル", "ピボット結果", "グラフ系列"} <= {c["kind"] for c in diffs}
    assert (old, old_body, new, new_body) == originals
    # 古い表無しの比較元は既存の保存形式の読取り経路で確認する。
    old, old_body = edition("old", "精算", "期限は5日")
    new_text, new_text_body = edition("new", "精算", "期限は3日")
    text_result = publication_review_data.comparison(wiki, doc, new_text, new_text_body)
    assert text_result["changes"] == [{"removed": ["期限は5日"], "added": ["期限は3日"]}]
    assert text_result["spreadsheet_changes"] == []
    # 版に記録された派生結果と本文が異なる場合は比較を成功扱いしない。
    bad = copy.deepcopy(new_body)
    bad["native_derivation"]["digest"] = "0" * 64
    with expected_error(Problem, match="版証跡が一致"):
        publication_review_data.comparison(wiki, doc, new, bad)
