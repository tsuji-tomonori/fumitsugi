"""CPythonでも実行できる配布正本の入力・権限・表計算を独立した期待値で確認する。"""

import asyncio
from copy import deepcopy

import pytest

from packages.frontend.src.web_app import editor, native_tables, navigation, reader_state
from packages.frontend.src.web_app.attachment_download import fetch_attachment
from packages.frontend.src.web_app.native_grid import Grid


def test_expanded_pure_unit_boundaries():
    """閲覧資格と版を照合し、共有先・分類・添付・表操作の正常値と境界で誤った情報を保持しない。"""
    reader = {"subject": "reader", "admin": False, "auditor": False}
    menus = navigation.menu(reader, [], [], [])
    assert menus["組織・管理"] == ["組織"] and "編集・公開" not in menus
    assert navigation.menu(reader, [{"id": "project"}], [], [])["編集・公開"] == ["編集・承認", "レビュー"]
    assert "閲覧状況" in navigation.menu(reader | {"auditor": True}, [], [], [])["組織・管理"]
    assert navigation.decode("") == ("文書", "", {})
    assert navigation.decode("#/invalid") == (None, "", {})
    document, revision = "a" * 32, "b" * 32
    assert navigation.valid_detail("文書", document, {"revision": revision, "section": "12"})
    assert not navigation.valid_detail("文書", document, {"revision": revision, "section": "0"})
    assert not navigation.valid_detail("文書", document, {"revision": revision})
    public = [
        {"id": "one", "project": "p1", "revision": "r1", "metadata": {"tag": "公開"}, "can_view_metrics": True},
        {
            "id": "two",
            "project": "p1",
            "revision": "r2",
            "metadata": {"other": "非表示"},
            "requires_request": True,
        },
        {"id": "three", "project": "p2", "revision": None},
    ]
    groups = [
        {"id": "p1", "name": "同名", "kind": "プロジェクト"},
        {"id": "p2", "name": "同名", "kind": "プロジェクト"},
        {"id": "unrelated", "name": "非所属", "kind": "部署"},
    ]
    filtered = navigation.legacy_catalog(reader, groups, public, [{}], 20, "tag", "p1", {"one", "two", "three"})
    assert (filtered["number"], filtered["total"], filtered["rows"], filtered["permitted"]) == (
        1,
        1,
        [public[0]],
        [public[0]],
    )
    assert filtered["metrics"] is True and filtered["work"] is True
    assert filtered["spaces"] == ["p1", "p2"]
    empty = navigation.legacy_catalog(reader, groups, public, [], 1, "", "unrelated", ())
    assert empty["number"] == 1 and empty["total"] == 0 and empty["rows"] == []
    hidden = navigation.legacy_catalog(reader, groups, public, [], 0, "tag", "", ())
    assert (hidden["number"], hidden["total"], hidden["rows"]) == (0, 0, [])
    cards, counts, _, _ = navigation.board_page(
        [{"reporter": "x", "status": "対応済み"}], [], [{"status": "承認待ち"}], "すべて", 1, pending=True
    )
    assert cards == [("閲覧承認", {"status": "承認待ち"})] and counts["すべて"] == 1

    tags = [
        {"id": "dep", "kind": "部署", "name": "精算"},
        {"id": "tag", "kind": "category", "name": "別名", "aliases": ["ＡＢＣ"], "keywords": ["旅費"]},
        {"id": "hidden", "kind": "category", "name": "精算", "exclusions": ["不要"]},
        {"id": "empty", "kind": "category", "name": "", "aliases": [" ", "別"]},
    ]
    assert editor.suggestions("abc と精算、不要です", tags) == {"tag": "ＡＢＣ"}
    assert editor.suggestions("関係なし", tags) == {}
    assert editor.suggestions("旅費", tags) == {"tag": "旅費"}
    assert editor.inline_link("上位", "./..") is None
    assert editor.inline_link("改行", "https://example.invalid/\nother") is None
    original = "~~~text\n|表|\n|---|\n~~~ 開いたまま\n終わり"
    assert list(editor.visual_blocks(original)) == [("raw", original, None)]

    # 執筆時のリンク表現と読取側の安全なURL・引用位置は、通信を使わず別の期待値で照合する。
    assert editor.external_href("https://example.test:65535/guide") == "https://example.test:65535/guide"
    for invalid in ("https://example.test:0/", "https://example.test:65536/", "https://[broken/"):
        assert editor.external_href(invalid) is None
    assert editor.external_href("https://name@example.test/path") is None
    assert editor.external_href("https://example.test/path" + chr(127)) is None
    assert editor.inline_link("参照", "./旅 費 (合成).xlsx") == "[参照](<./旅 費 (合成).xlsx>)"
    assert editor.inline_link("公開仕様", "https://example.test/guide") == "[公開仕様](https://example.test/guide)"
    for label, target in (
        (" ", "https://example.test/guide"),
        ("壊れた]", "https://example.test/guide"),
        ("参照", ""),
        ("参照", "./."),
        ("参照", "./../secret"),
    ):
        assert editor.inline_link(label, target) is None
    assert list(
        editor.visual_inline(
            "前**太字**[参照](https://example.test/guide)[資料](<./旅 費.xlsx>)[拒否](javascript:alert)後"
        )
    ) == [
        ("span", "前", None),
        ("strong", "太字", None),
        ("link", "参照", "https://example.test/guide"),
        ("link", "資料", "./旅 費.xlsx"),
        ("span", "[拒否](javascript:alert)", None),
        ("span", "後", None),
    ]
    source = "A**BC**D==E==F"
    # 原文位置0〜14から表示位置ABCDEFへ。開閉記号は表示幅を持たない。
    assert [editor.display_offset(source, offset) for offset in range(len(source) + 1)] == [
        0,
        1,
        1,
        1,
        2,
        3,
        3,
        3,
        4,
        4,
        4,
        5,
        5,
        5,
        6,
    ]
    assert editor.quote_range("**==中==**", "**==") is None
    assert editor.quote_range("前後", "前", 1) is None
    assert editor.quote_range("前**中**後", "**中", 0, 6) == (1, 2)
    assert editor.structured_quote("平文", "平文", "ul") == (0, 2)
    assert editor.structured_quote("平文", "平文", "h3") == (0, 2)
    assert editor.table_quotes("|A|B|", "|A|B|") == [(0, 1), (0, 1)]
    assert editor.table_quotes("区切りなし", "区切りなし") == []
    assert list(editor.visual_blocks("|A|\n|---|\n|B|")) == [
        ("table", "|A|\n|---|\n|B|", [["---"], [["A"], ["B"]]])
    ]

    requested = []

    async def request(path, *, binary):
        requested.append((path, binary))
        return b"saved"

    assert asyncio.run(fetch_attachment(request, "known", "旅 費.txt", False, "")) == b"saved"
    assert requested == [("documents/known/attachments/%E6%97%85%20%E8%B2%BB.txt?workspace=false", True)]

    current = {"result": {"citations": [{"document": "own", "revision": "old"}], "answer": "保持"}}
    revoked = {
        "result": {
            "citations": [{"document": "own", "revision": "old"}, {"document": "locked", "revision": "rev"}]
        }
    }
    outdated = {"result": {"citations": [{"document": "own", "revision": "new"}]}}
    no_result = {"result": None, "error": "確認できません"}
    evidence = {
        "reader_turns": [current, revoked, outdated, no_result],
        "reader_question": "質問",
        "reader_excerpt": "抜粋",
        "other": 42,
    }
    reader_state.prune_reader_chat(
        evidence,
        [
            {"id": "own", "revision": "old"},
            {"id": "locked", "revision": "rev", "requires_request": True},
        ],
    )
    assert current == {"result": {"citations": [{"document": "own", "revision": "old"}], "answer": "保持"}}
    assert revoked == outdated == {"result": None, "unavailable": True}
    assert no_result == {"result": None, "error": "確認できません"}
    reader_state.prune_reader_chat({}, [])
    reader_state.clear_reader_chat(evidence)
    assert evidence == {"other": 42}

    table = native_tables.new_table(document, "表", 1, 1)
    identifier = table["id"]
    marker = native_tables.marker(identifier)
    assert native_tables.split_cells("not-table") == []
    assert native_tables.split_cells("|A\\B|") == ["A\\B"]
    assert native_tables.split_cells("|A\\|") == []
    assert native_tables.candidates("|一行|") == []
    assert native_tables.typed_cell("9" * 25, True) == {"kind": "text", "value": "9" * 25}
    assert native_tables.line_insert("", 0, identifier) == "## 概要\n" + marker
    with pytest.raises(ValueError, match="挿入位置"):
        native_tables.line_insert("既存", 5, identifier)
    source = "## 見出し\n~~~text\n本文\n"
    with pytest.raises(ValueError, match="コードブロック"):
        native_tables.line_insert(source, len(source), identifier)
    source = "## 見出し\n|列|\n|---|\n|値|"
    with pytest.raises(ValueError, match="Markdown表の途中"):
        native_tables.line_insert(source, source.index("|列|"), identifier)
    assert native_tables.collect("本文", None, document) is None
    with pytest.raises(ValueError, match="対応する表"):
        native_tables.collect("## 見出し\n" + marker, None, document)
    assert native_tables.collect("先頭行\n本文", native_tables.empty_book(document), document) == (
        [{"heading": "先頭行", "text": "本文"}],
        native_tables.empty_book(document),
    )
    with pytest.raises(ValueError, match="各節"):
        native_tables.collect("## 空", native_tables.empty_book(document), document)

    from packages.frontend.src.web_app.native_formula import formula_text

    assert formula_text({}) == "" and formula_text({"formula": None}) == ""
    assert formula_text({"formula": "=SUM('明細'!A1)"}) == "=SUM('明細'!A1)"
    grid = Grid(table)
    with pytest.raises(ValueError, match="戻せる"):
        grid.undo()
    with pytest.raises(ValueError, match="シート"):
        grid.choose_sheet(1)
    with pytest.raises(ValueError, match="セル"):
        grid.select(1, 0)
    with pytest.raises(ValueError, match="セル"):
        grid.move_handle("focus", 0, 1)
    with pytest.raises(ValueError, match="範囲の端"):
        grid.move_handle("wrong", 0, 0)
    before = deepcopy(grid.table)
    with pytest.raises(ValueError, match="一つ以上"):
        grid.structure("row", "delete")
    with pytest.raises(ValueError, match="行列操作"):
        grid.structure("row", "wrong")
    grid.structure("row", "up")
    grid.structure("column", "down")
    assert grid.table == before
    grid.write("日本A")
    assert grid.cell(0, 0)["input"]["value"] == "日本A"
    grid.auto_size("column")
    assert grid.sheet["columns"][0]["size"] == 64
    wide = Grid(native_tables.new_table(document, "最大列", 1, 100))
    before = deepcopy(wide.table)
    with pytest.raises(ValueError, match="行列数の上限"):
        wide.structure("column", "insert")
    assert wide.table == before
    multi = deepcopy(table)
    multi["sheets"].append(deepcopy(table["sheets"][0]) | {"id": "second", "name": "シート2"})
    grid = Grid(multi)
    grid.write("最初")
    grid.choose_sheet(1)
    assert grid.cell() == {} and grid.selection == "A1"
    grid.undo()
    assert grid.table == multi and grid.sheet_index == 0 and grid.cell() == {}
    with pytest.raises(ValueError, match="戻せる"):
        grid.undo()
    grid.redo()
    assert grid.sheet_index == 1 and grid.cell() == {}
    grid.choose_sheet(0)
    assert grid.cell()["input"]["value"] == "最初"
    assert grid.table["sheets"][1] == multi["sheets"][1]


def test_expanded_backend_unit_boundaries(monkeypatch):
    """並列承認の設定から実行順を解決し、偽の承認履歴と不正PNGを拒否し、権限エラーの状態を区別する。"""
    import base64
    import struct
    import zlib
    from datetime import UTC, datetime

    from packages.backend.src import approval_graph as graph
    from packages.backend.src.cover_image import png_size, revision_object
    from packages.backend.src.errors import Problem, now, require

    def stage(key, role="admin", *, after=(), when=(), unless=()):
        return {
            "id": key,
            "assignee": role,
            "after": list(after),
            "when_any": list(when),
            "unless_any": list(unless),
        }

    monkeypatch.delenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", raising=False)
    graph.require_activation({"steps": ["admin"]})
    with pytest.raises(Problem, match="互換性") as failure:
        graph.require_activation({"access_steps": [stage("A")]})
    assert failure.value.code == 409
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    graph.require_activation({"steps": [stage("A")]})
    assert graph.normalize(["department", "admin"]) == ["department", "admin"]
    with pytest.raises(Problem, match="試行結果"):
        graph.normalize(["plan:{}"])
    with pytest.raises(Problem, match="混在"):
        graph.normalize([stage("A"), "admin"])
    with pytest.raises(Problem, match="段階のID"):
        graph.normalize(["stage:invalid"])
    for values, reason in (
        ([stage("A"), stage("A")], "重複"),
        ([stage("A", after=("unknown",))], "先行段階"),
        ([stage("A"), stage("B", after=("A", "A"))], "先行段階"),
        ([stage("A", after=("B",)), stage("B", after=("A",))], "循環"),
        ([stage("A", when=("x",), unless=("x",))], "適用条件"),
    ):
        with pytest.raises(Problem, match=reason) as failure:
            graph.normalize(values)
        assert failure.value.code == 422

    configured = graph.normalize(
        [
            stage("B", "delegate/team", after=("A",), when=("member",), unless=("stopped",)),
            stage("C", "person/reviewer", after=("B",)),
            stage("A", "admin"),
        ]
    )
    assert [graph.configured(value)["id"] for value in configured] == ["A", "B", "C"]
    assert graph.configuration_groups(configured[1]) == ["member", "stopped"]
    assert graph.configuration_groups("project_leader") == []
    assert graph.assignee(configured[1]) == "delegate/team"
    assert graph.assignee("admin") == "admin"
    layers = [("up", configured), ("low", ["project_leader", "project_leader"])]

    def belongs(key, actor):
        return (actor, key) in {
            ("reader", "member"),
            ("reader", "team"),
            ("stopped", "member"),
            ("stopped", "stopped"),
        }

    actual = graph.resolve(layers, belongs, "reader")
    rows = [graph.plan_stage(value) for value in actual]
    assert rows == [
        {"id": "up/A", "assignee": "admin", "after": []},
        {"id": "up/B", "assignee": "team", "after": ["up/A"]},
        {"id": "up/C", "assignee": "person/reviewer", "after": ["up/B"]},
        {"id": "low/0", "assignee": "project_leader", "after": ["up/C"]},
    ]
    assert graph.assignee(actual[1]) == "team"
    skipped = [graph.plan_stage(value) for value in graph.resolve(layers, belongs, "stopped")]
    assert skipped == [
        {"id": "up/A", "assignee": "admin", "after": []},
        {"id": "up/C", "assignee": "person/reviewer", "after": ["up/A"]},
        {"id": "low/0", "assignee": "project_leader", "after": ["up/C"]},
    ]
    unrestricted = [graph.plan_stage(value) for value in graph.resolve(layers, belongs, None)]
    assert unrestricted[1] == {"id": "up/B", "assignee": "delegate/team", "after": ["up/A"]}
    assert graph.delegated("delegate/team", belongs, "outsider") == "project_leader"
    assert graph.ready(rows, {"up/A"}) == [rows[1]]
    item = {"steps": actual, "votes": ["manager", "leader"], "vote_stages": ["up/A", "up/B"]}
    assert graph.history(item) == [("up/A", "admin", "manager"), ("up/B", "team", "leader")]
    assert graph.unvoted(item) == actual[2:]
    for changes, reason in (({"vote_stages": ["up/A"]}, "段階"), ({"vote_stages": ["up/B", "up/A"]}, "承認順")):
        with pytest.raises(Problem, match=reason) as failure:
            graph.history(item | changes)
        assert failure.value.code == 409
    legacy = {"steps": ["admin", "project_leader"], "votes": ["manager"]}
    assert graph.history(legacy) == [(None, "admin", "manager")]
    assert graph.unvoted(legacy) == ["project_leader"]
    with pytest.raises(Problem, match="320"):
        graph.resolve([(str(i), [stage("s")]) for i in range(321)], belongs, None)

    signature = b"\x89PNG\r\n\x1a\n"

    def chunk(kind, payload=b""):
        return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload))

    def header(width=2, height=1, depth=8, mode=2, compression=0, filtering=0, interlace=0):
        return chunk(
            b"IHDR", struct.pack(">IIBBBBB", width, height, depth, mode, compression, filtering, interlace)
        )

    data = chunk(b"IDAT", zlib.compress(b"\x00" + b"\xa0\xb1\xc2" * 2))
    end = chunk(b"IEND")
    valid = signature + header() + data + end
    assert png_size(valid) == (2, 1)
    rgba = signature + header(mode=6) + chunk(b"IDAT", zlib.compress(b"\x00" + b"\x01\x02\x03\x04" * 2)) + end
    assert png_size(rgba) == (2, 1)
    palette = chunk(b"PLTE", b"\x00\x00\x00")
    text = chunk(b"tEXt", b"Comment\x00synthetic")
    gamma = chunk(b"gAMA", b"\x00\x00\x00\x01")
    assert png_size(signature + header() + palette + gamma + data + text + end) == (2, 1)
    for invalid in (
        b"not-png",
        signature + b"x" * 250_001,
        signature + header()[:-1],
        valid[:-1],
        valid + b"x",
        signature + chunk(b"IHDR", b"short") + data + end,
        signature + header(width=0) + data + end,
        signature + header(height=2049) + data + end,
        signature + header(width=2048, height=2048) + data + end,
        signature + header(depth=4) + data + end,
        signature + header(mode=1) + data + end,
        signature + header(compression=1) + data + end,
        signature + header(filtering=1) + data + end,
        signature + header(interlace=1) + data + end,
        signature + header() + data + chunk(b"IEND", b"bad"),
        signature + header() + gamma + gamma + data + end,
        signature + header() + chunk(b"gAMA", b"short") + data + end,
        signature + header() + chunk(b"acTL", b"animated") + data + end,
        signature + header() + data + text + data + end,
        signature + header() + chunk(b"IDAT", zlib.compress(b"bad")) + end,
        signature + header() + chunk(b"IDAT", zlib.compress(b"\x05" + b"\x00" * 6)) + end,
        signature + header(mode=6) + chunk(b"tRNS", b"\x00" * 6) + data + end,
    ):
        with pytest.raises((ValueError, StopIteration, zlib.error)):
            png_size(invalid)
    body = {
        "sections": [{"heading": "節", "text": "本文"}],
        "attachments": [{"name": "cover.PNG", "data": base64.b64encode(valid).decode()}],
    }
    assert revision_object(body) == body
    assert revision_object(body | {"cover_attachment": "cover.PNG"})["cover"] == {
        "name": "cover.PNG",
        "media_type": "image/png",
        "size": len(valid),
        "width": 2,
        "height": 1,
    }
    for changed, reason in (
        ({"cover_attachment": "other.png"}, "この版"),
        ({"cover_attachment": "cover.PNG", "attachments": [{"name": "cover.PNG", "data": "!"}]}, "静止PNG"),
    ):
        with pytest.raises(Problem, match=reason) as failure:
            revision_object(body | changed)
        assert failure.value.code == 422
    require(True)
    with pytest.raises(Problem) as failure:
        require(False)
    assert (failure.value.code, str(failure.value)) == (403, "この操作を行う権限がありません。")
    with pytest.raises(Problem) as failure:
        require(False, 409, "世代不一致")
    assert (failure.value.code, str(failure.value)) == (409, "世代不一致")
    before = datetime.now(UTC)
    observed = datetime.fromisoformat(now())
    assert before <= observed <= datetime.now(UTC) and observed.utcoffset().total_seconds() == 0


