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
    assert len(cases) == len({case.key for case in cases}) == 394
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