def test_expanded_validator_unit_boundaries(tmp_path, monkeypatch, capsys):
    """検査元と実行された直接検査を照合し、不正な元・重複・未実行を拒否して、URL入力の制約欠落を検出する。"""
    import json
    import runpy
    from pathlib import Path
    from xml.etree import ElementTree as ET

    from packages.backend.src.api import app
    from packages.tools.ci import objectives, provenance
    from packages.tools.testing import condition_results as conditions
    from packages.tools.testing.parameter_contract import PARAMETERS, constrained, inventory

    command = Path(conditions.__file__).resolve()
    api = app.openapi()
    expected = inventory(api)
    assert expected["GET", "/api/groups/{key}/members", 422] >= {
        "GET-/api/groups/{key}/members-limit-0",
        "GET-/api/groups/{key}/members-offset-0",
    }
    assert not constrained({"type": "string"}, True, "path")
    assert constrained({"type": "string"}, True, "query")
    assert not constrained({"anyOf": [{"type": "string"}, {"type": "null"}]}, False, "query")
    assert constrained({"anyOf": [{"type": "integer"}, {"type": "null"}]}, False, "query")
    assert constrained({"type": "string", "pattern": "^[0-9]+$"}, True, "path")
    refs = next(p for p in PARAMETERS if p.path == "/api/catalog" and p.name == "references")
    limits = next(p for p in PARAMETERS if p.path == "/api/groups/{key}/members" and p.name == "limit")
    assert refs.location_for(0) == ["query", "references", 0]
    assert refs.location_for(1) == ["query", "references"]
    assert limits.location_for(0) == ["query", "limit"]
    missing = deepcopy(api)
    route = missing["paths"]["/api/groups/{key}/members"]["get"]
    route["parameters"] = [p for p in route["parameters"] if p["name"] != "limit"]
    with pytest.raises(ValueError, match="URL入力制約"):
        inventory(missing)
    widened = deepcopy(api)
    (limit,) = [
        p for p in widened["paths"]["/api/groups/{key}/members"]["get"]["parameters"] if p["name"] == "limit"
    ]
    limit["schema"]["anyOf"][0].pop("maximum")
    with pytest.raises(ValueError, match="URL入力制約"):
        inventory(widened)

    monkeypatch.chdir(tmp_path)
    Path("fixture.py").write_text(
        "def test_case(expected_error, value):\n"
        "    if value:\n"
        "        assert value == 9\n"
        "    with expected_error(ValueError):\n"
        "        int('invalid')\n"
        "    def helper():\n"
        "        assert value > 0\n"
        "    class Hidden:\n"
        "        def test_hidden(self):\n"
        "            assert value > 0\n"
        "async def test_async():\n"
        "    assert await ready()\n"
        "def test_duplicate(a, b):\n"
        "    assert a; assert b\n"
    )
    key = "fixture.py::test_case"
    sources = {}
    assert conditions.check_inventory(key, sources) == {"assertions": {3}, "expected_errors": {4}}
    assert conditions.check_inventory("fixture.py::test_async", sources) == {
        "assertions": {12},
        "expected_errors": set(),
    }
    for illegal in ("../fixture.py::test_case", "/tmp/fixture.py::test_case", "fixture.txt::test_case"):
        with pytest.raises(ValueError, match="参照元が不正"):
            conditions.check_inventory(illegal, sources)
    with pytest.raises(ValueError, match="参照元がありません"):
        conditions.check_inventory("fixture.py::test_missing", sources)
    with pytest.raises(ValueError, match="複数の検査式"):
        conditions.check_inventory("fixture.py::test_duplicate", sources)

    records = {"QA": {"conditions": {"QA-001": "test_case", "QA-002": None}}}
    node = key + "[one]"
    plan = [node]
    evidence = Path("build/evidence")
    evidence.mkdir(parents=True)
    (evidence / "test-plan.json").write_text(json.dumps(plan))
    report = evidence / "tests.xml"

    def make_xml(*nodes, lines=(), exception_lines=(), kind=None):
        suite = ET.Element("testsuite")
        for name in nodes:
            case = ET.SubElement(suite, "testcase")
            props = ET.SubElement(case, "properties")
            if name is not None:
                ET.SubElement(props, "property", name="nodeid", value=name)
            for line in lines:
                ET.SubElement(props, "property", name="assertion_line", value=str(line))
            for line in exception_lines:
                ET.SubElement(props, "property", name="expected_error_line", value=str(line))
            if kind:
                ET.SubElement(case, kind)
        ET.ElementTree(suite).write(report)

    make_xml(None, kind="error")
    with pytest.raises(ValueError, match="テスト収集失敗"):
        conditions.summarize(records, plan, report)
    make_xml(None)
    with pytest.raises(ValueError, match="識別子"):
        conditions.summarize(records, plan, report)
    for nodes in ((node, node), ("fixture.py::unknown",)):
        make_xml(*nodes)
        with pytest.raises(ValueError, match="実行計画"):
            conditions.summarize(records, plan, report)
    make_xml(node, lines=(7,), exception_lines=(4,))
    with pytest.raises(ValueError, match="実行行"):
        conditions.summarize(records, plan, report)
    make_xml(node, lines=(3,), exception_lines=(4,))
    good = conditions.summarize(records, plan, report)
    assert good["QA-001"]["status"] == "合格" and good["QA-002"]["status"] == "対象外"
    assert good["QA-001"]["assertions"] == [{"test": key, "expected": [3], "missing": []}]
    assert good["QA-001"]["expected_errors"] == [{"test": key, "expected": [4], "missing": []}]
    for kind, desired in (("error", "不合格"), ("skipped", "未実行")):
        make_xml(node, kind=kind)
        assert conditions.summarize(records, plan, report)["QA-001"]["status"] == desired

    source = {"sha": "f" * 40}
    monkeypatch.setattr(objectives, "catalog", lambda: records)
    monkeypatch.setattr(provenance, "identity", lambda: source)
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "2")
    make_xml(node)
    with pytest.raises(SystemExit, match="未達"):
        runpy.run_path(str(command), run_name="__main__")
    failed = json.loads((evidence / "condition-results.json").read_text())
    assert failed["source"] == source and failed["attempt"] == 2
    assert failed["conditions"]["QA-001"]["status"] == "検査式未実行"
    printed = capsys.readouterr().out
    assert "検査式未実行 [3]" in printed and "例外検査未実行 [4]" in printed
    make_xml(node, lines=(3,), exception_lines=(4,))
    runpy.run_path(str(command), run_name="__main__")
    actual = json.loads((evidence / "condition-results.json").read_text())
    assert actual == {"source": source, "attempt": 2, "conditions": good}


def test_expanded_provenance_unit_boundaries(tmp_path, monkeypatch, capsys, coverage_samples):
    """実行元・再試行・要件変更・再生成・公開証跡を独立期待値で照合し、欠測や改変を拒む。"""
    import json
    import runpy
    import shutil
    import subprocess
    import sys
    from pathlib import Path
    from xml.etree import ElementTree as ET

    from packages.tools.ci import (
        artifact_source,
        design_check,
        formal_scope,
        requirements,
        rollout,
        sanitize_evidence,
    )
    from packages.tools.testing import evidence, provenance_coverage

    commands = {
        module.__name__: Path(module.__file__).resolve()
        for module in (
            artifact_source,
            design_check,
            requirements,
            sanitize_evidence,
            provenance_coverage,
        )
    }
    root = tmp_path / "repo"
    root.mkdir()
    monkeypatch.chdir(root)
    subprocess.run(["git", "init", "-q", "-b", "main"], check=True)
    samples = root / "tests"
    samples.mkdir()
    spec = samples / "test_case.py"
    spec.write_text('def test_case():\n    """初版条件"""\n    assert 1 == 1\n')
    (samples / "fixture.txt").write_text("補助入力")
    subprocess.run(["git", "add", "tests"], check=True)
    subprocess.run(
        [
            "git",
            "-c",
            "user.name=fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "commit",
            "-qm",
            "baseline",
        ],
        check=True,
    )
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    monkeypatch.setenv("GITHUB_REPOSITORY", "fixture/repo")
    monkeypatch.setenv("SOURCE_RUN", "42")
    monkeypatch.setenv("TARGET_SHA", sha)
    monkeypatch.setenv("GITHUB_RUN_ID", "42")
    monkeypatch.setenv("VERIFIED_COMMIT", sha)
    monkeypatch.setenv("GITHUB_EVENT_NAME", "push")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "3")
    monkeypatch.delenv("PR_NUMBER", raising=False)
    source = {"repository": "fixture/repo", "sha": sha, "run": "42", "pr": "", "event": "push"}
    out = root / "build/evidence"
    out.mkdir(parents=True)

    def entry(module, *args):
        monkeypatch.setattr(sys, "argv", [str(commands[module.__name__]), *map(str, args)])
        runpy.run_path(str(commands[module.__name__]), run_name="__main__")

    keys = ("acceptance", "distribution", "scale", "architecture", "replay", "references")
    jobs = {
        key: {"result": "success", "outputs": {"artifact": str(index), "digest": "a" * 64, "attempt": "2"}}
        for index, key in enumerate(keys, 1)
    }
    monkeypatch.setenv("PRODUCERS", json.dumps(jobs))
    entry(artifact_source)
    producer = json.loads((out / "producers.json").read_text())
    assert producer["source"] == source and producer["attempt"] == 3
    assert producer["jobs"]["distribution"]["artifact"] == "2"
    assert producer["reachability"]["artifact"] == "6"
    report_jobs = [
        {"name": "distribution", "conclusion": "success", "head_sha": sha, "run_attempt": 2},
        {"name": "reports", "conclusion": "success", "head_sha": sha, "run_attempt": 3},
    ]
    artifact = {
        "name": "distribution-2",
        "id": 2,
        "expired": False,
        "digest": "sha256:" + "a" * 64,
        "workflow_run": {"head_sha": sha, "id": 42},
    }
    historical = artifact | {"name": "verification", "id": 10}
    live = {"archive": producer}
    requests = []

    def gh(args, **kwargs):
        requests.append(args)
        if args[:2] != ["gh", "api"]:
            raise AssertionError(args)
        route = args[-1]
        if route == "repos/fixture/repo/actions/runs/42/jobs?per_page=100&filter=latest":
            return json.dumps([{"jobs": report_jobs[:1]}, {"jobs": report_jobs[1:]}]).encode()
        if route == "repos/fixture/repo/actions/runs/42/artifacts?per_page=100":
            return json.dumps([{"artifacts": [artifact]}, {"artifacts": [historical]}]).encode()
        if route == f"repos/fixture/repo/contents/commits/{sha}/producers.json?ref=evidence":
            return json.dumps(live["archive"]).encode()
        raise AssertionError(route)

    with monkeypatch.context() as offline:
        offline.setattr(artifact_source.subprocess, "check_output", gh)
        entry(artifact_source, "distribution")
        assert capsys.readouterr().out.strip() == "artifact=2"
        assert [call[-1].split("?")[0].split("/")[-1] for call in requests] == [
            "jobs",
            "artifacts",
            "producers.json",
        ]
        entry(artifact_source, "verification")
        assert capsys.readouterr().out.strip() == "artifact=10"
        live["archive"] = producer | {"source": source | {"run": "41"}}
        with pytest.raises(ValueError, match="別の検証結果"):
            entry(artifact_source, "distribution")
        offline.setenv("SOURCE_RUN", "42/other")
        with pytest.raises(ValueError, match="実行番号"):
            artifact_source.lookup("distribution")
    with pytest.raises(ValueError, match="生成元が不足"):
        artifact_source.producers({"acceptance": jobs["acceptance"]}, 3)
    with pytest.raises(ValueError, match="生成元の失敗"):
        artifact_source.producer_output("distribution", jobs["distribution"] | {"result": "failure"}, 3)
    with pytest.raises(ValueError, match="生成元の失敗"):
        artifact_source.producer_output(
            "distribution",
            {"result": "success", "outputs": jobs["distribution"]["outputs"] | {"artifact": "0"}},
            3,
        )
    with pytest.raises(ValueError, match="生成ジョブ"):
        artifact_source.select(report_jobs + report_jobs, [artifact], "distribution", sha, 42)
    with pytest.raises(ValueError, match="実行元"):
        artifact_source.select(report_jobs, [artifact | {"digest": "bad"}], "distribution", sha, 42)
    with pytest.raises(ValueError, match="欠落"):
        artifact_source.select(
            report_jobs, [historical, historical | {"name": "verification-2"}], "verification", sha, 42
        )

    # 実Gitで受入文の追加と既存文だけの機能追加を区別する。
    monkeypatch.delenv("PR_BASE", raising=False)
    entry(requirements)
    assert json.loads((out / "requirements.json").read_text()) == {"tests/test_case.py::test_case": "初版条件"}
    monkeypatch.setenv("PR_BASE", sha)
    monkeypatch.setenv("PR_BRANCH", "feat/fixture")
    monkeypatch.delenv("PR_TITLE", raising=False)
    with pytest.raises(ValueError, match="新しい受入条件"):
        entry(requirements)
    spec.write_text('def test_case():\n    """改訂条件"""\n    assert 1 == 1\n')
    entry(requirements)
    assert json.loads((out / "requirements.json").read_text()) == {"tests/test_case.py::test_case": "改訂条件"}
    monkeypatch.setenv("PR_BRANCH", "fix/fixture")
    monkeypatch.setenv("PR_TITLE", "feat: fixture")
    entry(requirements)
    monkeypatch.setenv("PR_TITLE", "fix: fixture")
    entry(requirements)
    with pytest.raises(ValueError, match="受入条件が必要"):
        requirements.acceptance("def test_case(): pass", "tests/test_case.py")

    # 形式正本の有無と、文言変更を実際のAST変更から区別する。
    model = root / "model.qnt"
    bindings = {"QA-001": (str(model),)}
    monkeypatch.setattr(formal_scope, "BINDINGS", bindings)
    records = {"QA": {"conditions": {"QA-001": "test_case"}}}
    point = "tests/test_case.py::test_case"
    current = {point: "改訂条件"}
    old = {point: "初版条件"}
    original = 'def test_case():\n    """初版条件"""\n    assert 1 == 1\n'
    with pytest.raises(ValueError, match="参照先がありません"):
        formal_scope.verify(records, current, {}, set(), lambda _: original)
    model.write_text("module fixture {}")
    formal_scope.verify(records, current, {}, set(), lambda _: original)
    formal_scope.verify(records, current, current, set(), lambda _: original)
    formal_scope.verify(records, current, old, {str(model)}, lambda _: original)
    with pytest.raises(ValueError, match="モデル・実装観測"):
        formal_scope.verify(records, current, old, set(), lambda _: original)
    spec.write_text('def test_case():\n    """改訂条件"""\n    assert 2 == 2\n')
    formal_scope.verify(records, current, old, set(), lambda _: original)
    with pytest.raises(ValueError, match="形式対象の観測"):
        formal_scope.observation("value = 1", "test_case")

    # 再生成器の境界は固定出力のfixture。実際のコピー・再生成順序・バイト照合を試験する。
    baseline = root / "rebuild"
    baseline.mkdir()
    for name in design_check.INPUTS:
        file = baseline / name
        if name == "screenshots":
            file.mkdir()
            (file / "image.png").write_bytes(b"synthetic")
        else:
            file.write_bytes(b"fixture-input")
    expected_outputs = {
        "requirements.json": b"requirements",
        "report.md": b"observed",
        "handoff.md": b"handoff",
        "design.md": b"design",
    }
    for name, content in expected_outputs.items():
        (baseline / name).write_bytes(content)
    order = []

    def generated(name, dest):
        assert (dest / "screenshots/image.png").read_bytes() == b"synthetic"
        assert not (dest / name).exists()
        order.append(name)
        (dest / name).write_bytes(expected_outputs[name])

    def generator(verify, dest):
        if verify:
            generated("design.md", dest)
        else:
            assert not list(dest.iterdir())
            (dest / "design.md").write_bytes(b"design-only")

    with monkeypatch.context() as stubs:
        from packages.tools import verify

        stubs.setattr(requirements, "main", lambda dest: generated("requirements.json", dest))
        stubs.setattr(evidence, "report", lambda dest: generated("report.md", dest))
        stubs.setattr(rollout, "handoff", lambda dest: generated("handoff.md", dest))
        stubs.setattr(verify, "generate", generator)
        stubs.setattr(design_check, "report", evidence.report)
        stubs.setattr(design_check, "generate", generator)
        design_check.check(baseline)
        assert order == list(expected_outputs)
        (baseline / "report.md").write_bytes(b"edited")
        with pytest.raises(ValueError, match="report.md"):
            design_check.check(baseline)
        entry(design_check, "--design")
        (baseline / "report.md").write_bytes(b"observed")
        local = root / "separate"
        local.mkdir()
        shutil.copytree(baseline, local / "build/evidence")
        stubs.chdir(local)
        entry(design_check)
    # 実際の sanitize CLI はエラー判定を残して認証値・出力を除去する。
    xml = root / "private.xml"
    case = ET.Element("testcase")
    props = ET.SubElement(case, "properties")
    ET.SubElement(props, "property", name="nodeid", value=point)
    ET.SubElement(
        props,
        "property",
        name="observation",
        value="HTTP 403 Basic abc123 password=fixture-secret eyJabc.def.ghi user@example.invalid",
    )
    ET.SubElement(case, "system-err").text = "private-error"
    for kind in ("error", "failure", "skipped"):
        ET.SubElement(case, kind, message="private").text = "private"
    ET.ElementTree(case).write(xml)
    entry(sanitize_evidence, xml)
    public = ET.parse(xml).getroot()
    assert public.find("./properties/property[@name='nodeid']").get("value") == point
    assert (
        public.find("./properties/property[@name='observation']").get("value")
        == "HTTP 403 Basic [非表示] password=[非表示] [非表示] [非表示]"
    )
    assert public.find("system-err") is None
    assert all(
        public.find(kind).text is None and not public.find(kind).attrib for kind in ("error", "failure", "skipped")
    )

    # 計測の公開CLIは同じ試行の元データだけを再採用する。
    target = root / provenance_coverage.TARGET
    target.parent.mkdir(parents=True)
    target.write_text("pass\n")
    (root / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline=90\nbranch=85\n")
    counts = {"num_statements": 100, "covered_lines": 90, "num_branches": 100, "covered_branches": 85}
    raw = root / "raw.json"
    raw.write_text(
        json.dumps(
            {"meta": {"branch_coverage": True}, "files": {provenance_coverage.TARGET: coverage_samples(counts)}}
        )
    )
    report = root / "validated.json"
    entry(provenance_coverage, raw, report)
    revision = json.loads(report.read_text())
    assert revision["source"] == source and revision["attempt"] == 3
    assert revision["coverage"]["line"] == {"covered": 90, "total": 100, "minimum_percent": 90}
    assert revision["coverage"]["branch"] == {"covered": 85, "total": 100, "minimum_percent": 85}
    assert "90/100" in capsys.readouterr().out
    entry(provenance_coverage, raw, report, "--check-attempt", 3)
    assert "一致しました" in capsys.readouterr().out
    with pytest.raises(ValueError, match="試行番号"):
        entry(provenance_coverage, raw, report, "--check-attempt", 4)
    raw.write_text(raw.read_text() + "\n")
    with pytest.raises(ValueError, match="元データ"):
        entry(provenance_coverage, raw, report, "--check-attempt", 3)


def test_expanded_orchestration_unit_boundaries(tmp_path, monkeypatch, capsys, expected_error):
    """必須ゲート・画面工程・証跡復旧の実際の入口で、欠落・失敗・別版・意図しない上書きを拒む。"""
    import hashlib
    import json
    import os
    import runpy
    import subprocess
    import sys
    from pathlib import Path

    from packages.backend.src.api import app
    from packages.tools.ci import (
        browser_runs,
        browser_trace,
        formal_scope,
        gates,
        objectives,
        provenance,
        reachability,
        recover_evidence,
    )

    entries = {
        module.__name__: Path(module.__file__).resolve()
        for module in (gates, browser_runs, browser_trace, recover_evidence)
    }
    root = tmp_path / "repo"
    root.mkdir()
    monkeypatch.chdir(root)

    def invoke(module, *args):
        monkeypatch.setattr(sys, "argv", [str(entries[module.__name__]), *map(str, args)])
        runpy.run_path(str(entries[module.__name__]), run_name="__main__")

    def git(*args):
        return subprocess.check_output(["git", *args], text=True).strip()

    def commit(message):
        git("add", ".")
        git("-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", message)
        return git("rev-parse", "HEAD")

    nodes = root / "tests"
    nodes.mkdir()
    test_file = nodes / "test_fixture.py"
    test_file.write_text('def test_fixture():\n    """原本の作成を照合する。"""\n    assert 1 == 1\n')
    (nodes / "helper.txt").write_text("補助入力")
    git("init", "-q", "-b", "main")
    (root / ".gitignore").write_text("build/\nevent.json\n")
    registry_path = root / "packages/tools/ci/registry.py"
    registry_path.parent.mkdir(parents=True)
    operations = sorted(gates.public_operations(app.routes))
    role = {
        "goal": "文書の確認",
        "actor": "読者",
        "term": "文書",
        "meaning": "最新版",
        "prerequisite": "閲覧権",
        "operations": operations,
        "conditions": {"QA-001": "test_fixture"},
    }
    records = {"QA": role}
    registry_path.write_text(
        "REGISTRY = (Requirement("
        + ", ".join(
            map(
                repr,
                (
                    "QA",
                    role["goal"],
                    role["actor"],
                    role["term"],
                    role["meaning"],
                    role["prerequisite"],
                    operations,
                    [["QA-001", "test_fixture"]],
                ),
            )
        )
        + "),)\n"
    )
    old = commit("baseline")
    monkeypatch.setattr(objectives, "CATALOG", registry_path)
    monkeypatch.setattr(objectives, "catalog", lambda: records)
    monkeypatch.setattr(formal_scope, "BINDINGS", {})
    reach_calls = []

    def local_reach(base, read_git, output, *, producer, attempt):
        assert read_git("rev-parse", "HEAD").strip() == git("rev-parse", "HEAD")
        reach_calls.append((base, producer, attempt))
        output.write_text(json.dumps({"fixture": True}))

    # 到達性解析そのものは独立した既存テスト。ここは本物のGitと受入台帳で呼出し順序・引数・判定を検査。
    monkeypatch.setattr(reachability, "check", local_reach)
    for name in ("PR_BASE", "VERIFIED_COMMIT", "PR_NUMBER"):
        monkeypatch.delenv(name, raising=False)
    invoke(gates, "references")
    result = json.loads(capsys.readouterr().out)
    assert set(result["required"]) == {"G1", "G2", "G3", "G4", "G5"}
    assert (root / "build/evidence/objectives.md").read_text().count("QA-001") == 1
    assert reach_calls == [(None, None, None)]

    test_file.write_text('def test_fixture():\n    """原本と保存後の値を照合する。"""\n    assert 2 == 2\n')
    current = commit("change")
    point = "tests/test_fixture.py::test_fixture"
    body = "受入変更理由：保存後の値を独立観測\n要件への影響：機能変更\n要件対応：QA-001 " + point
    event = root / "event.json"
    event.write_text(json.dumps({"pull_request": {"body": body}}))
    monkeypatch.setenv("PR_BASE", old)
    monkeypatch.setenv("VERIFIED_COMMIT", current)
    monkeypatch.setenv("GITHUB_REPOSITORY", "fixture/repo")
    monkeypatch.setenv("GITHUB_RUN_ID", "42")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "2")
    monkeypatch.setenv("PR_NUMBER", "7")
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(event))
    invoke(gates, "references")
    changed = json.loads(capsys.readouterr().out)
    assert changed["changes"] == ["実装・要件"]
    assert reach_calls[-1] == (
        old,
        {"repository": "fixture/repo", "sha": current, "run": "42", "pr": "7", "event": "pull_request"},
        2,
    )
    assert "原本と保存後の値" in (root / "build/evidence/objectives.md").read_text()
    event.write_text(json.dumps({"pull_request": {"body": ""}}))
    with expected_error(ValueError, match="受入変更理由"):
        invoke(gates, "references")
    event.write_text(json.dumps({"pull_request": {"body": body.split("\n要件対応")[0]}}))
    with expected_error(ValueError, match="要件対応"):
        invoke(gates, "references")
    event.write_text(json.dumps({"pull_request": {"body": body}}))
    # 旧版のJSON台帳を読む経路も実際のGitに保持する。
    registry_path.unlink()
    registry_path.with_name("conditions.json").write_text(json.dumps(records))
    fallback = commit("legacy catalog")
    monkeypatch.setenv("PR_BASE", fallback)
    monkeypatch.setenv("VERIFIED_COMMIT", fallback)
    invoke(gates, "references")
    assert json.loads(capsys.readouterr().out)["required"] == ["G1", "G2", "G3", "G4", "G5"]
    registry_path.with_name("conditions.json").unlink()
    empty_base = commit("before catalog")
    monkeypatch.setenv("PR_BASE", empty_base)
    monkeypatch.setenv("VERIFIED_COMMIT", empty_base)
    invoke(gates, "references")
    assert json.loads(capsys.readouterr().out)["required"] == ["G1", "G2", "G3", "G4", "G5"]

    monkeypatch.setenv("RESULTS", json.dumps({"references": {"result": "success"}}))
    invoke(gates, "G1")
    monkeypatch.setenv(
        "RESULTS",
        json.dumps(
            {
                "G1": {"result": "success"},
                "G2": {"result": "success"},
                "G3": {"result": "success"},
                "G4": {"result": "success"},
                "G5": {"result": "success"},
            }
        ),
    )
    invoke(gates, "test")
    with expected_error(ValueError, match="必須ジョブ"):
        invoke(gates, "G1")
    for body, message in (
        ("要件への影響：不明", "機能追加または機能変更"),
        ("要件への影響：機能変更\n要件対応：不正な形式", "固定条件ID"),
        ("要件への影響なし：内部だけ", "公開操作"),
    ):
        new = {"QA": role | {"operations": [*operations, "DELETE /fixture"]}}
        with expected_error(ValueError, match=message):
            gates.validate_impact_declaration(body, new, {point: "検証"}, records, {point: "検証"})
    with expected_error(ValueError, match="条件ID:"):
        gates.validate_registry({"QA": role | {"conditions": {"QA-incorrect": "test_fixture"}}}, set(operations))
    retired = {
        "QA": role
        | {"conditions": {"QA-001": None}, "retired": {"QA-001": {"reason": "置換", "alternative": "QA-002"}}}
    }
    gates.validate_registry(retired, set(operations), records)
    gates.placement(
        ["docs/readme.md", "packages/backend", "packages/tools/verify.py", "packages/backend/src/api.py"]
    )
    assert gates.selection(["pyproject.toml"])["changes"] == ["依存"]
    assert gates.selection(["docs/readme.md"])["changes"] == ["文書"]
    assert gates.selection(["unmapped"])["changes"] == ["影響不明"]

    assert gates.validate_impact_declaration("要件への影響なし：内部のみ", records, {point: "観測"}) == {
        "classification": "影響なし",
        "reason": "内部のみ",
        "links": {},
    }
    with expected_error(ValueError, match="混在"):
        gates.validate_impact_declaration(
            "要件への影響なし：内部のみ\n要件対応：QA-001 " + point, records, {point: "観測"}, records
        )
    declared = "要件への影響：機能変更\n要件対応：QA-001 " + point
    assert gates.validate_impact_declaration(declared, records, {point: "観測"}, records)["links"] == {
        "QA-001": point
    }
    assert gates.validate_impact_declaration(
        declared, records, {point: "観測"}, retired, {}, changed_tests=(point,)
    )["links"] == {"QA-001": point}
    with monkeypatch.context() as dependency_fixture:
        dependency_fixture.setattr(
            gates, "package_dependencies", lambda: {("backend", "model"), ("frontend", "backend")}
        )
        affected = gates.selection(["packages/model/src/fixture.py"])
        assert "tests/test_api.py" in affected["impacted_suites"]
        assert "tests/architecture/test_portal.py" in affected["impacted_suites"]
        assert affected["required"] == ["G1", "G2", "G3", "G4", "G5"]

    # Nodeの外側にローカルfixture実行ファイルを置く。実Chromeの実測と混同せず、実子プロセス・分割・環境・失敗を観測。
    src = root / "packages/frontend/src/web_app"
    dist = root / "packages/frontend/dist"
    src.mkdir(parents=True)
    dist.mkdir(parents=True)
    for name in ("app.py", "workspace.py"):
        (src / name).write_text("def step():\n    return 1\n")
        (dist / name).write_bytes((src / name).read_bytes())
    binary = root / "bin/node"
    binary.parent.mkdir()
    binary.write_text(
        "#!"
        + sys.executable
        + "\n"
        + """
import json, os, sys
from pathlib import Path
names={'lifecycle.cjs':'lifecycle','markdown-intake.cjs':'intake','portal.cjs':'portal','demo_review.cjs':'demo','guide_check.cjs':'guides'}
stage=names[Path(sys.argv[1]).name]
root=Path(os.environ['FIXTURE_RECORDS'])
root.mkdir(exist_ok=True)
record={'args':sys.argv[1:],'port':os.environ['FUMITSUGI_TEST_PORT'],'python':os.environ['FUMITSUGI_BROWSER_PYTHON'],'comparison':os.getenv('UI_COMPARISON_DIR'),'traced':bool(os.getenv('FUMITSUGI_E2E_TRACE'))}
(root/(stage+'.json')).write_text(json.dumps(record))
if os.getenv('FIXTURE_FAIL')==stage:
    sys.exit(9)
if 'FUMITSUGI_E2E_TRACE' in os.environ:
    trace=json.loads(os.environ['FUMITSUGI_E2E_TRACE'])
    row={k:trace[k] for k in ('source','stage','port')}
    row.update(injections=1,errors=0,versions=['3.12.7'],arcs={'app.py':[[-1,2],[2,-1]],'workspace.py':[[-1,2],[2,-1]]})
    Path(trace['output']).write_text(json.dumps(row))
"""
    )
    binary.chmod(0o755)
    monkeypatch.setenv("PATH", str(binary.parent) + os.pathsep + os.environ["PATH"])
    recorded = root / "records"
    monkeypatch.setenv("FIXTURE_RECORDS", str(recorded))
    monkeypatch.setenv("UI_COMPARISON_DIR", "must-not-leak")
    monkeypatch.delenv("FUMITSUGI_E2E_TRACE", raising=False)
    source = {"repository": "fixture/repo", "sha": empty_base, "run": "42", "pr": "7", "event": "pull_request"}
    invoke(browser_runs, "--workers", 1)
    receipt = json.loads(browser_runs.RUN_RECEIPT.read_text())
    assert receipt["source"] == source and receipt["workers"] == 1
    assert tuple(r["id"] for r in receipt["stages"]) == ("lifecycle", "intake", "portal", "demo", "guides")
    records_from_node = {
        name: json.loads((recorded / (name + ".json")).read_text()) for name in browser_runs.COMMANDS
    }
    assert records_from_node["lifecycle"]["args"] == ["tests/e2e/lifecycle.cjs", "--local"]
    assert records_from_node["intake"]["comparison"] == "build/evidence/demo-intake"
    assert records_from_node["portal"]["comparison"] is None and not records_from_node["portal"]["traced"]
    assert records_from_node["guides"]["port"] == "8042" and records_from_node["demo"]["port"] == "8043"
    assert all(v["python"] == sys.executable for v in records_from_node.values())
    invoke(browser_runs, "--workers", 2, "--trace")
    verified = json.loads(browser_trace.REPORT.read_text())
    assert set(verified["stages"]) == set(browser_runs.COMMANDS)
    assert verified["source"] == source and verified["stages"]["portal"]["versions"] == ["3.12.7"]
    assert verified["inventory"]["app.py"]["sha256"] == hashlib.sha256((src / "app.py").read_bytes()).hexdigest()
    assert json.loads((recorded / "intake.json").read_text())["traced"]
    invoke(browser_trace)
    assert "| portal | 3.12.7 | 2/2 | 4 |" in capsys.readouterr().out
    with expected_error(ValueError, match="分割数"):
        browser_runs.run(source, True)
    with expected_error(ValueError, match="完了していない"):
        invalid = deepcopy(receipt)
        invalid["stages"][0]["elapsed_ms"] = -1
        browser_runs.check_receipt(invalid, source)
    for stage in ("demo", "guides"):
        monkeypatch.setenv("FIXTURE_FAIL", stage)
        with expected_error(subprocess.CalledProcessError):
            invoke(browser_runs, "--trace")
        assert not browser_runs.RUN_RECEIPT.exists() and not browser_trace.REPORT.exists()
    monkeypatch.delenv("FIXTURE_FAIL")
    for key, value in (
        ("versions", []),
        ("versions", ["3.bad"]),
        ("injections", 0),
        ("arcs", {"app.py": [], "workspace.py": [[1, 2]]}),
    ):
        invalid = deepcopy(verified)
        invalid["stages"]["demo"][key] = value
        with expected_error(ValueError, match="ブラウザーPython"):
            browser_trace.check_report(
                invalid,
                source,
                root,
                {name: item["sha256"] for name, item in verified["inventory"].items()},
                browser_runs.PORTS,
            )

    # 実Git証跡の復旧CLIへ、合成artifactを渡す。破損・欠落・違う版・linkを拒否する。
    files_root = tmp_path / "artifact"
    files_root.mkdir()
    artifact = files_root / "verification"
    artifact.mkdir()
    archive = root / "archive"
    merge_sha = "b" * 40
    merged_source = {"sha": merge_sha, "repository": "fixture/repo", "run": "45", "pr": "", "event": "push"}
    pull = {
        "merged_at": "now",
        "merge_commit_sha": merge_sha,
        "number": 9,
        "head": {"sha": "a" * 40},
        "base": {"ref": "main", "repo": {"full_name": "fixture/repo"}},
    }
    (files_root / "merged-pulls.json").write_text(json.dumps([pull]))
    for filename in ("README.md", "evidence.md"):
        (artifact / filename).write_text("原本")
    conditions = artifact / "condition-results.json"
    conditions.write_text(json.dumps({"source": merged_source, "conditions": {"QA-001": {"status": "合格"}}}))
    provenance.manifest("verification", artifact, merged_source)
    monkeypatch.setenv("RUNNER_TEMP", str(files_root))
    monkeypatch.setenv("TARGET_SHA", merge_sha)
    monkeypatch.setenv("SOURCE_RUN", "45")
    invoke(recover_evidence)
    assert "4ファイル" in capsys.readouterr().out
    destination = archive / "commits" / merge_sha
    assert (destination / "README.md").read_text() == "原本"
    assert json.loads((destination / "merge.json").read_text()) == merged_source | {
        "head": "a" * 40,
        "merged_pr": 9,
    }
    assert (archive / "README.md").read_text().count(merge_sha) == 2
    invoke(recover_evidence)
    assert "0ファイル" in capsys.readouterr().out
    with expected_error(ValueError, match="統合SHA"):
        recover_evidence.recover(artifact, archive, merged_source | {"sha": "short"}, [pull])
    metadata = destination / "merge.json"
    original = metadata.read_bytes()
    metadata.write_text("{}")
    with expected_error(ValueError, match="既存の統合記録"):
        recover_evidence.recover(artifact, archive, merged_source, [pull])
    metadata.write_bytes(original)
    conditions.write_text(json.dumps({"source": merged_source, "conditions": {"QA-001": {"status": "未実行"}}}))
    provenance.manifest("verification", artifact, merged_source)
    with expected_error(ValueError, match="受入結果"):
        recover_evidence.recover(artifact, archive, merged_source, [pull])
    conditions.write_text(json.dumps({"source": merged_source, "conditions": {"QA-001": {"status": "合格"}}}))
    (artifact / "README.md").unlink()
    provenance.manifest("verification", artifact, merged_source)
    with expected_error(ValueError, match="必要な証跡"):
        recover_evidence.recover(artifact, archive, merged_source, [pull])
    (artifact / "README.md").write_text("原本")
    external = tmp_path / "external"
    external.write_text("保持")
    (artifact / "link").symlink_to(external)
    provenance.manifest("verification", artifact, merged_source)
    with expected_error(ValueError, match="成果物のリンク"):
        recover_evidence.recover(artifact, archive, merged_source, [pull])
    (artifact / "link").unlink()
    (artifact / ".git").mkdir()
    (artifact / ".git/fixture").write_text("拒否")
    provenance.manifest("verification", artifact, merged_source)
    with expected_error(ValueError, match="保存先"):
        recover_evidence.recover(artifact, archive, merged_source, [pull])
    (artifact / ".git/fixture").unlink()
    (artifact / ".git").rmdir()
    provenance.manifest("verification", artifact, merged_source)
    (destination / "link").symlink_to(external)
    with expected_error(ValueError, match="履歴のリンク"):
        recover_evidence.recover(artifact, archive, merged_source, [pull])
    (destination / "link").unlink()
    index = archive / "README.md"
    index.unlink()
    index.symlink_to(external)
    with expected_error(ValueError, match="索引のリンク"):
        recover_evidence.recover(artifact, archive, merged_source, [pull])
    assert external.read_text() == "保持"


def test_expanded_http_contract_unit_boundaries(tmp_path, monkeypatch, expected_error):
    """公開HTTP全経路の独立入力台帳、拒否の対応先、未実測応答の表示を別々に照合する。"""
    import runpy
    import sys
    from collections import Counter
    from pathlib import Path
    from xml.etree import ElementTree as ET

    from packages.backend.src.api import app
    from packages.tools.testing import body_contract, http_contracts, request_contract
    from packages.tools.testing.http_trace import CASE_OPERATIONS, boundary_operations
    from tests.architecture.test_http_evidence import add_case, boundary_sample, operation_sample

    specification = app.openapi()
    routes = request_contract.route_inventory(specification)
    cases = body_contract.body_inventory(specification)
    schemas = specification["components"]["schemas"]
    assert len(routes) == 58
    assert routes["GET", "/api/documents/{key}/versions/{revision}"] is None
    assert len(body_contract.SAMPLES) == 22
    # OpenAPIのrequestBodyを独立に走査して、固定の到達スキーマ母集団と照合する。
    # body_inventoryの固定指紋と到達母集団の同時削除を見逃さない。
    expected_schemas = {
        "AccessVote",
        "AnswerQuery",
        "ApprovalPreview-Input",
        "ApprovalStage",
        "Attachment",
        "Axis",
        "Border",
        "Bulletin",
        "Cell",
        "Chart",
        "ConfirmChange",
        "Document",
        "Evaluation",
        "ExpectedGeneration",
        "Fact",
        "Group",
        "InquiryAction",
        "Invitation",
        "MetadataField",
        "OrganizationChange",
        "PersonalDraft",
        "Pivot",
        "Placement",
        "ProfileUpdate",
        "PublicationControl",
        "Query",
        "Range",
        "Revision",
        "RouteSettings",
        "Rule",
        "Section",
        "Sheet",
        "ShelfChange",
        "Style",
        "Table",
        "Value",
        "Vote",
        "Workbook",
    }
    expected_schemas.update({"DataFilter", "NamedDataTable"})  # #196
    expected_schemas.update({"PivotAxis", "PivotDestination", "PivotValue", "PivotView"})  # #197
    expected_schemas.update({"ChartPlacement", "ChartSeries", "ChartView"})  # #198
    expected_schemas.update({"Protection", "ValidationRule", "ConditionalRule"})  # #201
    assert len(expected_schemas) == 50

    def direct_references(value):
        if isinstance(value, dict):
            ref = value.get("$ref")
            if ref is not None:
                assert ref.startswith("#/components/schemas/")
                yield ref.rsplit("/", 1)[1]
            for item in value.values():
                yield from direct_references(item)
        elif isinstance(value, list):
            for item in value:
                yield from direct_references(item)

    requests = [
        operation["requestBody"]["content"]["application/json"]["schema"]
        for path in specification["paths"].values()
        for operation in path.values()
        if isinstance(operation, dict) and "requestBody" in operation
    ]
    roots = {root for request in requests for root in direct_references(request)}
    assert len(requests) == 26 and len(roots) == 22
    assert roots == body_contract.SAMPLES.keys()
    reached = set(roots)
    pending = list(roots)
    while pending:
        for target in direct_references(schemas[pending.pop()]):
            if target not in reached:
                reached.add(target)
                pending.append(target)
    assert reached == expected_schemas
    assert body_contract.reachable_schemas(schemas) == expected_schemas
    assert body_contract.SCHEMA_DIGESTS.keys() == expected_schemas
    assert len(cases) == len({case.key for case in cases}) == 403
    assert routes["POST", "/api/documents/{key}/revisions"] == "Revision"
    assert routes["PUT", "/api/documents/{key}/personal-draft"] == "PersonalDraft"
    assert routes["GET", "/api/profile"] is None
    assert not request_contract.DECLARED_ONLY_404.keys() & set(request_contract.MISSING_TARGETS)
    assert len(request_contract.DECLARED_ONLY_404) == 24
    assert request_contract.DEPENDENCY_503 == {("GET", "/api/profile"), ("POST", "/api/invitations")}

    # 各ケースは独立コピーから1項目だけを除去・置換し、他の入力と元台帳を変更しない。
    samples = deepcopy(body_contract.SAMPLES)
    kinds = Counter()
    for case in cases:
        body = case.body()
        reference = samples[case.model]
        assert case.location[:2] == ["body", case.field]
        if case.invalid.label == "required":
            assert case.field in reference and set(body) == set(reference) - {case.field}
        else:
            assert case.field in body and body[case.field] == case.invalid.value
            assert set(body) == set(reference) | {case.field}
        assert {k: v for k, v in body.items() if k != case.field} == {
            k: v for k, v in reference.items() if k != case.field
        }
        kinds[case.invalid.label] += 1
        if case.invalid.label == "required":
            # 次のケースの正常形を汚染しない。
            body["unexpected"] = True
    assert body_contract.SAMPLES == samples
    assert kinds["required"] > 0 and kinds["count-over"] > 0 and kinds["length-over"] > 0
    required = next(c for c in cases if c.key == "PUT-/api/profile-name-required")
    assert required.location == ["body", "name"] and required.body() == {"expected": 0, "display_name": "表示名"}
    nested = next(c for c in cases if c.key == "POST-/api/documents/{key}/revisions-sections-text-over")
    assert nested.location == ["body", "sections", 0, "text"] and len(nested.body()["sections"][0]["text"]) == 8001
    copy = nested.body()
    copy["sections"][0]["text"] = "変更"
    assert len(nested.body()["sections"][0]["text"]) == 8001
    assert [e.label for e in body_contract.string_errors(3, allow_empty=True)] == ["length-over", "non-string"]
    assert [e.label for e in body_contract.list_errors(2, "x", minimum=True)] == [
        "count-over",
        "empty",
        "non-array",
    ]

    unused = deepcopy(specification)
    unused["paths"]["/api/profile"]["parameters"] = {"description": "非操作"}
    assert request_contract.route_inventory(unused) == routes
    altered = deepcopy(specification)
    altered["paths"]["/api/profile"]["get"]["responses"]["500"]["content"] = {}
    with expected_error(ValueError, match="共通HTTP応答契約の変更"):
        request_contract.route_inventory(altered)
    altered = deepcopy(specification)
    altered["paths"].pop("/api/profile")
    with expected_error(ValueError, match="公開HTTP操作・入力の母集団差分"):
        request_contract.route_inventory(altered)
    with monkeypatch.context() as local:
        local.delitem(body_contract.FORM_FIELDS, "ProfileUpdate")
        with expected_error(ValueError, match="入力モデルの母集団"):
            body_contract.body_inventory(specification)

    # スキーマと期待値のどちらも同じ変更をして偽合格させない。不変の固定fingerprintへ照合する。
    for name, key, value in (
        ("ProfileUpdate", "additionalProperties", True),
        ("Revision", "required", ["title", "sections"]),
        ("Group", "properties", {}),
    ):
        altered = deepcopy(specification)
        altered["components"]["schemas"][name][key] = value
        with expected_error(ValueError, match="本文入力の必須項目"):
            body_contract.body_inventory(altered)
    altered = deepcopy(specification)
    altered["components"]["schemas"]["Section"]["properties"]["text"]["maxLength"] += 1
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_contract.body_inventory(altered)
    altered = deepcopy(specification)
    altered["components"]["schemas"]["Revision"]["properties"]["sections"]["items"]["$ref"] = (
        "#/components/schemas/Fact"
    )
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_contract.body_inventory(altered)
    altered = deepcopy(specification)
    altered["components"]["schemas"]["DataFilter"]["properties"]["values"]["maxItems"] += 1
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_contract.body_inventory(altered)
    altered = deepcopy(specification)
    altered["components"]["schemas"]["PivotView"]["properties"]["values"]["maxItems"] += 1
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_contract.body_inventory(altered)
    altered = deepcopy(specification)
    altered["components"]["schemas"]["ChartView"]["properties"]["series"]["maxItems"] += 1
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_contract.body_inventory(altered)
    altered = deepcopy(specification)
    altered["components"]["schemas"]["ValidationRule"]["properties"]["choices"]["maxItems"] += 1
    with expected_error(ValueError, match="本文入力スキーマの境界"):
        body_contract.body_inventory(altered)
    invalid_error = {"loc": ["body", 0], "msg": "拒否", "type": "value_error"}
    assert request_contract.validation_body({"detail": [invalid_error]})
    assert request_contract.validation_body({"detail": [invalid_error | {"ctx": {}, "input": None}]})
    for value in (
        {"detail": "拒否"},
        {"detail": [None]},
        {"detail": [invalid_error | {"loc": "body"}]},
        {"detail": [invalid_error | {"msg": None}]},
        {"detail": [invalid_error | {"type": 1}]},
        {"detail": [invalid_error | {"ctx": False}]},
        {"detail": [invalid_error | {"loc": [False]}]},
    ):
        assert not request_contract.validation_body(value)

    original_order = {name: tuple(operations) for name, operations in CASE_OPERATIONS.items()}
    # #115の本人限定問い合わせは、本文の有無とヘッダー契約を混同しない。
    proof_path = "/api/activity/{trace}/inquiries"
    proof = specification["paths"][proof_path]["post"]
    assert proof["x-answer-proof"] == {
        "scope": "self",
        "bound_to": ["subject", "trace"],
        "invalid_status": 404,
        "request_body": False,
    }
    assert routes["POST", proof_path] is None and "requestBody" not in proof
    for key, value in (("name", "X-Other"), ("required", True), ("schema", {"type": "string"})):
        edited = deepcopy(specification)
        header = next(row for row in edited["paths"][proof_path]["post"]["parameters"] if row["in"] == "header")
        header[key] = value
        with expected_error(ValueError, match="回答問い合わせの証明ヘッダー"):
            request_contract.route_inventory(edited)
    node = "tests/test_governance.py::test_answer_handoff_requires_owner"
    for key, status in (
        ("handoff-other", 404),
        ("handoff-no-proof", 404),
        ("handoff-empty-proof", 404),
        ("handoff-wrong-proof", 404),
        ("handoff-other-scope", 404),
        ("handoff-body", 422),
    ):
        assert (node, key) in http_contracts.negative_operations(specification)[("POST", proof_path, status)]
        with monkeypatch.context() as local:
            local.setitem(
                CASE_OPERATIONS, node, {name: op for name, op in CASE_OPERATIONS[node].items() if name != key}
            )
            reason = "回答問い合わせの本文禁止検査" if status == 422 else "回答問い合わせの証明境界"
            with expected_error(ValueError, match=reason):
                http_contracts.negative_operations(specification)

    # 宣言済みでも営業上の404や依存先503の受入登録を消すと許さない。
    for target, message in (
        (("GET", "/api/documents/{key}", 404), "対象の404契約が未登録"),
        (("POST", "/api/invitations", 503), "依存先の503契約が未登録"),
        (("PUT", "/api/profile", 409), "公開した競合検査が未登録"),
    ):
        with monkeypatch.context() as local:
            removed = [
                (node, key)
                for node, operations in CASE_OPERATIONS.items()
                for key, operation in operations.items()
                if operation.route == target
            ]
            assert removed
            for node, key in removed:
                local.setitem(
                    CASE_OPERATIONS, node, {name: op for name, op in CASE_OPERATIONS[node].items() if name != key}
                )
            with expected_error(ValueError, match=message):
                http_contracts.negative_operations(specification)

    assert {name: tuple(operations) for name, operations in CASE_OPERATIONS.items()} == original_order
    assert (
        request_contract.unmeasured_reason("GET", "/api/profile", "404")
        == "宣言のみ・個別未実測（本人情報が未登録でも既定値を返す）"
    )
    assert request_contract.unmeasured_reason("GET", "/api/profile", "503") == "宣言のみ・個別未実測"
    assert (
        request_contract.unmeasured_reason("GET", "/api/catalog", "503")
        == "宣言のみ・個別未実測（全操作への共通障害応答定義。個別依存先503は未登録）"
    )
    assert request_contract.unmeasured_reason("GET", "/api/documents/{key}", "404") == "宣言のみ・個別未実測"

    # 実際のOpenAPIの一操作を対象に、通常の証跡読取器で独立fixtureを読む。全57実HTTPの代用にはしない。
    path = "/api/invitations"
    spec = {"paths": {path: {"post": deepcopy(specification["paths"][path]["post"]), "parameters": []}}}
    suite = ET.Element("testsuite")
    ET.SubElement(suite, "testcase")  # 期待するnodeidがない実行を採用しない。
    for status, name in ((401, "test_login_required"), (422, "test_invalid_body")):
        node = f"tests/test_http_contracts.py::{name}[POST-{path}]"
        route = ("POST", path, status)
        add_case(suite, boundary_sample(node, route, boundary_operations(node)["boundary"]))
    invited = {"id": "synthetic-ref", "name": "synthetic-name"}
    invitation = operation_sample(
        "tests/test_governance.py::test_directory_invitation",
        outputs={"invite": invited, "repeat-invite": invited, "invited-member": [invited, invited]},
    )
    add_case(suite, invitation)
    junit = tmp_path / "tests.xml"
    ET.ElementTree(suite).write(junit)
    http_contracts.contract_docs(tmp_path, spec)
    report = (tmp_path / "http-contracts.md").read_text()
    unmeasured = [line for line in report.splitlines() if "宣言のみ・個別未実測" in line]
    assert any(
        "| 404 |  | 宣言のみ・個別未実測（本人照合先の異常は別の503・競合409） | — |" in line
        for line in unmeasured
    )
    assert any(
        "| 503 |" in line and "[test_directory_invitation]" in line and "未実測" not in line
        for line in report.splitlines()
    )
    assert any(
        "| 201 | ○ |" in line and "[invite]" in line and "[repeat-invite]" in line for line in report.splitlines()
    )
    unsupported = {"paths": {"/api/absent": {"get": {"operationId": "unknown", "responses": {"200": {}}}}}}
    with expected_error(ValueError, match="操作別の代表検査が未登録"):
        http_contracts.response_matrix(unsupported, junit)
    with expected_error(ValueError, match="HTTP契約の観測結果が不足"):
        http_contracts.response_matrix({"paths": {}}, junit)
    # 実CLIに不完全な入力を渡した場合、実OpenAPI全量のうち欠測した操作を列挙して停止する。
    script = Path(http_contracts.__file__).resolve()
    monkeypatch.setattr(sys, "argv", [str(script), str(junit)])
    with expected_error(ValueError, match="HTTP契約の観測結果が不足"):
        runpy.run_path(str(script), run_name="__main__")


def test_catalog_independent_unit88():
    """認可済み候補・版別メタデータ・作業と監査のページを独立した権限境界の単体で照合する。"""
    from packages.backend.src.catalog import page, spaces_for

    groups = [
        {"id": "dept", "name": "部署", "kind": "部署", "is_member": True},
        {"id": "p", "name": "同名", "kind": "プロジェクト", "parent": "dept", "is_member": False},
        {"id": "q", "name": "同名", "kind": "プロジェクト", "is_member": False},
        {"id": "tag", "name": "公開分類", "kind": "属性値", "is_member": False},
    ]

    def document(identifier, project="p", **changes):
        row = {
            "id": identifier,
            "project": project,
            "owner": "other",
            "published": "rev-" + identifier,
            "draft": None,
            "allowed": True,
            "visible": True,
            "work": False,
            "pending": False,
            "metadata": ["tag", "private-tag"],
        }
        return row | changes

    documents = [document(f"p{i:02}", owner="reader" if i == 0 else "other") for i in range(13)]
    documents[1] = document("p01", visible=False)
    documents[2] = document("p02", metadata=["private-tag"])
    documents[3] = document("p03", work=True, pending=False)
    documents[4] = document("p04", work=True, pending=True)
    documents.extend(
        [
            document("q00", "q", metadata=["tag"]),
            document("q01", "q", paused=True, work=True, pending=True),
            document("q02", "q", published=None, draft="private-draft", work=True),
            document("q03", "q", allowed=False, work=True, pending=True),
            document("q04", "unlisted", owner="reader", metadata=[]),
        ]
    )
    documents = sorted(documents, key=lambda row: row["id"])
    records = {row["published"]: {"metadata": row["metadata"]} for row in documents if row["published"]}

    class DB:
        def __init__(self, project_member):
            self.windows = []
            self.prefetches = []
            self.memberships = ["dept", "p"] if project_member else ["dept"]

        def window(self, kind, cursor, limit, *, memberships):
            assert (kind, limit, memberships) == ("doc", 100, self.memberships)
            self.windows.append(cursor)
            return [doc for doc in documents if doc["id"] > cursor][:7]

        def prefetch(self, kind, keys):
            self.prefetches.append((kind, tuple(keys)))

    class Wiki:
        def __init__(self, admin=False, auditor=False, project_member=False):
            self.db = DB(project_member)
            self.project_member = project_member
            self.me = "reader"
            self.admin = admin
            self.auditor = auditor
            self.summaries = []
            self.lookups = []

        def groups(self):
            return [
                row | {"is_member": True} if self.project_member and row["id"] == "p" else row for row in groups
            ]

        def audience(self, doc):
            return doc["allowed"]

        def visible(self, doc):
            return doc["visible"]

        def requires_access(self, doc):
            return not doc["visible"]

        def access_id(self, doc):
            return "access-" + doc["id"]

        def work_revision(self, doc):
            return doc["draft"] if doc["work"] else None

        def scopes(self, doc):
            return ["dept"] if doc["project"] == "p" else [doc["project"]]

        def member(self, key):
            return key == "dept"

        def row(self, kind, key):
            assert kind == "rev"
            self.lookups.append(key)
            return records[key]

        def listing(self, *, source, labels, workspace=False, metadata=""):
            assert set(labels) == {"dept", "p", "q", "tag"}
            self.summaries.append(tuple(doc["id"] for doc in source))
            return [
                {"id": doc["id"], "progress": {"can_vote": doc["pending"]} if workspace else None}
                for doc in source
                if not workspace or (doc["work"] and (not metadata or metadata in doc["metadata"]))
            ]

    wiki = Wiki()
    assert list(spaces_for("p", {row["id"]: row for row in groups})) == ["p", "dept"]
    assert list(spaces_for("a", {"a": {"parent": "b"}, "b": {"parent": "a"}})) == ["a", "b"]
    assert list(spaces_for("unknown", {})) == []

    def ids(result):
        return [row["id"] for row in result["rows"]]

    references = ["p00", "p01", "q01", "q03", "q04"]
    initial = page(wiki, 1, "", "", references)
    assert (initial["number"], initial["total"], ids(initial)) == (1, 15, [f"p{i:02}" for i in range(10)])
    assert wiki.db.windows == ["", "p06", "q00", "q04"]
    assert wiki.summaries == [tuple(f"p{i:02}" for i in range(10))]
    assert initial["permitted"] == [
        {"id": "p00", "revision": "rev-p00", "project": "p", "metadata": ["tag"]},
        {"id": "q04", "revision": "rev-q04", "project": None, "metadata": []},
    ]
    assert initial["spaces"] == ["dept", "p", "q"] and initial["work"] and initial["metrics"]
    final = page(Wiki(), 5, "", "", [])
    assert (final["number"], final["total"], ids(final)) == (2, 15, ["p10", "p11", "p12", "q00", "q04"])
    scoped = page(Wiki(), 1, "", "dept", [])
    assert scoped["total"] == 13 and ids(scoped) == [f"p{i:02}" for i in range(10)]
    hidden = page(Wiki(), 1, "", "missing", [])
    assert (hidden["number"], hidden["total"], hidden["rows"]) == (1, 0, [])
    summary = page(Wiki(), 0, "", "", ["q00"])
    assert (summary["number"], summary["total"], summary["rows"]) == (0, 0, [])
    assert [row["id"] for row in summary["permitted"]] == ["q00"]
    member = Wiki(project_member=True)
    assert page(member, 0, "", "", [])["work"] is True and member.db.prefetches == []
    tag_wiki = Wiki()
    tagged = page(tag_wiki, 1, "tag", "dept", [])
    assert tagged["total"] == 11 and ids(tagged) == ["p00", *[f"p{i:02}" for i in range(3, 12)]]
    assert ("access", ("access-p01",)) in tag_wiki.db.prefetches
    forbidden_tag = page(Wiki(), 1, "private-tag", "", [])
    assert forbidden_tag["total"] == 0 and forbidden_tag["rows"] == []
    workspace = page(Wiki(), 1, "", "", [], view="workspace")
    assert workspace["pending_total"] == 2 and workspace["total"] == 4
    assert ids(workspace) == ["p04", "q01", "p03", "q02"]
    workspace_scoped = page(Wiki(), 1, "tag", "dept", [], view="workspace")
    assert workspace_scoped["pending_total"] == 1 and ids(workspace_scoped) == ["p04", "p03"]
    metrics = page(Wiki(), 1, "", "", [], view="metrics")
    assert metrics["total"] == 2 and ids(metrics) == ["p00", "q04"]
    managed = page(Wiki(admin=True), 2, "", "", [], view="metrics")
    assert managed["total"] == 14 and ids(managed) == ["p10", "p11", "p12", "q04"]
    assert page(Wiki(auditor=True), 0, "", "", ["q00"])["metrics"] is True


def test_native_evidence_and_input_unit(expected_error):
    """表示用の表根拠と保存入力を、固定原本・非表示・破損・上限・型の独立単体で検証する。"""
    import base64
    import hashlib
    from types import SimpleNamespace

    from pydantic import ValidationError

    from packages.backend.src import native_evidence, native_review, schemas, spreadsheet
    from packages.backend.src.spreadsheet import Workbook
    from tests.test_native_evidence import fixture_book
    from tests.test_native_spreadsheets import payload

    document = "a" * 32
    book = Workbook.model_validate(fixture_book(document, 3500)).model_dump()
    revision = {
        "id": "revision",
        "document": document,
        "spreadsheet_digest": spreadsheet.digest(book),
        "native_derivation": native_review.derivation_receipt(book),
    }
    data = payload({"id": document, "sequence": 1}, book)
    body = {"spreadsheet": book, "sections": data["sections"], "native_derivation": revision["native_derivation"]}
    calls = []

    def get_body(key):
        calls.append(key)
        assert key == "revision"
        return deepcopy(body)

    objects = SimpleNamespace(read=get_body)
    assert native_evidence.book_for(objects, revision) == (body, book)
    assert native_evidence.available(objects, revision) == (body, book)
    assert calls == ["revision", "revision"]
    old_body = deepcopy(body)
    old_body.pop("native_derivation")
    old_revision = {key: value for key, value in revision.items() if key != "native_derivation"}
    assert native_evidence.available(SimpleNamespace(read=lambda _: old_body), old_revision) == (old_body, None)
    assert native_evidence.available(objects, revision | {"spreadsheet_digest": "0" * 64}) == (None, None)
    assert native_evidence.available(
        objects, revision | {"native_derivation": {"version": 1, "digest": "0" * 64}}
    ) == (None, None)
    absent = SimpleNamespace(read=lambda _: (_ for _ in ()).throw(FileNotFoundError("revision")))
    assert native_evidence.available(absent, revision) == (None, None)
    items = [{"section": 1, "text": "固定値"}, {"section": 2, "text": "次の値"}]
    expected_raw = (
        b'{"section":1,"text":"' + "固定値".encode() + b'"}\n{"section":2,"text":"' + "次の値".encode() + b'"}\n'
    )
    assert native_evidence.index_receipt(items) == {
        "version": 1,
        "count": 2,
        "digest": hashlib.sha256(expected_raw).hexdigest(),
    }
    assert native_evidence.index_receipt([]) == {
        "version": 1,
        "count": 0,
        "digest": hashlib.sha256(b"").hexdigest(),
    }
    assert native_evidence.index_receipt(items[::-1])["digest"] != native_evidence.index_receipt(items)["digest"]
    hidden_destination = deepcopy(book)
    hidden_destination["tables"][0]["sheets"][0]["rows"][4]["hidden"] = True
    visible_pivots = [
        item["native"]
        for item in native_evidence.projections(hidden_destination)
        if item["native"]["kind"] == "pivot"
    ]
    assert visible_pivots == []

    # 明細の指定範囲、結合領域、空値、エラー、非表示行列から根拠を作らない。
    projected_book = deepcopy(book)
    sheet = projected_book["tables"][0]["sheets"][0]
    rect = {"first_row": "r1", "last_row": "r3", "first_column": "c1", "last_column": "c2"}
    sheet["data_tables"] = [{"id": "sales", "name": "支店精算", "range": rect, "filters": []}]
    chart = projected_book["chart_views"][0]
    chart.update(pivot=None, named="sales", category="c1", scope="visible")
    chart["series"][0]["field"] = "c2"
    sheet["cells"].extend(
        [
            {"row": "r3", "column": "c1", "input": {"kind": "text", "value": "欠測対象"}},
            {"row": "r3", "column": "c2", "input": {"kind": "blank", "value": None}},
            {"row": "r4", "column": "c1", "input": {"kind": "error", "value": "#REF!"}},
        ]
    )
    projections = list(native_evidence.projections(projected_book))
    assert any("支店精算" in q["text"] for q in projections)
    plotted = [q for q in projections if q["native"]["kind"] == "chart"]
    assert (
        len(plotted) == 1
        and plotted[0]["native"]["source_range"] == "A1:B3"
        and "表示行のみ" in plotted[0]["text"]
    )
    assert not any(q["native"]["kind"] == "cell" and q["native"]["range"] in {"B3", "A4"} for q in projections)
    chart.update(scope="all", named=None, range=rect)
    sheet["data_tables"] = []
    sheet["rows"][2]["hidden"] = True
    assert not any(q["native"]["kind"] == "chart" for q in native_evidence.projections(projected_book))
    sheet["rows"][2]["hidden"] = False
    sheet["columns"][1]["hidden"] = True
    assert not any(q["native"]["kind"] == "chart" for q in native_evidence.projections(projected_book))
    sheet["columns"][1]["hidden"] = False
    chart["category"] = "unknown"
    sheet["pivot_views"][0]["destination"]["row"] = "missing"
    sheet["merges"] = [{"first_row": "r1", "last_row": "r1", "first_column": "c1", "last_column": "c2"}]
    merged = list(native_evidence.projections(projected_book))
    assert all(q["native"]["kind"] == "cell" for q in merged)
    assert merged[0]["native"]["range"] == "A1:B1"
    assert not any(q["native"]["range"] == "B1" for q in merged)
    assert list(native_evidence.projections(None)) == []
    sheet["hidden"] = True
    assert list(native_evidence.projections(projected_book)) == []
    assert native_evidence.public_text([{"heading": "題<!--表計算:" + document + "/one-->", "text": "本文"}]) == [
        {"heading": "題", "text": "本文"}
    ]

    # 保存入力はPydanticの厳密な正本を直接検証し、HTTP/DBの試験へ依存しない。
    assert (
        schemas.OrganizationChange.model_validate({"action": "移管", "target": "p", "parent": "d"}).parent == "d"
    )
    assert schemas.OrganizationChange.model_validate({"action": "削除", "target": "p"}).parent is None
    for change in ({"action": "移管", "target": "p"}, {"action": "削除", "target": "p", "parent": "d"}):
        with expected_error(ValidationError, match="移管先"):
            schemas.OrganizationChange.model_validate(change)
    assert schemas.Rule.model_validate({"project": "p", "title": "規程", "checks": ["一", "二"]}).checks == [
        "一",
        "二",
    ]
    with expected_error(ValidationError, match="一度ずつ"):
        schemas.Rule.model_validate({"project": "p", "title": "規程", "checks": ["一", " 一 "]})
    assert (
        schemas.InquiryAction.model_validate({"action": "回答", "expected": 1, "answer": "完了"}).answer == "完了"
    )
    assert schemas.InquiryAction.model_validate({"action": "確認", "expected": 1}).answer is None
    for action in ({"action": "回答"}, {"action": "確認", "answer": "不要"}):
        with expected_error(ValidationError, match="回答時だけ"):
            schemas.InquiryAction.model_validate(action | {"expected": 1})
    revision_input = {
        "title": "境界",
        "expected": 0,
        "sections": [
            {"heading": "1", "text": "あ" * 8000},
            {"heading": "2", "text": "あ" * 8000},
            {"heading": "3", "text": "a" * 2000},
        ],
    }
    accepted = schemas.Revision.model_validate(revision_input)
    assert sum(len(s.text.encode()) for s in accepted.sections) == 50000
    oversize = deepcopy(revision_input)
    oversize["sections"][2]["text"] += "a"
    with expected_error(ValidationError, match="50 KB"):
        schemas.Revision.model_validate(oversize)
    assert schemas.Revision.model_validate(data).spreadsheet is not None
    for files, reason in (
        ([{"name": "same", "data": "YQ=="}, {"name": "same", "data": "Yg=="}], "添付名が重複"),
        ([{"name": "bad", "data": "not base64"}], "base64"),
        (
            [
                {"name": "one", "data": base64.b64encode(b"a" * 500001).decode()},
                {"name": "two", "data": base64.b64encode(b"b" * 500000).decode()},
            ],
            "合計は1 MB",
        ),
    ):
        with expected_error(ValidationError, match=reason):
            schemas.Revision.model_validate(revision_input | {"attachments": files})
    files = [
        {"name": name, "data": base64.b64encode(data).decode()}
        for name, data in (("one", b"a" * 500000), ("two", b"b" * 500000))
    ]
    assert len(schemas.Revision.model_validate(revision_input | {"attachments": files}).attachments) == 2
    draft = {"title": "境界", "text": "あ" * 16666 + "ab", "expected": 0, "generation": 0}
    assert len(schemas.PersonalDraft.model_validate(draft).text.encode()) == 50000
    with expected_error(ValidationError, match="50 KB"):
        schemas.PersonalDraft.model_validate(draft | {"text": draft["text"] + "a"})
    assert schemas.PersonalDraft.model_validate(draft | {"attachments": []}).attachments == []
    assert schemas.PersonalDraft.model_validate(draft).attachments is None
    assert schemas.PersonalDraft.model_validate(draft).retry_id is None
    assert schemas.PersonalDraft.model_validate(draft | {"retry_id": "a" * 32}).retry_id == "a" * 32
    for invalid in ("a" * 31, "A" * 32, "g" * 32, "a" * 33):
        with expected_error(ValidationError, match="retry_id"):
            schemas.PersonalDraft.model_validate(draft | {"retry_id": invalid})
    with expected_error(ValidationError, match="添付名が重複"):
        schemas.PersonalDraft.model_validate(draft | {"attachments": [files[0], files[0]]})


class UnitRecords:
    def __init__(self, values):
        self.data = {kind: {r["id"]: deepcopy(r) for r in rows} for kind, rows in values.items()}
        self.writes = []
        self.prefetched = []

    def rows(self, kind):
        return deepcopy(list(self.data.get(kind, {}).values()))

    def get(self, kind, key):
        return deepcopy(self.data.get(kind, {}).get(key))

    def put(self, kind, row):
        self.writes.append(("put", kind, row["id"]))
        self.data.setdefault(kind, {})[row["id"]] = deepcopy(row)
        return deepcopy(row)

    def remove(self, kind, key):
        self.writes.append(("remove", kind, key))
        del self.data[kind][key]

    def prefetch(self, kind, keys):
        self.prefetched.append((kind, tuple(keys)))

    def indexed_audit(self, trace):
        return [r for r in self.rows("audit") if r.get("trace") == trace]

    def document_audit(self, key):
        return [r for r in self.rows("audit") if r["document"] == key]


class UnitActor:
    def __init__(self, db, me, *, admin=False, auditor=False, memberships=()):
        self.db, self.me, self.admin, self.auditor = db, me, admin, auditor
        self.memberships = memberships
        self.objects = None
        self.public = []
        self.tasks = []
        self.requests = []

    def groups(self):
        return [r | {"is_member": self.member(r)} for r in self.db.rows("group")]

    def member(self, group):
        return group["id"] in self.memberships

    def scopes(self, doc):
        current = doc.get("project")
        while current and (row := self.db.get("group", current)):
            yield row
            current = row.get("parent")

    def listing(self, work=False):
        return self.tasks if work else self.public

    def access_requests(self):
        return self.requests

    def row(self, kind, key):
        from packages.backend.src.errors import require

        row = self.db.get(kind, key)
        require(row is not None, 404)
        return row

    def readable_revision(self, key, _):
        doc = self.row("doc", key)
        return doc, self.row("rev", doc["published"])

    def fence(self, doc):
        assert doc["id"] == "public"

    def policy(self):
        return self.db.get("policy", "global")

    def assignee_candidates(self, role, doc):
        return self.row("group", doc["project"])["leaders"] if role == "leader" else ()

    def audience_for(self, doc, subject):
        return subject != "excluded"


def test_governance_services_independent_units(expected_error, monkeypatch):
    """通知・問い合わせ・名簿・本人連絡先・監査・組織変更は現在の権限、正確な範囲、世代を照合する。"""
    from types import SimpleNamespace as Cmd

    from packages.backend.src import activity, messages
    from packages.backend.src.errors import Problem

    date = "2027-01-01T00:00:00+00:00"
    earlier = "2026-12-31T23:00:00+00:00"
    db = UnitRecords(
        {
            "group": [
                {
                    "id": "p",
                    "kind": "部署",
                    "name": "部門",
                    "members": ["reader", "reader", "other"],
                    "leaders": ["admin"],
                },
                {"id": "tag", "kind": "タグ", "name": "分類", "members": [], "leaders": []},
                {"id": "outside", "kind": "部署", "name": "外部", "members": [], "leaders": []},
            ],
            "doc": [{"id": "public", "project": "p", "published": "r1"}, {"id": "hidden", "project": "outside"}],
            "rev": [{"id": "r1"}],
            "audit": [
                {
                    "id": "a",
                    "document": "public",
                    "actor": "reader",
                    "time": earlier,
                    "kind": "閲覧",
                    "trace": "t",
                },
                {"id": "b", "document": "public", "actor": "reader", "time": date, "kind": "閲覧", "trace": "t"},
                {
                    "id": "c",
                    "document": "public",
                    "actor": "other",
                    "time": date,
                    "kind": "回答参照",
                    "trace": "u",
                },
                {"id": "d", "document": "hidden", "actor": "other", "time": date, "kind": "閲覧", "trace": "t"},
                {"id": "e", "document": "missing", "actor": "other", "time": date, "kind": "閲覧", "trace": "t"},
            ],
            "notice": [{"id": "r1"}],
            "bulletin": [{"id": "old", "target": "outside", "people": ["reader"], "title": "非表示"}],
            "hidden-view": [{"id": "other", "owner": "other", "document": "public", "time": date}],
            "favorite": [{"id": "other", "owner": "other", "document": "hidden", "time": date}],
        }
    )
    reader = UnitActor(db, "reader", memberships=["p"])
    admin = UnitActor(db, "admin", admin=True, memberships=["p"])
    other = UnitActor(db, "other")
    second = UnitActor(db, "second", admin=True)
    reader.public = [
        {"id": "public", "revision": "r1", "title": "公開", "requires_request": False},
        {"id": "hidden", "revision": "r2", "title": "制限", "requires_request": True},
    ]
    reader.tasks = [
        {"id": "d1", "sequence": 2, "title": "承認", "progress": {"can_vote": True}},
        {
            "id": "d2",
            "revision": "s2",
            "title": "修正",
            "applicant": "reader",
            "progress": {"can_vote": False, "status": "差戻し"},
        },
        {
            "id": "d3",
            "revision": "s3",
            "title": "別人",
            "applicant": "other",
            "progress": {"can_vote": False, "status": "差戻し"},
        },
        {"id": "d4"},
    ]
    reader.requests = [
        {"id": "x1", "generation": 2, "title": "閲覧承認", "author": "other", "can_vote": True},
        {
            "id": "x2",
            "generation": 3,
            "title": "差戻し",
            "author": "reader",
            "can_vote": False,
            "status": "差戻し",
        },
        {"id": "x3", "generation": 4, "title": "別人", "author": "other", "can_vote": False, "status": "差戻し"},
    ]
    body = Cmd(target="p", title="共有", nonce="a", receipt=None)
    with expected_error(Problem, match="権限"):
        messages.bulletin(reader, body)
    with expected_error(Problem, match="宛先"):
        messages.bulletin(admin, Cmd(target="tag", title="共有", nonce="a", receipt=None))
    preview = messages.bulletin(admin, body)
    assert preview["count"] == 3 and preview["sent"] is False and db.writes == []
    body.receipt = "invalid"
    with expected_error(Problem, match="対象が"):
        messages.bulletin(admin, body)
    body.receipt = preview["receipt"]
    assert messages.bulletin(admin, body)["sent"] is True
    assert messages.bulletin(admin, body)["sent"] is True
    assert db.writes == [("put", "bulletin", preview["receipt"])]
    assert db.get("bulletin", preview["receipt"])["people"] == ["admin", "other", "reader"]

    own = activity.history(reader, "self", "t")
    assert [r["time"] for r in own] == [date, earlier]
    assert len(activity.history(admin, "organization")) == 3
    assert len(activity.history(admin, "organization", "t")) == 2
    assert activity.history(other, "self", "t") == [
        {"time": date, "kind": "閲覧", "trace": "t"},
        {"time": date, "kind": "閲覧", "trace": "t"},
    ]
    with expected_error(Problem, match="権限"):
        activity.history(reader, "organization")
    with expected_error(Problem, match="見つかりません"):
        activity.history(reader, "self", "unknown")
    assert activity.audit_documents(admin, db.rows("audit")) == {"public"}
    monkeypatch.setenv("ORIGIN_SECRET", "isolated-unit")
    receipt = activity.answer_receipt(reader)
    key = activity.inquire(reader, "t", "self")["id"]
    assert activity.inquire(reader, "t", "self")["id"] == key
    signed = activity.inquire(reader, receipt["request_id"], "self", receipt["inquiry_proof"])
    assert signed["reporter"] == "reader"
    for actor, scope, proof in (
        (other, "self", receipt["inquiry_proof"]),
        (reader, "organization", receipt["inquiry_proof"]),
        (reader, "self", "非ASCII"),
    ):
        with expected_error(Problem, match="見つかりません"):
            activity.inquire(actor, receipt["request_id"], scope, proof)
    with expected_error(Problem, match="権限"):
        activity.inbox(reader)
    assert {r["id"] for r in activity.inbox(admin)} == {key, signed["id"]}
    with expected_error(Problem, match="受付がありません"):
        activity.transition(other, key, Cmd(action="確認", expected=0))
    with expected_error(Problem, match="権限"):
        activity.transition(reader, key, Cmd(action="確認", expected=0))
    assert activity.transition(admin, key, Cmd(action="引受", expected=0))["actions"] == ["回答"]
    assert activity.transition(second, key, Cmd(action="引継", expected=1))["assignee"] == "second"
    with expected_error(Problem, match="別の操作"):
        activity.transition(admin, key, Cmd(action="回答", expected=1, answer="旧"))
    row = activity.transition(second, key, Cmd(action="回答", expected=2, answer="秘密の回答"))
    assert row["generation"] == 3 and row["answer"] == "秘密の回答"
    assert activity.presentation(admin, db.get("inquiry", key))["answer"] is None
    assert activity.presentation(admin, db.get("inquiry", key))["history"] == []
    assert activity.presentation(reader, db.get("inquiry", key))["actions"] == ["確認"]
    feed = messages.feed(reader)
    assert sorted(r["kind"] for r in feed["items"]) == sorted(
        ["周知", "公開", "公開承認依頼", "公開差戻し", "閲覧承認依頼", "閲覧差戻し", "問い合わせ回答"]
    )
    assert (feed["unread"], feed["pending"]) == (7, 5)
    assert feed["items"][0]["action"] is True
    mark = feed["items"][0]["id"]
    assert messages.feed(reader, mark)["unread"] == 6
    assert messages.feed(reader, mark)["unread"] == 6
    with expected_error(Problem, match="対象の通知"):
        messages.feed(other, mark)
    assert db.get("read-receipt", mark)["owner"] == "reader"
    assert activity.transition(reader, key, Cmd(action="確認", expected=3))["status"] == "完了"
    assert messages.feed(reader)["pending"] == 4

    assert activity.shelf(reader, "お気に入り") == []
    assert [r["id"] for r in activity.shelf(reader, "履歴")] == ["public"]
    with expected_error(Problem, match="公開版"):
        activity.bookmark(reader, "public", Cmd(revision="old", action="登録"))
    assert activity.bookmark(reader, "public", Cmd(revision="r1", action="登録")) == {"favorite": True}
    assert activity.bookmark(reader, "public", Cmd(revision="r1", action="登録")) == {"favorite": True}
    assert [r["id"] for r in activity.shelf(reader, "お気に入り")] == ["public"]
    assert activity.bookmark(reader, "public", Cmd(revision="r1", action="解除")) == {"favorite": False}
    assert activity.bookmark(reader, "public", Cmd(revision="r1", action="解除")) == {"favorite": False}
    monkeypatch.setattr(activity, "now", lambda: date)
    assert activity.bookmark(reader, "public", Cmd(revision="r1", action="履歴から削除")) == {"favorite": False}
    assert activity.shelf(reader, "履歴") == []
    _directory_independent_boundaries(expected_error, monkeypatch)
    _audit_metrics_independent_boundaries(expected_error, monkeypatch)
    _organization_change_independent_boundaries(expected_error)


def _directory_independent_boundaries(expected_error, monkeypatch):
    """所属と氏名の開示を別々に判定し、招待・本人連絡先の境界失敗と世代競合で原本を変えない。"""
    import io
    import json
    from types import SimpleNamespace as Cmd

    import boto3
    from botocore.exceptions import ClientError

    from packages.backend.src import directory, schemas
    from packages.backend.src.errors import Problem

    db = UnitRecords(
        {
            "group": [
                {
                    "id": "parent",
                    "kind": "部署",
                    "name": "本部",
                    "members": ["member", "unverified"],
                    "leaders": ["lead"],
                    "verified": ["lead", "member"],
                },
                {
                    "id": "child",
                    "kind": "プロジェクト",
                    "name": "子",
                    "parent": "parent",
                    "members": ["other"],
                    "leaders": ["lead2"],
                    "verified": ["lead2"],
                },
                {"id": "outside", "kind": "部署", "name": "外部", "leaders": ["alien"], "members": []},
                {"id": "tag", "kind": "タグ", "name": "分類", "members": [], "leaders": []},
            ],
            "profile": [
                {"id": p, "name": "氏名" + p, "display_name": p}
                for p in ("member", "unverified", "lead", "lead2", "other", "alien")
            ],
            "governance": [{"id": "administrators", "generation": 1, "roles": {}, "disabled": ["unverified"]}],
        }
    )
    member = UnitActor(db, "member", memberships=["parent"])
    lead = UnitActor(db, "lead", memberships=["parent"])
    admin = UnitActor(db, "admin", admin=True)
    absent = UnitActor(db, "absent")
    with expected_error(Problem, match="所属一覧"):
        directory.roster(absent, "parent")
    with expected_error(Problem, match="所属一覧"):
        directory.roster(admin, "tag")
    visible = directory.roster(member, "parent")
    assert [p["subject"] for p in visible] == ["lead", "member"]
    assert all(p["membership"] == "直接" for p in visible)
    all_lead = directory.roster(lead, "parent")
    assert [p["subject"] for p in all_lead] == ["lead", "member", "unverified", "lead2"]
    assert all_lead[2]["status"] == "利用停止" and all_lead[2]["name"] is None
    assert all_lead[-1]["membership"] == "継承" and all_lead[-1]["name"] == "氏名lead2"
    all_admin = directory.roster(admin, "parent")
    assert len(all_admin) == 5 and all_admin[2]["name"] == "氏名unverified"
    assert directory.roster(admin, "parent", 2, 1) == all_admin[1:3]
    assert directory.roster(admin, "parent", 2, 3) == all_admin[3:5]
    assert directory.roster(admin, "parent", 2, 9) == []
    assert directory.own_profile(absent) == {"id": "absent", "name": "", "display_name": "", "generation": 0}
    assert directory.own_profile(member)["generation"] == 0
    assert (
        directory.own_profile(member, Cmd(expected=0, name="新しい名前", display_name="名称"))["generation"] == 1
    )
    with expected_error(Problem, match="プロフィールが変更"):
        directory.own_profile(member, Cmd(expected=0, name="上書き禁止", display_name="旧"))
    assert directory.own_profile(member)["name"] == "新しい名前"
    assert directory.own_profile(absent, Cmd(expected=0, name="追加", display_name="追加"))["generation"] == 1

    class External:
        payload = None
        error = None
        identity = {}
        record = {}
        create_error = None

        def invoke(self, **kwargs):
            self.payload = json.loads(kwargs["Payload"])
            assert kwargs["FunctionName"] == "synthetic-invite"
            if self.error == "sdk":
                raise ClientError({"Error": {"Code": "AccessDenied", "Message": "synthetic"}}, "Invoke")
            if self.error == "function":
                return {"FunctionError": "Unhandled"}
            if self.error == "missing":
                return {}
            if self.error == "malformed":
                return {"Payload": io.BytesIO(b"not-json")}
            return {"Payload": io.BytesIO(json.dumps(self.identity).encode())}

        def admin_create_user(self, **kwargs):
            assert kwargs["UserPoolId"] == "synthetic-pool"
            assert kwargs["DesiredDeliveryMediums"] == ["EMAIL"]
            if self.create_error:
                raise ClientError(
                    {"Error": {"Code": self.create_error, "Message": "synthetic"}}, "AdminCreateUser"
                )
            return {"User": {"Attributes": self.record["UserAttributes"]}}

        def admin_get_user(self, **kwargs):
            assert kwargs["UserPoolId"] == "synthetic-pool"
            return self.record

    external = External()
    monkeypatch.setenv("POOL", "synthetic-pool")
    monkeypatch.setenv("INVITE_FUNCTION", "synthetic-invite")
    monkeypatch.setattr(boto3, "client", lambda service, **kw: external)
    values = {
        "sub": "new-id",
        "email": "new@example.test",
        "name": "招待",
        "nickname": "表示",
        "email_verified": "true",
    }
    external.record = {"UserAttributes": [{"Name": k, "Value": v} for k, v in values.items()], "Enabled": True}
    event = {"email": "new@example.test", "name": "招待", "display_name": "表示"}
    assert directory.provision(event, None) == {"subject": "new-id"}
    external.create_error = "UsernameExistsException"
    assert directory.provision(event, None) == {"subject": "new-id"}
    assert directory.provision(event | {"name": "別名"}, None) == {"conflict": True}
    external.create_error = "AccessDenied"
    with expected_error(ClientError, match="AccessDenied"):
        directory.provision(event, None)
    request = {"operation": "verified_contact", "username": "new@example.test", "subject": "new-id"}
    assert directory.provision(request, None) == {"subject": "new-id", "contact": "new@example.test"}
    assert directory.provision(request | {"subject": "other"}, None) == {"conflict": True}
    external.record["Enabled"] = False
    assert directory.provision(request, None) == {"conflict": True}
    external.record["Enabled"] = True
    external.record["UserAttributes"][-1]["Value"] = "false"
    assert directory.provision(request, None) == {"subject": "new-id", "contact": None}
    assert not directory.valid_contact(None) and not directory.valid_contact("a" * 254 + "@x.jp")
    assert not directory.valid_contact("not-an-email")

    for error in ("sdk", "function", "missing", "malformed"):
        external.error = error
        with expected_error(Problem, match="失敗"):
            directory.directory_request({"operation": "synthetic"}, "失敗")
    external.error = None
    external.identity = ["bad"]
    with expected_error(Problem, match="失敗"):
        directory.directory_request({}, "失敗")
    for identity in (
        {"conflict": True},
        {"subject": "other", "contact": None},
        {"subject": "member"},
        {"subject": "member", "contact": "malformed"},
    ):
        external.identity = identity
        with expected_error(Problem, match="確認済み"):
            directory.verified_contact(member, "member-name")
    external.identity = {"subject": "member", "contact": None}
    assert directory.verified_contact(member, "member-name") is None
    external.identity = {"subject": "member", "contact": "member@example.test"}
    assert directory.verified_contact(member, "member-name") == "member@example.test"
    assert external.payload == {"operation": "verified_contact", "username": "member-name", "subject": "member"}
    for name in (None, "", "a" * 129):
        with expected_error(Problem, match="確認済み"):
            directory.verified_contact(member, name)
    invitation = schemas.Invitation.model_validate(event)
    with expected_error(Problem, match="権限"):
        directory.invite(member, invitation)
    external.identity = {"conflict": True}
    with expected_error(Problem, match="登録済み"):
        directory.invite(admin, invitation)
    for subject in (None, "", "a" * 101, "日本語", "x/y"):
        external.identity = {"subject": subject}
        with expected_error(Problem, match="招待"):
            directory.invite(admin, invitation)
    external.identity = {"subject": "new-id"}
    saved = directory.invite(admin, invitation)
    assert saved == {"id": "new-id", "name": "招待", "display_name": "表示"}
    before = list(db.writes)
    assert directory.invite(admin, invitation) == saved and db.writes == before
    with expected_error(Problem, match="既存"):
        directory.invite(admin, schemas.Invitation.model_validate(event | {"name": "別名"}))
    db.put("profile", saved | {"disabled": True})
    with expected_error(Problem, match="既存"):
        directory.invite(admin, invitation)


def _audit_metrics_independent_boundaries(expected_error, monkeypatch):
    """現在の監査権限・日本時間範囲・決定理由の対応・固定ページの期限を独立に検査する。"""
    from datetime import UTC, date, datetime

    from packages.backend.src import insights
    from packages.backend.src.errors import Problem

    at = "2026-12-30T15:00:00+00:00"
    previous = "2026-12-30T14:59:59+00:00"
    after = "2026-12-31T15:00:00+00:00"
    day = date(2026, 12, 31)
    assert insights.during({"time": at}, day, day)
    assert not insights.during({"time": previous}, day, None)
    assert not insights.during({"time": after}, None, day)
    assert insights.during({"time": previous}, None, None)
    rows = [
        {
            "id": id_,
            "document": doc,
            "actor": actor,
            "time": time,
            "kind": kind,
            "trace": "trace",
            "revision": "v",
            **extra,
        }
        for id_, doc, actor, time, kind, extra in (
            ("a", "public", "reader", at, "閲覧", {"source": "検索"}),
            ("b", "public", "reader", at, "閲覧", {}),
            ("c", "public", "reader", at, "回答参照", {}),
            ("d", "public", "outsider", at, "閲覧", {}),
            ("e", "public", "reader", previous, "閲覧", {}),
            ("f", "hidden", "reader", at, "閲覧", {}),
            ("g", "public", "lead", at, "承認", {"decision_key": "current"}),
            ("h", "public", "lead", at, "承認", {"reason_recorded": False}),
            ("i", "public", "lead", at, "差戻し", {}),
            ("j", "public", "lead", at, "閲覧承認", {"decision_key": "other", "applicant": "reader"}),
        )
    ]
    db = UnitRecords(
        {
            "group": [
                {
                    "id": "p",
                    "kind": "部署",
                    "name": "内部",
                    "leaders": ["lead"],
                    "members": ["reader", "disabled"],
                },
                {"id": "q", "kind": "部署", "name": "外部", "leaders": [], "members": ["outsider"]},
                {"id": "tag", "kind": "タグ", "leaders": [], "members": ["not-actor"]},
            ],
            "doc": [
                {"id": "public", "project": "p", "owner": "admin", "published": "v"},
                {"id": "hidden", "project": "q", "owner": "other", "published": "v"},
                {"id": "draft", "project": "p", "owner": "admin", "published": None},
            ],
            "rev": [{"id": "v", "title": "公開"}],
            "audit": rows,
            "decision": [
                {
                    "id": "current",
                    "actor": "lead",
                    "time": at,
                    "event": "g",
                    "document": "public",
                    "revision": "v",
                    "result": "承認",
                    "reason_recorded": True,
                    "reason": "本文は非公開",
                },
                {"id": "publication/v", "actor": "lead", "time": at, "reason": "理由の記入なし"},
                {
                    "id": "other",
                    "actor": "lead",
                    "author": "outsider",
                    "time": at,
                    "event": "j",
                    "document": "public",
                    "revision": "v",
                    "result": "閲覧承認",
                },
            ],
            "profile": [{"id": "extra"}, {"id": "disabled", "disabled": True}],
            "governance": [{"id": "administrators", "generation": 1, "roles": {}, "disabled": ["disabled"]}],
        }
    )

    class MetricsActor(UnitActor):
        def visible(self, doc):
            return self.me in {"admin", "reader", "lead", "disabled"} and doc["project"] == "p"

        def requires_access(self, doc):
            return doc["id"] == "public"

        def access_id(self, doc):
            return self.me + "/" + doc["id"]

    admin = MetricsActor(db, "admin", admin=True, memberships=["p"])
    reader = MetricsActor(db, "reader", memberships=["p"])
    auditor = MetricsActor(db, "auditor", auditor=True, memberships=["p"])
    monkeypatch.setattr(insights, "Wiki", lambda db, objects, subject: MetricsActor(db, subject))
    assert insights.report(admin, day, day) == [
        {
            "document": "public",
            "title": "公開",
            "audience": 2,
            "views": 2,
            "citations": 1,
            "arrivals": 1,
            "readers": 1,
        }
    ]
    assert insights.report(reader, day, day) == []
    with expected_error(Problem, match="期間"):
        insights.report(admin, day, date(2026, 12, 30))
    with expected_error(Problem, match="権限"):
        insights.audit_rows(reader, None, None, None, None, None)
    with expected_error(Problem, match="期間"):
        insights.audit_rows(admin, day, date(2026, 12, 30), None, None, None)
    output = insights.audit_rows(auditor, day, day, None, None, None)
    assert [r["id"] for r in output] == ["j", "i", "h", "g", "d", "c", "b", "a"]
    assert "decision" not in output[0] and output[1]["reason_recorded"] is False
    assert output[2]["reason_recorded"] is False and output[3]["reason_recorded"] is True
    assert "本文は非公開" not in str(output)
    assert insights.audit_rows(admin, day, day, None, "hidden", None) == []
    assert insights.audit_rows(admin, day, day, None, "missing", None) == []
    assert insights.audit_rows(admin, day, day, "trace", "public", "承認") == [output[2], output[3]]
    assert insights.audit_rows(admin, day, day, None, "public", "承認") == [output[2], output[3]]
    assert insights.audit_rows(admin, day, day, "trace", None, None) == output
    assert insights.audit_rows(admin, day, day, "other", None, None) == []
    for modified in (
        {"actor": "other"},
        {"event": "wrong"},
        {"document": "wrong"},
        {"revision": "wrong"},
        {"result": "差戻し"},
    ):
        assert insights.audit_decision(rows[-4], db.get("decision", "current") | modified) is None
    legacy = {"id": "old", "actor": "lead", "time": at, "reason": "旧理由"}
    assert insights.audit_decision(rows[-4], legacy) is None
    assert insights.audit_decision(rows[-4], None) is None
    assert insights.audit_decision_key({"kind": "差戻し"}) is None
    observed = datetime(2027, 1, 1, tzinfo=UTC)
    monkeypatch.setattr(insights, "now", lambda: "2027-01-02T00:00:00+00:00")
    with expected_error(Problem, match="タイムゾーン"):
        insights.audit_snapshot(admin, day, day, None, None, None, datetime(2027, 1, 1), None)
    with expected_error(Problem, match="検索時点"):
        insights.audit_snapshot(admin, day, day, None, None, None, None, "bad")
    with expected_error(Problem, match="未来"):
        insights.audit_snapshot(admin, day, day, None, None, None, datetime(2028, 1, 1, tzinfo=UTC), None)
    page = insights.audit_page(admin, day, day, None, None, None, observed, None, 1, 3)
    assert (page["total"], page["pages"], page["rows"]) == (8, 3, output[:3])
    with expected_error(Problem, match="検索時点"):
        insights.audit_page(admin, day, day, None, None, None, observed, None, 2, 3)
    assert (
        insights.audit_page(admin, day, day, None, None, None, observed, page["snapshot"], 2, 3)["rows"]
        == output[3:6]
    )
    with expected_error(Problem, match="ページ"):
        insights.audit_page(admin, day, day, None, None, None, observed, page["snapshot"], 4, 3)
    with expected_error(Problem, match="監査範囲"):
        insights.audit_page(auditor, day, day, None, None, None, observed, page["snapshot"], 2, 3)
    assert insights.export(admin, day, day, None, None, None, observed, page["snapshot"]) == output
    exported = db.rows("audit-export")
    assert len(exported) == 1 and exported[0]["count"] == 8 and exported[0]["snapshot"] == page["snapshot"]
    assert insights.audit_rows(admin, day, day, None, None, None, datetime.fromisoformat(at)) == []


def _organization_change_independent_boundaries(expected_error):
    """組織変更の世代・担当・参照範囲を再確認し、古い確認や自己停止で操作を確定しない。"""
    from packages.backend.src import organization_changes as org
    from packages.backend.src import schemas
    from packages.backend.src.errors import Problem

    def command(action, target, parent=None):
        return schemas.OrganizationChange.model_validate({"action": action, "target": target, "parent": parent})

    db = UnitRecords(
        {
            "group": [
                {
                    "id": "p",
                    "kind": "部署",
                    "name": "部署",
                    "parent": None,
                    "generation": 1,
                    "members": ["target"],
                    "leaders": ["target"],
                },
                {
                    "id": "child",
                    "kind": "プロジェクト",
                    "name": "子",
                    "parent": "p",
                    "generation": 1,
                    "members": ["other"],
                    "leaders": ["admin"],
                },
                {
                    "id": "next",
                    "kind": "部署",
                    "name": "移管先",
                    "parent": None,
                    "generation": 2,
                    "members": [],
                    "leaders": [],
                },
                {
                    "id": "empty",
                    "kind": "部署",
                    "name": "空",
                    "parent": None,
                    "generation": 1,
                    "members": [],
                    "leaders": [],
                },
                {
                    "id": "tag",
                    "kind": "タグ",
                    "name": "分類",
                    "parent": None,
                    "generation": 1,
                    "members": [],
                    "leaders": [],
                },
            ],
            "profile": [{"id": "target", "generation": 4}, {"id": "other"}, {"id": "disabled", "disabled": True}],
            "governance": [
                {"id": "administrators", "generation": 2, "roles": {"admin": True}, "disabled": ["disabled"]}
            ],
            "policy": [{"id": "global", "steps": ["p"], "access_steps": [], "viewers": []}],
            "doc": [
                {"id": "one", "project": "p", "owner": "other", "draft": "r1", "sequence": 3, "viewers": ["p"]},
                {"id": "two", "project": "child", "owner": "target", "draft": "r2", "sequence": 2},
                {"id": "three", "project": "next", "owner": "other", "draft": None, "sequence": 1},
            ],
            "rev": [
                {"id": "r1", "steps": ["person/target"], "votes": []},
                {"id": "r2", "steps": ["admin"], "votes": [], "vote_stages": []},
            ],
            "rule": [{"id": "rule", "project": "child"}],
            "inquiry": [
                {"id": "ticket", "assignee": "target", "status": "対応中", "generation": 1},
                {"id": "done", "assignee": "target", "status": "完了"},
            ],
            "access": [
                {
                    "id": "pending",
                    "document": "one",
                    "author": "other",
                    "status": "承認待ち",
                    "steps": ["person/target"],
                    "votes": [],
                    "generation": 1,
                },
                {
                    "id": "grant",
                    "document": "one",
                    "author": "target",
                    "status": "承認済み",
                    "votes": [],
                    "generation": 1,
                },
                {
                    "id": "other",
                    "document": "three",
                    "author": "other",
                    "status": "承認済み",
                    "votes": [],
                    "generation": 1,
                },
                {
                    "id": "possible",
                    "document": "two",
                    "author": "other",
                    "status": "承認待ち",
                    "steps": ["admin"],
                    "votes": [],
                    "generation": 2,
                },
                {
                    "id": "voted",
                    "document": "three",
                    "author": "other",
                    "status": "承認待ち",
                    "steps": ["admin"],
                    "votes": ["target"],
                    "generation": 2,
                },
            ],
        }
    )
    admin = UnitActor(db, "admin", admin=True)
    outsider = UnitActor(db, "other")
    assert org.administrators(UnitRecords({})) == {"id": "administrators", "generation": 0, "roles": {}}
    with expected_error(Problem, match="権限"):
        org.preview(outsider, command("削除", "empty"))
    with expected_error(Problem, match="停止"):
        org.preview(admin, command("利用停止", "admin"))
    with expected_error(Problem, match="停止済み"):
        org.preview(admin, command("利用停止", "disabled"))
    c = command("利用停止", "target")
    preview = org.preview(admin, c)
    assert preview["generation"] == 2 and preview["profile_generation"] == 4
    assert preview["documents"] == ["one", "two"] and preview["groups"] == ["p"]
    assert preview["sole"] == ["p"] and preview["tickets"] == ["ticket"]
    assert preview["pending"] == ["pending", "voted"] and preview["grants"] == ["grant"]
    assert preview["reviews"] == ["one"] and preview["admin_possible"] == ["possible", "two"]
    assert preview["references"] == 3 and preview["admin_retained"] == "admin"
    assert db.writes == []
    db.put("inquiry", db.get("inquiry", "ticket") | {"generation": 2})
    assert org.preview(admin, c)["receipt"] != preview["receipt"]
    with expected_error(Problem, match="影響範囲"):
        org.apply(admin, c, preview["receipt"])
    assert "disabled" not in db.get("profile", "target")
    preview = org.preview(admin, c)
    saved = org.apply(admin, c, preview["receipt"])
    assert saved["actor"] == "admin" and saved["impact"] == preview
    assert db.get("profile", "target")["disabled"] is True
    assert db.get("profile", "target")["generation"] == 5
    roles = org.administrators(db)
    assert roles["disabled"] == ["disabled", "target"] and roles["roles"]["target"] is False
    writes = list(db.writes)
    assert org.apply(admin, c, preview["receipt"]) == saved and db.writes == writes
    with expected_error(Problem, match="確認内容"):
        org.apply(admin, command("剥奪", "other"), preview["receipt"])
    with expected_error(Problem, match="停止済み"):
        org.preview(admin, command("付与", "target"))
    with expected_error(Problem, match="自分"):
        org.preview(admin, command("付与", "admin"))
    with expected_error(Problem, match="利用者"):
        org.preview(admin, command("付与", "missing"))
    for action, state in (("付与", True), ("剥奪", False)):
        c = command(action, "other")
        preview = org.preview(admin, c)
        assert preview["documents"] == [] and preview["references"] == 0
        org.apply(admin, c, preview["receipt"])
        assert org.administrators(db)["roles"]["other"] is state
    with expected_error(Problem, match="部署"):
        org.preview(admin, command("削除", "tag"))
    c = command("削除", "p")
    preview = org.preview(admin, c)
    assert preview["groups"] == ["child"] and preview["documents"] == ["one", "two"] and preview["references"] == 3
    with expected_error(Problem, match="使用中"):
        org.apply(admin, c, preview["receipt"])
    assert db.get("group", "p")["parent"] is None
    for target, parent in (("p", "p"), ("p", "child"), ("child", "p"), ("p", "tag")):
        with expected_error(Problem, match="移管先"):
            org.preview(admin, command("移管", target, parent))
    c = command("移管", "child", "next")
    preview = org.preview(admin, c)
    assert preview["documents"] == ["two"]
    org.apply(admin, c, preview["receipt"])
    assert db.get("group", "child")["parent"] == "next" and db.get("group", "child")["generation"] == 2
    assert db.get("doc", "two")["sequence"] == 3 and db.get("doc", "two")["access_epoch"] == 1
    assert db.get("doc", "one")["sequence"] == 3
    c = command("削除", "empty")
    preview = org.preview(admin, c)
    org.apply(admin, c, preview["receipt"])
    assert db.get("group", "empty") is None


def test_native_perf_receipt_boundaries(expected_error):
    """性能の達成・未達と測定対象を分離し、欠測や偽p95、秘匿対象入りの実測票を受理しない。"""
    from packages.tools.ci import native_perf_receipt as perf

    contract = perf.contract()
    legal = contract["legal_fixture"]
    assert contract["candidate"] == {
        "rows": 1000,
        "columns": 20,
        "admissible": False,
        "reason": "全候補セル数が保存上限を超えるため、合法な独立fixtureで測定。",
    }
    assert (contract["samples"], contract["warmup"], contract["inputTarget"], contract["derivedTarget"]) == (
        30,
        3,
        100,
        1000,
    )
    assert (legal["rows"], legal["columns"], legal["storedCells"]) == (240, 20, 720)
    assert 90_000 <= legal["normalizedBytes"] <= 100_000

    # 固定した合成時刻だけを使う単体検査。実ブラウザーの性能測定を名乗らない。
    # 29番目で合否が変わる値と最大値を入れ、順序・平均・最大値による誤判定を検出する。
    def receipt(width, input_seconds, derived_seconds, meets):
        return {
            "case": f"perf-{width}",
            "width": width,
            "height": 1000 if width == 1280 else 1024,
            "input": input_seconds,
            "derived": derived_seconds,
            "inputP95": 100 if meets else 101,
            "derivedP95": 1000,
            "candidateOriginalAdmissible": False,
            "thresholdMetWithinLegalFixture": meets,
            **legal,
            "browser": "141.0.7390.0",
            "cpu": "Intel(R) Xeon(R) CPU",
            "parallelism": 2,
        }

    input_good = [800, 100] + [40] * 28
    input_bad = [40] * 28 + [101, 800]
    derived = [4000, 1000] + [250] * 28
    report = {
        "perfContract": contract,
        "browser": "Chromium 141.0.7390.0",
        "perfMeasurements": [
            receipt(1280, input_good, derived, True),
            receipt(768, input_bad, derived, False),
        ],
    }
    assert perf.p95(input_good, 30) == 100
    assert perf.p95(input_bad, 30) == 101
    assert perf.p95(derived, 30) == 1000
    assert perf.check(report) == report["perfMeasurements"]
    assert perf.check(report)[1]["thresholdMetWithinLegalFixture"] is False
    # 単一幅traceの正当なstageは受けるが、通常版で幅を欠落させることは許さない。
    assert perf.check_perf_measurements([report["perfMeasurements"][1]], ["perf-768"], report["browser"]) == [
        report["perfMeasurements"][1]
    ]

    for bad_samples in (
        [1] * 29,
        [1] * 31,
        tuple([1] * 30),
        [1] * 29 + [float("nan")],
        [1] * 29 + [float("inf")],
        [1] * 29 + [-float("inf")],
        [1] * 29 + [-1],
        [1] * 29 + [0],
        [1] * 29 + [True],
        [1] * 29 + ["1"],
        [1] * 29 + [None],
    ):
        for field in ("input", "derived"):
            altered = deepcopy(report)
            altered["perfMeasurements"][0][field] = bad_samples
            with expected_error(ValueError, match="実時間が不足または不正"):
                perf.check(altered)

    for field, value in (
        ("inputP95", 40),
        ("inputP95", 800),
        ("inputP95", "100"),
        ("derivedP95", 250),
        ("derivedP95", 4000),
        ("derivedP95", True),
        ("candidateOriginalAdmissible", True),
        ("candidateOriginalAdmissible", 0),
        ("thresholdMetWithinLegalFixture", False),
        ("thresholdMetWithinLegalFixture", 1),
    ):
        altered = deepcopy(report)
        altered["perfMeasurements"][0][field] = value
        with expected_error(ValueError, match="p95・判定が実サンプル"):
            perf.check(altered)
    # 未達の実測票を合格にすり替えない。
    altered = deepcopy(report)
    altered["perfMeasurements"][1]["thresholdMetWithinLegalFixture"] = True
    with expected_error(ValueError, match="p95・判定が実サンプル"):
        perf.check(altered)

    for field, value in (
        ("width", 768),
        ("width", 1280.0),
        ("height", 1024),
        ("height", True),
        ("rows", 239),
        ("columns", 19),
        ("storedCells", 719),
        ("normalizedBytes", legal["normalizedBytes"] - 1),
        ("normalizedBytes", float(legal["normalizedBytes"])),
        ("case", "perf-768"),
        ("browser", "140.0.0.0"),
        ("cpu", ""),
        ("cpu", "unknown"),
        ("cpu", "synthetic@private.invalid"),
        ("cpu", "A" * 161),
        ("cpu", "cpu\nprivate"),
        ("cpu", "秘密"),
        ("parallelism", 0),
        ("parallelism", 1025),
        ("parallelism", True),
        ("authorization", "synthetic-not-allowed"),
        ("document_title", "synthetic-not-allowed"),
    ):
        altered = deepcopy(report)
        altered["perfMeasurements"][0][field] = value
        with expected_error(ValueError, match="幅・fixture・CPU・配布環境"):
            perf.check(altered)

    for field in ("input", "derived", "normalizedBytes", "cpu", "candidateOriginalAdmissible"):
        altered = deepcopy(report)
        altered["perfMeasurements"][0].pop(field)
        with expected_error(ValueError, match="幅・fixture・CPU・配布環境"):
            perf.check(altered)
    for measurements in (
        [],
        [report["perfMeasurements"][0]],
        list(reversed(report["perfMeasurements"])),
        [report["perfMeasurements"][0]] * 2,
        report["perfMeasurements"] + [report["perfMeasurements"][0]],
    ):
        altered = deepcopy(report)
        altered["perfMeasurements"] = measurements
        with expected_error(ValueError, match="実ブラウザー幅|幅・fixture・CPU・配布環境"):
            perf.check(altered)
    for cases in ([], ["perf-320"], ["perf-768", "perf-1280"], ["perf-1280", "perf-1280"]):
        with expected_error(ValueError, match="実ブラウザー幅"):
            perf.check_perf_measurements(report["perfMeasurements"], cases, report["browser"])
    for browser in (
        None,
        141,
        "141.0.7390.0",
        "Chromium 141",
        "Chromium private@example.invalid",
        "Chromium 141.0.7390.0\n",
    ):
        altered = deepcopy(report)
        altered["browser"] = browser
        for entry in altered["perfMeasurements"]:
            entry["browser"] = browser.removeprefix("Chromium ") if isinstance(browser, str) else browser
        with expected_error(ValueError, match="ブラウザー版が不正"):
            perf.check(altered)
    for field, value in (
        ("samples", 29),
        ("warmup", 0),
        ("inputTarget", 101),
        ("derivedTarget", 1001),
        ("scope", "trace-instrumented"),
        ("clock", "network"),
        ("candidate", report["perfContract"]["candidate"] | {"admissible": True}),
        ("legal_fixture", legal | {"storedCells": 1}),
    ):
        altered = deepcopy(report)
        altered["perfContract"][field] = value
        with expected_error(ValueError, match="母集団・閾値・時計"):
            perf.check(altered)
