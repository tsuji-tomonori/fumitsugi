"""CPythonでも実行できる配布正本の入力・権限・表計算を独立した期待値で確認する。"""

import asyncio
from copy import deepcopy

import pytest

from packages.database.src.objects import Objects as RevisionObjects
from packages.frontend.src.web_app import editor, native_tables
from packages.frontend.src.web_app.actions.attachment_download import fetch_attachment
from packages.frontend.src.web_app.native_grid import Grid
from packages.frontend.src.web_app.routing import navigation
from packages.frontend.src.web_app.runtime import reader_state


def test_expanded_pure_unit_boundaries(expected_error):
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
    assert reader_state.hide_unconfirmed_reader_chat(evidence)
    assert current == {"result": None, "unavailable": True, "unverified": True}
    assert revoked == outdated == {"result": None, "unavailable": True}
    assert no_result == {"result": None, "error": "確認できません"}
    assert "reader_excerpt" not in evidence
    assert not reader_state.hide_unconfirmed_reader_chat({"reader_turns": [{"result": {"citations": []}}]})
    assert not reader_state.hide_unconfirmed_reader_chat({})
    assert reader_state.hide_unconfirmed_reader_chat({"reader_native": {"range": "A1"}})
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
    with expected_error(ValueError, match="挿入位置"):
        native_tables.line_insert("既存", 5, identifier)
    source = "## 見出し\n~~~text\n本文\n"
    with expected_error(ValueError, match="コードブロック"):
        native_tables.line_insert(source, len(source), identifier)
    source = "## 見出し\n|列|\n|---|\n|値|"
    with expected_error(ValueError, match="Markdown表の途中"):
        native_tables.line_insert(source, source.index("|列|"), identifier)
    assert native_tables.collect("本文", None, document) is None
    with expected_error(ValueError, match="対応する表"):
        native_tables.collect("## 見出し\n" + marker, None, document)
    assert native_tables.collect("先頭行\n本文", native_tables.empty_book(document), document) == (
        [{"heading": "先頭行", "text": "本文"}],
        native_tables.empty_book(document),
    )
    with expected_error(ValueError, match="各節"):
        native_tables.collect("## 空", native_tables.empty_book(document), document)

    from packages.frontend.src.web_app.native_formula import formula_text

    assert formula_text({}) == "" and formula_text({"formula": None}) == ""
    assert formula_text({"formula": "=SUM('明細'!A1)"}) == "=SUM('明細'!A1)"
    grid = Grid(table)
    with expected_error(ValueError, match="戻せる"):
        grid.undo()
    with expected_error(ValueError, match="シート"):
        grid.choose_sheet(1)
    with expected_error(ValueError, match="セル"):
        grid.select(1, 0)
    with expected_error(ValueError, match="セル"):
        grid.move_handle("focus", 0, 1)
    with expected_error(ValueError, match="範囲の端"):
        grid.move_handle("wrong", 0, 0)
    before = deepcopy(grid.table)
    with expected_error(ValueError, match="一つ以上"):
        grid.structure("row", "delete")
    with expected_error(ValueError, match="行列操作"):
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
    with expected_error(ValueError, match="行列数の上限"):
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
    with expected_error(ValueError, match="戻せる"):
        grid.undo()
    grid.redo()
    assert grid.sheet_index == 1 and grid.cell() == {}
    grid.choose_sheet(0)
    assert grid.cell()["input"]["value"] == "最初"
    assert grid.table["sheets"][1] == multi["sheets"][1]


def test_expanded_backend_unit_boundaries(monkeypatch, expected_error):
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
    with expected_error(Problem, match="互換性") as failure:
        graph.require_activation({"access_steps": [stage("A")]})
    assert failure.value.code == 409
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    graph.require_activation({"steps": [stage("A")]})
    assert graph.normalize(["department", "admin"]) == ["department", "admin"]
    with expected_error(Problem, match="試行結果"):
        graph.normalize(["plan:{}"])
    with expected_error(Problem, match="混在"):
        graph.normalize([stage("A"), "admin"])
    with expected_error(Problem, match="段階のID"):
        graph.normalize(["stage:invalid"])
    for values, reason in (
        ([stage("A"), stage("A")], "重複"),
        ([stage("A", after=("unknown",))], "先行段階"),
        ([stage("A"), stage("B", after=("A", "A"))], "先行段階"),
        ([stage("A", after=("B",)), stage("B", after=("A",))], "循環"),
        ([stage("A", when=("x",), unless=("x",))], "適用条件"),
    ):
        with expected_error(Problem, match=reason) as failure:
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
        with expected_error(Problem, match=reason) as failure:
            graph.history(item | changes)
        assert failure.value.code == 409
    legacy = {"steps": ["admin", "project_leader"], "votes": ["manager"]}
    assert graph.history(legacy) == [(None, "admin", "manager")]
    assert graph.unvoted(legacy) == ["project_leader"]
    with expected_error(Problem, match="320"):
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
        with expected_error((ValueError, StopIteration, zlib.error)):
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
        with expected_error(Problem, match=reason) as failure:
            revision_object(body | changed)
        assert failure.value.code == 422
    require(True)
    with expected_error(Problem) as failure:
        require(False)
    assert (failure.value.code, str(failure.value)) == (403, "この操作を行う権限がありません。")
    with expected_error(Problem) as failure:
        require(False, 409, "世代不一致")
    assert (failure.value.code, str(failure.value)) == (409, "世代不一致")
    before = datetime.now(UTC)
    observed = datetime.fromisoformat(now())
    assert before <= observed <= datetime.now(UTC) and observed.utcoffset().total_seconds() == 0


def test_expanded_validator_unit_boundaries(tmp_path, monkeypatch, capsys, expected_error):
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
    with expected_error(ValueError, match="URL入力制約"):
        inventory(missing)
    widened = deepcopy(api)
    (limit,) = [
        p for p in widened["paths"]["/api/groups/{key}/members"]["get"]["parameters"] if p["name"] == "limit"
    ]
    limit["schema"]["anyOf"][0].pop("maximum")
    with expected_error(ValueError, match="URL入力制約"):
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
        with expected_error(ValueError, match="参照元が不正"):
            conditions.check_inventory(illegal, sources)
    with expected_error(ValueError, match="参照元がありません"):
        conditions.check_inventory("fixture.py::test_missing", sources)
    with expected_error(ValueError, match="複数の検査式"):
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
    with expected_error(ValueError, match="テスト収集失敗"):
        conditions.summarize(records, plan, report)
    make_xml(None)
    with expected_error(ValueError, match="識別子"):
        conditions.summarize(records, plan, report)
    for nodes in ((node, node), ("fixture.py::unknown",)):
        make_xml(*nodes)
        with expected_error(ValueError, match="実行計画"):
            conditions.summarize(records, plan, report)
    make_xml(node, lines=(7,), exception_lines=(4,))
    with expected_error(ValueError, match="実行行"):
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
    with expected_error(SystemExit, match="未達"):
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


def test_expanded_provenance_unit_boundaries(tmp_path, monkeypatch, capsys, coverage_samples, expected_error):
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
        with expected_error(ValueError, match="別の検証結果"):
            entry(artifact_source, "distribution")
        offline.setenv("SOURCE_RUN", "42/other")
        with expected_error(ValueError, match="実行番号"):
            artifact_source.lookup("distribution")
    with expected_error(ValueError, match="生成元が不足"):
        artifact_source.producers({"acceptance": jobs["acceptance"]}, 3)
    with expected_error(ValueError, match="生成元の失敗"):
        artifact_source.producer_output("distribution", jobs["distribution"] | {"result": "failure"}, 3)
    with expected_error(ValueError, match="生成元の失敗"):
        artifact_source.producer_output(
            "distribution",
            {"result": "success", "outputs": jobs["distribution"]["outputs"] | {"artifact": "0"}},
            3,
        )
    with expected_error(ValueError, match="生成ジョブ"):
        artifact_source.select(report_jobs + report_jobs, [artifact], "distribution", sha, 42)
    with expected_error(ValueError, match="実行元"):
        artifact_source.select(report_jobs, [artifact | {"digest": "bad"}], "distribution", sha, 42)
    with expected_error(ValueError, match="欠落"):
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
    with expected_error(ValueError, match="新しい受入条件"):
        entry(requirements)
    spec.write_text('def test_case():\n    """改訂条件"""\n    assert 1 == 1\n')
    entry(requirements)
    assert json.loads((out / "requirements.json").read_text()) == {"tests/test_case.py::test_case": "改訂条件"}
    monkeypatch.setenv("PR_BRANCH", "fix/fixture")
    monkeypatch.setenv("PR_TITLE", "feat: fixture")
    entry(requirements)
    monkeypatch.setenv("PR_TITLE", "fix: fixture")
    entry(requirements)
    with expected_error(ValueError, match="受入条件が必要"):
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
    with expected_error(ValueError, match="参照先がありません"):
        formal_scope.verify(records, current, {}, set(), lambda _: original)
    model.write_text("module fixture {}")
    formal_scope.verify(records, current, {}, set(), lambda _: original)
    formal_scope.verify(records, current, current, set(), lambda _: original)
    formal_scope.verify(records, current, old, {str(model)}, lambda _: original)
    with expected_error(ValueError, match="モデル・実装観測"):
        formal_scope.verify(records, current, old, set(), lambda _: original)
    spec.write_text('def test_case():\n    """改訂条件"""\n    assert 2 == 2\n')
    formal_scope.verify(records, current, old, set(), lambda _: original)
    with expected_error(ValueError, match="形式対象の観測"):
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
        with expected_error(ValueError, match="report.md"):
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
    with expected_error(ValueError, match="試行番号"):
        entry(provenance_coverage, raw, report, "--check-attempt", 4)
    raw.write_text(raw.read_text() + "\n")
    with expected_error(ValueError, match="元データ"):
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
        guide_stage_ranges,
        objectives,
        provenance,
        reachability,
        recover_evidence,
    )

    entries = {
        module.__name__: Path(module.__file__).resolve()
        for module in (gates, browser_runs, browser_trace, guide_stage_ranges, recover_evidence)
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
    first = commit("initial root")
    # 完全履歴でも親のない初回commitを検証成功にはできない。
    with expected_error(subprocess.CalledProcessError):
        gates.impact_base(None, None)
    (nodes / "helper.txt").write_text("比較元から変更した補助入力")
    old = commit("baseline")
    assert git("rev-parse", "HEAD^1") == first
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

    def reference_result(source, base, producer=None, attempt=None, status="PR本文適用外"):
        impact, result = map(json.loads, capsys.readouterr().out.splitlines())
        record = json.loads((root / "build/evidence/pr-impact.json").read_text())
        assert impact["source"] == record["source"] == source
        assert impact["base"] == record["base"] == base
        assert impact["producer"] == record["producer"] == producer
        assert impact["attempt"] == record["attempt"] == attempt
        assert impact["declaration"] == record["declaration"]["status"] == status
        assert impact["changed_paths"] == len(record["paths"])
        assert impact["static_changes"] == len(record["full"]["changes"])
        assert impact["required"] == len(record["required"])
        return result, record

    invoke(gates, "references")
    result, baseline_record = reference_result(old, first)
    assert baseline_record["paths"] == ["tests/helper.txt"]
    assert baseline_record["declaration"]["body_sha256"] is None
    assert set(result["required"]) == {"G1", "G2", "G3", "G4", "G5"}
    assert (root / "build/evidence/objectives.md").read_text().count("QA-001") == 1
    assert reach_calls == [(None, None, None)]

    # PR本文のないpush/scheduleも、実際の第一親と同一実行のproducerを明示する。
    with monkeypatch.context() as ci:
        ci.setenv("VERIFIED_COMMIT", old)
        ci.setenv("GITHUB_REPOSITORY", "fixture/repo")
        ci.setenv("GITHUB_RUN_ID", "41")
        ci.setenv("GITHUB_RUN_ATTEMPT", "1")
        for kind in ("push", "schedule"):
            ci.setenv("GITHUB_EVENT_NAME", kind)
            producer = {"repository": "fixture/repo", "sha": old, "run": "41", "pr": "", "event": kind}
            invoke(gates, "references")
            selected, saved = reference_result(old, first, producer, 1)
            assert selected == result
            assert saved["paths"] == baseline_record["paths"]
            assert saved["declaration"] == baseline_record["declaration"]
            assert reach_calls[-1] == (None, producer, 1)

    test_file.write_text('def test_fixture():\n    """原本と保存後の値を照合する。"""\n    assert 2 == 2\n')
    current = commit("change")
    point = "tests/test_fixture.py::test_fixture"
    body = "受入変更理由：保存後の値を独立観測\n要件への影響：機能変更\n要件対応：QA-001 " + point
    event = root / "event.json"

    def write_event(value, head=current, base=old):
        event.write_text(
            json.dumps({"pull_request": {"body": value, "head": {"sha": head}, "base": {"sha": base}}})
        )

    write_event(body)
    monkeypatch.setenv("PR_BASE", old)
    monkeypatch.setenv("VERIFIED_COMMIT", current)
    monkeypatch.setenv("GITHUB_REPOSITORY", "fixture/repo")
    monkeypatch.setenv("GITHUB_RUN_ID", "42")
    monkeypatch.setenv("GITHUB_EVENT_NAME", "pull_request")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "2")
    monkeypatch.setenv("PR_NUMBER", "7")
    monkeypatch.setenv("GITHUB_EVENT_PATH", str(event))
    invoke(gates, "references")
    producer = {"repository": "fixture/repo", "sha": current, "run": "42", "pr": "7", "event": "pull_request"}
    changed, pr_record = reference_result(current, old, producer, 2, "照合済み")
    assert changed["changes"] == ["実装・要件"]
    assert reach_calls[-1] == (old, producer, 2)
    assert pr_record["declaration"]["body_sha256"] == hashlib.sha256(body.encode()).hexdigest()
    assert pr_record["declaration"]["links"] == {"QA-001": point}
    assert "原本と保存後の値" in (root / "build/evidence/objectives.md").read_text()
    for wrong_head, wrong_base in ((old, old), (current, first)):
        write_event(body, wrong_head, wrong_base)
        with expected_error(ValueError, match="本文と比較版"):
            invoke(gates, "references")
    write_event("")
    with expected_error(ValueError, match="受入変更理由"):
        invoke(gates, "references")
    write_event(body.split("\n要件対応")[0])
    with expected_error(ValueError, match="要件対応"):
        invoke(gates, "references")
    write_event(body)
    # 旧版のJSON台帳を読む経路も実際のGitに保持する。
    registry_path.unlink()
    registry_path.with_name("conditions.json").write_text(json.dumps(records))
    fallback = commit("legacy catalog")
    monkeypatch.setenv("PR_BASE", fallback)
    monkeypatch.setenv("VERIFIED_COMMIT", fallback)
    write_event(body, fallback, fallback)
    invoke(gates, "references")
    result, _ = reference_result(fallback, fallback, producer | {"sha": fallback}, 2, "照合済み")
    assert result["required"] == ["G1", "G2", "G3", "G4", "G5"]
    registry_path.with_name("conditions.json").unlink()
    empty_base = commit("before catalog")
    monkeypatch.setenv("PR_BASE", empty_base)
    monkeypatch.setenv("VERIFIED_COMMIT", empty_base)
    write_event(body, empty_base, empty_base)
    invoke(gates, "references")
    result, _ = reference_result(empty_base, empty_base, producer | {"sha": empty_base}, 2, "照合済み")
    assert result["required"] == ["G1", "G2", "G3", "G4", "G5"]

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
if 'NODE_V8_COVERAGE' in os.environ:
    path=Path(sys.argv[1]).resolve()
    measured=Path(os.environ['NODE_V8_COVERAGE'])
    sample={'url':path.as_uri(),'functions':[{'isBlockCoverage':True,'ranges':[{'startOffset':0,'endOffset':len(path.read_text()),'count':1}]}]}
    (measured/'coverage-fixture.json').write_text(json.dumps({'result':[sample]}))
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
    # 実CLIの分割入口は一方の実測をもう一方に混ぜない。
    for part, stages in (("capture", browser_runs.CAPTURE_STAGES), ("guides", browser_runs.GUIDE_STAGES)):
        reports = root / part
        invoke(browser_runs, "--trace", "--part", part, "--report-directory", reports)
        assert (
            tuple(row["id"] for row in json.loads((reports / browser_runs.RUN_RECEIPT.name).read_text())["stages"])
            == stages
        )
        assert set(json.loads((reports / browser_trace.REPORT.name).read_text())["stages"]) == set(stages)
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

    # 範囲の検証は実Node別試験。ここでは既存の工程実行CLIへ任意計測を併用した場合の経路を独立検査。
    registered = {}
    for number, (stage, (entry, *_)) in enumerate(browser_runs.COMMANDS.items(), 1):
        path = root / entry
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('const marker = "fixture";', encoding="utf-8")
        registered[f"UI-{number:03d}"] = {"followups": [[stage, entry, "fixture"]]}
    guide_map = root / "tests/e2e/condition_guide_map.json"
    guide_map.write_text(json.dumps({"user": registered}), encoding="utf-8")
    guide_source = commit("synthetic guide stage fixture")
    monkeypatch.setenv("VERIFIED_COMMIT", guide_source)
    for part in ("capture", "guides"):
        output = root / (part + "-ranges")
        invoke(browser_runs, "--trace", "--guide-ranges", "--part", part, "--report-directory", output)
        measured = json.loads((output / guide_stage_ranges.REPORT.name).read_text())
        assert measured["part"] == part
        assert set(measured["stage_samples"]) == set(guide_stage_ranges.PARTS[part])
    for options in (("--guide-ranges",), ("--trace", "--guide-ranges", "--workers", "2")):
        invoke(browser_runs, *options)
        range_report = json.loads(guide_stage_ranges.REPORT.read_text())
        assert range_report["source"]["sha"] == guide_source
        assert range_report["attempt"] == 2
        assert len(range_report["summary"]["rows"]) == len(browser_runs.COMMANDS)
        assert (
            range_report["browser_run_sha256"] == hashlib.sha256(browser_runs.RUN_RECEIPT.read_bytes()).hexdigest()
        )
        invoke(guide_stage_ranges)
        assert "Nodeの実行範囲" in capsys.readouterr().out
    monkeypatch.setenv("FIXTURE_FAIL", "intake")
    with expected_error(subprocess.CalledProcessError):
        invoke(browser_runs, "--trace", "--guide-ranges")
    assert not guide_stage_ranges.REPORT.exists() and not browser_runs.RUN_RECEIPT.exists()
    monkeypatch.delenv("FIXTURE_FAIL")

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
    from tests.architecture.test_http_evidence import (
        add_case,
        boundary_sample,
        directory_boundary_sample,
        operation_sample,
    )

    specification = app.openapi()
    routes = request_contract.route_inventory(specification)
    cases = body_contract.body_inventory(specification)
    schemas = specification["components"]["schemas"]
    assert len(routes) == 59
    assert routes["GET", "/api/documents/{key}/versions/{revision}"] is None
    assert len(body_contract.SAMPLES) == 23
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
    expected_schemas.update({"OfficeBinding", "OfficeCommand", "OfficeSource", "OfficeChange"})
    assert len(expected_schemas) == 54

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
    assert len(requests) == 27 and len(roots) == 23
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
    assert len(cases) == len({case.key for case in cases}) == 572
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

    request_contract.profile_contact_contract(specification)
    for field, value in (
        ("oneOf", []),
        ("additionalProperties", True),
        ("type", "array"),
        ("required", ["id"]),
    ):
        edited = deepcopy(specification)
        edited["components"]["schemas"]["OwnProfileContact"][field] = value
        with expected_error(ValueError, match="本人連絡先"):
            request_contract.profile_contact_contract(edited)
    for field in ("verified_contact", "contact_status"):
        edited = deepcopy(specification)
        edited["components"]["schemas"]["OwnProfileContact"]["properties"][field]["anyOf"] = []
        with expected_error(ValueError, match="本人連絡先"):
            request_contract.profile_contact_contract(edited)
    edited = deepcopy(specification)
    edited["paths"]["/api/profile"]["get"]["responses"]["200"]["headers"].clear()
    with expected_error(ValueError, match="本人連絡先"):
        request_contract.profile_contact_contract(edited)
    altered = deepcopy(specification)
    altered["paths"]["/api/profile"]["get"]["responses"]["500"]["content"] = {}
    with expected_error(ValueError, match="共通HTTP応答契約の変更"):
        request_contract.route_inventory(altered)
    altered = deepcopy(specification)
    altered["paths"].pop("/api/profile")
    with expected_error(ValueError, match="公開HTTP操作・入力の母集団差分"):
        request_contract.route_inventory(altered)
    # 旧一覧の任意入力、公開版・引用・履歴の読取り応答を独立単体で拒否する。
    # 既存の実HTTP受入の成功と、公開契約そのものの不正変更の検出は別の検査。
    for changed_value in ("workspace", None):
        altered = deepcopy(specification)
        view = next(p for p in altered["paths"]["/api/catalog"]["get"]["parameters"] if p["name"] == "view")
        if changed_value is None:
            altered["paths"]["/api/catalog"]["get"]["parameters"].remove(view)
        else:
            view["schema"]["default"] = changed_value
        with expected_error(ValueError, match="一覧viewの公開既定値"):
            request_contract.route_inventory(altered)
    altered = deepcopy(specification)
    altered["components"]["schemas"]["CatalogPage"]["required"].append("pending_total")
    with expected_error(ValueError, match="一覧の承認待ち件数"):
        request_contract.route_inventory(altered)
    altered = deepcopy(specification)
    altered["paths"]["/api/me"]["get"]["responses"]["200"]["content"]["application/json"]["schema"] = {
        "$ref": "#/components/schemas/CatalogPage"
    }
    with expected_error(ValueError, match="一覧能力の本人応答"):
        request_contract.route_inventory(altered)
    for capability in ("catalog_paging", "catalog_views"):
        altered = deepcopy(specification)
        altered["components"]["schemas"]["Identity"]["properties"][capability]["anyOf"][0]["const"] = False
        with expected_error(ValueError, match="一覧能力の任意・真値限定"):
            request_contract.route_inventory(altered)

    # 引用要素の消失・意図しない汎用配列への付け替えを検出する。
    for name in ("Citation", "NativeCitation", "Answer"):
        altered = deepcopy(specification)
        altered["components"]["schemas"].pop(name)
        with expected_error(ValueError, match=f"本文・表計算の引用応答形状.*{name}"):
            request_contract.route_inventory(altered)
    for path in ("/api/search", "/api/answers"):
        altered = deepcopy(specification)
        altered["paths"][path]["post"]["responses"]["200"]["content"]["application/json"]["schema"] = {
            "type": "object"
        }
        with expected_error(ValueError, match="検索と回答の引用応答契約"):
            request_contract.route_inventory(altered)
    # バージョン識別子の入力制約を緩め、あるいは固定版の差分応答を欠落させない。
    altered = deepcopy(specification)
    revision = next(
        p for p in altered["paths"][request_contract.ARCHIVE]["get"]["parameters"] if p["name"] == "revision"
    )
    revision["schema"].pop("pattern")
    with expected_error(ValueError, match="公開履歴の入力・応答契約"):
        request_contract.route_inventory(altered)
    for name, required in (("ArchivedVersion", "sections"), ("PublicationComparison", "changes")):
        altered = deepcopy(specification)
        altered["components"]["schemas"][name]["required"].remove(required)
        with expected_error(ValueError, match=f"公開履歴・審査差分の応答形状.*{name}"):
            request_contract.route_inventory(altered)
    assert request_contract.route_inventory(specification) == routes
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
    add_case(suite, directory_boundary_sample())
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


def test_catalog_independent_unit88(expected_error, monkeypatch, tmp_path, request):
    """認可済み候補・版別メタデータ・作業と監査のページを独立した権限境界の単体で照合する。"""
    from packages.backend.src.catalog import spaces_for
    from packages.backend.src.catalog import window_page as page
    from packages.backend.src.governance import Governance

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
    records = {
        row["published"]: {
            "id": row["published"],
            "document": row["id"],
            "status": "公開済み",
            "metadata": row["metadata"],
        }
        for row in documents
        if row["published"]
    }

    class DB:
        def __init__(self, project_member):
            self.windows = []
            self.prefetches = []
            self.lookups = []
            self.memberships = ["dept", "p"] if project_member else ["dept"]

        def window(self, kind, cursor, limit, *, memberships, summary=False):
            assert (kind, limit, memberships) == ("doc", 100, self.memberships)
            self.windows.append(cursor)
            return [doc for doc in documents if doc["id"] > cursor][:7]

        def catalog_metadata(self, kind, revisions, tag):
            assert kind == "rev"
            return {
                key: records[key] | {"candidate": tag in records[key]["metadata"]}
                for key in revisions
                if key in records
            }

        def prefetch(self, kind, keys):
            self.prefetches.append((kind, tuple(keys)))

        def get(self, kind, key):
            if kind == "doc":
                return next((doc for doc in documents if doc["id"] == key), None)
            assert kind == "rev"
            self.lookups.append(key)
            return records.get(key)

    class Wiki:
        publication_record = Governance.publication_record

        def __init__(self, admin=False, auditor=False, project_member=False):
            self.db = DB(project_member)
            self.project_member = project_member
            self.me = "reader"
            self.admin = admin
            self.auditor = auditor
            self.summaries = []
            self.lookups = self.db.lookups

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
            return self.db.get(kind, key)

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

    from packages.backend.src.catalog import allowed_projects, full_documents
    from packages.backend.src.errors import Problem

    with expected_error(Problem, match="一覧の内容が変わりました"):
        full_documents(Wiki(), [{"id": "missing"}])
    with expected_error(Problem, match="一覧の内容が変わりました"):
        full_documents(Wiki(), [{"id": "p00", "published": "stale"}])

    import json
    import sqlite3

    from packages.database.src.store import Store

    board = Store(sqlite3.connect(":memory:"))
    candidate = {"id": "one", "project": "p", "viewers": []}
    assert board.decode_summary("doc", ("one", 4, json.dumps(candidate))) == candidate
    assert board.read_stamp() == {("doc", "one"): 4}
    for malformed in (
        candidate | {"id": "different"},
        candidate | {"project": None},
        candidate | {"viewers": "p"},
    ):
        with expected_error(ValueError, match="文書の一覧投影"):
            board.decode_summary("doc", ("one", 5, json.dumps(malformed)))
        assert board.read_stamp() == {("doc", "one"): 4}
    for kind, memberships in (("rev", []), ("doc", None)):
        with expected_error(ValueError, match="文書一覧以外の投影"):
            board.window(kind, "", 100, memberships=memberships, summary=True)
    board.conn.close()

    for groups_with_error in (
        [{"id": "p", "parent": "p", "viewers": []}],
        [{"id": "p", "parent": "missing", "viewers": []}],
        [{"id": "p", "parent": None, "viewers": ["missing"]}],
    ):
        with expected_error(Problem, match="一覧の所属設定が不正"):
            allowed_projects(Wiki(), groups_with_error)

    from packages.database.src.store import SCHEMA

    with sqlite3.connect(":memory:") as conn:
        conn.execute(SCHEMA)
        board = Store(conn)
        with expected_error(ValueError, match="文書一覧以外の集約"):
            board.catalog_counts("rev", "a", [], [])
        with expected_error(ValueError, match="文書一覧以外のページ取得"):
            board.catalog_keys("rev", [], "a", [], [], 10, 0)
        with expected_error(ValueError, match="文書一覧以外の直接参照"):
            board.catalog_reference_keys("rev", [], [], [])
        with expected_error(ValueError, match="文書件数の照合なし"):
            board.catalog_keys("doc", [], "a", [], [], 10, 0)
        with expected_error(ValueError, match="文書件数の照合なし"):
            board.catalog_reference_keys("doc", [], [], [])
        assert board.catalog_counts("doc", "a", [], []) == ()
        assert board.catalog_keys("doc", [], "a", [], [], 10, 0) == ()
        assert board.catalog_reference_keys("doc", [], [], []) == ()
        receipt = board.read_stamp()
        assert board.same_read_stamp(receipt)
        board.catalog_discard()
        assert board.read_stamp() == {}

    catalog_aggregate_boundaries(expected_error)
    usage = catalog_metadata_projection_http(expected_error, monkeypatch, tmp_path)
    import json

    request.node.user_properties.append(("metadata_projection", json.dumps(usage, sort_keys=True)))


def catalog_metadata_projection_http(expected_error, monkeypatch, tmp_path):
    import json
    import sqlite3
    from collections import Counter

    from fastapi.testclient import TestClient

    from packages.backend.src import catalog
    from packages.backend.src.api import app, principal
    from packages.backend.src.wiki import Wiki
    from packages.database.src import store
    from packages.tools.testing.storage_inventory import sources
    from packages.tools.testing.storage_trace import native_operation, operation
    from tests.paging125 import count_versions, sql_dialect
    from tests.test_publication import group

    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    path = tmp_path / "metadata.db"
    monkeypatch.setenv("WIKI_DB", str(path))
    monkeypatch.setenv("WIKI_OBJECTS", str(tmp_path / "metadata-objects"))
    with store.transaction(True) as db:
        wiki = Wiki(db, RevisionObjects(), "owner", admin=True)
        project = group(wiki, members=["reader"])
        locked = group(wiki, name="別の提供元")
        tag = group(wiki, "部署", members=["reader"])["id"]
        for i in range(12):
            key, rev = f"{i + 1:032x}", f"{i + 101:032x}"
            db.put(
                "doc",
                {
                    "id": key,
                    "project": locked["id"] if i == 11 else project["id"],
                    "owner": "owner",
                    "viewers": [],
                    "published": rev,
                    "draft": None,
                    "steps": [],
                    "sequence": 1,
                    "paused": i == 10,
                    "request_access": i == 11,
                },
            )
            db.put(
                "rev",
                {
                    "id": rev,
                    "document": key,
                    "title": f"文書{i}",
                    "number": 1,
                    "metadata": [tag] if i in (0, 3, 10, 11) else [],
                    "extra": "x" * 4096,
                },
            )
    with sqlite3.connect(path) as conn:
        conn.execute("PRAGMA journal_mode=WAL")
    monkeypatch.setitem(app.dependency_overrides, principal, lambda: ("reader", False, False))

    def no_object(*args):
        raise AssertionError("分類一覧は本文を取得しません。")

    monkeypatch.setattr(RevisionObjects, "read", no_object)
    calls, materialized, logical = [], Counter(), Counter()
    projected, projected_bytes, version_rows, version_bytes = Counter(), Counter(), Counter(), Counter()
    decode, sql = store.Store.decode, store.Store.sql

    def observed_decode(db, kind, row):
        materialized[kind] += 1
        logical[kind] += len(row[2].encode())
        return decode(db, kind, row)

    def observed_sql(db, statement, args=()):
        calls.append((statement, args))
        if statement == store.CATALOG_METADATA_SQLITE:
            assert operation(statement, args) == ("SELECT", "rev", None)
            assert len(json.loads(args[1])) <= 100
        return count_versions(
            sql(db, statement, args), statement, args, version_rows, version_bytes, projected, projected_bytes
        )

    monkeypatch.setattr(store.Store, "decode", observed_decode)
    monkeypatch.setattr(store.Store, "sql", observed_sql)

    def sample(http, legacy=False, **params):
        calls.clear()
        for counts in (materialized, logical, projected, projected_bytes, version_rows, version_bytes):
            counts.clear()
        with monkeypatch.context() as patch:
            if legacy:
                patch.setattr(
                    catalog, "page", lambda *args, **kwargs: catalog.window_page(*args, **kwargs, projection=False)
                )
            response = http.get("/api/catalog", params={"number": 1, "metadata": tag} | params)
        assert all(s.startswith("SELECT ") for s, _ in calls)
        return response, (
            len(calls),
            materialized.copy(),
            logical.copy(),
            projected.copy(),
            projected_bytes.copy(),
        )

    with TestClient(app, raise_server_exceptions=False) as http:
        previous, old = sample(http, True)
        current, new = sample(http)
        assert current.status_code == previous.status_code == 200 and current.json() == previous.json()
        assert [(row["id"], row["revision"]) for row in current.json()["rows"]] == [
            (f"{i + 1:032x}", f"{i + 101:032x}") for i in (0, 3)
        ]
        assert current.json()["total"] == 2
        assert old[1]["rev"] == 11 and new[1]["rev"] == 3  # 閉鎖版も候補でも、閲覧権限のない版は表示しない。
        assert new[3]["metadata-key"] == 11 and old[3]["metadata-key"] == 0
        assert new[2]["rev"] + new[4]["metadata-key"] < old[2]["rev"]
        assert new[0] == old[0] + 1
        measurement = {
            "documents": 12,
            "old": {"sql": old[0], "revision_rows": old[1]["rev"], "revision_bytes": old[2]["rev"]},
            "new": {
                "sql": new[0],
                "revision_rows": new[1]["rev"],
                "revision_bytes": new[2]["rev"],
                "projection_rows": new[3]["metadata-key"],
                "projection_bytes": new[4]["metadata-key"],
            },
            "http_equal": current.content == previous.content,
            "object_reads": 0,
            "dsql_executed": False,
        }
        assert measurement["http_equal"]
        for params in (
            {"number": 0},
            {"metadata": "unknown"},
            {"number": 99},
            {"view": "metrics"},
            {"references": [f"{1:032x}", f"{12:032x}"]},
        ):
            before, _ = sample(http, True, **params)
            after, _ = sample(http, **params)
            assert before.status_code == after.status_code == 200 and before.content == after.content
        # 非所属の閲覧申請、承認、世代失効を実業務判定で確認する。
        locked_key = f"{12:032x}"
        with store.transaction(True) as db:
            reader = Wiki(db, RevisionObjects(), "reader")
            grant = reader.request_access(locked_key)
            assert grant["status"] == "承認済み"
        before, _ = sample(http, True)
        after, _ = sample(http)
        assert before.content == after.content and after.json()["total"] == 3
        with store.transaction(True) as db:
            locked_doc = db.get("doc", locked_key)
            db.put("doc", locked_doc | {"access_epoch": 1})
        before, _ = sample(http, True)
        after, _ = sample(http)
        assert before.content == after.content and after.json()["total"] == 2
        # 投影の世代・原本参照不一致と、旧非標準metadataの意味を保持する。
        target = f"{102:032x}"
        doc_key = f"{2:032x}"
        with store.transaction(True) as db:
            original = db.get("rev", target)
            original_doc = db.get("doc", doc_key)
            db.put("doc", original_doc | {"draft": target})
        before, _ = sample(http, True)
        after, _ = sample(http)
        assert before.status_code == after.status_code == 404 and before.content == after.content
        with store.transaction(True) as db:
            assert db.get("doc", doc_key)["draft"] == target
            db.put("doc", original_doc | {"published": 12345})
        before, _ = sample(http, True)
        after, _ = sample(http)
        assert before.status_code == after.status_code == 404 and before.content == after.content
        with store.transaction(True) as db:
            assert db.get("doc", doc_key)["published"] == 12345
            db.put("doc", original_doc)
        for invalid in (
            original | {"status": None},
            original | {"id": "different"},
            original | {"id": 102},
            original | {"document": 2},
            original | {"document": f"{999:032x}"},
        ):
            with sqlite3.connect(path) as conn:
                conn.execute(
                    "UPDATE entries SET version=version+1,payload=? WHERE kind='rev' AND id=?",
                    (json.dumps(invalid), target),
                )
            before, _ = sample(http, True)
            after, _ = sample(http)
            assert before.status_code == after.status_code == 404 and before.json() == after.json()
        # SQLite JSON1は重複キーの先頭値、原本json.loadsは末尾値を採る。
        # 曖昧な原本を除外せず、旧読取りと同じ末尾値で判定する。
        for duplicate, value, status in (
            ("metadata", [tag], 200),
            ("status", None, 404),
            ("id", "different", 404),
            ("document", f"{999:032x}", 404),
        ):
            raw = (
                json.dumps(original | {"status": "公開済み"})[:-1]
                + ","
                + json.dumps(duplicate)
                + ":"
                + json.dumps(value)
                + "}"
            )
            with sqlite3.connect(path) as conn:
                conn.execute(
                    "UPDATE entries SET version=version+1,payload=? WHERE kind='rev' AND id=?", (raw, target)
                )
            before, _ = sample(http, True)
            after, _ = sample(http)
            assert before.status_code == after.status_code == status and before.content == after.content
            if status == 200:
                assert after.json()["total"] == 3
        # Pythonの旧原本読取りは非標準NaNも受け付ける。SQLite投影で解析せず正本へ戻す。
        for raw, status in (
            (json.dumps(original | {"metadata": [tag], "extra": float("nan")}), 200),
            ("invalid-json", 500),
        ):
            with sqlite3.connect(path) as conn:
                assert conn.execute("SELECT json_valid(?)", (raw,)).fetchone() == (0,)
                conn.execute(
                    "UPDATE entries SET version=version+1,payload=? WHERE kind='rev' AND id=?", (raw, target)
                )
            before, _ = sample(http, True)
            after, _ = sample(http)
            assert before.status_code == after.status_code == status and before.content == after.content
            if status == 200:
                assert after.json()["total"] == 3
        for odd in (
            original | {"metadata": tag},
            original | {"metadata": None},
            original | {"metadata": [False, tag]},
            {key: val for key, val in original.items() if key != "status"},
        ):
            with sqlite3.connect(path) as conn:
                conn.execute(
                    "UPDATE entries SET version=version+1,payload=? WHERE kind='rev' AND id=?",
                    (json.dumps(odd), target),
                )
            before, _ = sample(http, True)
            after, _ = sample(http)
            assert before.status_code == after.status_code and before.content == after.content
        with sqlite3.connect(path) as conn:
            conn.execute("DELETE FROM entries WHERE kind='rev' AND id=?", (target,))
        before, _ = sample(http, True)
        after, _ = sample(http)
        assert before.status_code == after.status_code == 404 and before.json() == after.json()
        with sqlite3.connect(path) as conn:
            conn.execute(
                "INSERT INTO entries(kind,id,version,payload) VALUES('rev',?,1,?)", (target, json.dumps(original))
            )

        # 旧版が不一致→一致へ変わる場合、現世代の照合で1回再構成する。再変更なら409。
        renew = store.Store.renew_read
        for twice in (False, True):
            with sqlite3.connect(path) as conn:
                conn.execute(
                    "UPDATE entries SET version=version+1,payload=? WHERE kind='rev' AND id=?",
                    (json.dumps(original), target),
                )
            refreshes = []

            def change_then_renew(db, **kwargs):
                refreshes.append(1)
                if len(refreshes) == 1 or twice:
                    with sqlite3.connect(path) as conn:
                        value = original | {"metadata": [tag] if len(refreshes) == 1 else []}
                        conn.execute(
                            "UPDATE entries SET version=version+1,payload=? WHERE kind='rev' AND id=?",
                            (json.dumps(value), target),
                        )
                return renew(db, **kwargs)

            with monkeypatch.context() as patch:
                patch.setattr(store.Store, "renew_read", change_then_renew)
                response = http.get("/api/catalog", params={"number": 1, "metadata": tag})
            assert len(refreshes) == 2
            assert response.status_code == (409 if twice else 200)
            if not twice:
                assert response.json()["total"] == 3

    with store.transaction() as db:
        with expected_error(ValueError, match="100件"):
            db.catalog_metadata("doc", [target], tag)
        with expected_error(ValueError, match="100件"):
            db.catalog_metadata("rev", [str(i) for i in range(101)], tag)
        assert db.catalog_metadata("rev", [], tag) == {}
        native = []
        db.conn.set_trace_callback(native.append)
        results = db.catalog_metadata("rev", [target, "missing"], tag)
        assert set(results) == {target} and db.read_stamp()["rev", "missing"] is None
        assert [native_operation(query) for query in native] == [("SELECT", "rev", None)]
        assert db.same_read_stamp(db.read_stamp())
        plan = db.conn.execute(
            "EXPLAIN QUERY PLAN " + store.CATALOG_METADATA_SQLITE, (tag, json.dumps([target]))
        ).fetchall()
        assert any("INDEX" in row[-1] and "kind=? AND id=?" in row[-1] for row in plan)
    # 版の原本を後から取得しても、分類判定の最初の物理版を上書きしない。
    with store.transaction(True) as db:
        for full_first in (False, True):
            if full_first:
                db.prefetch("rev", [target])
            else:
                db.catalog_metadata("rev", [target], tag)
            first = db.read_stamp()["rev", target]
            db.conn.execute("UPDATE entries SET version=version+1 WHERE kind='rev' AND id=?", (target,))
            if full_first:
                db.catalog_metadata("rev", [target], tag)
            else:
                db.prefetch("rev", [target])
            assert db.read_stamp()["rev", target] == first
            assert not db.same_read_stamp(db.read_stamp())
            db.renew_read()
            assert not db.metadata_versions and not db.lookup and not db.versions
        db.catalog_metadata("rev", ["missing"], tag)
        db.conn.execute("INSERT INTO entries(kind,id,version,payload) VALUES('rev','missing',1,'{}')")
        assert set(db.catalog_metadata("rev", ["missing"], tag)) == {"missing"}
        assert db.read_stamp()["rev", "missing"] is None
        assert not db.same_read_stamp(db.read_stamp())
        db.renew_read()
        assert not db.metadata_versions and db.read_stamp() == {}
    assert sql_dialect()
    assert any(row[-1] == "catalog_metadata" for row in sources())
    return measurement


def catalog_aggregate_boundaries(expected_error):
    from packages.backend.src import catalog
    from packages.backend.src.errors import Problem

    groups = [
        {"id": "p", "parent": None, "viewers": [], "kind": "プロジェクト", "name": "公開", "is_member": False},
        {"id": "q", "parent": None, "viewers": [], "kind": "プロジェクト", "name": "非公開", "is_member": False},
        {
            "id": "hidden",
            "parent": None,
            "viewers": [],
            "kind": "プロジェクト",
            "name": "非表示",
            "is_member": False,
        },
        {"id": "tag", "parent": None, "viewers": [], "kind": "分類", "name": "分類", "is_member": False},
    ]
    docs = {
        key: {
            "id": key,
            "project": project,
            "owner": owner,
            "published": "r-" + key,
            "paused": False,
            "viewers": [],
            "visible": visible,
        }
        for key, project, owner, visible in (
            ("a", "p", "reader", True),
            ("b", "p", "other", False),
            ("c", "q", "other", True),
            ("d", "hidden", "reader", True),
        )
    }
    counts = (("p", 2, 1, 0, 0), ("q", 1, 0, 0, 0), ("hidden", 1, 1, 0, 0), ("tag", 0, 0, 0, 0))

    class DB:
        def __init__(self, reported=counts, keys=(), references=()):
            self.reported, self.keys, self.references = reported, keys, references
            self.discarded = False
            self.requests = []

        def rows(self, kind):
            assert kind == "group"
            return groups

        def catalog_counts(self, kind, actor, known, memberships):
            assert (kind, actor, known, memberships) == ("doc", "reader", ["hidden", "p", "q", "tag"], [])
            return self.reported

        def catalog_discard(self):
            self.discarded = True

        def catalog_keys(self, kind, eligible, actor, managed, memberships, size, offset, reverse):
            assert kind == "doc" and actor == "reader" and memberships == []
            self.requests.append((eligible, managed, size, offset, reverse))
            return [(key, 1) for key in self.keys]

        def catalog_reference_keys(self, kind, keys, allowed, memberships):
            assert kind == "doc" and keys == sorted(set(keys)) and "hidden" not in allowed and memberships == []
            return [(key, 1) for key in self.references]

        def prefetch(self, kind, keys):
            assert kind == "doc"
            tuple(keys)

        def get(self, kind, key):
            assert kind == "doc"
            return docs.get(key)

    class Wiki:
        me = "reader"
        admin = False
        auditor = False

        def __init__(self, db):
            self.db = db

        def groups(self, source):
            return [row for row in source if row["id"] in {"p", "tag"}]

        def audience(self, doc):
            return doc["project"] != "hidden"

        def visible(self, doc):
            return doc["visible"]

        def publication_record(self, doc):
            return {"metadata": ["tag", "private-tag"]}

        def listing(self, *, source, labels):
            return [{"id": doc["id"]} for doc in source]

    # 閲覧申請候補の一覧表示は許可しても、直接閲覧と未開示の所属・分類の表示は許可しない。
    db = DB(keys=("a", "b", "c"), references=("a", "b", "c"))
    actual = catalog.page(Wiki(db), 1, "", "", ["c", "b", "a", "a"])
    assert actual["total"] == 3 and actual["rows"] == [{"id": "a"}, {"id": "b"}, {"id": "c"}]
    assert actual["spaces"] == ["p"] and actual["work"] is False and actual["metrics"] is True
    assert actual["permitted"] == [
        {"id": "a", "revision": "r-a", "project": "p", "metadata": ["tag"]},
        {"id": "c", "revision": "r-c", "project": None, "metadata": ["tag"]},
    ]
    assert db.requests == [(["p", "q"], ["p", "q"], 3, 0, False)]

    # 一般利用者の実績は本人分のみ。
    db = DB(keys=("a",))
    assert catalog.page(Wiki(db), 1, "", "", [], view="metrics")["rows"] == [{"id": "a"}]
    assert db.requests == [(["p", "q"], [], 1, 0, False)]
    assert catalog.page(Wiki(DB()), 1, "", "unknown", [])["rows"] == []
    assert catalog.page(Wiki(DB()), 0, "", "", [])["number"] == 0

    # 不正な集約・審査資格が未確定の下書きは集約結果を破棄する。
    for reported in (
        (("unknown", 1, 0, 0, 0),),
        (("p", 1, 0, 0, 1),),
        (("p", 1, 0, 1, 0),),
    ):
        db = DB(reported=reported)
        assert catalog.aggregate_page(Wiki(db), 1, "", [], "public") is None
        assert db.discarded and not db.requests

    # 件数結果と異なる候補、認可されない候補、消失した候補を拒否する。
    for keys in ((), ("a", "b", "d"), ("a", "b", "missing")):
        with expected_error(Problem, match="一覧の内容が変わりました"):
            catalog.page(Wiki(DB(keys=keys)), 1, "", "", [])
    with expected_error(Problem, match="一覧の内容が変わりました"):
        catalog.page(Wiki(DB(keys=("b",))), 1, "", "", [], view="metrics")

    # 公開済み12文書の最後の2件を選択。ページを越える要求は最終ページに丸める。
    for i in range(10):
        key = f"p{i:02}"
        docs[key] = docs["a"] | {"id": key, "published": f"r-{key}"}
    db = DB(reported=(("p", 12, 11, 0, 0),), keys=("p08", "p09"))
    result = catalog.page(Wiki(db), 9, "", "p", [])
    assert result["number"] == 2 and result["total"] == 12
    assert result["rows"] == [{"id": "p08"}, {"id": "p09"}]
    assert db.requests == [(["p"], ["p"], 2, 0, True)]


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
        self.listing_sources = []

    def groups(self):
        return [r | {"is_member": self.member(r)} for r in self.db.rows("group")]

    def member(self, group):
        return group["id"] in self.memberships

    def scopes(self, doc):
        current = doc.get("project")
        while current and (row := self.db.get("group", current)):
            yield row
            current = row.get("parent")

    def listing(self, work=False, *, source=None):
        if source is not None:
            self.listing_sources.append((work, source))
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
    # The fixture retains its old no-source behavior and records only explicit source selection.
    assert UnitActor.listing(reader) is reader.public
    assert UnitActor.listing(reader, True) is reader.tasks
    assert reader.listing_sources == []
    source = db.rows("doc")
    assert UnitActor.listing(reader, source=source) is reader.public
    assert UnitActor.listing(reader, True, source=source) is reader.tasks
    assert reader.listing_sources == [(False, source), (True, source)]
    assert all(observed is source for _, observed in reader.listing_sources)
    reader.listing_sources.clear()
    feed = messages.feed(reader)
    (public, documents), (work, work_documents) = reader.listing_sources
    assert public is False and work is True and documents is work_documents
    assert {row["id"] for row in documents} == {"public", "hidden"}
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
            if self.error == "not-response":
                return []
            if self.error == "not-stream":
                return {"Payload": None}
            return {"Payload": io.BytesIO(json.dumps(self.identity).encode())}

        def admin_create_user(self, **kwargs):
            assert kwargs["UserPoolId"] == "synthetic-pool"
            assert kwargs["DesiredDeliveryMediums"] == ["EMAIL"]
            if self.create_error:
                raise ClientError(
                    {"Error": {"Code": self.create_error, "Message": "synthetic"}}, "AdminCreateUser"
                )
            return {"User": {"Attributes": self.record["UserAttributes"], "Enabled": self.record["Enabled"]}}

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
    for invalid in (0, None, "false"):
        external.identity = {"subject": "new-id", "conflict": invalid}
        with expected_error(Problem, match="失敗"):
            directory.directory_request({}, "失敗")
    external.identity = {"subject": "new-id", "conflict": False}
    assert directory.directory_request({}, "失敗") == external.identity

    for error in ("sdk", "function", "missing", "malformed", "not-response", "not-stream"):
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
    from packages.backend.src.governance import Governance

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
            "revision": "v" if doc == "public" else "hidden-v",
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
                {"id": "hidden", "project": "q", "owner": "other", "published": "hidden-v"},
                {"id": "draft", "project": "p", "owner": "admin", "published": None},
            ],
            "rev": [
                {"id": "v", "document": "public", "status": "公開済み", "title": "公開"},
                {"id": "hidden-v", "document": "hidden", "status": "公開済み", "title": "非表示"},
            ],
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
        publication_record = Governance.publication_record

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


def test_native_perf_receipt_boundaries(expected_error, tmp_path):
    """性能の達成・未達と測定対象を分離し、欠測や偽p95、秘匿対象入りの実測票を受理しない。"""
    from packages.tools.ci import native_perf_receipt as perf

    contract = perf.contract()
    legal = contract["legal_fixture"]
    assert contract["candidate"] == {
        "rows": 1000,
        "columns": 20,
        "admissible": True,
        "reason": "空欄を含む1,000行×20列。実セル3,000個、明細999行の式、部署別集計と棒グラフを保存。",
    }
    assert (contract["samples"], contract["warmup"], contract["inputTarget"], contract["derivedTarget"]) == (
        30,
        3,
        100,
        1000,
    )
    assert (legal["rows"], legal["columns"], legal["storedCells"]) == (1000, 20, 3000)
    assert legal["normalizedBytes"] == 402_986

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
            "candidateOriginalAdmissible": True,
            "timeoutRecovery": {
                "before": {"status": 504, "generation": None},
                "after": {"status": 504, "generation": 1},
                "retryAttempts": 7,
                "retryStatus": 200,
                "finalGeneration": 1,
            },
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
    markdown = perf.markdown(report)
    assert "| 1280 | 100.0 | 1000.0 | 達成 (100ms) | 達成 (1000ms) |" in markdown
    assert "| 768 | 101.0 | 1000.0 | 未達 (100ms) | 達成 (1000ms) |" in markdown
    assert any("1,000行×20列" in row and "402,986" in row for row in markdown)
    with expected_error(ValueError, match="基準を超過.*幅768"):
        perf.require_targets(report)
    perf.require_targets(
        report | {"perfMeasurements": [receipt(w, input_good, derived, True) for w in perf.WIDTHS]}
    )
    one = {
        key: value
        for key, value in report["perfMeasurements"][0].items()
        if key not in ("derived", "derivedP95", "thresholdMetWithinLegalFixture", "timeoutRecovery")
    }
    one["operation"] = "input"
    assert perf.check_perf_measurements([one], ["perf-1280"], report["browser"], operation="input") == [one]
    with expected_error(ValueError, match="計測範囲"):
        perf.check_perf_measurements(
            [one | {"operation": "derived"}], ["perf-1280"], report["browser"], operation="input"
        )
    with expected_error(ValueError, match="計測範囲"):
        perf.check_perf_measurements([one], ["perf-1280"], report["browser"], operation="unknown")
    # 明示504が欠ける、片方が偽の成功、確定世代が増える、不正型、秘密項目を拒否する。
    recovery = {
        key: value
        for key, value in report["perfMeasurements"][0].items()
        if key not in ("input", "inputP95", "derived", "derivedP95", "thresholdMetWithinLegalFixture")
    } | {"operation": "recovery"}
    assert perf.check_perf_measurements([recovery], ["perf-1280"], report["browser"], operation="recovery") == [
        recovery
    ]
    for edit in (
        lambda item: item.pop("before"),
        lambda item: item["before"].update(status=503),
        lambda item: item["before"].update(generation=1),
        lambda item: item["after"].update(status=200),
        lambda item: item["after"].update(generation=True),
        lambda item: item["after"].update(generation=2),
        lambda item: item.update(retryAttempts=6),
        lambda item: item.update(retryStatus=504),
        lambda item: item.update(finalGeneration=2),
        lambda item: item.update(cell="synthetic-secret"),
    ):
        altered = deepcopy(report)
        edit(altered["perfMeasurements"][0]["timeoutRecovery"])
        with expected_error(ValueError, match="HTTP 504復帰"):
            perf.check(altered)
        altered = deepcopy(recovery)
        edit(altered["timeoutRecovery"])
        with expected_error(ValueError, match="HTTP 504復帰"):
            perf.check_perf_measurements([altered], ["perf-1280"], report["browser"], operation="recovery")
    import json

    fixture_path, contract_path = tmp_path / perf.FIXTURE, tmp_path / perf.CONTRACT
    fixture_path.parent.mkdir(parents=True)
    fixture = json.loads(perf.FIXTURE.read_text())
    fixture_path.write_text(json.dumps(fixture | {"tables": [], "placements": []}))
    contract_path.write_text(perf.CONTRACT.read_text())
    with expected_error(ValueError, match="固定表"):
        perf.contract(tmp_path)
    fixture_path.write_text(perf.FIXTURE.read_text())
    bad_contract = json.loads(perf.CONTRACT.read_text())
    contract_path.write_text(json.dumps(bad_contract | {"samples": 29}))
    with expected_error(ValueError, match="ブラウザー契約"):
        perf.contract(tmp_path)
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
        ("candidateOriginalAdmissible", False),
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

    for field in ("input", "derived", "normalizedBytes", "cpu", "candidateOriginalAdmissible", "timeoutRecovery"):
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
        ("candidate", report["perfContract"]["candidate"] | {"admissible": False}),
        ("legal_fixture", legal | {"storedCells": 1}),
    ):
        altered = deepcopy(report)
        altered["perfContract"][field] = value
        with expected_error(ValueError, match="母集団・閾値・時計"):
            perf.check(altered)


def test_spreadsheet_storage_contract_unit(expected_error, monkeypatch):
    """表計算原本と版の対応、保存前検証、旧形式の消失防止、承認試行と実決定を独立に照合する。"""
    from pydantic import ValidationError

    from packages.backend.src import spreadsheet as storage
    from packages.backend.src.errors import Problem
    from tests.test_native_rules import validation, value
    from tests.test_native_sheets import cross_pivot_chart
    from tests.test_native_sheets import select_sheet as choose

    doc = "a" * 32
    g, source, target, proposal = cross_pivot_chart(doc)
    normalized = storage.Workbook.model_validate(proposal).model_dump()
    table = normalized["tables"][0]
    tid, cid = table["id"], normalized["chart_views"][0]["id"]
    sections = [{"heading": "根拠", "text": f"<!--表計算:{tid}-->\n<!--グラフ:{cid}-->"}]
    marker = storage.digest(normalized)
    assert storage.verified(normalized, doc, stored_digest=marker, sections=sections) == normalized
    assert storage.read_data({"spreadsheet": normalized, "sections": sections}, doc, marker) == normalized
    assert storage.read_data({"sections": [{"text": "旧版"}]}, doc) is None
    for data, document, stored in (
        (None, doc, marker),
        (normalized, "b" * 32, marker),
        (normalized, doc, "wrong"),
        ({"format_version": 9}, doc, None),
    ):
        with expected_error(Problem, match="復元"):
            storage.verified(data, document, stored_digest=stored)
    for body, stored in (([], None), ({"spreadsheet": normalized}, None), ({}, marker)):
        with expected_error(Problem):
            storage.read_data(body, doc, stored)
    for invalid in (None, [None], [{"text": 3}], [{"text": ""}]):
        with expected_error(ValueError):
            storage.validate_sections(invalid, None)
    storage.validate_sections([{"text": "~~~\n<!--表計算:" + tid + "-->\n~~~\n本文"}], None)
    with expected_error(ValueError, match="表計算参照"):
        storage.validate_sections([{"text": f"<!--表計算:{tid}-->"}], None)
    with expected_error(ValueError, match="グラフ参照"):
        storage.validate_sections([{"text": f"<!--グラフ:{cid}-->"}], None)
    with expected_error(ValueError, match="節の本文"):
        storage.validate_sections([{"text": "本文"}], {"placements": [{"section": 2, "table": tid}]})
    storage.validate_sections([{"text": ""}], {"placements": [{"section": 1, "table": tid}]})

    class Objects:
        def __init__(self, exception=None):
            self.exception = exception

        def read(self, revision):
            if self.exception:
                raise self.exception("local object failure")
            assert revision == "r1"
            return {"spreadsheet": normalized}

    assert storage.load_body(Objects(), "r1") == {"spreadsheet": normalized}
    for exception in (OSError, ValueError):
        with expected_error(Problem, match="復元"):
            storage.load_body(Objects(exception), "r1")

    for key in (
        "FUMITSUGI_NATIVE_SPREADSHEETS",
        "WIKI_DB",
        "WIKI_OBJECTS",
        "DSQL_HOST",
        "BODY_BUCKET",
        "FUMITSUGI_SOURCE_SHA",
    ):
        monkeypatch.delenv(key, raising=False)
    assert storage.native_enabled() is False
    assert storage.new_data(doc, None, None) is None
    with expected_error(Problem, match="最新版"):
        storage.new_data(doc, None, normalized)
    with expected_error(Problem, match="互換性"):
        storage.new_data(doc, normalized, None)
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    monkeypatch.setenv("WIKI_DB", "isolated-unit")
    monkeypatch.setenv("WIKI_OBJECTS", "isolated-unit")
    assert storage.native_enabled() is True
    for key in ("DSQL_HOST", "BODY_BUCKET", "FUMITSUGI_SOURCE_SHA"):
        with monkeypatch.context() as env:
            env.setenv(key, "production-marker")
            assert storage.native_enabled() is False
    with expected_error(Problem, match="同じ文書"):
        storage.new_data("b" * 32, normalized, None)
    assert storage.new_data(doc, normalized, None, sections=sections) == normalized
    assert storage.new_data(doc, normalized, normalized, sections=sections) == normalized

    def reject(change, message, old=normalized):
        candidate = deepcopy(normalized)
        change(candidate)
        original = deepcopy(old)
        with expected_error(Problem, match=message):
            storage.new_data(doc, candidate, old)
        assert old == original

    reject(lambda b: (b.pop("chart_views"), b.pop("chart_placements")), "グラフ定義")
    reject(lambda b: b["chart_views"][0].update(table=doc + "/missing"), "元の表")
    reject(lambda b: b["tables"][0]["sheets"][1].pop("pivot_views"), "集計定義")
    reject(lambda b: b["tables"][0]["sheets"][0].pop("data_tables"), "復元|明細")
    reject(lambda b: b["tables"][0].update(removed_sheets=[source]), "復元")
    candidate = deepcopy(normalized)
    candidate.pop("chart_views")
    candidate.pop("chart_placements")
    candidate["removed_charts"] = [cid]
    assert storage.new_data(doc, candidate, normalized)["removed_charts"] == [cid]
    candidate = deepcopy(normalized)
    candidate["tables"][0]["sheets"][1]["pivot_views"][0]["destination"] = {"row": "r1", "column": "c1"}
    with expected_error(Problem):
        storage.new_data(doc, candidate, None)
    with expected_error(Problem):
        storage.new_data(doc, candidate, normalized)
    choose(g, target)
    g.select(7, 3)
    g.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 10)))
    # Existing validated input failure is a normal product rejection, not an empty value.
    bad = deepcopy(normalized)
    bad["tables"][0] = deepcopy(g.table)
    with expected_error(Problem, match="D8 範囲内の整数"):
        storage.new_data(doc, bad, normalized)
    g.write("5", kind="number")
    good = deepcopy(normalized)
    good["tables"][0] = deepcopy(g.table)
    good = storage.new_data(doc, good, normalized)
    assert good["tables"][0]["sheets"][1]["validation_rules"] and storage.digest(good) != marker
    missing_rule = deepcopy(good)
    missing_rule["tables"][0]["sheets"][1].pop("validation_rules")
    with expected_error(Problem, match="規則|解除"):
        storage.new_data(doc, missing_rule, good)
    absent_table = {"format_version": 1, "document": doc, "tables": [], "placements": [], "removed_charts": [cid]}
    with expected_error(Problem, match="最新版"):
        storage.new_data(doc, absent_table, good)
    legacy = Grid(native_tables.new_table(doc, "旧規則", 3, 3))
    legacy.rule_set("validation_rules", validation("integer", value("number", 1), value("number", 10)))
    legacy.write("1", kind="number")
    legacy_book = {
        "format_version": 1,
        "document": doc,
        "tables": [legacy.table],
        "placements": [{"section": 1, "table": legacy.table["id"]}],
    }
    legacy_book = storage.new_data(doc, legacy_book, None)
    with expected_error(Problem, match="規則"):
        storage.new_data(doc, absent_table, legacy_book)
    # Rejection of malformed typed values is separate from write compatibility.
    for kind, raw in (
        ("number", True),
        ("text", "あ" * 8001),
        ("time", "24:00"),
        ("datetime", "2026-12-31"),
        ("date", "2026-02-29"),
        ("number", 10**15 + 1),
        ("number", float("inf")),
    ):
        with expected_error(ValidationError):
            storage.Value.model_validate({"kind": kind, "value": raw})
    for kind, raw in (
        ("time", "23:59"),
        ("datetime", "2024-02-29T12:00"),
        ("date", "2024-02-29"),
        ("number", 10**15),
        ("boolean", True),
        ("blank", None),
    ):
        assert storage.Value.model_validate({"kind": kind, "value": raw}).value == raw
    with expected_error(ValidationError, match="数式と計算結果"):
        storage.Cell.model_validate(
            {"row": "r1", "column": "c1", "input": {"kind": "blank", "value": None}, "formula": "=1"}
        )
    simple = Grid(native_tables.new_table(doc, "型境界", 4, 4))
    simple.write("10", kind="number")
    sheet = deepcopy(simple.sheet)
    rect = {"first_row": "r1", "last_row": "r2", "first_column": "c1", "last_column": "c2"}
    pivot = {"id": "p", "source": rect, "rows": ["c1"], "columns": [], "value_column": "c2", "aggregate": "sum"}
    chart = {"id": "c", "kind": "bar", "title": "型", "source": rect}
    assert (
        storage.Sheet.model_validate(
            sheet | {"pivots": [pivot], "charts": [chart, chart | {"id": "c2", "source": None, "pivot": "p"}]}
        ).name
        == "シート1"
    )
    for attrs, message in (
        ({"rows": [sheet["rows"][0]] * 2}, "重複"),
        ({"rows": [r | {"hidden": True} for r in sheet["rows"]]}, "表示"),
        ({"rows": [sheet["rows"][0], sheet["rows"][1] | {"frozen": True}]}, "固定"),
        ({"cells": [sheet["cells"][0] | {"row": "missing"}]}, "行列"),
        ({"merges": [rect | {"first_row": "missing"}]}, "範囲"),
        ({"merges": [rect | {"first_row": "r3"}]}, "順序"),
        ({"merges": [rect, rect]}, "重複"),
        ({"pivots": [pivot | {"value_column": "c4"}]}, "集計範囲"),
        ({"charts": [chart | {"source": None, "pivot": "missing"}]}, "集計先"),
        ({"charts": [chart | {"pivot": "p"}]}, "一つ"),
        ({"calculation_at": "2026-12-30T00:00:00Z"}, "計算時点"),
        ({"table_formula": True}, "管理計算"),
    ):
        with expected_error(ValidationError, match=message):
            storage.Sheet.model_validate(sheet | attrs)
    simple.select(1, 0)
    simple.write("=TODAY()", kind="formula")
    managed = deepcopy(simple.sheet)
    with expected_error(ValidationError, match="計算時点"):
        storage.Sheet.model_validate(
            {k: v for k, v in managed.items() if k not in ("calculation_at", "calculation_zone")}
        )
    candidate = deepcopy(managed)
    candidate["cells"][-1]["input"] = {"kind": "number", "value": 4}
    with expected_error(ValidationError, match="入力値"):
        storage.Sheet.model_validate(candidate)
    candidate = deepcopy(managed)
    candidate["cells"][-1]["result"] = {"kind": "number", "value": 4}
    with expected_error(ValidationError, match="計算結果"):
        storage.Sheet.model_validate(candidate)
    simple_book = {
        "format_version": 1,
        "document": doc,
        "tables": [simple.table],
        "placements": [{"section": 1, "table": simple.table["id"]}],
    }
    future = deepcopy(simple_book)
    future["tables"][0]["sheets"][0]["calculation_at"] = "2099-01-01T00:00:00Z"
    from packages.model.src.spreadsheet_formula import recalculate

    future["tables"][0]["sheets"][0] = recalculate(future["tables"][0]["sheets"][0])[0]
    with expected_error(Problem, match="未来"):
        storage.new_data(doc, future, None)
    # 下書きと公開版の参照検証は異なる。コード例の識別子は実参照にしない。
    source = f"## 根拠\n<!--表計算:{tid}-->\n<!--グラフ:{cid}-->\n"
    assert storage.validate_draft_references(source, normalized) is True
    fake = f"~~~python\n## 例\n<!--表計算:{doc}/fake-->\n~~~ not closing\n<!--グラフ:{doc}/fake-->\n~~~\n"
    assert storage.validate_draft_references(fake, normalized) is False
    assert storage.validate_draft_references("旧版本文だけ\n", normalized) is False
    assert (
        storage.validate_draft_references(
            "前置き\n<!--表計算:" + tid + "-->\n<!--グラフ:" + cid + "-->", normalized
        )
        is True
    )
    for broken, message in (
        (f"<!--表計算:{tid}-->\n## 根拠", "節の本文"),
        (f"<!--グラフ:{cid}-->\n## 根拠", "節の本文"),
        (source.replace(tid, doc + "/missing"), "配置"),
        (source.replace(cid, doc + "/missing"), "配置"),
        (source.replace("<!--グラフ:", "## 別節\n<!--グラフ:"), "配置"),
        (source + f"<!--表計算:{tid}-->", "配置"),
    ):
        with expected_error(ValueError, match=message):
            storage.validate_draft_references(broken, normalized)
    assert storage.read_revision_data({"spreadsheet": normalized, "sections": sections}, doc, marker) == normalized
    for body in (
        {"spreadsheet": normalized},
        {"sections": []},
        {"sections": [{"heading": None, "text": "本文"}]},
        {"sections": [None]},
    ):
        with expected_error(Problem, match="版の本文"):
            storage.read_revision_data(body, doc, marker)
    storage.validate_sections([{"text": fake + "本文"}], None)

    # 削除記録は単調で、旧版管理表への降格やID再利用を許さない。
    removed = {
        "format_version": 1,
        "document": doc,
        "tables": [],
        "placements": [],
        "removed_tables": [tid],
        "removed_charts": [cid],
    }
    assert storage.new_data(doc, removed, normalized)["removed_tables"] == [tid]
    with expected_error(Problem, match="削除記録"):
        storage.new_data(doc, dict(removed, removed_tables=[]), removed)
    for invalid in (
        normalized | {"removed_tables": [tid]},
        normalized | {"removed_tables": ["b" * 32 + "/other"]},
        normalized | {"removed_charts": [cid]},
        normalized | {"placements": []},
    ):
        with expected_error(ValidationError):
            storage.Workbook.model_validate(invalid)
    # 保存済みの壊れたグラフ元は、正しいダイジェストでも公開できない。
    orphan = deepcopy(normalized)
    orphan["chart_views"][0]["table"] = doc + "/absent"
    orphan = storage.Workbook.model_validate(orphan).model_dump()
    with expected_error(Problem, match="グラフの元の表"):
        storage.read_data({"spreadsheet": orphan, "sections": sections}, doc, storage.digest(orphan))
    for query, expected in (
        ({"column": "c1", "mode": "contains", "text": "営業"}, "営業"),
        ({"column": "c1", "mode": "values", "values": [{"kind": "text", "value": "営業"}]}, None),
    ):
        assert storage.DataFilter.model_validate(query).text == expected
    with expected_error(ValidationError):
        storage.DataFilter.model_validate({"column": "c1", "mode": "contains"})
    _approval_decision_unit(expected_error, monkeypatch)


def _approval_decision_unit(expected_error, monkeypatch):
    """承認試行と実際の世代、担当変更、再申請、取消の決定をI/O境界から独立に照合する。"""
    from packages.backend.src import approval_graph as graph
    from packages.backend.src.errors import Problem
    from packages.backend.src.wiki import Wiki

    class MemoryStore(UnitRecords):
        def record_audit(self, row):
            self.put("audit", row)
            return row

    def group(key, kind="部署", *, parent=None, leaders=(), members=(), verified=(), viewers=(), **extra):
        return dict(
            id=key,
            kind=kind,
            name=key,
            parent=parent,
            leaders=list(leaders),
            members=list(members),
            verified=list(verified),
            viewers=list(viewers),
            **extra,
        )

    rows = [
        group("dept", leaders=["lead", "owner"], members=["reader"], verified=["lead", "owner", "reader"]),
        group(
            "project",
            "プロジェクト",
            parent="dept",
            leaders=["owner", "review-a"],
            members=["writer", "reader"],
            verified=["owner", "review-a", "writer", "reader"],
        ),
        group("peers", leaders=["review-b"], members=["review-c", "excluded"], verified=["review-b", "review-c"]),
        group("auto", "category", leaders=["admin"], members=["reader"]),
        group("childtag", "category", parent="auto", leaders=["owner"], members=["writer"]),
    ]
    document = {
        "id": "doc",
        "owner": "owner",
        "project": "project",
        "published": "published",
        "draft": None,
        "viewers": [],
        "steps": ["department"],
        "access_steps": ["project_leader", "person/review-b"],
        "request_access": True,
        "sequence": 3,
        "access_epoch": 0,
    }
    db = MemoryStore(
        {
            "group": rows,
            "doc": [document],
            "rev": [{"id": "published", "document": "doc", "status": "公開済み", "title": "公開"}],
            "profile": [{"id": "reader"}],
        }
    )
    owner = Wiki(db, None, "owner")
    admin = Wiki(db, None, "admin", admin=True)
    reader = Wiki(db, None, "reader")
    viewer = Wiki(db, None, "outsider")
    lead = Wiki(db, None, "lead")
    ra = Wiki(db, None, "review-a")
    rb = Wiki(db, None, "review-b")
    rc = Wiki(db, None, "review-c")
    assert owner.policy()["steps"] == [] and "部署" in owner.fields()
    with expected_error(Problem, match="権限"):
        owner.configure("field", "category", {"expected": 0, "label": "分類", "visibility": "所属者"})
    assert (
        admin.configure("field", "category", {"expected": 0, "label": "分類", "visibility": "所属者"})[
            "generation"
        ]
        == 1
    )
    with expected_error(Problem, match="更新"):
        admin.configure("field", "category", {"expected": 0, "label": "分類", "visibility": "全員"})
    assert (
        admin.configure("policy", "workflow", {"expected": 0, "steps": ["admin"], "access_steps": []})[
            "generation"
        ]
        == 1
    )
    assert next(r for r in admin.groups() if r["id"] == "project")["members"] == ["writer", "reader"]
    assert "verified" not in next(r for r in admin.groups() if r["id"] == "project")
    assert "members" in next(r for r in admin.groups() if r["id"] == "childtag")
    assert "members" not in next(r for r in reader.groups() if r["id"] == "dept")
    assert "auto" not in {r["id"] for r in viewer.groups()}
    assert "childtag" not in {r["id"] for r in reader.groups()}
    assert "project" in {r["id"] for r in lead.groups()}
    assert "members" not in next(r for r in lead.groups() if r["id"] == "project")
    assert "childtag" in {r["id"] for r in owner.groups()}

    assert owner.steps(document) == ["admin", "department"]
    assert owner.assignee_candidates("admin", document) is None
    assert owner.assignee_candidates("provider", document) == {"owner", "review-a", "writer", "reader"}
    assert owner.assignee_candidates("department", document) == {"lead", "owner"}
    assert owner.assignee_candidates("peers", document) == {"review-b"}
    assert owner.assignee_candidates("person/review-a", document) == {"review-a"}
    assert ra.assigned("project_leader", document, "review-a")
    assert not viewer.assigned("admin", document, "outsider")
    assert admin.assigned("admin", document, "admin")
    assert owner.requires_access(document)
    delegated = {"steps": [], "access_steps": ["delegate/dept"], "auto_values": ["auto"]}
    owner.validate_routes(delegated)
    assert owner.steps(document | delegated, "access_steps", "reader") == []
    assert owner.steps(document | delegated, "access_steps", "outsider") == ["project_leader"]
    for values, message in (
        ({"steps": ["person/missing"]}, "登録"),
        ({"steps": ["delegate/dept"]}, "委任"),
        ({"steps": ["auto"]}, "承認先"),
        ({"steps": [], "access_steps": ["delegate/auto"]}, "委任"),
    ):
        with expected_error(Problem, match=message):
            owner.validate_routes(values)
    settings = {
        "expected": 3,
        "project": "project",
        "viewers": [],
        "steps": ["project_leader"],
        "access_steps": ["person/review-b"],
        "request_access": True,
    }
    with expected_error(Problem, match="権限"):
        viewer.approval_preview("doc", "outsider", settings)
    with expected_error(Problem, match="権限"):
        owner.approval_preview("doc", "reader", settings)
    with expected_error(Problem, match="更新"):
        owner.approval_preview("doc", "owner", settings | {"expected": 2})
    before = list(db.writes)
    simulation = owner.approval_preview("doc", "owner", settings)
    assert simulation["saved"]["publication"] == ["admin", "department"]
    assert simulation["candidate"]["publication"] == ["admin", "project_leader"]
    assert simulation["pending_access"] is None and db.writes == before

    req = reader.request_access("doc")
    key = req["id"]
    assert req["steps"] == ["project_leader", "person/review-b"] and req["status"] == "承認待ち"
    assert reader.request_access("doc") == req
    assert reader.access_requests()[0]["next_action"] == "担当者の決定を待つ"
    assert ra.access_requests()[0]["can_vote"]
    assert viewer.access_requests() == []
    with expected_error(Problem, match="権限"):
        viewer.withdraw_access(key, 1)
    with expected_error(Problem, match="権限"):
        reader.access_vote(key, 1, True)
    with expected_error(Problem, match="順次承認"):
        ra.access_vote(key, 1, True, stage_id="legacy")
    with expected_error(Problem, match="申請状態"):
        ra.access_vote(key, 0, True)
    rejected = ra.access_vote(key, 1, False, "再提出")
    assert rejected["status"] == "差戻し" and rejected["generation"] == 2
    assert reader.access_requests()[0]["decision"]["reason"] == "再提出"
    replacement = reader.request_access("doc")
    assert replacement["generation"] == 3 and db.get("access-history", key + "/2")["status"] == "差戻し"
    assert reader.withdraw_access(key, 3)["status"] == "取下げ"
    with expected_error(Problem, match="申請状態"):
        reader.withdraw_access(key, 3)
    replacement = reader.request_access("doc")
    assert replacement["generation"] == 5
    first = ra.access_vote(key, 5, True)
    assert first["votes"] == ["review-a"] and first["status"] == "承認待ち"
    assert rb.access_requests()[0]["can_vote"]
    final = rb.access_vote(key, 6, True, "確認済")
    assert final["status"] == "承認済み" and final["votes"] == ["review-a", "review-b"]
    assert db.get("decision", f"access/{key}/7")["reason_recorded"] is True
    assert db.get("decision", f"access/{key}/6") is None
    assert reader.valid_access(document, final) and not reader.valid_access(document | {"access_epoch": 1}, final)
    with expected_error(Problem, match="権限"):
        viewer.revoke_access(key, 7)
    with expected_error(Problem, match="申請状態"):
        owner.revoke_access(key, 6)
    assert owner.revoke_access(key, 7)["status"] == "取消済み"
    db.put("doc", document | {"closed": True})
    with expected_error(Problem, match="受け付けていません"):
        reader.request_access("doc")
    db.put("doc", document | {"paused": True})
    with expected_error(Problem, match="申請できる"):
        reader.request_access("doc")
    assert reader.access_requests() == []
    db.put("doc", document | {"access_steps": [], "request_access": True})
    assert reader.request_access("doc")["status"] == "承認済み"
    db.put("doc", document)
    db.put(
        "governance",
        {"id": "administrators", "generation": 1, "roles": {"admin": False}, "disabled": ["review-b"]},
    )
    assert not reader.active_route(document, ["person/review-b"], "reader")
    assert not rb.assigned("person/review-b", document, "review-b")
    assert not admin.prior_voter("admin", document, "admin")
    with expected_error(Problem, match="停止した担当者"):
        reader.request_access("doc")

    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    db.put("governance", {"id": "administrators", "generation": 2, "roles": {}, "disabled": []})

    def stage(id_, role, after=(), when=()):
        return {"id": id_, "assignee": role, "after": list(after), "when_any": list(when), "unless_any": []}

    configuration = [
        stage("a", "person/review-a"),
        stage("b", "person/review-b"),
        stage("c", "person/review-c", ("a",), ("auto",)),
        stage("joint", "department", ("b", "c")),
    ]
    routes = graph.normalize(configuration)
    candidate = document | {"access_steps": routes, "steps": routes, "draft": "draft"}
    db.put("doc", candidate)
    pending_rev = {
        "id": "draft",
        "document": "doc",
        "author": "reader",
        "status": "承認待ち",
        "steps": owner.steps(candidate, applicant="reader"),
        "votes": [],
    }
    db.put("rev", pending_rev)
    simulator = Wiki(db, None, "owner", admin=True)
    prospective = settings | {"steps": configuration, "access_steps": configuration}
    with expected_error(Problem, match="登録済み"):
        simulator.approval_preview("doc", "missing", prospective)
    db.put("governance", {"id": "administrators", "generation": 3, "roles": {}, "disabled": ["reader"]})
    with expected_error(Problem, match="利用中"):
        simulator.approval_preview("doc", "reader", prospective)
    db.put("governance", {"id": "administrators", "generation": 4, "roles": {}, "disabled": []})
    before = list(db.writes)
    simulation = simulator.approval_preview("doc", "reader", prospective)
    assert simulation["saved"]["access_graph"][-1] == {
        "id": "doc/joint",
        "assignee": "department",
        "after": ["doc/b", "doc/c"],
    }
    assert simulation["candidate"]["access_blocked"] == []
    assert simulation["pending_publication"]["status"] == "承認待ち"
    assert db.writes == before
    g_req = reader.request_access("doc")
    ids = [graph.plan_stage(s)["id"] for s in g_req["steps"]]
    assert ids == ["doc/a", "doc/b", "doc/c", "doc/joint"]
    assert owner.blocked_stages(candidate, g_req["steps"], "reader") == []
    assert not reader.graph_progress(candidate, g_req, "access_steps", {})["can_vote"]
    assert ra.graph_progress(candidate, g_req, "access_steps", {})["can_vote"]
    assert [s["status"] for s in ra.graph_progress(candidate, g_req, "access_steps", {})["stages"]] == [
        "承認待ち",
        "承認待ち",
        "未到達",
        "未到達",
    ]
    with expected_error(Problem, match="段階"):
        ra.access_vote(key, g_req["generation"], True)
    with expected_error(Problem, match="先行承認"):
        lead.access_vote(key, g_req["generation"], True, stage_id="doc/joint")
    b_vote = rb.access_vote(key, g_req["generation"], True, stage_id="doc/b")
    a_vote = ra.access_vote(key, b_vote["generation"], True, stage_id="doc/a")
    c_vote = rc.access_vote(key, a_vote["generation"], True, stage_id="doc/c")
    finished = lead.access_vote(key, c_vote["generation"], True, stage_id="doc/joint")
    assert finished["status"] == "承認済み" and finished["vote_stages"] == ["doc/b", "doc/a", "doc/c", "doc/joint"]
    assert reader.voted_by_current(candidate, finished)
    assert reader.graph_progress(candidate, finished, "access_steps", {})["next_action"] == "処理結果を確認"
    bad = finished | {"vote_stages": ["doc/joint", "doc/b", "doc/a", "doc/c"]}
    assert not reader.voted_by_current(candidate, bad)
    assert reader.graph_progress(candidate, bad, "access_steps", {})["status"] == "再申請が必要"
    db.put("doc", candidate | {"access_epoch": 2})
    fresh = reader.request_access("doc")
    rejected = ra.access_vote(key, fresh["generation"], False, stage_id="doc/a")
    assert rejected["rejected_stage"] == "doc/a"
    assert reader.graph_progress(candidate, rejected, "access_steps", {})["stages"][0]["status"] == "差戻し"
    # A fixed actor who left the organization cannot remain eligible in a resolved plan.
    db.put("group", db.get("group", "peers") | {"members": ["excluded"]})
    c_stage = g_req["steps"][2]
    assert not rc.route_assigned(c_stage, candidate, "review-c")
    assert "doc/c" in owner.blocked_stages(candidate, g_req["steps"], "reader")
    assert not reader.voted_by_current(candidate, finished)
    assert reader.graph_progress(candidate, finished, "access_steps", {})["status"] == "再申請が必要"
    alternate = [
        graph.token(graph.PLAN, {"id": "admin-stage", "assignee": "admin", "after": []}),
        graph.token(graph.PLAN, {"id": "provider-stage", "assignee": "provider", "after": []}),
        graph.token(graph.PLAN, {"id": "leader-stage", "assignee": "project_leader", "after": []}),
        graph.token(graph.PLAN, {"id": "group-stage", "assignee": "peers", "after": []}),
    ]
    assert owner.blocked_stages(candidate, alternate, "reader") == []
    db.put("governance", {"id": "administrators", "generation": 5, "roles": {}, "disabled": ["review-b"]})
    assert owner.blocked_stages(candidate, alternate, "reader") == ["group-stage"]


def test_api_wiki_independent_lifecycle(expected_error, monkeypatch):
    """公開・個人下書き・認可・監査の実業務をI/OとHTTP配送から独立して再生する。"""
    from contextlib import contextmanager
    from types import SimpleNamespace
    from uuid import UUID

    import mangum
    from fastapi import Request, Response

    from packages.backend.src import api, authentication, browser_session, schemas
    from packages.backend.src.apis import announcements as announcements_api
    from packages.backend.src.apis import approvals as approvals_api
    from packages.backend.src.apis import documents as documents_api
    from packages.backend.src.apis import inquiries as inquiries_api
    from packages.backend.src.apis import knowledge as knowledge_api
    from packages.backend.src.apis import organizations as organizations_api
    from packages.backend.src.apis import profiles as profiles_api
    from packages.backend.src.apis import publication as publication_api
    from packages.backend.src.apis import regulations as regulations_api
    from packages.backend.src.apis import reports as reports_api
    from packages.backend.src.core import citations
    from packages.backend.src.errors import Problem
    from packages.backend.src.wiki import Wiki
    from packages.database.src.store import Conflict

    class MemoryStore(UnitRecords):
        def __init__(self):
            super().__init__({})
            self.renewals = 0
            self.windows = []

        def record_audit(self, row):
            return self.put("audit", row)

        def renew_read(self, *, write=True):
            self.renewals += 1

        def read_stamp(self):
            return deepcopy(self.data)

        def same_read_stamp(self, observed):
            return self.data == observed

        def catalog_counts(self, kind, actor, known, memberships):
            assert kind == "doc"
            counts = {}
            for row in self.rows(kind):
                if row["viewers"] and not set(row["viewers"]).intersection(memberships):
                    continue
                project = row["project"]
                total, own, drafts = counts.get(project, (0, 0, 0))
                public = bool(row["published"] and not row.get("paused"))
                counts[project] = (
                    total + public,
                    own + (public and row["owner"] == actor),
                    drafts + bool(row["draft"]),
                )
            return tuple((project, *counts[project], 0) for project in sorted(counts))

        def catalog_keys(self, kind, projects, actor, organizations, memberships, limit, offset, reverse=False):
            assert kind == "doc"
            selected = sorted(
                row["id"]
                for row in self.rows(kind)
                if row["project"] in projects
                and (row["owner"] == actor or row["project"] in organizations)
                and row["published"]
                and not row.get("paused")
                and (not row["viewers"] or set(row["viewers"]).intersection(memberships))
            )
            source = selected[::-1] if reverse else selected
            page = source[offset : offset + limit]
            return tuple((key, 1) for key in (page[::-1] if reverse else page))

        def catalog_discard(self):
            pass

        def window(self, kind, after, limit, *, memberships=None, summary=False):
            self.windows.append((kind, after, limit, memberships))
            records = [r for r in sorted(self.rows(kind), key=lambda r: r["id"]) if r["id"] > after][:limit]
            if summary:
                assert kind == "doc" and memberships is not None
                return [
                    {
                        key: record.get(key)
                        for key in ("id", "project", "owner", "published", "draft", "paused", "viewers")
                    }
                    for record in records
                ]
            return records

    class Objects:
        def __init__(self):
            self.saved = {}
            self.reads = []

        def read(self, key):
            self.reads.append(key)
            return deepcopy(self.saved[key])

        def save(self, key, value):
            assert key not in self.saved
            self.saved[key] = deepcopy(value)

    db, objects = MemoryStore(), Objects()
    admin = Wiki(db, objects, "admin", admin=True)
    owner = Wiki(db, objects, "owner")
    reader = Wiki(db, objects, "reader")
    reviewer = Wiki(db, objects, "reviewer")
    outsider = Wiki(db, objects, "outsider")
    auditor = Wiki(db, objects, "admin", auditor=True)
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-secret")
    for k in (
        "FUMITSUGI_APPROVAL_GRAPH_ENABLED",
        "FUMITSUGI_NATIVE_SPREADSHEETS",
        "DSQL_HOST",
        "BODY_BUCKET",
        "FUMITSUGI_SOURCE_SHA",
    ):
        monkeypatch.delenv(k, raising=False)

    def request(method="GET", pattern="/api/me", headers=(), claims=None):
        return Request(
            {
                "type": "http",
                "method": method,
                "path": pattern,
                "headers": list(headers),
                "route": SimpleNamespace(path_format=pattern),
                "aws.event": {"requestContext": {"authorizer": {"jwt": {"claims": claims or {}}}}},
            }
        )

    claims = {
        "sub": "owner",
        "token_use": "access",
        "cognito:groups": ["admins", "auditors"],
        "username": "owner-login",
    }
    token = "synthetic-access"
    headers = [
        (b"authorization", b"Bearer " + token.encode()),
        (b"cookie", (browser_session.COOKIE + "=" + browser_session.proof(token)).encode()),
    ]
    assert authentication.jwt_claims(request(claims=claims)) == claims
    for groups, expected in (
        (["admins", "auditors"], ("owner", True, True)),
        ('["admins"]', ("owner", False, True)),
        ("[auditors]", ("owner", True, False)),
        ([], ("owner", False, False)),
    ):
        assert (
            authentication.principal(request(headers=headers, claims=claims | {"cognito:groups": groups}))
            == expected
        )
    for supplied in ({}, claims | {"token_use": "id"}, claims | {"sub": ""}):
        with expected_error(Problem, match="ログイン"):
            authentication.principal(request(headers=headers, claims=supplied))
    for bad in (
        [],
        headers[:1],
        headers[1:],
        [(b"authorization", b"Basic bad"), headers[1]],
        [headers[0], (b"cookie", (browser_session.COOKIE + "=bad").encode())],
    ):
        with expected_error(Problem, match="再度ログイン"):
            authentication.principal(request(headers=bad, claims=claims))

    transactions = []
    dispatched = []

    @contextmanager
    def transaction(*, write=True):
        transactions.append(("enter", write))
        try:
            yield db
        finally:
            transactions.append(("exit", write))

    monkeypatch.setattr(authentication, "transaction", transaction)
    monkeypatch.setattr(authentication, "Objects", lambda: objects)
    monkeypatch.setattr(
        authentication.outbox,
        "dispatch",
        lambda items: dispatched.append(("dispatch", deepcopy(items), transactions[-1])),
    )
    monkeypatch.setattr(authentication.outbox, "recover", lambda: dispatched.append(("recover", transactions[-1])))
    for method, pattern, write, handoff in (
        ("GET", "/api/me", False, False),
        ("POST", "/api/search", False, True),
        ("POST", "/api/answers", False, True),
        ("GET", "/api/documents/{key}", False, True),
        ("GET", "/api/documents/{key}/attachments/{name}", False, True),
        ("GET", "/api/documents/{key}/versions/{revision}", False, True),
        ("GET", "/api/profile", False, True),
        ("GET", "/api/messages", False, True),
        ("POST", "/api/documents/{key}/approval-preview", False, False),
        ("PUT", "/api/profile", True, False),
        ("GET", "/api/documents/{key}/metrics", True, False),
    ):
        session = authentication.session(request(method, pattern), ("admin", False, True))
        context = next(session)
        assert context.me == "admin" and context.admin is True
        assert bool(context.refresh) == handoff and transactions[-1] == ("enter", write)
        if handoff:
            db.put(
                "governance", {"id": "administrators", "generation": 1, "roles": {"admin": False}, "disabled": []}
            )
            context.refresh()
            assert context.admin is False
            db.put("governance", {"id": "administrators", "generation": 2, "roles": {}, "disabled": []})
        if method == "PUT":
            context.pending.append({"id": "synthetic-revision", "trace": "synthetic-trace"})
        with expected_error(StopIteration):
            next(session)
        assert transactions[-1] == ("exit", write)
    assert db.renewals == 7
    assert dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ]
    db.put("governance", {"id": "administrators", "generation": 3, "roles": {}, "disabled": ["owner"]})
    with expected_error(Problem, match="利用は停止"):
        next(authentication.session(request(), ("owner", False, False)))
    db.put("governance", {"id": "administrators", "generation": 4, "roles": {}, "disabled": []})
    active = authentication.session(request("GET", "/api/profile"), ("owner", False, False))
    context = next(active)
    db.put("governance", {"id": "administrators", "generation": 5, "roles": {}, "disabled": ["owner"]})
    with expected_error(Problem, match="利用は停止"):
        context.refresh()
    active.close()
    db.put("governance", {"id": "administrators", "generation": 6, "roles": {}, "disabled": []})
    assert profiles_api.me(owner)["admin"] is False
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    monkeypatch.setenv("WIKI_DB", "isolated")
    monkeypatch.setenv("WIKI_OBJECTS", "isolated")
    observed = profiles_api.me(owner, catalog=True)
    assert (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    )
    monkeypatch.delenv("FUMITSUGI_NATIVE_SPREADSHEETS", raising=False)

    # FastAPI handlers are invoked directly; domain and storage primitives are real except for isolated I/O.
    assert (
        profiles_api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    )
    response = Response()
    assert profiles_api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者"
    assert response.headers["Cache-Control"] == "private, no-store"

    def contact(wiki, username):
        assert (wiki.me, username) == ("owner", "owner-login")
        return "owner@example.test"

    monkeypatch.setattr(profiles_api.directory, "verified_contact", contact)
    owner.refresh = lambda: db.renew_read()
    renewals = db.renewals
    assert (
        profiles_api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"]
        == "owner@example.test"
    )
    monkeypatch.setattr(profiles_api.directory, "verified_contact", lambda wiki, username: None)
    assert profiles_api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認"
    assert db.renewals == renewals + 4  # 外部照合後と本人情報の返却前にそれぞれ再評価する。
    owner.refresh = None
    assert sorted(x["id"] for x in profiles_api.metadata(admin)) == ["プロジェクト", "部署"]
    assert (
        profiles_api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)[
            "generation"
        ]
        == 1
    )
    with expected_error(Problem, match="管理者"):
        approvals_api.approval_policy(owner)
    assert approvals_api.approval_policy(admin)["steps"] == []
    assert approvals_api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1
    department = organizations_api.group_new(
        schemas.Group(kind="部署", name="部", leaders=["admin", "reviewer"], members=["owner"]), admin
    )
    project = organizations_api.group_new(
        schemas.Group(
            kind="プロジェクト",
            name="プロジェクト",
            parent=department["id"],
            leaders=["owner", "reviewer"],
            members=["writer"],
        ),
        admin,
    )
    tag = organizations_api.group_new(
        schemas.Group(kind="tag", name="分類", leaders=["admin"], members=["owner"]), admin
    )
    assert [g["name"] for g in organizations_api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"]
    assert [p["subject"] for p in organizations_api.group_members(project["id"], admin)] == [
        "owner",
        "reviewer",
        "writer",
    ]
    updated = schemas.Group.model_validate(
        {k: v for k, v in project.items() if k in schemas.Group.model_fields}
        | {"expected": 1, "name": "新プロジェクト"}
    )
    assert organizations_api.group_edit(project["id"], updated, admin)["generation"] == 2
    with expected_error(Problem, match="更新"):
        organizations_api.group_edit(project["id"], updated, admin)
    with expected_error(Problem, match="権限"):
        documents_api.doc_new(schemas.Document(project=project["id"]), outsider)
    created = documents_api.doc_new(schemas.Document(project=project["id"]), owner)
    key = created["id"]
    assert created["sequence"] == 1 and created["publication_plan"] == []
    assert documents_api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書"
    assert documents_api.documents(w=reader) == []
    assert publication_api.draft_read(key, owner) == {"draft": None}
    draft = schemas.PersonalDraft(
        title="作業中",
        text="下書き",
        expected=1,
        generation=0,
        retry_id="a" * 32,
        attachments=[schemas.Attachment(name="手順.txt", data="YQ==")],
    )
    stored = publication_api.draft_store(key, draft, owner)
    assert stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}]
    writes = list(db.writes)
    assert publication_api.draft_store(key, draft, owner) == stored and db.writes == writes
    with expected_error(Problem, match="再試行ID"):
        publication_api.draft_store(key, draft.model_copy(update={"text": "別下書き"}), owner)
    with expected_error(Problem, match="権限"):
        publication_api.draft_read(key, reader)
    removed = publication_api.draft_store(
        key, draft.model_copy(update={"generation": 1, "retry_id": "b" * 32, "attachments": []}), owner
    )
    assert removed["attachments"] == [] and removed["generation"] == 2
    assert publication_api.draft_read(key, owner)["draft"] == removed

    body = schemas.Revision(
        title="手順",
        expected=1,
        sections=[schemas.Section(heading="手順", text="申請締切は8営業日以内。")],
        metadata=[tag["id"]],
        attachments=[schemas.Attachment(name="手順.txt", data="YQ==")],
    )
    published = documents_api.revision(key, body, owner)
    first = published["published"]
    assert published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。"
    assert documents_api.doc_read(key, w=reader)["id"] == first
    attachment = documents_api.download(key, "手順.txt", revision=first, w=reader)
    assert attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store"
    assert attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt"
    with expected_error(Problem, match="添付"):
        documents_api.download(key, "missing.txt", w=reader)
    with expected_error(Problem, match="カバー"):
        documents_api.download(key, "手順.txt", purpose="cover", w=reader)
    assert documents_api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"}
    assert documents_api.documents(document=key, w=reader)[0]["id"] == key
    assert documents_api.documents(document="b" * 32, w=reader) == []
    assert documents_api.documents(limit=1, w=reader)[0]["id"] == key
    assert documents_api.documents(after=key, w=reader) == []
    assert documents_api.catalog_page(w=reader, number=1)["total"] == 1
    db.put("notice", {"id": first})
    assert announcements_api.notices(w=reader)[0]["revision"] == first
    assert documents_api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {
        "favorite": True
    }
    assert documents_api.personal_shelf("お気に入り", reader)[0]["id"] == key
    assert documents_api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {
        "favorite": False
    }
    assert documents_api.personal_shelf("お気に入り", reader) == []
    assert knowledge_api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first
    answer = knowledge_api.answer(schemas.AnswerQuery(query="申請締切はいつまで", document=key), reader)
    assert "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first
    assert documents_api.metrics(key, w=owner)["citations"] == 1
    assert documents_api.metrics(key, by_group=True, w=owner)["views"] == 1
    with expected_error(Problem, match="権限"):
        documents_api.metrics(key, w=reader)
    assert any(r["kind"] == "回答参照" for r in documents_api.audit(key, w=auditor))
    assert reports_api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。
    assert reports_api.audit_records(document=key, w=auditor)["total"] > 0
    assert reports_api.audit_export(document=key, w=auditor)
    activity_rows = inquiries_api.activity_list(w=reader)
    trace = UUID(activity_rows[0]["trace"])
    assert inquiries_api.activity_detail(trace, w=reader)
    for hdr in ([(b"content-length", b"1")], [(b"transfer-encoding", b"chunked")]):
        with expected_error(Problem, match="本文"):
            inquiries_api.submit_inquiry(trace, request(headers=hdr), w=reader)
    ticket = inquiries_api.submit_inquiry(trace, request(), w=reader)
    assert inquiries_api.operator_inbox(admin)[0]["id"] == ticket["id"]
    assert inquiries_api.inquiry_threads(reader)[0]["status"] == "受付"
    assert (
        inquiries_api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)[
            "status"
        ]
        == "対応中"
    )
    assert (
        inquiries_api.inquiry_action(
            ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin
        )["status"]
        == "回答済み"
    )
    feed = announcements_api.messages_list(reader)
    assert feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"])
    mark = next(x["id"] for x in feed["items"] if x["kind"] == "問い合わせ回答")
    assert announcements_api.read_message(mark, reader)["unread"] == feed["unread"] - 1
    bulletin = schemas.Bulletin(target=department["id"], title="連絡", nonce="one")
    preview = announcements_api.send_bulletin(bulletin, admin)
    assert preview["sent"] is False and preview["count"] == 3
    assert announcements_api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)[
        "sent"
    ]

    document = documents_api.doc_settings(
        key,
        schemas.Document(
            project=project["id"],
            expected=published["sequence"],
            steps=["person/reviewer"],
            request_access=True,
            access_steps=["project_leader"],
        ),
        owner,
    )
    assert document["published"] == first and document["access_epoch"] == 2
    assert documents_api.approval_preview(
        key,
        schemas.ApprovalPreview(
            applicant="owner",
            settings=schemas.Document(
                project=project["id"],
                expected=document["sequence"],
                steps=["person/reviewer"],
                request_access=True,
                access_steps=["project_leader"],
            ),
        ),
        owner,
    )["saved"]["publication"] == ["person/reviewer"]
    assert documents_api.documents(w=reader)[0]["requires_request"]
    with expected_error(Problem, match="文書が"):
        documents_api.doc_read(key, w=reader)
    req = approvals_api.request_access(key, reader)
    assert approvals_api.requests(reader)[0]["status"] == "承認待ち"
    denied = approvals_api.withdraw_access(
        req["id"], schemas.ExpectedGeneration(expected=req["generation"]), reader
    )
    assert denied["status"] == "取下げ"
    req = approvals_api.request_access(key, reader)
    grant = approvals_api.access_vote(
        req["id"], schemas.AccessVote(expected=req["generation"], accept=True), reviewer
    )
    assert grant["status"] == "承認済み"
    assert documents_api.doc_read(key, w=reader)["id"] == first
    new_body = body.model_copy(
        update={
            "expected": document["sequence"],
            "title": "新版",
            "reason": "更新",
            "sections": [schemas.Section(heading="新版", text="申請締切は2営業日以内。")],
        }
    )
    waiting = documents_api.revision(key, new_body, owner)
    assert waiting["published"] == first and documents_api.doc_read(key, w=reader)["id"] == first
    assert documents_api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"]
    assert (
        documents_api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    )
    with expected_error(Problem, match="権限"):
        documents_api.vote(
            key, schemas.Vote(revision=waiting["draft"], expected=waiting["sequence"], accept=True), owner
        )
    old = documents_api.vote(
        key,
        schemas.Vote(revision=waiting["draft"], expected=waiting["sequence"], accept=False, reason="修正"),
        reviewer,
    )
    assert old["published"] == first and old["draft"] is None
    assert documents_api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正"
    assert documents_api.doc_read(key, w=reader)["id"] == first
    withdrawn = documents_api.revision(key, new_body.model_copy(update={"expected": old["sequence"]}), owner)
    result = approvals_api.withdraw_publication(
        key, schemas.ExpectedGeneration(expected=withdrawn["sequence"]), owner
    )
    assert result["draft"] is None and result["published"] == first
    waiting = documents_api.revision(key, new_body.model_copy(update={"expected": result["sequence"]}), owner)
    final = documents_api.vote(
        key,
        schemas.Vote(revision=waiting["draft"], expected=waiting["sequence"], accept=True, reason="承認"),
        reviewer,
    )
    second = final["published"]
    assert second != first and "2営業日" in documents_api.doc_read(key, w=reader)["sections"][0]["text"]
    assert [r["id"] for r in publication_api.public_history(key, owner)] == [second, first]
    assert publication_api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。"
    with expected_error(Problem, match="公開履歴"):
        publication_api.archived_version(key, first, reader)
    with expected_error(Problem, match="版"):
        documents_api.download(key, "手順.txt", revision=first, w=reader)
    assert (
        approvals_api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)[
            "status"
        ]
        == "取消済み"
    )
    assert knowledge_api.search(schemas.Query(query="申請締切"), reader) == []
    status = publication_api.publication_control(
        key, schemas.PublicationControl(expected=final["sequence"], action="掲載停止"), owner
    )
    assert status["paused"] is True and documents_api.documents(w=reader) == []
    status = publication_api.publication_control(
        key, schemas.PublicationControl(expected=status["sequence"], action="再公開"), owner
    )
    assert status["paused"] is False
    status = publication_api.publication_control(
        key, schemas.PublicationControl(expected=status["sequence"], action="受付停止"), owner
    )
    assert status["closed"] is True
    status = publication_api.publication_control(
        key, schemas.PublicationControl(expected=status["sequence"], action="受付再開"), owner
    )
    assert status["closed"] is False

    rule = regulations_api.new_rule(schemas.Rule(project=project["id"], title="規程", checks=["期限"]), owner)
    assert regulations_api.rules(owner)[0]["id"] == rule["id"]
    assert regulations_api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer"
    evaluation = regulations_api.evaluate(
        rule["id"],
        schemas.Evaluation(
            facts=[
                schemas.Fact(
                    check="期限", document=key, revision=second, section=1, quote="2営業日以内", holds=True
                )
            ]
        ),
        reviewer,
    )
    assert regulations_api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"]
    # 同じ実原本で版、添付、索引の引渡し境界を照合する。
    from datetime import date, datetime, timedelta, timezone

    from packages.agent.src.retrieval import UNKNOWN
    from packages.backend.src import native_evidence, spreadsheet

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    native_doc = documents_api.doc_new(schemas.Document(project=project["id"]), owner)
    nk = native_doc["id"]
    grid = Grid(native_tables.new_table(nk, "在庫表", 3, 3))
    grid.write("在庫")
    grid.select(1, 0)
    grid.write("12", kind="number")
    table = grid.table
    book = {
        "document": nk,
        "format_version": 1,
        "tables": [table],
        "placements": [{"section": 1, "table": table["id"]}],
    }
    import base64
    import struct
    import zlib

    def chunk(kind, payload=b""):
        return struct.pack(">I", len(payload)) + kind + payload + struct.pack(">I", zlib.crc32(kind + payload))

    png = base64.b64encode(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(b"\0\xff\x00\x00"))
        + chunk(b"IEND")
    ).decode()
    native_body = schemas.Revision(
        title="在庫",
        expected=native_doc["sequence"],
        sections=[schemas.Section(heading="在庫", text=native_tables.marker(table["id"]))],
        spreadsheet=book,
        attachments=[schemas.Attachment(name="cover.png", data=png)],
        cover_attachment="cover.png",
    )
    pd = publication_api.draft_store(
        nk,
        schemas.PersonalDraft(
            title="下書き",
            text="在庫",
            expected=1,
            generation=0,
            spreadsheet=book,
            attachments=[schemas.Attachment(name="cover.png", data=png)],
            cover_attachment="cover.png",
        ),
        owner,
    )
    assert pd["spreadsheet"]["document"] == nk and pd["cover_attachment"] == "cover.png"
    pd = publication_api.draft_store(
        nk, schemas.PersonalDraft(title="下書き2", text="在庫", expected=1, generation=1, spreadsheet=book), owner
    )
    assert pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png
    nd = documents_api.revision(nk, native_body, owner)
    nr = nd["published"]
    original_row = db.get("rev", nr)
    assert original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"])
    assert documents_api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk
    assert documents_api.download(
        nk, "cover.png", revision=nr, purpose="cover", w=reader
    ).body == base64.b64decode(png)
    assert publication_api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"]
    with expected_error(Problem, match="最新版"):
        documents_api.revision(
            nk, native_body.model_copy(update={"expected": nd["sequence"], "spreadsheet": None}), owner
        )
    with expected_error(Problem, match="最新版"):
        publication_api.draft_store(
            nk, schemas.PersonalDraft(title="旧", text="旧", expected=nd["sequence"], generation=0), reviewer
        )
    with expected_error(Problem, match="作業内容"):
        publication_api.draft_store(
            nk, schemas.PersonalDraft(title="古いUI", text="旧", expected=1, generation=0, spreadsheet=book), owner
        )
    old_book = deepcopy(objects.saved[nr])
    scores = {}
    evidence = list(reader.evidence_sections(scores, nk))
    native_hits = [r for r in evidence if r.get("native")]
    assert any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence)
    assert citations.current_hits(reader, evidence) == evidence
    assert all("_native_stamp" not in citations.public_hit(r) for r in evidence)
    previous = deepcopy(original_row)
    db.put("rev", original_row | {"native_derivation": {"version": 99, "digest": "bad"}})
    assert citations.current_hits(reader, native_hits) == []
    assert list(reader.evidence_sections({}, nk)) == []
    db.put("rev", previous)
    # A stale native index must not substitute arbitrary text, and changed projection must not emit fake native rows.
    db.put(
        "index",
        {
            "id": nr,
            "sections": [{"heading": "偽", "text": "偽の金額"}],
            "encoder": "synthetic",
            "model_embeddings": [[1.0]],
            "native_source": {"version": 0},
        },
    )
    stale_scores = {}
    assert list(reader.evidence_sections(stale_scores, nk)) == evidence and stale_scores == {}
    db.put(
        "index",
        db.get("index", nr)
        | {"native_source": previous["native_derivation"], "native_projection": {"digest": "bad"}},
    )
    stale_scores = {}
    assert all("native" not in r for r in reader.evidence_sections(stale_scores, nk))
    assert stale_scores[(nr, 1)] == {"model": "synthetic", "values": [1.0]}
    db.put(
        "index",
        db.get("index", nr)
        | {
            "native_projection": native_evidence.index_receipt(
                list(native_evidence.projections(old_book["spreadsheet"]))
            )
        },
    )
    assert list(reader.evidence_sections({}, nk)) == evidence

    # Authority change after read or search must not return the cached body.
    def hide_now():
        db.put("doc", nd | {"paused": True})

    reader.refresh = hide_now
    with expected_error(Problem, match="文書が"):
        documents_api.doc_read(nk, w=reader)
    assert citations.current_hits(reader, native_hits) == []
    db.put("doc", nd)
    reader.refresh = None

    def change_stamp():
        db.put("rev", previous | {"native_derivation": {"version": 99, "digest": "bad"}})

    reader.refresh = change_stamp
    with expected_error(Problem, match="表計算を再取得"):
        documents_api.doc_read(nk, w=reader)
    db.put("rev", previous)
    reader.refresh = None
    owner.refresh = change_stamp
    with expected_error(Problem, match="公開履歴の版"):
        publication_api.archived_version(nk, nr, owner)
    db.put("rev", previous)
    owner.refresh = None
    # Untrusted ranking IDs may neither manufacture references nor duplicate them.
    from packages.agent.src.candidates import section_key

    with monkeypatch.context() as patch:
        patch.setattr(
            citations,
            "rank_keys",
            lambda query, sections, scores: [
                section_key(evidence[0]),
                ("foreign", "missing", 99),
                section_key(evidence[0]),
            ],
        )
        assert citations.matches(reader, "在庫", nk) == [evidence[0]]
    # Use real answer matching again, now with a known public text and a refresh that removes visibility.
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-secret")
    old = db.get("doc", key)
    db.put("doc", old | {"request_access": False, "access_steps": []})
    reader.refresh = lambda: db.put("doc", old | {"paused": True})
    denied_answer = knowledge_api.answer(schemas.AnswerQuery(query="申請締切はいつまで", document=key), reader)
    assert denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == []
    reader.refresh = None
    db.put("doc", old)
    # Current-time metrics, explicit source and filtered page boundaries.
    viewed = next(r for r in db.document_audit(nk) if r["kind"] == "閲覧")
    today = datetime.fromisoformat(viewed["time"]).astimezone(timezone(timedelta(hours=9))).date()
    assert documents_api.metrics(nk, start=today, end=today, w=owner)["views"] == 1
    with expected_error(Problem, match="開始日"):
        documents_api.metrics(nk, start=date(2028, 1, 1), end=date(2027, 1, 1), w=owner)
    assert documents_api.doc_read(nk, source="検索", w=reader)["id"] == nr
    assert db.rows("audit")[-1]["source"] == "検索"
    assert announcements_api.notices(w=reader, limit=1) == []
    assert documents_api.documents(metadata=tag["id"], w=reader) == []
    assert documents_api.documents(workspace=True, w=outsider) == []

    # 管理変更も実組織状態に対して確認結果を照合する。
    empty = organizations_api.group_new(schemas.Group(kind="部署", name="一時組織", leaders=["admin"]), admin)
    change = schemas.OrganizationChange(action="削除", target=empty["id"])
    impact = organizations_api.preview_change(change, admin)
    assert impact["documents"] == [] and impact["references"] == 0
    answer = organizations_api.commit_change(
        schemas.ConfirmChange(change=change, receipt=impact["receipt"]), admin
    )
    assert answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None

    def invite_transport(payload, unavailable):
        assert payload == {"email": "new@example.test", "name": "新規", "display_name": "新"}
        return {"subject": "invited"}

    monkeypatch.setattr(profiles_api.directory, "directory_request", invite_transport)
    assert (
        organizations_api.invite_member(
            schemas.Invitation(email="new@example.test", name="新規", display_name="新"), admin
        )["id"]
        == "invited"
    )
    assert db.get("profile", "invited")["name"] == "新規"

    # Origin check and ASGI transport are tested directly; actual HTTP handler contract remains in the HTTP suite.
    result = api.handler({}, None)
    assert result["statusCode"] == 403

    class Transport:
        def __init__(self, app, lifespan):
            assert app is api.app and lifespan == "off"

        def __call__(self, event, context):
            if event.get("fail"):
                raise RuntimeError("synthetic transport exception")
            return {"statusCode": 200, "body": "transport"}

    monkeypatch.setattr(mangum, "Mangum", Transport)
    assert api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}}, None)["body"] == "transport"
    with expected_error(RuntimeError, match="transport"):
        api.handler({"headers": {"x-fumitsugi-origin": "synthetic-secret"}, "fail": True}, None)
    assert asyncio.run(api.problem(None, Problem(422, "型"))).status_code == 422
    assert asyncio.run(api.conflict(None, Conflict())).status_code == 409
    unexpected = asyncio.run(api.unexpected(None, RuntimeError("秘密")))
    assert unexpected.status_code == 500 and "秘密" not in unexpected.body.decode()


def test_full_source_scope_inventory(expected_error):
    """全Python正本を単体・専用・未登録に重複なく分類し、同じソースと測定証跡の作成元を照合する。"""
    import hashlib
    from pathlib import Path

    from packages.tools.testing.coverage_gate import (
        coverage_inventory,
        independent_unit_files,
        scope_inventory,
        scope_rows,
    )
    from packages.tools.testing.frontend_pyodide_unit import PURE

    full = coverage_inventory(False)
    selected = coverage_inventory(True)
    independent = independent_unit_files()
    # このfixtureは分類の分母だけであり、実網羅率の合格を表さない。
    rows = {
        name: {"summary": {"covered_lines": 0, "num_statements": 1, "covered_branches": 0, "num_branches": 1}}
        for name in full
    }
    report = scope_inventory(rows)
    result = report["files"]
    assert set(result) == full
    assert sum(report["counts"].values()) == len(full)
    assert {key for key, row in result.items() if row["classification"] == "independent"} == independent
    assert {
        key for key, row in result.items() if row["classification"] == "package_unit"
    } == selected - independent
    assert all(result[key]["source_sha256"] == hashlib.sha256(Path(key).read_bytes()).hexdigest() for key in full)
    assert "合格を意味しない" in report["scope"]
    for name, job, artifact in (
        ("packages/model/encoder/handler.py", "distribution", "build/evidence/encoder-unit-coverage.json"),
        ("packages/tools/testing/encoder_probe.py", "distribution", "build/evidence/encoder-tools-coverage.json"),
        (
            "packages/tools/testing/encoder_journey.py",
            "distribution",
            "build/evidence/encoder-tools-coverage.json",
        ),
        ("packages/tools/testing/encoder_unit.py", "distribution", "build/evidence/encoder-tools-coverage.json"),
        (
            "packages/tools/testing/native_spreadsheet_compatibility.py",
            "replay",
            "build/evidence/compatibility-tools-coverage.json",
        ),
        (
            "packages/tools/testing/approval_graph_compatibility.py",
            "replay",
            "build/evidence/compatibility-tools-coverage.json",
        ),
        ("packages/tools/build_lambda.py", "distribution", "build/evidence/lambda-build-coverage.json"),
        ("packages/tools/build_frontend.py", "distribution", "build/evidence/frontend-build-coverage.json"),
        ("packages/tools/ci/provenance.py", "architecture", "build/provenance-coverage.json"),
        (
            "packages/tools/testing/synthetic_lifecycle.py",
            "architecture",
            "build/synthetic-lifecycle-coverage.json",
        ),
        ("packages/tools/testing/failure_delivery.py", "architecture", "build/failure-delivery-coverage.json"),
        ("packages/tools/ci/check_text.py", "replay", "build/tools-cli-coverage.json"),
        ("packages/tools/testing/version_compatibility.py", "replay", "build/tools-cli-coverage.json"),
    ):
        assert result[name]["classification"] == "dedicated"
        assert [(e["producer"], e["artifact"]) for e in result[name]["evidence"]] == [(job, artifact)]
    actual_pure = {
        Path(path).name
        for path, row in result.items()
        if any(e["producer"] == "native-pyodide-unit" for e in row["evidence"])
    }
    assert actual_pure == set(PURE)
    assert result["packages/model/src/spreadsheet_limits.py"]["classification"] == "dedicated"
    assert {e["producer"] for e in result["packages/model/src/spreadsheet_limits.py"]["evidence"]} == {
        "native-coverage",
        "native-pyodide-unit",
    }
    assert result["packages/tools/ci/history.py"]["classification"] == "independent"
    assert result["packages/tools/ci/history_impact.py"]["classification"] == "independent"
    assert result["packages/tools/ci/guide_traceability.py"]["classification"] == "independent"
    assert result["packages/tools/testing/http_trace.py"]["classification"] == "independent"
    assert result["packages/tools/testing/recovery.py"]["classification"] == "independent"
    assert result["packages/tools/design_docs.py"]["classification"] == "independent"
    assert result["packages/tools/verify.py"]["classification"] == "independent"
    assert result["packages/tools/testing/failure_delivery.py"]["classification"] == "dedicated"
    assert all(row["evidence"] == [] for path, row in result.items() if row["classification"] == "unregistered")
    infra = result["packages/infra/app.py"]
    assert infra["classification"] == "package_unit" and {entry["producer"] for entry in infra["evidence"]} == {
        "acceptance",
        "architecture",
    }
    # 正本が全登録になっても未登録の拒否表示を削除しない。意図的な一件欠落で独立確認する。
    from unittest.mock import patch

    from packages.tools.testing import coverage_gate

    assert bool(report["counts"]["unregistered"]) == any(
        "未登録・全体観測では完了しない" in line for line in scope_rows(rows)
    )
    omitted = "packages/tools/testing/failure_delivery.py"
    with patch.dict(
        coverage_gate.DEDICATED_COVERAGE,
        {name: value for name, value in coverage_gate.DEDICATED_COVERAGE.items() if name != omitted},
        clear=True,
    ):
        missing = scope_inventory(rows)["files"][omitted]
        assert missing["classification"] == "unregistered" and missing["evidence"] == []
        assert any(omitted in line and "未登録・全体観測では完了しない" in line for line in scope_rows(rows))
    with expected_error(ValueError, match="欠落"):
        scope_inventory({k: v for k, v in rows.items() if k != "packages/tools/testing/http_trace.py"})
    with expected_error(ValueError, match="対象外"):
        scope_inventory(rows | {"packages/backend/src/absent.py": rows["packages/backend/src/api.py"]})


def test_incident_objective_independent_unit(tmp_path, monkeypatch, expected_error):
    """配備障害の起票再試行・受入条件の重複と欠落・掲載画像の機密検査を独立した外部境界で確認する。"""
    import json
    import os
    import runpy
    import subprocess
    import sys

    from packages.tools.ci import incident, objectives, screen_privacy

    repo = "fixture/repo"
    run = "123"
    url = f"https://github.com/{repo}/actions/runs/{run}"
    marker = f"<!-- deploy-run {url} -->"
    endpoint = f"repos/{repo}/issues"
    summary = tmp_path / "summary.md"
    for key, value in {
        "GITHUB_REPOSITORY": repo,
        "GITHUB_RUN_ID": run,
        "GITHUB_SHA": "f" * 40,
        "GITHUB_STEP_SUMMARY": str(summary),
    }.items():
        monkeypatch.setenv(key, value)
    pages = [
        [
            {"number": 1, "pull_request": {}, "body": marker},
            {"number": 2, "body": None},
            {"number": 3, "body": url + "4"},
        ],
        [{"number": 4, "state": "closed", "body": "legacy\n" + url}],
    ]
    calls = []

    def gh(args):
        calls.append(args)
        if args == ["gh", "api", "--paginate", "--slurp", endpoint + "?state=all&per_page=100"]:
            return json.dumps(pages).encode()
        assert args[:4] == ["gh", "api", endpoint, "-f"]
        assert args[4] == "title=配備の失敗を確認する（実行 123）"
        assert args[5] == "-f" and marker in args[6] and "f" * 40 in args[6]
        return b'{"number": 5}'

    monkeypatch.setattr(subprocess, "check_output", gh)
    incident.execute()
    assert summary.read_text() == "障害の記録 #4\n"
    assert len(calls) == 1
    pages.pop()
    runpy.run_module("packages.tools.ci.incident", run_name="__main__")
    assert len(calls) == 3 and summary.read_text() == "障害の記録 #4\n障害の記録 #5\n"
    pages.append([{"number": 5, "body": marker}])
    incident.execute()
    assert len(calls) == 4 and summary.read_text() == "障害の記録 #4\n障害の記録 #5\n障害の記録 #5\n"

    record = {
        "goal": "目的",
        "actor": "利用者",
        "prerequisite": "条件",
        "term": "用語",
        "meaning": "意味",
        "operations": ["GET /api/me"],
        "conditions": {"QA-1": "test_a", "QA-2": None},
    }
    monkeypatch.setattr(objectives, "catalog", lambda: {"QA": record})
    path = "tests/example.py::test_a"
    objectives.trace(tmp_path, {path: "値を照合", "other": "対象外"}, [path + "[normal]", path + "[refused]"])
    result = (tmp_path / "objectives.md").read_text()
    assert "QA-1" in result and "値を照合" in result and "GET /api/me" in result
    assert "test_a[normal]" in result and "test_a[refused]" in result and "対象外" not in result
    with expected_error(ValueError, match="テスト名が重複"):
        objectives.trace(tmp_path, {path: "一", "tests/other.py::test_a": "二"}, verify=True)
    record["conditions"]["QA-2"] = "test_a"
    with expected_error(ValueError, match="要求が重複"):
        objectives.trace(tmp_path, {path: "一"}, verify=True)

    # OCR実機構ではなく、OCRから返った文字列を機密判定する実関数の単体境界。
    def ocr(args, **kwargs):
        assert args == ["tesseract", "synthetic.png", "stdout", "-l", "eng"]
        assert kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        }
        return subprocess.CompletedProcess(args, 0, stdout=observation)

    monkeypatch.setattr(subprocess, "run", ocr)
    for observation, blocked in [
        ("Approved document", False),
        ("reader-fixture", True),
        ("test@example.invalid", True),
        ("Bearer fixture", True),
    ]:
        assert screen_privacy.inspect("synthetic.png") is blocked

    # 独立単体で全画像・陽性対照・旧Python・失敗の境界を、別OCR文字列から検証する。
    images = tmp_path / "ocr-images"
    images.mkdir()
    control = tmp_path / "positive.png"
    clean = images / "clean.png"
    other = images / "other.png"
    from tests.distribution_fixtures import _png

    for path, dimensions in ((control, (32, 32)), (clean, (32, 32)), (other, (48, 32))):
        path.write_bytes(_png(*dimensions))
        assert screen_privacy.png_pixels(path) == dimensions[0] * dimensions[1]
    texts = {str(control): "control@example.invalid", str(clean): "Clean", str(other): "Other"}
    observed = []

    def ocr_rows(args, **kwargs):
        assert args == ["tesseract", args[1], "stdout", "-l", "eng"]
        assert kwargs == {
            "capture_output": True,
            "text": True,
            "check": True,
            "timeout": 60,
            "env": os.environ | {"OMP_THREAD_LIMIT": "1", "OMP_NUM_THREADS": "1"},
        }
        observed.append(args[1])
        return subprocess.CompletedProcess(args, 0, stdout=texts[args[1]])

    monkeypatch.setattr(subprocess, "run", ocr_rows)
    with monkeypatch.context() as current:
        current.setattr(os, "process_cpu_count", lambda: 16, raising=False)
        current.setattr(sys, "argv", ["screen_privacy", str(images), str(control)])
        runpy.run_module("packages.tools.ci.screen_privacy", run_name="__main__")
    assert observed[0] == str(control) and sorted(observed[1:]) == sorted([str(clean), str(other)])
    observed.clear()
    with monkeypatch.context() as current:
        current.delattr(os, "process_cpu_count", raising=False)
        current.setattr(os, "cpu_count", lambda: None)
        screen_privacy.verify(images, control)
    assert observed == [str(control), str(clean), str(other)]
    # 寸法不明の資材はOCR文字列が正常でも、掲載画像を読み始める前に拒否する。
    observed.clear()
    prior = clean.read_bytes()
    clean.write_bytes(b"")
    with expected_error(ValueError, match="PNG寸法.*clean.png"):
        screen_privacy.verify(images, control)
    assert observed == [str(control)]
    clean.write_bytes(prior)
    assert screen_privacy.png_pixels(clean) == 32 * 32
    texts[str(other)] = "reader-fixture"
    with expected_error(ValueError, match="other.png"):
        screen_privacy.verify(images, control)
    texts[str(control)] = "No positive marker"
    with expected_error(ValueError, match="合成メール"):
        screen_privacy.verify(images, control)
    texts[str(control)] = "control@example.invalid"
    clean.unlink()
    other.unlink()
    with expected_error(ValueError, match="掲載画像がありません"):
        screen_privacy.verify(images, control)


def test_release_monthly_evidence_unit(tmp_path, monkeypatch, expected_error, capsys):
    """配布版の再確認・月次実績の未確定・隔離印刷の漏えい・検証利用者の限定削除を独立単体で拒否する。"""
    import io
    import json
    import runpy
    import sys
    from datetime import date
    from hashlib import sha256
    from unittest.mock import Mock
    from urllib import request

    import boto3

    from packages.tools.ci import monthly, release
    from packages.tools.ci import native_print_evidence as printing
    from packages.tools.ci.cognito import index
    from tests.distribution_fixtures import native_print_fixture

    sha = "a" * 40
    other = "b" * 40
    path = tmp_path / "revision.json"
    monkeypatch.setattr(sys, "argv", ["release", "write", str(path), sha])
    runpy.run_module("packages.tools.ci.release", run_name="__main__")
    assert json.loads(path.read_text()) == {"sha": sha}
    with expected_error(ValueError, match="SHA"):
        release.marker("invalid")
    outcomes = [OSError("temporary"), {"sha": other}, {"sha": sha}]
    calls = []

    def fetch(url, timeout):
        calls.append(url)
        assert url == f"https://example.invalid/release.json?sha={sha}" and timeout == 15
        result = outcomes.pop(0)
        if isinstance(result, Exception):
            raise result
        return io.BytesIO(json.dumps(result).encode())

    monkeypatch.setattr(request, "urlopen", fetch)
    monkeypatch.setattr(release, "urlopen", fetch)
    sleep = Mock()
    monkeypatch.setattr(release.time, "sleep", sleep)
    monkeypatch.setattr(sys, "argv", ["release", "check", "https://example.invalid/", sha])
    runpy.run_module("packages.tools.ci.release", run_name="__main__")
    assert len(calls) == 3 and sleep.call_count == 2 and not outcomes
    outcomes.extend([{"sha": other}] * 6)
    with expected_error(ValueError, match="不一致"):
        runpy.run_module("packages.tools.ci.release", run_name="__main__")
    assert len(calls) == 9 and sleep.call_count == 7 and not outcomes
    outcomes.append({"sha": sha})
    release.check("https://example.invalid", sha)
    assert not outcomes

    month = "2026-01"
    rows = [{"month": month, "synthetic": True, "id": "a", "route": "検索", "result": "成功", "ms": 4000}]
    invoice = {
        "month": month,
        "synthetic": True,
        "confirmed": True,
        "yen": {"固定": 0, "共有": 50, "税": 50, "従量": 400},
    }

    def calculate(**changes):
        return monthly.evaluate(
            **(
                {
                    "month": month,
                    "today": date(2026, 2, 1),
                    "samples": rows,
                    "expected": {"検索": 1},
                    "invoice": invoice,
                    "synthetic": True,
                }
                | changes
            )
        )

    result = calculate()
    assert (
        result["kind"] == "合成" and result["routes"]["検索"]["passed"] is True and result["within_budget"] is True
    )
    for invalid in ({"today": date(2025, 12, 31)}, {"month": "2026-1"}):
        with expected_error(ValueError):
            calculate(**invalid)
    for invalid in ({"id": ""}, {"route": "未定義"}):
        with expected_error(ValueError, match="分類"):
            calculate(samples=[rows[0] | invalid])
    for invalid in ({"固定": -1}, {"固定": "NaN"}, {"固定": "Infinity"}):
        with expected_error(ValueError, match="費用の値"):
            calculate(invoice=invoice | {"yen": invoice["yen"] | invalid})
    with expected_error(ValueError, match="内訳"):
        calculate(invoice=invoice | {"yen": {"税": 50}})
    assert calculate(invoice=invoice | {"month": "2025-12"})["within_budget"] is None
    assert calculate(invoice=invoice | {"synthetic": False})["within_budget"] is None
    assert calculate(invoice=None)["cost"] == {}
    path.write_text(
        json.dumps(
            {
                "month": month,
                "today": "2026-02-01",
                "samples": rows,
                "expected": {"検索": 1},
                "invoice": invoice,
                "synthetic": True,
            }
        )
    )
    monkeypatch.setattr(sys, "argv", ["monthly", str(path)])
    runpy.run_module("packages.tools.ci.monthly", run_name="__main__")
    assert json.loads(capsys.readouterr().out) == result

    directory = tmp_path / "print"
    with expected_error(ValueError, match="不足"):
        printing.hashes(directory)
    native_print_fixture(directory)
    expected = {p.name: sha256(p.read_bytes()).hexdigest() for p in directory.iterdir()}
    assert (
        set(expected)
        == {
            f"{kind}-{width}.{extension}"
            for kind in ("export", "export-chart", "emphasis-print")
            for width in (1280, 320)
            for extension in ("pdf", "txt")
        }
        and printing.hashes(directory) == expected
    )
    link = tmp_path / "linked"
    link.symlink_to(directory, target_is_directory=True)
    with expected_error(ValueError, match="不足"):
        printing.hashes(link)
    file = directory / "export-320.pdf"
    raw = file.read_bytes()
    file.unlink()
    with expected_error(ValueError, match="不足"):
        printing.hashes(directory)
    file.mkdir()
    with expected_error(ValueError, match="通常ファイル"):
        printing.hashes(directory)
    file.rmdir()
    file.symlink_to(directory / "export-1280.pdf")
    with expected_error(ValueError, match="通常ファイル"):
        printing.hashes(directory)
    file.unlink()
    for corrupt in (b"not PDF", b"%PDF-1.4 missing end"):
        file.write_bytes(corrupt)
        with expected_error(ValueError, match="PDF形式"):
            printing.hashes(directory)
    file.write_bytes(raw)
    file = directory / "export-320.txt"
    raw = file.read_bytes()
    for text in (
        "秘密行",
        "秘密列",
        "見出し",
        "見出し\f最後まで印刷されます 結合の原文",
        "見出し\f見出し 結合の原文",
        "見出し\f見出し 最後まで印刷されます",
    ):
        file.write_text(text)
        with expected_error(ValueError, match="抽出証跡"):
            printing.hashes(directory)
    file.write_bytes(raw)
    chart = directory / "export-chart-1280.txt"
    chart_raw = chart.read_bytes()
    for text in ("売上 総計", "売上 3500", "総計 3500"):
        chart.write_text(text)
        with expected_error(ValueError, match="グラフと集計"):
            printing.hashes(directory)
    chart.write_bytes(chart_raw)
    assert printing.hashes(directory) == expected

    # 検証利用者の合成SDK境界。実Cognitoには接続しない。
    monkeypatch.setenv("POOL", "fixture-pool")
    client = Mock()
    factory = Mock(return_value=client)
    monkeypatch.setattr(boto3, "client", factory)
    event = {"run": "123-2-" + "a" * 32, "action": "create"}
    name = f"fumitsugi-e2e-{event['run']}@example.invalid"
    params = {"UserPoolId": "fixture-pool", "Username": name}
    client.admin_create_user.return_value = {"User": {"Username": "created-id"}}
    with expected_error(ValueError, match="実行ID"):
        index.handler(event | {"run": "real-user@example.invalid"}, None)
    factory.assert_not_called()
    result = index.handler(event, None)
    assert result["username"] == name and result["id"] == "created-id"
    assert result["password"].startswith("F1!") and result["password"].endswith("a")
    client.admin_create_user.assert_called_once_with(
        **params,
        MessageAction="SUPPRESS",
        TemporaryPassword=result["password"],
        UserAttributes=[{"Name": "email", "Value": name}, {"Name": "email_verified", "Value": "true"}],
    )
    client.admin_get_user.return_value = {"Username": "different-id"}
    with expected_error(ValueError, match="一致"):
        index.handler(event | {"action": "remove", "id": "created-id"}, None)
    client.admin_delete_user.assert_not_called()
    client.admin_get_user.return_value = {"Username": "created-id"}
    assert index.handler(event | {"action": "remove", "id": "created-id"}, None) == {"removed": True}
    client.admin_delete_user.assert_called_once_with(**params)
    with expected_error(ValueError, match="未定義"):
        index.handler(event | {"action": "admin-delete"}, None)
    assert client.admin_delete_user.call_count == 1


def test_assurance_image_recovery_independent_unit(tmp_path, monkeypatch, expected_error, capsys):
    """開発規則・配備画像・隔離復元の証跡を実ファイル、同版の指紋と独立した欠測・改変例で検査する。"""
    import io
    import json
    import runpy
    import sys
    from hashlib import sha256
    from pathlib import Path
    from urllib import request

    from packages.tools.ci import assurance, guide_images
    from packages.tools.testing import recovery, recovery_evidence
    from tests.distribution_fixtures import _png

    output = tmp_path / "assurance"
    output.mkdir()
    conditions = {
        f"QA-{i}": {
            "test": rule.test,
            "objective": "QA",
            "status": "合格",
            "cases": [
                {
                    "result": "合格",
                    "item": f"items/{i}.md",
                    "node": f"tests/architecture/test_quality_gates.py::{rule.test}[case]",
                }
            ],
        }
        for i, rule in enumerate(assurance.RULES)
    }
    for key in ("PUB-001", "KNOW-004"):
        conditions[key] = {"test": "test_a", "objective": key[:3], "status": "合格", "cases": []}
    req = {
        case["node"].partition("[")[0]: f"独立条件 {cid}"
        for cid, row in conditions.items()
        for case in row["cases"]
    }
    monkeypatch.setattr(assurance, "catalog", lambda: {"QA": {"conditions": dict.fromkeys(conditions)}})
    (output / "requirements.json").write_text(json.dumps(req))
    (output / "condition-results.json").write_text(json.dumps({"conditions": conditions}))
    assurance.write(output)
    report = (output / "assurance.md").read_text()
    assert report.count("DEV-") == len(assurance.RULES)
    assert "Leanの規程判定" in report and "有限モデルと実装再生" in report and "形式保証の対象外" in report
    assert "独立条件 QA-0" in report and "[case]" in report and "items/0.md" in report
    record = next(iter(conditions.values()))
    record["cases"][0]["result"] = "失敗"
    with expected_error(ValueError, match="未実行または未達"):
        list(assurance.rules(conditions))
    record["cases"][0]["result"] = "合格"
    record["status"] = "未実行"
    with expected_error(ValueError, match="未実行または未達"):
        list(assurance.rules(conditions))
    record["status"] = "合格"
    conditions["extra"] = record
    with expected_error(ValueError, match="参照不正"):
        list(assurance.rules(conditions))
    conditions.pop("extra")
    original_rules = assurance.RULES
    monkeypatch.setattr(assurance, "RULES", (original_rules[0], original_rules[0]))
    with expected_error(ValueError, match="参照不正"):
        list(assurance.rules(conditions))
    monkeypatch.setattr(assurance, "RULES", (original_rules[0]._replace(why=" "),))
    with expected_error(ValueError, match="参照不正"):
        list(assurance.rules(conditions))
    monkeypatch.setattr(assurance, "RULES", original_rules)
    (output / "condition-results.json").write_text(json.dumps({"conditions": {}}))
    with expected_error(ValueError, match="掲載漏れ"):
        assurance.write(output)
    assurance.suppressions("x=1 # noqa: F401 # 外部公開用の再公開")
    assurance.suppressions("x=1 # type: ignore[argument] # 合成境界のため")
    with expected_error(ValueError, match="規則と理由"):
        assurance.suppressions("x=1 # type: ignore")

    directory = tmp_path / "guide-images"
    names = {"one-light-original.png", "one-light-marked.png"}
    monkeypatch.setattr(guide_images, "FILES", names)
    with expected_error(ValueError, match="不足"):
        guide_images.manifest(directory)
    directory.mkdir()
    original = directory / "one-light-original.png"
    marked = directory / "one-light-marked.png"
    original.write_bytes(_png(9, 8, 0))
    with expected_error(ValueError, match="不足"):
        guide_images.manifest(directory)
    marked.write_bytes(original.read_bytes())
    with expected_error(ValueError, match="重複"):
        guide_images.manifest(directory)
    marked.write_bytes(_png(10, 8, 1))
    with expected_error(ValueError, match="寸法"):
        guide_images.manifest(directory)
    for broken in (b"bad", b"x" * 50, original.read_bytes()[:-4], _png(0, 8, 1)):
        marked.write_bytes(broken)
        with expected_error(ValueError, match="PNG形式"):
            guide_images.manifest(directory)
    marked.unlink()
    marked.symlink_to(original)
    with expected_error(ValueError, match="画像がありません"):
        guide_images.manifest(directory)
    marked.unlink()
    marked.write_bytes(_png(9, 8, 1))
    expected = {p.name: sha256(p.read_bytes()).hexdigest() for p in (original, marked)}
    assert guide_images.manifest(directory) == expected
    link = tmp_path / "linked"
    link.symlink_to(directory, target_is_directory=True)
    with expected_error(ValueError, match="不足"):
        guide_images.manifest(link)

    class ImageResponse(io.BytesIO):
        @property
        def headers(self):
            class Headers:
                def get_content_type(self):
                    return media

            return Headers()

    sha = "f" * 40
    media = "image/png"
    corrupt = False
    observed = []

    def fetch(url, timeout):
        assert (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        )
        filename = url.split("/")[-1].split("?")[0]
        observed.append(filename)
        return ImageResponse(b"other" if corrupt else (directory / filename).read_bytes())

    monkeypatch.setattr(request, "urlopen", fetch)
    monkeypatch.setattr(guide_images, "urlopen", fetch)
    assert guide_images.verify_public(directory, "https://example.invalid/", sha) == {
        "sha": sha,
        "images": expected,
    }
    assert set(observed) == names
    media = "text/plain"
    with expected_error(ValueError, match="一致しません"):
        guide_images.verify_public(directory, "https://example.invalid", sha)
    media = "image/png"
    corrupt = True
    with expected_error(ValueError, match="一致しません"):
        guide_images.verify_public(directory, "https://example.invalid", sha)
    corrupt = False
    # CLI checks the complete canonical filename inventory, using synthetic PNGs only.
    from tests.distribution_fixtures import guide_image_evidence

    actual = tmp_path / "full-guide"
    monkeypatch.undo()
    guide_image_evidence(actual)
    # Reapply only the transport boundary; no external requests.
    directory = actual
    destination = tmp_path / "install"
    expected = guide_images.manifest(actual)
    monkeypatch.setattr(request, "urlopen", fetch)
    monkeypatch.setattr(sys, "argv", ["guide_images", str(actual), "--install", str(destination)])
    runpy.run_module("packages.tools.ci.guide_images", run_name="__main__")
    assert {p.name: sha256(p.read_bytes()).hexdigest() for p in destination.iterdir()} == expected
    monkeypatch.setattr(
        sys, "argv", ["guide_images", str(actual), "--portal", "https://example.invalid", "--sha", sha]
    )
    runpy.run_module("packages.tools.ci.guide_images", run_name="__main__")
    assert json.loads(capsys.readouterr().out) == {"sha": sha, "images": expected}

    node, key = recovery_evidence.NODE, recovery_evidence.KEY
    source = recovery.source_identity()
    stamp = 1760000000000000000
    receipt = dict(
        source=source,
        mode="合成・ローカル",
        production=False,
        account=recovery.LOCAL_ACCOUNT,
        target=recovery.LOCAL_TARGET,
        restore_point=recovery.LOCAL_POINT,
        budget_yen=0,
        observations=recovery.OBSERVATIONS.copy(),
        checkpoint_manifest={"db": "a" * 64, "ObjectsFixture/" + "c" * 32: "b" * 64},
        checkpoint_fingerprint=recovery.fingerprint({"db": "a" * 64, "ObjectsFixture/" + "c" * 32: "b" * 64}),
        template_fingerprint="b" * 64,
        configuration_fingerprint="c" * 64,
        begin=stamp,
        point=stamp + 1,
        latest_acknowledged=stamp + 2,
        start=stamp + 3,
        resumed=stamp + 4,
        deleted=stamp + 5,
        monotonic_ticks={"begin": 1, "point": 2, "latest": 3, "start": 4, "resumed": 5, "deleted": 6},
        rpo_ns=1,
        rto_ns=1,
        cleanup_ns=1,
        real_rpo_ns=None,
        real_rto_ns=None,
        unavailable=recovery.UNAVAILABLE.copy(),
        measurements=recovery.MEASUREMENTS.copy(),
        rpo_scope=recovery.RPO_SCOPE,
        rto_scope=recovery.RTO_SCOPE,
        revocation_guard_scope=recovery.REVOCATION_SCOPE,
    )
    lines = recovery_evidence.assertion_line()
    values = {key: [json.dumps(receipt)], "assertion_line": [str(lines)]}
    rendered = "\n".join(recovery_evidence.render(values, node))
    assert source["sha"] in rendered and "合成RPO" in rendered and "本番のRPO・RTOは未確定" in rendered
    assert recovery_evidence.render({}, "other") == []
    with expected_error(ValueError, match="別の受入"):
        recovery_evidence.render(values, "other")
    for invalid in ({}, values | {key: values[key] * 2}):
        with expected_error(ValueError, match="欠落または重複"):
            recovery_evidence.render(invalid, node)
    with expected_error(ValueError, match="未実行"):
        recovery_evidence.render(values | {"assertion_line": []}, node)
    with expected_error(ValueError, match="単調時計"):
        recovery_evidence.render(values | {key: [json.dumps(receipt | {"rto_ns": 2})]}, node)
    path, function = node.split("::")
    fake = tmp_path / "assertion-removed"
    (fake / Path(path).parent).mkdir(parents=True)
    (fake / path).write_text(f"def {function}():\n    pass\n")
    monkeypatch.chdir(fake)
    with expected_error(ValueError, match="検査式がありません"):
        recovery_evidence.assertion_line()


def test_formal_adapter_independent_units(tmp_path, monkeypatch, expected_error, capsys):
    """規程の判定照合・競合結果・公開再生・認可モデルの入出力境界で、欠落・誤判定・変異の見逃しを拒否する。"""
    import itertools
    import json
    import runpy
    import subprocess
    import sys
    from pathlib import Path

    from packages.tools.testing import (
        authorization_cases,
        compare_lean,
        decision_orders,
        interruptions,
        publication_replay,
    )

    # 外部証明器の実行とは別に、121入力を独立列挙した合成応答で受領側を検証する。
    samples = ["".join(x) for n in range(5) for x in itertools.product("10?", repeat=n)]
    results = [
        "Verdict.fail" if "0" in x else "Verdict.unknown" if not x or "?" in x else "Verdict.pass" for x in samples
    ]

    def lean(args, *, text):
        assert text and args == ["lean", "--run", "tests/formal/Decision.lean", *samples]
        return "\n".join(results) + "\n"

    monkeypatch.setattr(subprocess, "check_output", lean)
    compare_lean.main()
    assert "121件" in capsys.readouterr().out
    runpy.run_module("packages.tools.testing.compare_lean", run_name="__main__")
    assert "121件" in capsys.readouterr().out
    original = results[0]
    results[0] = "Verdict.pass"
    with expected_error(AssertionError):
        compare_lean.main()
    results[0] = original
    results.pop()
    with expected_error(ValueError):
        compare_lean.main()

    # 競合２結果の実ファイルを独立した合成応答と照合。
    response = '["approved", "returned"]\n[1,1]\n'

    def quint_decision(args, **kwargs):
        assert args == ["quint", "repl", "-q", "-r", "tests/formal/decision_race.qnt::decision_race"]
        assert (
            kwargs["input"]
            == "List(outcomes(true)._1, outcomes(false)._1)\nList(outcomes(true)._2, outcomes(false)._2)\n"
        )
        assert kwargs["text"] and kwargs["capture_output"] and kwargs["check"]
        return subprocess.CompletedProcess(args, 0, stdout=response)

    monkeypatch.setattr(subprocess, "run", quint_decision)
    decision_orders.check("quint")
    monkeypatch.setattr(sys, "argv", ["decision_orders", "quint"])
    runpy.run_module("packages.tools.testing.decision_orders", run_name="__main__")
    response = '["approved", "returned"]\n[1,0]\n'
    with expected_error(ValueError, match="監査件数"):
        decision_orders.check("quint")

    # 役割ごとの独立許可表。外部モデル側の実演は別工程。
    actors = ("owner", "approver", "reader", "outside")
    stages = ("draft", "pending", "granted", "revoked", "removed")
    actions = ("read", "attachment", "sections", "search", "citation", "workspace", "publish_vote", "access_vote")
    vectors = []
    for actor, stage in itertools.product(actors, stages):
        allowed = {
            "owner": "workspace access_vote" if stage == "pending" else "workspace",
            "approver": "workspace publish_vote"
            if stage == "draft"
            else "workspace access_vote"
            if stage == "pending"
            else "workspace",
            "reader": "",
            "outside": "",
        }[actor].split()
        if (actor in ("owner", "approver") and stage != "draft") or (actor, stage) == ("reader", "granted"):
            allowed.extend(actions[:5])
        expected = [a in allowed for a in actions]
        assert [authorization_cases.permitted(actor, stage, a) for a in actions] == expected
        vectors.append(expected)
    assert not authorization_cases.permitted("outside", "unknown", "read")
    assert not authorization_cases.permitted("unknown", "granted", "read")
    assert not authorization_cases.permitted("owner", "granted", "unknown")

    def quint_authorization(args, **kwargs):
        assert args == [
            "quint",
            "repl",
            "-q",
            "-r",
            "tests/formal/document_authorization.qnt::document_authorization",
        ]
        assert kwargs["text"] and kwargs["capture_output"] and kwargs["check"]
        expressions = kwargs["input"].splitlines()
        assert len(expressions) == 20
        assert expressions[0] == "List(" + ",".join(f'permits("owner","draft","{a}")' for a in actions) + ")"
        assert expressions[-1] == "List(" + ",".join(f'permits("outside","removed","{a}")' for a in actions) + ")"
        return subprocess.CompletedProcess(args, 0, stdout="\n".join(json.dumps(x) for x in vectors))

    monkeypatch.setattr(subprocess, "run", quint_authorization)
    assert authorization_cases.generate("quint") == authorization_cases.CASES
    monkeypatch.setattr(sys, "argv", ["authorization_cases", "quint"])
    runpy.run_module("packages.tools.testing.authorization_cases", run_name="__main__")
    assert "160判定" in capsys.readouterr().out
    vectors[-1][0] = True
    with expected_error(SystemExit, match="一致しません"):
        runpy.run_module("packages.tools.testing.authorization_cases", run_name="__main__")
    vectors[-1][0] = False
    vectors.pop()
    with expected_error(ValueError):
        authorization_cases.generate("quint")

    trace = interruptions.trace()
    assert trace.count(".then(") == 11 and trace.count(".expect(") == 11
    assert (
        ".then(approve).expect(state.published == 1 and state.draft == 0 and state.queued == 1 and state.indexed == 0)"
        in trace
    )
    assert trace.endswith(
        ".then(interrupt).expect(state.published == 1 and state.draft == 0 and state.queued == 0 and state.indexed == 1)"
    )
    model = publication_replay.MODEL.read_text()
    expected = publication_replay.replay_model(model, publication_replay.CASES)
    for name, steps in publication_replay.CASES.items():
        publication_replay.verify_steps(name, steps)
        assert f"run {name}ReplayTest = init" in expected
        with expected_error(ValueError, match="重複または欠落"):
            publication_replay.verify_steps(name, steps[:-1])
    assert trace in expected
    with expected_error(ValueError, match="終端"):
        publication_replay.replay_model(model + "invalid", publication_replay.CASES)
    recorded = []
    simulation = (1, "twoStagesReplayTest failed")

    def quint_replay(args, **kwargs):
        assert args[:-1] == ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"]
        assert kwargs["timeout"] == 180
        observed = Path(args[-1]).read_text()
        recorded.append(observed)
        if kwargs.get("check"):
            assert observed == expected
            return subprocess.CompletedProcess(args, 0, stdout="passed")
        assert kwargs["capture_output"] and kwargs["text"]
        assert observed == expected.replace("state.votes + 1 == state.required", "true")
        return subprocess.CompletedProcess(args, simulation[0], stdout=simulation[1], stderr="")

    monkeypatch.setattr(subprocess, "run", quint_replay)
    publication_replay.main()
    assert len(recorded) == 2 and recorded[0] != recorded[1]
    runpy.run_module("packages.tools.testing.publication_replay", run_name="__main__")
    assert len(recorded) == 4
    for simulation in ((0, "passed"), (1, "other failed"), (1, "twoStagesReplayTest passed")):
        with expected_error(ValueError, match="変異をモデルの再生"):
            publication_replay.main()
    source = tmp_path / "bad.qnt"
    source.write_text(model.replace("state.votes + 1 == state.required", "true"))
    monkeypatch.setattr(publication_replay, "MODEL", source)
    expected = publication_replay.replay_model(source.read_text(), publication_replay.CASES)
    with expected_error(ValueError, match="ガードが一意"):
        publication_replay.main()


def test_alias_auth_lifecycle_unit(tmp_path, monkeypatch, expected_error):
    """配備前後の公開版・切戻し床と検証利用者の一時作成・削除を隔離したSDKとHTTP境界で検査する。"""
    import io
    import json
    import runpy
    import subprocess
    import sys
    from pathlib import Path
    from unittest.mock import Mock
    from urllib import request

    import boto3
    from botocore.exceptions import ClientError

    from packages.infra.approval_graph_floor import reader_contract
    from packages.tools.ci import alias_history, auth_smoke

    source = "a" * 40
    old_source = "b" * 40
    contract = reader_contract(Path("."))
    for key, value in {
        "GITHUB_RUN_ID": "12",
        "GITHUB_RUN_ATTEMPT": "3",
        "GITHUB_SHA": source,
        "GITHUB_STEP_SUMMARY": str(tmp_path / "summary"),
    }.items():
        monkeypatch.setenv(key, value)
    cfn, functions = Mock(), Mock()
    function_names = dict(alias_history.PREFIXES)
    entries = [
        {
            "ResourceType": "AWS::Lambda::Function",
            "LogicalResourceId": prefix + "Fixture",
            "PhysicalResourceId": name,
        }
        for name, prefix in function_names.items()
    ]
    cfn.get_paginator.return_value.paginate.return_value = [
        {"StackResourceSummaries": entries + [{"ResourceType": "AWS::S3::Bucket"}]}
    ]
    functions.get_alias.return_value = {"FunctionVersion": "9"}
    variables = {
        "FUMITSUGI_SOURCE_SHA": source,
        "SECRET": "fixture-not-public",
        "FUMITSUGI_APPROVAL_GRAPH_ENABLED": "0",
        "FUMITSUGI_APPROVAL_GRAPH_FORMAT": "1",
        "FUMITSUGI_NATIVE_SPREADSHEETS": "0",
        "FUMITSUGI_NATIVE_SPREADSHEET_FORMAT": "2",
        "FUMITSUGI_SHARED_READER_SHA256": contract,
        "FUMITSUGI_APPROVAL_GRAPH_ACTIVATION_RUN": "0",
        "FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN": "0",
    }
    config = {"Version": "9", "CodeSha256": "fixture-hash", "Environment": {"Variables": variables}}
    functions.get_function_configuration.return_value = config
    outputs = [{"OutputKey": "PortalUrl", "OutputValue": "https://fixture.cloudfront.net"}]
    stack = {"Outputs": outputs}
    cfn.describe_stacks.return_value = {"Stacks": [stack]}

    def lookup(name):
        return {"cloudformation": cfn, "lambda": functions}[name]

    monkeypatch.setattr(boto3, "client", lookup)

    def fetch(url, timeout):
        assert url == "https://fixture.cloudfront.net/release.json?run=12" and timeout == 20
        return io.BytesIO(json.dumps({"sha": source}).encode())

    monkeypatch.setattr(request, "urlopen", fetch)
    monkeypatch.setattr(alias_history, "urlopen", fetch)
    current = alias_history.snapshot()
    assert (
        current["release_sha"] == source
        and current["approval_graph_floor"] is current["native_spreadsheet_floor"] is None
    )
    assert set(current["functions"]) == {"Api", "Worker", "Encoder"}
    assert current["functions"]["Api"]["reader_contract"] == contract and "fixture-not-public" not in json.dumps(
        current
    )
    cfn.describe_stacks.side_effect = ClientError(
        {"Error": {"Code": "ValidationError", "Message": "Stack does not exist"}}, "DescribeStacks"
    )
    assert alias_history.snapshot(first=True) == {"release_sha": None, "functions": {}}
    with expected_error(ClientError):
        alias_history.snapshot()
    cfn.describe_stacks.side_effect = ClientError(
        {"Error": {"Code": "AccessDenied", "Message": "not permitted"}}, "DescribeStacks"
    )
    with expected_error(ClientError):
        alias_history.snapshot(first=True)
    cfn.describe_stacks.side_effect = ClientError(
        {"Error": {"Code": "ValidationError", "Message": "wrong input"}}, "DescribeStacks"
    )
    with expected_error(ClientError):
        alias_history.snapshot(first=True)
    cfn.describe_stacks.side_effect = None
    for bad in ("http://fixture.cloudfront.net", "https://fixture.example.invalid", "https:///"):
        outputs[0]["OutputValue"] = bad
        with expected_error(ValueError, match="公開入口"):
            alias_history.snapshot()
    outputs[0]["OutputValue"] = "https://fixture.cloudfront.net"
    outputs.extend(
        [
            {"OutputKey": "ApprovalGraphFloor", "OutputValue": "{}"},
            {"OutputKey": "ApprovalGraphFloor", "OutputValue": "{}"},
        ]
    )
    with expected_error(ValueError, match="互換性床"):
        alias_history.snapshot()
    outputs.pop()
    assert alias_history.snapshot()["approval_graph_floor"] == {}
    outputs.pop()
    functions.get_alias.return_value = {"FunctionVersion": "latest"}
    with expected_error(ValueError, match="一意"):
        alias_history.collect(cfn, functions, source)
    functions.get_alias.return_value = {"FunctionVersion": "9"}
    config["Version"] = "8"
    with expected_error(ValueError, match="公開版"):
        alias_history.collect(cfn, functions, source)
    config["Version"] = "9"
    for name, bad, match in [
        ("FUMITSUGI_APPROVAL_GRAPH_FORMAT", "7", "読取り形式"),
        ("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "unexpected", "有効化状態"),
        ("FUMITSUGI_SHARED_READER_SHA256", "invalid", "読取り契約"),
        ("FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN", "-1", "有効化証跡"),
    ]:
        original = variables[name]
        variables[name] = bad
        with expected_error(ValueError, match=match):
            alias_history.collect(cfn, functions, source)
        variables[name] = original
    graph = variables.pop("FUMITSUGI_APPROVAL_GRAPH_FORMAT")
    assert "approval_graph_format" not in alias_history.collect(cfn, functions, source)["functions"]["Api"]
    variables["FUMITSUGI_APPROVAL_GRAPH_FORMAT"] = graph
    old = current | {"release_sha": old_source}
    for name in ("Worker", "Encoder"):
        invalid = current | {
            "functions": current["functions"] | {name: current["functions"][name] | {"source_sha": old_source}}
        }
        with expected_error(ValueError, match="配備元"):
            alias_history.verified(old, invalid, source, {}, "12")
    with expected_error(ValueError, match="本番で検証"):
        alias_history.verified(old, current | {"functions": {}}, source, {}, "12")
    assert alias_history.verified(old, current, source, {"Api": 9}, "12")["verified"] == current

    # Run actual before/after commands with only local JSON configuration and simulated external responses.
    default = json.dumps({"enabled": False, "floor": None, "activation_run": None})
    templates = {
        "deploy/rollback.json": "{}",
        "deploy/approval-graph.json": default,
        "deploy/native-spreadsheet.json": default,
    }
    monkeypatch.chdir(tmp_path)
    Path("deploy").mkdir()
    for p, data in templates.items():
        Path(p).write_text(data)
    storage = tmp_path / "history"
    monkeypatch.setattr(sys, "argv", ["alias_history", "before", str(storage)])
    runpy.run_module("packages.tools.ci.alias_history", run_name="__main__")
    assert json.loads((storage / "previous.json").read_text()) == current
    monkeypatch.setattr(sys, "argv", ["alias_history", "after", str(storage)])
    runpy.run_module("packages.tools.ci.alias_history", run_name="__main__")
    saved = json.loads((storage / "verified.json").read_text())
    assert saved["verified"] == saved["rollback"] == current and saved["production_run"] == "12"
    assert all(name in (tmp_path / "summary").read_text() for name in function_names)
    (storage / "previous.json").write_text(json.dumps({"release_sha": None, "functions": {}}))
    runpy.run_module("packages.tools.ci.alias_history", run_name="__main__")
    assert "初回" in (tmp_path / "summary").read_text()

    with monkeypatch.context() as deployed:
        from packages.infra.approval_graph_floor import deployment_identity

        repository = "fixture/fumitsugi"
        for k, v in {
            "GITHUB_ACTIONS": "true",
            "GITHUB_REPOSITORY": repository,
            "GITHUB_REF": "refs/heads/main",
            "GITHUB_WORKFLOW_REF": repository + "/.github/workflows/deploy.yml@refs/heads/main",
            "GITHUB_EVENT_NAME": "push",
            "VERIFIED_COMMIT": source,
        }.items():
            deployed.setenv(k, v)
        first = deployment_identity()
        checks = ["入口", "公開承認", "閲覧承認", "実ナビ", "失効", "別タブ"]
        receipt = {
            "sha": source,
            "deployment": first,
            "checks": checks,
            "data_removed": True,
            "users_removed": 3,
            "native_revisions": None,
        }
        lifecycle = storage / "lifecycle.json"
        lifecycle.write_text(json.dumps(receipt))
        cmd = ["alias_history", "after", str(storage)]
        deployed.setattr(sys, "argv", [*cmd, "--lifecycle", str(lifecycle)])
        runpy.run_module("packages.tools.ci.alias_history", run_name="__main__")
        assert json.loads((storage / "verified.json").read_text())["lifecycle"] == receipt
        floor = {"version": 7, "production_run": 10, "source_sha": "d" * 40, "reader_contract": contract}
        settings = {
            "approval_graph": {"enabled": False, "floor": floor, "activation_run": None},
            "native_spreadsheet": {"enabled": True, "floor": floor, "activation_run": 11},
        }
        for key, data in settings.items():
            Path("deploy/" + key.replace("_", "-") + ".json").write_text(json.dumps(data))
            outputs.append({"OutputKey": key.title().replace("_", "") + "Floor", "OutputValue": json.dumps(floor)})
        variables.update(
            FUMITSUGI_NATIVE_SPREADSHEETS="1",
            FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN="11",
            FUMITSUGI_NATIVE_RELEASE_RUN="12",
            FUMITSUGI_NATIVE_RELEASE_ATTEMPT="3",
        )
        deployed.setattr(sys, "argv", cmd)
        with expected_error(ValueError, match="本番検証"):
            runpy.run_module("packages.tools.ci.alias_history", run_name="__main__")
        deployed.setattr(sys, "argv", [*cmd, "--lifecycle", str(lifecycle)])
        previous_api = current["functions"]["Api"] | {"version": "8", "source_sha": old_source}
        gate = {
            "deployment": first,
            "features": settings,
            "previous_floor": floor,
            "floor": floor,
            "previous_api": previous_api,
            "previous_release": old_source,
            "proof": {
                "repository": repository,
                "source_sha": old_source,
                "run": 11,
                "attempt": 1,
                "artifact_id": 42,
                "archive_sha256": "a" * 64,
            },
        }
        gatefile = storage / "graph-gate.json"
        gatefile.write_text(json.dumps(gate | {"features": {}}))
        with expected_error(ValueError, match="有効化設定"):
            runpy.run_module("packages.tools.ci.alias_history", run_name="__main__")
        gatefile.write_text(json.dumps(gate))
        with expected_error(ValueError, match="検査集合"):
            runpy.run_module("packages.tools.ci.alias_history", run_name="__main__")
        receipt.update(checks=[*checks, "表計算の公開値・集計・棒グラフ・版指定の失効"], native_revisions="1" * 64)
        lifecycle.write_text(json.dumps(receipt))
        runpy.run_module("packages.tools.ci.alias_history", run_name="__main__")
        proof = json.loads((storage / "verified.json").read_text())
        assert proof["native_grant"] == gate and proof["lifecycle"] == receipt
        assert proof["verified"]["functions"]["Api"]["native_release_run"] == 12

    # Auth smoke keeps credentials inside the request process; SDK failure and browser failure are not ignored.
    identity = {"username": "fixture@example.invalid", "password": "not-real", "id": "fixture-id"}
    payloads = []
    fail_create = False

    def invoke(**kwargs):
        assert kwargs["FunctionName"] == "identity-function"
        payload = json.loads(kwargs["Payload"])
        payloads.append(payload)
        if payload["action"] == "create":
            if fail_create:
                return {"FunctionError": "Unhandled"}
            return {"Payload": io.StringIO(json.dumps(identity))}
        assert payload["id"] == identity["id"]
        return {"Payload": io.StringIO('{"removed":true}')}

    functions.invoke.side_effect = invoke
    program = {"TestIdentityFunction": "identity-function", "PortalUrl": "https://fixture.cloudfront.net"}
    failure = False

    def node(args, **kwargs):
        assert args == ["node", "tests/e2e/authenticated.cjs", program["PortalUrl"]]
        assert (
            json.loads(kwargs["input"]) == identity
            and kwargs["text"]
            and kwargs["check"]
            and kwargs["timeout"] == 240
        )
        if failure:
            raise subprocess.CalledProcessError(1, args)
        return subprocess.CompletedProcess(args, 0)

    monkeypatch.setattr(subprocess, "run", node)
    auth_smoke.check(program, functions)
    assert [p["action"] for p in payloads] == ["create", "remove"] and payloads[0]["run"] == payloads[1]["run"]
    assert payloads[0]["run"].startswith("12-3-") and len(payloads[0]["run"]) == 37
    failure = True
    with expected_error(subprocess.CalledProcessError):
        auth_smoke.check(program, functions)
    assert [p["action"] for p in payloads[-2:]] == ["create", "remove"]
    failure = False
    fail_create = True
    with expected_error(RuntimeError, match="失敗"):
        auth_smoke.check(program, functions)
    assert payloads[-1]["action"] == "create"
    fail_create = False
    Path("outputs.json").write_text(json.dumps({"Fumitsugi": program}))
    monkeypatch.setattr(sys, "argv", ["auth_smoke", "outputs.json"])
    runpy.run_module("packages.tools.ci.auth_smoke", run_name="__main__")
    assert [p["action"] for p in payloads[-2:]] == ["create", "remove"] and payloads[-2]["run"] == payloads[-1][
        "run"
    ]


def test_guide_and_download_source_unit(tmp_path, expected_error):
    """ブラウザー取得の限定再試行と案内観測範囲の実計測で、別資材・不正通信・未観測を成功から除く。"""
    import json
    import subprocess
    from unittest.mock import Mock

    from packages.tools.ci import browser_download, guide_range_probe, guide_stage_ranges

    actual_browser = browser_download.browser

    def browser(*args, **kwargs):
        states = iter(
            [
                {"platform": "fixture", "required": 1, "missing": ["fixture"]},
                {"platform": "fixture", "required": 1, "missing": []},
            ]
        )
        return actual_browser(
            *args, **kwargs, dependency_check=lambda _: next(states), launch_check=lambda _: {"version": "fixture"}
        )

    label = "Chromium 141.0.7390.37 (playwright build v1194)"
    url = "https://cdn.playwright.dev/builds/chromium/1194/chromium-linux.zip"
    shell = "Chromium Headless Shell 141.0.7390.37 (playwright build v1194)"
    ffmpeg = "FFMPEG playwright build v1011"
    assert browser_download.requested_archive(label, url)
    assert browser_download.requested_archive(
        shell, url.replace("chromium-linux", "chromium-headless-shell-linux")
    )
    assert browser_download.requested_archive(
        ffmpeg, "https://cdn.playwright.dev/builds/ffmpeg/1011/ffmpeg-linux.zip"
    )
    for name, address in [
        (label, url.replace("1194", "1195")),
        (label, url.replace("cdn.playwright.dev", "example.invalid")),
        (shell, url),
        (ffmpeg, url),
        ("bad", url),
        (label, url + "?secret=x"),
    ]:
        assert not browser_download.requested_archive(name, address)
    for error in (
        "Error: read ECONNRESET",
        "Error: getaddrinfo EAI_AGAIN cdn.playwright.dev",
        "Error: connect ETIMEDOUT 192.0.2.1:443",
        "Error: connect ETIMEDOUT [2001:db8::1]:443",
        f"Error: Request to {url} timed out after 1000ms",
        f"Error: Download failed: server returned code 504 body 'Gateway Timeout'. URL: {url}",
    ):
        assert browser_download.network_error(error, url)
    for error in (
        "Error: getaddrinfo EAI_AGAIN evil.invalid",
        "Error: connect ETIMEDOUT 999.999.1.1:443",
        "Error: connect ETIMEDOUT 192.0.2.1:444",
        f"Error: Request to {url}/other timed out after 1000ms",
        f"Error: Download failed: server returned code 503 body 'unexpected'. URL: {url}",
        "Error: invalid checksum",
    ):
        assert not browser_download.network_error(error, url)
    start = f"Downloading {label} from {url}"
    progress = "| ■ | 50% of 1 MiB"
    finished = f"{label} downloaded to /tmp/fixture"
    final = f"Failed to install browsers\nError: Failed to download {label}, caused by\nError: Download failure, code=1"
    error = "Error: read ECONNRESET"
    failure = "\n".join((start, progress, error, "    at node:fixture:1:2", final))
    assert browser_download.retryable_download(failure)
    assert browser_download.retryable_download(
        "\n".join((start, finished, f"Downloading {label} from {url}", error, final))
    )
    for malformed in (
        "\n".join((start, start, error, final)),
        "\n".join((start, finished.replace(label, shell), error, final)),
        "\n".join((start, progress, error, final, "unexpected")),
        "\n".join((start, error, final[:-1])),
        "\n".join((start, finished)),
        "Failed to install browsers",
        "\n".join((start, error, progress, final)),
    ):
        assert not browser_download.retryable_download(malformed)
    command = [str(tmp_path / "node_modules/.bin/playwright"), "install", "chromium", "--with-deps"]
    run = Mock()
    for invalid in (
        command[:3],
        command[:1] + ["install", "firefox", "--with-deps"],
        ["relative", *command[1:]],
        [str(tmp_path / "playwright"), *command[1:]],
    ):
        with expected_error(ValueError, match="コマンド"):
            browser(invalid, run)
    run.assert_not_called()
    run.side_effect = OSError("fixture-only")
    proof = tmp_path / "failure.json"
    with expected_error(OSError):
        browser(command, run, report=proof)
    recorded = json.loads(proof.read_text())
    assert recorded["error"] == "OSError" and recorded["status"] == "取得失敗" and recorded["stage"] == "OS依存"
    assert recorded["attempts"][0]["result"] == "実行失敗" and recorded["attempts"][0]["exit"] is None
    run.side_effect = [subprocess.CompletedProcess([], 0, "ok\n"), subprocess.CompletedProcess([], 0, "ok\n")]
    browser(command, run)

    with expected_error(ValueError, match="空の観測点"):
        guide_range_probe.spans("example", "")
    for invalid in (
        {"isBlockCoverage": "true", "ranges": [{"startOffset": 0, "endOffset": 2, "count": 1}]},
        {"isBlockCoverage": True, "ranges": []},
    ):
        with expected_error(ValueError, match="範囲記録"):
            guide_range_probe.ranges({"functions": [invalid]})
    directory = tmp_path / "ranges"
    directory.mkdir()
    root = tmp_path / "sources"
    root.mkdir()
    valid = root / "run.cjs"
    valid.write_text("sample")
    outside = tmp_path / "other.cjs"
    outside.write_text("sample")
    script = {"functions": [{"isBlockCoverage": True, "ranges": [{"startOffset": 0, "endOffset": 6, "count": 1}]}]}
    rows = [
        script | {"url": valid.as_uri()},
        script | {"url": outside.as_uri()},
        script | {"url": valid.as_uri() + "?other=1"},
        script | {"url": "node:fixture"},
    ]
    (directory / "coverage-fixture.json").write_text(json.dumps({"result": rows}))
    assert guide_range_probe.covered_sources(directory, root, [valid.name]) == {valid.name: [[(0, 6, 1, True)]]}
    measured = {
        "rows": [{"status": guide_stage_ranges.ALL}, {"status": guide_stage_ranges.UNKNOWN}],
        "stages": {"portal": {guide_stage_ranges.ALL: 1}, "intake": {guide_stage_ranges.UNKNOWN: 1}},
        "conditions": {"UI-1": guide_stage_ranges.ALL, "UI-2": guide_stage_ranges.UNKNOWN},
    }
    report = "\n".join(guide_stage_ranges.markdown(measured))
    assert "登録観測点 2件／通常案内 2条件" in report and "| portal | 1 | 0 | 0 | 0 |" in report
    assert "未計測 1件" in report and "実行範囲だけの集計" in report


def test_cedar_receipt_independent_units(tmp_path, monkeypatch, expected_error):
    """Cedarとの比較用の全役割・段階・公開履歴のJUnit受領で属性欠落・拒否時更新・別版・二重計測を拒否する。"""
    import json
    import runpy
    from pathlib import Path
    from xml.etree.ElementTree import Element, ElementTree, SubElement

    from packages.backend.src.api import app
    from packages.tools.testing import archive_policy96 as archive
    from packages.tools.testing import authorization_cases, cedar_observations
    from packages.tools.testing import graph_policy96 as graph
    from packages.tools.testing import lifecycle_policy96 as lifecycle
    from packages.tools.testing import native_policy96 as native_policy
    from packages.tools.testing import operations_policy96 as operations
    from packages.tools.testing import remaining_policy96 as remaining

    facts = {
        "tokenAdmin": False,
        "tokenAuditor": False,
        "currentAdmin": False,
        "disabled": False,
        "scopeGroups": ["team"],
        "groups": {"team": {"leaders": [], "members": [], "viewers": []}},
        "owner": "owner",
        "epoch": 1,
        "grant": None,
        "accessRoute": ["project_leader"],
    }
    extra = {
        "verifiedSupervisors": [],
        "activityActor": "actor",
        "recipient": "reader",
        "draftAuthor": "owner",
        "approvedRule": True,
        "routeUsable": True,
        "catalogActive": True,
        "metadataGroup": "no-metadata-group",
        "snapshotIssuer": "upper-auditor",
        "snapshotCurrent": True,
        "snapshotHash": "a" * 64,
        "snapshotAsOf": "2026-12-24T00:00:00+00:00",
    }

    def rows_for(module):
        if module is operations:
            from tests.operations_policy96 import synthetic_receipt

            return [synthetic_receipt(actor, op) for actor, op in module.expected_cases()]
        result = []
        for (actor, op), allowed in module.expected_cases().items():
            screen, route, condition = module.OPERATIONS[op][:3]
            row = dict(
                actor=actor,
                operation=op,
                expected=allowed,
                allowed=allowed,
                status=module.expected_status(actor, op),
                screen=screen,
                route=route,
                condition=condition,
            )
            row.update(changed=[], facts=deepcopy(facts))
            if module is remaining:
                row["facts"]["extra"] = deepcopy(extra)
                row["changed"] = [["profile", "fixture"]] if allowed and op not in remaining.READS else []
                row["objects"] = ["fixture"] if allowed and op == "revision" else []
                row["external_calls"] = int(allowed and op == "invite")
            result.append(row)
        return result

    op_rows = rows_for(operations)
    life_rows = rows_for(lifecycle)
    remaining_rows = rows_for(remaining)
    archive_rows = []
    for (actor, scenario), allowed in archive.expected_cases().items():
        actual = deepcopy(facts)
        actual["disabled"] = actor == "disabled"
        actual["scopeGroups"] = ["team", "parent", "root"]
        actual["groups"] = {
            group: {"leaders": [], "members": [], "viewers": []} for group in actual["scopeGroups"]
        }
        actual["archive"] = {
            "valid": scenario != "malformed",
            "published": scenario not in {"unpublished", "malformed"},
            "owned": scenario not in {"foreign", "missing", "malformed"},
            "current": scenario == "current",
        }
        archive_rows.append(
            dict(
                actor=actor,
                scenario=scenario,
                operation="archive",
                expected=allowed,
                allowed=allowed,
                status=archive.expected_status(actor, scenario),
                route=archive.ROUTE,
                condition=archive.CONDITION,
                facts=actual,
                objects=[],
                external_calls=0,
                changed=["audit", "audit-trace"] if allowed else [],
            )
        )
    # 合成の受領検査は実HTTPとは別。既知の段階履歴・所属を固定する。
    parallel_rows = []
    for label, (channel, actor, stage, status) in graph.CASES.items():
        extra = channel == "access"
        stages = {
            "a": ("review-a", []),
            "b": ("review-b", []),
            "joint": ("lead", ["extra" if extra else "a", "b"]),
        }
        if extra:
            stages["extra"] = ("review-c", ["a"])
        history = graph.HISTORY[label]
        parallel_rows.append(
            {
                "case": label,
                "channel": channel,
                "status": status,
                "allowed": status == 200,
                "changed": status == 200,
                "facts": {
                    "actor": actor,
                    "applicant": "reader2" if extra else "owner",
                    "selected": ("foreign/" if "foreign" in label else "doc/") + stage,
                    "generation": 7,
                    "requested": 6 if "stale" in label else 7,
                    "plan": [
                        {"id": "doc/" + key, "assignee": "person/" + subject, "after": ["doc/" + v for v in after]}
                        for key, (subject, after) in stages.items()
                    ],
                    "completed": ["doc/" + key for key in history],
                    "voters": [stages[key][0] for key in history],
                    "members": ["review-b", "review-c", "lead"]
                    + ([] if label == "access-prior-lost" else ["review-a"]),
                    "disabled": [],
                    "pending": label != "access-closed",
                    "condition_members": ["reader2"],
                },
            }
        )
    native_rows = []
    for label, (actor, operation, revision, status) in native_policy.CASES.items():
        before = label.startswith("before-")
        removed = label.startswith("removed-")
        native_rows.append(
            {
                "case": label,
                "operation": operation,
                "revision": revision,
                "status": status,
                "allowed": status == 200,
                "changed": ["audit", "audit-trace"] if status == 200 else [],
                "objects_changed": False,
                "facts": {
                    "actor": actor,
                    "members": ["owner", "lead"] + ([] if removed else ["editor"]),
                    "leaders": ["owner", "lead"],
                    "grant": {
                        "author": actor,
                        "status": "取消済み" if label.startswith("revoked-") else "承認済み",
                        "epoch": 2,
                        "steps": ["project_leader"],
                        "votes": ["lead"],
                    }
                    if actor == "reader"
                    else None,
                    "epoch": 2,
                    "route": ["project_leader"],
                    "published": ("a" if before else "b") * 32,
                    "selected": ("a" if revision == "old" else "b") * 32,
                    "released": not (before and revision == "new"),
                },
            }
        )
    first = [
        (case["actor"], case["stage"], case["permit"] | {"unknown": False}) for case in authorization_cases.CASES
    ]
    values = [("observations", x) for x in first] + [
        ("operation_observations96", op_rows),
        ("lifecycle_observations96", life_rows),
        ("lifecycle_inventory96", lifecycle.inventory96(app.openapi())),
        ("remaining_observations96", remaining_rows),
        ("archive_observations96", archive_rows),
        ("parallel_observations96", parallel_rows),
        ("native_observations96", native_rows),
    ]
    monkeypatch.chdir(tmp_path)
    Path("build").mkdir()
    path = Path("build/model-http.xml")

    def write(entries):
        xml = Element("testsuite")
        for key, value in entries:
            SubElement(xml, "property", name=key, value=json.dumps(value))
        ElementTree(xml).write(path, encoding="utf-8")

    write(values)
    extracted = cedar_observations.extract(path)
    assert len(extracted) == 180 and {r["actor"] for r in extracted} == set(authorization_cases.ACTORS)
    assert all(not r["allowed"] for r in extracted if r["operation"] == "unknown")
    for invalid in (
        values[1:],
        values + [values[0]],
        [(values[0][0], ("unknown", "draft", first[0][2])), *values[1:]],
        [(values[0][0], (first[0][0], first[0][1], {"unknown": False})), *values[1:]],
    ):
        write(invalid)
        with expected_error(ValueError):
            cedar_observations.extract(path)
    factories = [
        ("operation_observations96", operations.extract_operations96),
        ("lifecycle_observations96", lifecycle.extract_lifecycle96),
        ("remaining_observations96", remaining.extract_remaining96),
        ("archive_observations96", archive.extract_archive96),
        ("parallel_observations96", graph.extract_parallel96),
        ("native_observations96", native_policy.extract_native96),
    ]
    for key, extract in factories:
        write(values)
        original = next(x for name, x in values if key == name)
        assert extract(path)["rows"] == original
        for invalid in ([row for row in values if row[0] != key], values + [(key, original)]):
            write(invalid)
            with expected_error(ValueError):
                extract(path)

    def edited(key, change):
        replaced = deepcopy(values)
        rows = next(value for name, value in replaced if name == key)
        change(rows)
        write(replaced)

    def fail_life(change):
        edited("lifecycle_observations96", change)
        with expected_error(ValueError):
            lifecycle.extract_lifecycle96(path)

    fail_life(lambda rows: rows[0].update(route="POST /wrong"))
    fail_life(lambda rows: next(r for r in rows if not r["allowed"]).update(changed=["doc"]))
    fail_life(lambda rows: rows[0]["facts"]["groups"]["team"].update(members="invalid"))
    fail_life(lambda rows: rows[0]["facts"].update(epoch=3))
    fail_life(lambda rows: rows[0]["facts"].update(grant={"id": "here"}))
    missing = deepcopy(app.openapi())
    del missing["paths"]["/api/documents/{key}"]["get"]
    with expected_error(ValueError, match="現行API"):
        lifecycle.inventory96(missing)

    def fail_remaining(change):
        edited("remaining_observations96", change)
        with expected_error(ValueError):
            remaining.extract_remaining96(path)

    fail_remaining(lambda rows: rows[0].update(route="POST /wrong"))
    fail_remaining(lambda rows: next(r for r in rows if not r["allowed"]).update(changed=["doc"]))
    fail_remaining(
        lambda rows: next(r for r in rows if r["operation"] == "audit_snapshot")["facts"]["extra"].update(
            snapshotIssuer="other"
        )
    )
    fail_remaining(
        lambda rows: next(r for r in rows if r["allowed"] and r["operation"] not in remaining.READS).update(
            changed=[]
        )
    )
    for change in (
        lambda rows: rows[0].update(allowed=not rows[0]["allowed"]),
        lambda rows: rows[0]["facts"]["archive"].pop("owned"),
        lambda rows: rows[0].update(objects=["unrelated"]),
        lambda rows: rows[0].update(external_calls=1),
        lambda rows: rows[0].update(changed=["doc"]),
        lambda rows: rows.pop(),
        lambda rows: rows.append(rows[0]),
    ):
        edited("archive_observations96", change)
        with expected_error(ValueError):
            archive.extract_archive96(path)
    for change in (
        lambda rows: rows.pop(),
        lambda rows: rows.append(rows[0]),
        lambda rows: rows[0].update(allowed=True),
        lambda rows: rows[0]["facts"].pop("members"),
        lambda rows: rows[0]["facts"]["plan"].append(rows[0]["facts"]["plan"][0]),
        lambda rows: rows[0]["facts"].update(condition_members=["owner"]),
        lambda rows: rows[0]["facts"]["plan"][2].update(after=[]),
        lambda rows: rows[0]["facts"].update(completed=["doc/a"], voters=["review-a"]),
        lambda rows: rows[0]["facts"].update(disabled=[False]),
    ):
        edited("parallel_observations96", change)
        with expected_error(ValueError):
            graph.extract_parallel96(path)
    for change in (
        lambda rows: rows.pop(),
        lambda rows: rows.append(rows[0]),
        lambda rows: rows[0].update(objects_changed=True),
        lambda rows: rows[0]["facts"].update(published="invalid"),
        lambda rows: rows[0]["facts"]["grant"].update(votes=["outsider"]),
        lambda rows: next(row for row in rows if row["facts"]["grant"] is None)["facts"].update(
            grant=rows[0]["facts"]["grant"]
        ),
    ):
        edited("native_observations96", change)
        with expected_error(ValueError):
            native_policy.extract_native96(path)
    write(values)
    runpy.run_module("packages.tools.testing.cedar_observations", run_name="__main__")
    assert json.loads(Path("build/cedar-observations.json").read_text()) == extracted
    for name, rows in [
        ("operations96", op_rows),
        ("lifecycle96", life_rows),
        ("remaining96", remaining_rows),
        ("archive96", archive_rows),
        ("parallel96", parallel_rows),
        ("native96", native_rows),
    ]:
        assert json.loads(Path("build/cedar-" + name + ".json").read_text())["rows"] == rows


def test_storage_and_paging_receipt_unit(tmp_path, monkeypatch, expected_error):
    """保存先の実SQLite単体観測とページ計測の証跡受領で、未確定更新・物理版・未登録SQL・別条件と不足を拒否する。"""
    import json

    from packages.database.src import store
    from packages.tools.testing import paging_evidence, storage_evidence, storage_routes, storage_trace
    from packages.tools.testing.storage_inventory import sources

    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "db"))
    objects = tmp_path / "objects"
    objects.mkdir()
    monkeypatch.setenv("WIKI_OBJECTS", str(objects))
    RevisionObjects().save("body", {"text": "private fixture"})
    assert list(storage_trace.object_snapshot()) == ["body"]
    with store.transaction(True) as db:
        db.put("doc", {"id": "one", "text": "original"})
    before = storage_trace.snapshot()
    assert before == {("doc", "one"): (1, {"id": "one", "text": "original"})}
    observer = storage_trace.Observer(monkeypatch, record_sites=True)
    with observer.capture(), store.transaction(True) as db:
        old = db.get("doc", "one")
        db.put("doc", old | {"text": "updated ' internal"})
        db.put("doc", {"id": "other"})
        db.remove("doc", "other")
        db.put("doc", {"id": "two"})
        audit = {"id": "y/one/event", "trace": "a" * 32, "document": "one"}
        db.record_audit(audit)
        assert list(db.document_audit("one")) == [audit]
        assert list(db.indexed_audit(audit["trace"])) == [audit]
        from packages.backend.src.wiki import Wiki

        assert Wiki(db, RevisionObjects(), "owner").row("doc", "one")["id"] == "one"
        db.prefetch("doc", ["one", "two"])
        assert db.get("doc", "two") == {"id": "two"}
        assert len(db.rows("doc")) == 2 and len(db.window("doc", "", 1)) == 1
    after = storage_trace.snapshot()
    changed = {("doc", "one"), ("doc", "two"), ("audit", "y/one/event"), ("audit-trace", "a" * 32 + "/one/event")}
    # The write-set includes transient SQL attempts, which a success receipt must not silently omit.
    with expected_error(ValueError, match="許可した更新行"):
        observer.receipt(before, after, changed)
    assert storage_trace.changed(before, after) == changed and after["doc", "one"][0] == 2
    assert observer.sites and observer.calls
    assert storage_routes.observed_sites(observer.sites) and storage_routes.observed_reads(observer.sites)
    before = after
    with observer.capture(), store.transaction(True) as db:
        db.get("doc", "one")
        db.put("doc", {"id": "one", "text": "again"})
        db.remove("doc", "two")
        db.put("doc", {"id": "three"})
    after = storage_trace.snapshot()
    expected = {("doc", "one"), ("doc", "two"), ("doc", "three")}
    assert observer.receipt(before, after, expected) == {
        "commit": True,
        "changed": 3,
        "mutations": {"DELETE doc": 1, "INSERT doc": 1, "UPDATE doc": 1},
    }
    assert "again" not in str(observer.events) and "again" not in str(observer.native)
    with expected_error(ValueError, match="直接SQL"):
        storage_trace.checked(
            observer.events, observer.native + [("UNREGISTERED", None, None)], before, after, expected
        )
    with expected_error(ValueError, match="到達"):
        storage_trace.checked(
            observer.events, observer.native, before, after, expected, attempted={("doc", "never")}
        )
    incorrect = after | {("doc", "one"): (99, after["doc", "one"][1])}
    with expected_error(ValueError, match="物理版"):
        storage_trace.checked(observer.events, observer.native, before, incorrect, expected)
    with expected_error(ValueError, match="物理版"):
        storage_trace.checked(
            [("UPDATE", "doc", "absent")],
            [("UPDATE", "doc", "absent"), ("COMMIT", None, None)],
            {},
            {("doc", "absent"): (1, {})},
            {("doc", "absent")},
        )
    before = after
    with expected_error(RuntimeError), observer.capture(), store.transaction(True) as db:
        db.put("doc", {"id": "rollback"})
        raise RuntimeError("stop")
    assert observer.receipt(
        before, storage_trace.snapshot(), set(), rollback=True, attempted={("doc", "rollback")}
    ) == {"commit": False, "changed": 0, "mutations": {"INSERT doc": 1}}
    with observer.capture(), store.transaction(True) as db:
        db.get("doc", "one")
        db.renew_read()
        db.get("doc", "one")
        db.put("doc", {"id": "one", "text": "after renew"})
    after = storage_trace.snapshot()
    with expected_error(ValueError, match="確定していない"):
        observer.receipt(before, after, {("doc", "one")})
    assert observer.receipt(before, after, {("doc", "one")}, allow_read_renewal=True)["changed"] == 1
    for statement, args in [
        ("SELECT * FROM outside", ()),
        ("CREATE TABLE entries (id TEXT)", ()),
        ("SELECT payload FROM entries WHERE kind=?", ("unknown",)),
    ]:
        with expected_error(ValueError):
            storage_trace.operation(statement, args)
    assert storage_trace.native_operation("SELECT unrelated") == ("UNREGISTERED", None, None)
    monkeypatch.setenv("DSQL_HOST", "blocked-test-only")
    with expected_error(ValueError, match="合成SQLite"):
        storage_trace.snapshot()
    monkeypatch.delenv("DSQL_HOST")
    # Receipt renderer holds the registered actual assertion line, not a guessed one.
    for node, (key, _, _) in storage_evidence.RECEIPTS.items():
        values = {
            key: [json.dumps(storage_evidence.EXPECTED[key])],
            "assertion_line": list(map(str, storage_evidence.direct_assertions(node))),
        }
        assert storage_evidence.receipt(values, node)
        for invalid in (
            {},
            values | {key: values[key] * 2},
            values | {key: ["{}"]},
            values | {"assertion_line": []},
        ):
            with expected_error(ValueError):
                storage_evidence.receipt(invalid, node)
        with expected_error(ValueError, match="受入条件が不一致"):
            storage_evidence.receipt(values, "a::other")
    assert storage_evidence.receipt({}, "a::other") == []
    uncalled = set(storage_routes.row_reference_scope())
    row = next(
        (f, fn, line, kind, method)
        for kind, op, f, fn, line, method in sources()
        if op == "R" and (f, fn, method) == ("wiki.py", "row", "get") and kind in uncalled
    )
    with expected_error(ValueError, match="動的呼出し"):
        storage_routes.read_scope({"observed_reads": [row], "called_reads": [row]})

    # Physical versions and absent authorization entries are both part of the read boundary.
    with store.transaction() as db:
        assert db.same_read_stamp({})
        assert db.get("doc", "one") is not None and db.get("access", "missing") is None
        observed = db.read_stamp()
        assert observed == {("doc", "one"): 4, ("access", "missing"): None}
        db.renew_read(write=False)
        assert db.read_stamp() == {} and db.same_read_stamp(observed)
        assert not db.same_read_stamp(observed | {("doc", "one"): 3})
    with store.transaction(True) as db:
        db.put("access", {"id": "missing"})
    with store.transaction() as db:
        assert not db.same_read_stamp(observed)

    from types import SimpleNamespace

    from packages.backend.src.catalog import stable_read
    from packages.backend.src.errors import Problem

    for outcomes, calls in (([True], 1), ([False, True], 2), ([False, False], 2)):
        fetched, refreshed = [], []
        boundary = SimpleNamespace(
            read_stamp=lambda: {"independent": len(fetched)},
            same_read_stamp=lambda stamp: outcomes.pop(0),
        )
        wiki = SimpleNamespace(db=boundary, refresh=lambda: refreshed.append(True))

        def fetch():
            fetched.append(len(fetched) + 1)
            return fetched[-1]

        if outcomes == [False, False]:
            with expected_error(Problem, match="一覧の内容が変わりました"):
                stable_read(wiki, fetch)
        else:
            assert stable_read(wiki, fetch) == calls
        assert len(fetched) == len(refreshed) == calls and outcomes == []
    assert stable_read(SimpleNamespace(refresh=None), lambda: 7) == 7

    # SQLite cursorの実返却と論理bytesは、payloadの復号結果とは独立して照合する。
    import sqlite3
    from collections import Counter

    from tests.paging125 import VersionCursor

    cursor_rows, cursor_bytes = Counter(), Counter()
    with sqlite3.connect(":memory:") as actual:
        cursor = VersionCursor(actual.execute("SELECT 'one', 4"), cursor_rows, cursor_bytes, "doc")
        assert cursor.fetchall() == [("one", 4)]
        assert cursor_rows == {"doc": 1} and cursor_bytes == {"doc": 4}
        cursor = VersionCursor(
            actual.execute("SELECT 'a', 22 UNION ALL SELECT 'b', 3"), cursor_rows, cursor_bytes, "key"
        )
        assert tuple(cursor) == (("a", 22), ("b", 3))
        assert cursor_rows == {"doc": 1, "key": 2} and cursor_bytes == {"doc": 4, "key": 5}

    # A tiny synthetic timing receipt proves only acceptance/rejection of the reporting contract.
    measures = {}
    for kind, selected in paging_evidence.KINDS.items():
        for pos in paging_evidence.POS:
            legacy = pos == "legacy"
            reads = {selected: 805 if legacy else 10}
            aggregate = kind == "catalog" and not legacy
            if kind == "catalog":
                reads["doc"] = 805 if legacy else 5 if pos == "last" else 10
                if aggregate:
                    reads[selected] = reads["doc"]
            if kind == "notice":
                reads["doc"] = 805 if legacy else 50
            versions = reads | {"governance": 0}
            keys = versions | {"governance": 1}
            version_sql = sum((n + 399) // 400 for n in keys.values())
            measures[f"{kind}-{pos}"] = {
                "samples": 20,
                "sql": (20 if legacy else 5) + version_sql + 1,
                "bytes": 10000 if legacy else 1000,
                "p95_ms": 2.1,
                "elapsed_ms": [2.1] * 20,
                "rows": reads,
                "decoded_bytes": {key: n * 32 for key, n in reads.items()},
                "version_sql": version_sql,
                "version_keys": keys,
                "identity_sql": 2,
                "version_rows": versions,
                "version_logical_bytes": {key: count * 32 for key, count in versions.items()},
                "query_rows": {"aggregate": 2, "page-key": reads["doc"] * 2, "group-key": 4} if aggregate else {},
                "query_bytes": {"aggregate": 76, "page-key": reads["doc"] * 66, "group-key": 132}
                if aggregate
                else {},
            }
    for pos in paging_evidence.POS[1:]:
        old = deepcopy(measures[f"catalog-{pos}"])
        old["rows"]["doc"] = 407
        old["decoded_bytes"]["doc"] = 18000
        old["version_keys"]["doc"] = old["version_rows"]["doc"] = 407
        old["version_logical_bytes"]["doc"] = 407 * 32
        old["version_sql"] = sum((n + 399) // 400 for n in old["version_keys"].values())
        old["sql"] = old["version_sql"] + 6
        old["query_rows"] = old["query_bytes"] = {}
        measures[f"catalog-{pos}-before"] = old
    # 分類投影の追加receiptは805件の既存fixtureに混ぜず、別の正負例で検証する。
    # 旧元データからの真の答えは i=0,3,6 と18以降の6刻み。小さな合成計測は性能実測ではない。
    tagged = [[f"{i + 1:032x}", f"{i + 1000:032x}"] for i in (0, 3, 6, *range(18, 805, 6))]
    page_positions = (("first", 1), ("middle", 7), ("last", 14))

    def metadata_cost(active):
        return {
            "samples": 11,
            "elapsed_ms": [1.0] * 11,
            "p95_ms": 1.0,
            "sql": 31 if active else 26,
            "window_sql": 6,
            "projection_sql": 5 if active else 0,
            "rows": {"doc": 407, "rev": 135 if active else 405, "group": 4},
            "decoded_bytes": {"doc": 18000, "rev": 19000 if active else 60000, "group": 400},
            "version_rows": {"doc": 407, "rev": 405, "group": 4, "governance": 0},
            "version_logical_bytes": {"doc": 13431, "rev": 13365, "group": 132, "governance": 0},
            "query_rows": {"metadata-key": 405} if active else {},
            "query_bytes": {"metadata-key": 50000} if active else {},
            "http_bytes": 1000,
            "http_sha256": "a" * 64,
            "plans": {
                "window": [["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id>?)"]],
                **{
                    name: [["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id=?)"]]
                    for name in (
                        ("revision", "revision-version", "projection")
                        if active
                        else ("revision", "revision-version")
                    )
                },
            },
        }

    metadata_proof = {
        "dataset_documents": 805,
        "object_reads": 0,
        "dsql_execution": False,
        "pages": {
            label: {
                "page": number,
                "total": len(tagged),
                "rows": tagged[(number - 1) * 10 : number * 10],
                "costs": {"before": metadata_cost(False), "after": metadata_cost(True)},
            }
            for label, number in page_positions
        },
    }
    proof = {
        "measurements": measures,
        "plans": [
            "SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id>?)",
            "SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id=?)",
        ],
        "candidate_plan": ["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id>?)"],
        "summary_plan": ["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id>?)"],
        "aggregate_plan": ["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=?)"],
        "key_plan": ["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=?)"],
        "reverse_key_plan": ["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=?)"],
        "original_candidate_bytes": 18000,
        "version_plan": ["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id=?)"],
        "equivalent": [36, 36],
        "dsql_sql_contract": True,
        "metadata_pages": metadata_proof,
    }
    key, node = paging_evidence.KEY, paging_evidence.NODE
    values = {key: [json.dumps(proof)]}
    rendered = "\n".join(paging_evidence.render(values, node))
    assert f"|catalog-middle|{measures['catalog-middle']['sql']}|10|2|20|4|" in rendered
    assert "実クラスタの実行計画・実測は未確認" in rendered
    assert "分類付き公開一覧" in rendered
    assert "69000" in rendered  # 投影込み論理bytesの増加も隠さず表示する。
    assert "+15.0%" in rendered  # 総量が悪化する正当な測定も拒否せず掲載する。
    for field, value in (
        ("metadata_pages", None),
        ("metadata_pages", metadata_proof | {"object_reads": 1}),
        ("metadata_pages", metadata_proof | {"dsql_execution": True}),
        ("metadata_pages", metadata_proof | {"dataset_documents": True}),
    ):
        broken = deepcopy(proof)
        broken[field] = value
        with expected_error(ValueError):
            paging_evidence.render({key: [json.dumps(broken)]}, node)
    for field, value in (
        ("sql", True),
        ("sql", 32),
        ("projection_sql", 7),
        ("projection_sql", 0),
        ("rows", {"doc": 407, "rev": 405, "group": 4}),
        ("query_rows", {"metadata-key": 404}),
        ("query_bytes", {"metadata-key": True}),
        ("query_bytes", {"metadata-key": 1}),
        ("version_rows", {"doc": 407, "rev": 404, "group": 4, "governance": 0}),
        ("http_sha256", "b" * 64),
        ("http_bytes", 999),
        ("plans", {"window": [["SCAN entries"]]}),
        ("p95_ms", 2.0),
        ("elapsed_ms", [1.0] * 10),
        ("unknown", 0),
    ):
        broken = deepcopy(proof)
        broken["metadata_pages"]["pages"]["middle"]["costs"]["after"][field] = value
        with expected_error(ValueError):
            paging_evidence.render({key: [json.dumps(broken)]}, node)
    broken = deepcopy(proof)
    broken["metadata_pages"]["pages"].pop("last")
    with expected_error(ValueError, match="分類付き"):
        paging_evidence.render({key: [json.dumps(broken)]}, node)
    broken = deepcopy(proof)
    broken["metadata_pages"]["pages"]["first"]["rows"][1] = broken["metadata_pages"]["pages"]["first"]["rows"][0]
    with expected_error(ValueError, match="順序"):
        paging_evidence.render({key: [json.dumps(broken)]}, node)
    broken = deepcopy(proof)
    broken["metadata_pages"]["pages"]["first"]["costs"]["after"]["plans"]["projection"] = [["SCAN entries"]]
    with expected_error(ValueError, match="主キー索引"):
        paging_evidence.render({key: [json.dumps(broken)]}, node)
    assert paging_evidence.render({}, "other") == []
    for invalid, where in ((values, "other"), ({}, node), (values | {key: values[key] * 2}, node)):
        with expected_error(ValueError):
            paging_evidence.render(invalid, where)
    with expected_error(ValueError, match="観測項目"):
        paging_evidence.render(
            {key: [json.dumps({k: v for k, v in proof.items() if k != "candidate_plan"})]}, node
        )
    missing_row = deepcopy(proof)
    missing_row["measurements"]["catalog-first"].pop("elapsed_ms")
    with expected_error(ValueError, match="観測項目"):
        paging_evidence.render({key: [json.dumps(missing_row)]}, node)
    for update in (
        {"equivalent": [35, 36]},
        {"dsql_sql_contract": False},
        {"plans": []},
        {"measurements": {}},
        {"candidate_plan": []},
        {"reverse_key_plan": []},
        {"reverse_key_plan": proof["reverse_key_plan"] + ["TEMP B-TREE FOR ORDER BY"]},
        {"version_plan": []},
        {"candidate_plan": proof["candidate_plan"] + ["TEMP B-TREE FOR ORDER BY"]},
    ):
        with expected_error(ValueError):
            paging_evidence.render({key: [json.dumps(proof | update)]}, node)
    for name, update in [
        ("catalog-first", {"samples": 19}),
        ("catalog-first", {"sql": 0}),
        ("catalog-first", {"sql": True}),
        ("catalog-first", {"bytes": 0}),
        ("catalog-first", {"bytes": True}),
        ("catalog-first", {"p95_ms": float("inf")}),
        ("catalog-first", {"p95_ms": 0}),
        ("catalog-first", {"p95_ms": True}),
        ("catalog-first", {"p95_ms": 2.2}),
        ("catalog-first", {"elapsed_ms": [2.1] * 19}),
        ("catalog-first", {"elapsed_ms": [True] + [2.1] * 19}),
        ("catalog-first", {"rows": {"doc": 400, "rev": 10}}),
        ("catalog-first", {"rows": {"doc": 407, "rev": 0}}),
        ("catalog-first", {"rows": {"doc": 407, "rev": 11}}),
        ("catalog-first", {"rows": {"doc": 407, "doc-summary": 407, "rev": 10}}),
        ("catalog-first", {"query_rows": {"aggregate": 407, "page-key": 20, "group-key": 4}}),
        ("catalog-first", {"query_rows": {"aggregate": 2, "page-key": 814, "group-key": 4}}),
        ("catalog-first", {"query_rows": {}, "query_bytes": {}}),
        ("catalog-first", {"decoded_bytes": {"doc": 18000, "doc-summary": 13000, "rev": 320}}),
        ("catalog-first", {"bytes": 2000}),
        ("catalog-first", {"sql": 12 + measures["catalog-first"]["version_sql"] + 1}),
        ("notice-first", {"sql": measures["notice-legacy"]["sql"]}),
        ("catalog-first", {"identity_sql": 1}),
        ("catalog-first", {"version_sql": 0}),
        ("catalog-first", {"version_rows": {"doc": 406, "rev": 10, "governance": 0}}),
        ("catalog-first", {"version_keys": {"doc": 406, "rev": 10, "governance": 1}}),
        ("catalog-first", {"version_logical_bytes": {"doc": 0, "rev": 320, "governance": 0}}),
        ("notice-first", {"rows": {"doc": 101, "rev": 10}}),
    ]:
        bad = proof | {"measurements": measures | {name: measures[name] | update}}
        with expected_error(ValueError):
            paging_evidence.render({key: [json.dumps(bad)]}, node)
    # Missing or removed assertion, diagnosed from a disposable source rather than changing the real tests.
    fake = tmp_path / "missing-tests"
    (fake / "tests").mkdir(parents=True)
    (fake / "tests/test_storage.py").write_text("def test_other():\n    pass\n")
    monkeypatch.chdir(fake)
    with expected_error(ValueError, match="存在しません"):
        storage_evidence.direct_assertions(storage_evidence.ROUTE_NODE)
    (fake / "tests/test_storage.py").write_text("def test_storage_route_journey():\n    pass\n")
    with expected_error(ValueError, match="登録が不一致"):
        storage_evidence.direct_assertions(storage_evidence.ROUTE_NODE)


def test_browser_observer_release_independent_unit(tmp_path, monkeypatch, expected_error):
    """画面操作のSQL観測・証跡の集約・配布版切戻しを独立したASGIと局所ファイルから検証し、未知の記録・誤公開を拒否する。"""
    import asyncio
    import json
    import runpy
    from pathlib import Path
    from types import SimpleNamespace

    from packages.backend.src.api import app
    from packages.database.src import store
    from packages.frontend.src.web_app.routing.navigation import PATHS
    from packages.tools.ci import provenance, release
    from packages.tools.testing import browser_actions, browser_contract, manual_actions, release_drill

    spec = app.openapi()
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.delenv("BODY_BUCKET", raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "db"))
    with store.transaction(True) as db:
        db.put("doc", {"id": "one"})
    monkeypatch.chdir(tmp_path)
    Path("build/evidence").mkdir(parents=True)
    file = Path("build/evidence/browser.jsonl")

    # Record via the actual ASGI decorator with a local SQL body; not a physical-browser observation.
    async def endpoint(scope, receive, send):
        with store.transaction() as db:
            data = db.get("doc", "one")
            assert data == {"id": "one"}
        if scope.get("set_route", True):
            scope["route"] = SimpleNamespace(path_format=scope["path"])
        if scope.get("respond", True):
            await send({"type": "http.response.start", "status": scope["status"]})
        await send({"type": "http.response.body", "body": b""})

    monkeypatch.setattr(store.Store, "sql", store.Store.sql)
    middleware = browser_contract.observe(endpoint)

    async def execute(
        action, query, *, screen="workspace", path="/api/documents", status=200, route=True, respond=True
    ):
        messages = []

        async def send(message):
            messages.append(message)

        async def receive():
            return {}

        await middleware(
            {
                "type": "http",
                "method": "GET",
                "path": path,
                "headers": [(b"x-test-screen", screen.encode()), (b"x-test-action", action.encode())],
                "query_string": query.encode(),
                "status": status,
                "set_route": route,
                "respond": respond,
            },
            receive,
            send,
        )
        assert messages[-1]["type"] == "http.response.body"
        assert browser_contract.current.get() is None

    asyncio.run(execute("", "", screen="unknown"))
    assert json.loads(file.read_text()) == ["initial", "GET", "/api/documents", 200, ["SELECT doc"]]
    cases = [
        ("create", "workspace=true&document=" + "a" * 32, "/api/documents", "workspace=true&document={key}"),
        ("open", "workspace=true", "/api/documents/{key}", "workspace=true"),
        ("create", "catalog=true", "/api/me", "catalog=true"),
        ("submit", "view=workspace&number=1", "/api/catalog", "view=workspace&number=1"),
        (
            "attachment-allowed",
            "workspace=false&revision=" + "a" * 32,
            "/api/documents/{key}/attachments/{name}",
            "revision=<revision>&workspace=false",
        ),
        ("access-apply", "", "/api/access-requests", ""),
        ("invitation", "", "/api/groups", ""),
        (
            "reader-open-space",
            "number=1&metadata=&space=" + "a" * 32,
            "/api/catalog",
            "number=1&metadata=&space=<group>",
        ),
        ("writer-metadata-submit", "", "/api/documents/{key}/revisions", ""),
        ("profile-contact", "contact=true", "/api/profile", "contact=true"),
        ("review-list318", "catalog=true", "/api/me", "catalog=true"),
        ("history-list332", "scope=self", "/api/activity", "scope=self"),
        ("notice-list334", "after=&limit=11", "/api/notices", "after=&limit=11"),
    ]
    for action, query, path, shape in cases:
        asyncio.run(execute(action, query, path=path))
        last = json.loads(file.read_text().splitlines()[-1])
        assert last[-2:] == [action, shape]
    before = file.read_bytes()
    asyncio.run(execute("", "", route=False))
    asyncio.run(execute("", "", respond=False))
    assert file.read_bytes() == before
    for action, query, path in [
        ("unknown", "", "/api/me"),
        ("create", "unexpected=true", "/api/me"),
        ("create", "catalog=true", "/api/documents"),
        ("review-list318", "unexpected=true", "/api/rules"),
        ("history-list332", "scope=unknown", "/api/activity"),
        ("notice-list334", "after=&limit=999", "/api/notices"),
    ]:
        with expected_error(ValueError):
            asyncio.run(execute(action, query, path=path))
        assert browser_contract.current.get() is None and file.read_bytes() == before
    with store.transaction() as db:
        assert db.get("doc", "one") == {"id": "one"}
    assert browser_contract.sql_kind("SELECT payload FROM entries WHERE kind='audit'", ()) == "SELECT audit"

    # The independent matrix receives a complete synthetic schema sample; the actual browser receipt is a distinct stage.
    events = [
        ["documents", "POST", "/api/documents/{key}/revisions", 201, ["INSERT rev"]],
        ["questions", "POST", "/api/answers", 200, ["SELECT doc"]],
        ["documents", "GET", "/api/documents/{key}", 200, ["INSERT audit"]],
    ]
    for invalid in (
        events[:2],
        [events[0][:3] + [199, []], *events[1:]],
        [events[0][:4] + [["SELECT unknown"]], *events[1:]],
    ):
        with expected_error(ValueError):
            browser_contract.matrix(spec, invalid)
    actions = []
    checks = []
    for action, routes in browser_actions.ACTIONS.items():
        wanted = list(routes.elements())
        checks.append(
            {
                "action": action,
                "requests": [list(x) for x in wanted],
                "storage_checked": True,
                "state": browser_actions.STATES[action],
            }
        )
        actions.extend(
            [
                "workspace",
                *r[:3],
                sorted(browser_actions.WRITES[action])
                if r[0] != "GET"
                else ["INSERT audit", "INSERT audit-trace"]
                if r[1] == browser_actions.DOC
                else [],
                action,
                r[3],
            ]
            for r in wanted
        )
    text = "\n".join(browser_actions.describe_actions(spec, actions, checks))
    assert "公開確認の取消" in text and "通信なし" in text and "自動読込" in text
    with expected_error(ValueError, match="未登録"):
        browser_actions.checked_actions(
            [*actions, ["workspace", "GET", "/api/me", 200, [], "foreign", ""]], checks
        )
    for change in (
        lambda rows: rows.pop(),
        lambda rows: rows[0].__setitem__(0, "documents"),
        lambda rows: next(row for row in rows if row[1:3] == ["GET", browser_actions.DOC])[4].remove(
            "INSERT audit-trace"
        ),
        lambda rows: next(row for row in rows if row[1] == "PUT")[4].remove("UPDATE doc"),
        lambda rows: next(row for row in rows if row[1] == "PUT")[4].append("UPDATE rev"),
        lambda rows: next(row for row in rows if row[1] == "POST" and row[5] == "submit")[4].append(
            "INSERT audit"
        ),
    ):
        changed = deepcopy(actions)
        change(changed)
        with expected_error(ValueError):
            browser_actions.checked_actions(changed, checks)
    for invalid in (
        checks[:-1],
        checks + [checks[0]],
        [checks[0] | {"state": None}, *checks[1:]],
        [checks[0] | {"storage_checked": False}, *checks[1:]],
        [checks[0] | {"state": [True, 0, 0, False, False]}, *checks[1:]],
        [checks[0] | {"state": [9, 0, 0, False, False]}, *checks[1:]],
    ):
        with expected_error(ValueError):
            browser_actions.checked_actions(actions, invalid)
    # For orchestration only replace the ten separately tested receipt producers, not matrix/writer/static source checks.
    visited = []
    other_families = (
        ("reader_rows", browser_contract.READER_ACTIONS),
        ("admin_rows", browser_contract.ADMIN_ACTIONS),
        ("journey_rows", browser_contract.JOURNEY_ACTIONS),
        ("access_rows", browser_contract.ACCESS_ACTIONS),
        ("writer_journey_rows", browser_contract.WRITER_JOURNEY_ACTIONS),
        ("settings_rows", browser_contract.SETTINGS_ACTIONS),
        ("review_rows", browser_contract.REVIEW_ACTIONS),
        ("inquiry_rows", browser_contract.INQUIRY_ACTIONS),
        ("dashboard_rows", browser_contract.DASHBOARD_ACTIONS),
        ("draft_retry_rows", browser_contract.DRAFT_RETRY_ACTIONS),
    )
    root = Path(browser_contract.__file__).resolve().parents[3]
    trials = json.loads((root / "tests/e2e/guide_followups.json").read_text())
    pages = {}
    for key, (case, shot, _, _) in manual_actions.BINDINGS.items():
        _, verb, path = key.split()
        pages[case, verb, path] = PATHS[trials[shot][1]]
    other_events = [
        [pages.get((name, m, p), "workspace"), m, p, status, [], name, query]
        for _, family in other_families
        for name, cases in family.items()
        for m, p, status, query in cases.elements()
    ]

    def receipts(family):
        return [
            {"action": name, "storage_checked": True, "requests": [list(r) for r in cases.elements()]}
            for name, cases in family.items()
        ]

    other_checks = [record for _, family in other_families for record in receipts(family)]
    all_events = events + actions + other_events
    all_checks = checks + other_checks
    for name, family in other_families:

        def section(rows, observations, name=name, family=family):
            assert rows == all_events and observations == receipts(family)
            visited.append(name)
            return ["receipt-section " + name]

        monkeypatch.setattr(browser_contract, name, section)
    # Static report reads actual source paths: restore the checkout cwd while writing to a disposable output directory.
    monkeypatch.chdir(root)
    out = tmp_path / "report"
    out.mkdir()
    (out / "browser.jsonl").write_text("\n".join(json.dumps(r) for r in all_events + all_checks))
    browser_contract.report(out, spec)
    output = (out / "browser-contract.md").read_text()
    assert len(visited) == 10 and all("receipt-section " + name in output for name in visited)
    assert all(f"`{case}`" in output for case, _, _ in pages)
    assert "APIから画面を探す" in output and "権限条件から画面を探す" in output and "物理表 `entries`" in output
    assert "画面での成功未観測" in output and "公開確認の取消" in output
    assert "画面操作区間・API応答項目・保存先の全経路索引" in output
    for invalid in (
        all_events + all_checks + [1],
        all_events + all_checks + [{"action": "foreign"}],
        all_events + all_checks + [["short"]],
    ):
        (out / "browser.jsonl").write_text("\n".join(json.dumps(r) for r in invalid))
        with expected_error(ValueError):
            browser_contract.report(out, spec)

    # The release drill's actual code mutates a disposable release marker and always restores it.
    fixture = tmp_path / "release"
    fixture.mkdir()
    monkeypatch.chdir(fixture)
    target = Path("packages/frontend/dist/release.json")
    target.parent.mkdir(parents=True)
    Path("build/evidence").mkdir(parents=True)
    source = {"sha": "a" * 40, "repository": "synthetic/repo", "run": "1"}
    monkeypatch.setattr(provenance, "identity", lambda: source)
    monkeypatch.setenv("GITHUB_JOB", "fixture-job")
    calls = []
    mode = "normal"

    def local_check(url, sha):
        assert url == "http://127.0.0.1:8042" and sha == source["sha"]
        observed = json.loads(target.read_text())["sha"]
        calls.append(observed)
        if observed != sha:
            if mode == "unexpected":
                raise ValueError("other error")
            if mode != "ignore":
                raise ValueError("実サイトの配備SHAが不一致です。")

    monkeypatch.setattr(release, "check", local_check)
    runpy.run_module("packages.tools.testing.release_drill", run_name="__main__")
    assert calls == ["a" * 40, "b" * 40, "a" * 40]
    proof = json.loads(Path("build/evidence/recovery.json").read_text())
    assert proof["source"] == source and proof["observations"] == [
        "配布版一致",
        "版不一致を拒否",
        "切り戻し後の版一致",
    ]
    assert proof["browser_job"] == "fixture-job" and release_drill.marker(source["sha"]) == {"sha": source["sha"]}
    for mode, match in [("unexpected", "other error"), ("ignore", "見逃しました")]:
        Path("build/evidence/recovery.json").unlink(missing_ok=True)
        with expected_error(ValueError, match=match):
            runpy.run_module("packages.tools.testing.release_drill", run_name="__main__")
        assert (
            json.loads(target.read_text()) == {"sha": source["sha"]}
            and not Path("build/evidence/recovery.json").exists()
        )
    source["sha"] = "b" * 40
    mode = "normal"
    calls.clear()
    runpy.run_module("packages.tools.testing.release_drill", run_name="__main__")
    assert calls == ["b" * 40, "a" * 40, "b" * 40]


def test_native_distribution_guide_unit(tmp_path, monkeypatch, expected_error):
    """通常版と隔離版の製品資材・同一試行・案内画像・撮影登録を欠測や異版・複製・機密境界の誤表示から守る。"""
    import json
    import runpy
    import shutil
    import sys
    from hashlib import sha256
    from pathlib import Path

    from packages.tools.build_frontend import DIST
    from packages.tools.ci import native_distribution as distribution
    from packages.tools.ci import native_guide_index as guide
    from packages.tools.ci import native_spreadsheet_browser, provenance
    from tests.distribution_fixtures import _png, native_guide_evidence

    source = {"sha": "a" * 40, "run": "1"}
    checkout = Path.cwd()
    # Read the actual map and actual capture sites; images are synthetic format fixtures, not real screenshots.
    definitions, captures = guide.definitions()
    names = guide.names()
    target = tmp_path / "guides"
    target.mkdir()
    with expected_error(ValueError, match="不足"):
        guide.hashes(target)
    target.rmdir()
    generated = native_guide_evidence(target)
    assert set(generated["guide_images"]) == names and len(names) == 4 * len(captures)
    fields = (
        "cases",
        "gridCases",
        "borderCases",
        "mergeCases",
        "formatCases",
        "batchCases",
        "formulaCases",
        "functionCases",
        "dataCases",
        "pivotCases",
        "chartCases",
        "reviewCases",
        "evidenceCases",
        "rulesCases",
        "sheetCases",
        "importCases",
        "exportCases",
        "emphasisCases",
        "perfCases",
        "journeyCases",
        "guideGapCases",
        "jointCases",
    )
    receipt = (
        generated
        | dict.fromkeys(fields, [])
        | {"source": source, "scope": "isolated-synthetic-only", "feature_flag": "on-for-fixture"}
    )
    receipt["cases"] = sorted({case for row in definitions.values() for case in row["cases"]})
    guide.check(receipt, source, target)
    for update in (
        {"source": {"sha": "b" * 40}},
        {"scope": "production"},
        {"feature_flag": "on"},
        {"guide_map": "wrong"},
        {"guide_capture": "wrong"},
        {"cases": []},
        {"guide_images": {}},
    ):
        with expected_error(ValueError, match="不一致|一致しません"):
            guide.check(receipt | update, source, target)
    first = next(n for n in names if n.endswith("-original.png"))
    original = target / first
    marked = target / first.replace("-original.png", "-marked.png")
    raw = original.read_bytes()
    marked_raw = marked.read_bytes()
    original.unlink()
    with expected_error(ValueError, match="不足"):
        guide.hashes(target)
    original.symlink_to(marked)
    with expected_error(ValueError, match="画像ではありません"):
        guide.hashes(target)
    original.unlink()
    for invalid in (b"bad", b"x" * 50, _png(0, 4, 1)):
        original.write_bytes(invalid)
        with expected_error(ValueError, match="形式|寸法"):
            guide.hashes(target)
    original.write_bytes(marked_raw)
    with expected_error(ValueError, match="重複") as duplicate:
        guide.hashes(target)
    assert original.name in str(duplicate.value) and marked.name in str(duplicate.value)
    original.write_bytes(_png(12345, 10, 0))
    with expected_error(ValueError, match="寸法"):
        guide.hashes(target)
    original.write_bytes(raw)
    assert guide.hashes(target) == generated["guide_images"]
    fixture = tmp_path / "guide-source"
    (fixture / "tests").mkdir(parents=True)
    # Copy only the small JS and JSON source files used by the real scanner.
    shutil.copytree(
        "tests/e2e", fixture / "tests/e2e", ignore=shutil.ignore_patterns("*.png", "*.jpg", "node_modules")
    )
    mapping = fixture / guide.MAP
    baseline = mapping.read_text()
    for invalid in ("{}", '{"UI-001": {},"UI-001": {}}'):
        mapping.write_text(invalid)
        with expected_error((ValueError, KeyError)):
            guide.definitions(fixture)
    mapping.write_text(baseline)
    bad = deepcopy(definitions)
    key = next(iter(bad))
    bad[key]["role"] = ""
    mapping.write_text(json.dumps(bad))
    with expected_error(ValueError, match="重複や不足"):
        guide.definitions(fixture)
    bad = deepcopy(definitions)
    key = next(k for k, row in bad.items() if row["images"])
    bad[key]["images"][0] = "nonexistent-fixture"
    mapping.write_text(json.dumps(bad))
    with expected_error(ValueError, match="撮影|旅費"):
        guide.definitions(fixture)
    mapping.write_text(baseline)
    travel = fixture / "tests/e2e/native_travel206.cjs"
    raw_code = travel.read_text()
    travel.write_text(raw_code.replace('"pc-focus"', '"wrong"'))
    with expected_error(ValueError, match="旅費"):
        guide.definitions(fixture)
    travel.write_text(raw_code)
    report_root = tmp_path / "guide-report"
    report_root.mkdir()
    target.rename(report_root / guide.DIRECTORY.name)
    rows = {key: {"scope": "isolated"} for key in definitions}
    from packages.tools.ci.registry import catalog

    active = {
        cid: ("test.py::" + name, "期待値を確認する。")
        for group in catalog().values()
        for cid, name in group["conditions"].items()
        if name
    }
    evidence = {cid: [f"items/{cid}.md"] for cid in active}
    guide.write(report_root, rows, active=active)
    output = (report_root / guide.INDEX).read_text()
    assert "設計登録のみ" in output and "画像未確認" in output
    (report_root / native_spreadsheet_browser.REPORT.name).write_text(json.dumps(receipt))
    with expected_error(ValueError, match="実測"):
        guide.write(report_root, rows, active=active, source=source)
    guide.write(report_root, rows, active=active, source=source, evidence=evidence)
    output = (report_root / guide.INDEX).read_text()
    assert "隔離工程の記録と画像のバイトを照合" in output and "original.png" in output and "marked.png" in output
    with expected_error(ValueError, match="条件が一致"):
        guide.write(report_root, {}, active=active)
    assert output.count("| AC-") == 76
    for issue in range(187, 207):
        assert output.count(f"| [#{issue}]") == (3 if issue in (200, 201, 202, 203) else 4)
    assert "[UI-266 合格](items/UI-266.md)" in output
    for invalid in ({"UI-266": []}, {"QA-411": []}):
        with expected_error(ValueError, match="実測"):
            guide.issue_index(definitions, active, evidence | invalid)
    with expected_error(ValueError, match="検査先"):
        guide.issue_index(definitions, active | {"UI-266": active["UI-267"]}, evidence)
    with expected_error(ValueError, match="操作・画像"):
        guide.issue_index(definitions | {"UI-266": definitions["UI-266"] | {"images": []}}, active, evidence)
    with expected_error(ValueError, match="未対応"):
        guide.issue_index(definitions | {"UI-099": definitions["UI-266"]}, active, evidence)
    for altered in ((), ("bad",) * 4, ("UI-266 UI-266",) * 4):
        with monkeypatch.context() as patch:
            patch.setitem(guide.ACCEPTANCE, 205, altered)
            with expected_error(ValueError):
                guide.issue_index(definitions, active, evidence)
    with monkeypatch.context() as patch:
        patch.delitem(guide.ACCEPTANCE, 205)
        with expected_error(ValueError, match="子Issue"):
            guide.issue_index(definitions, active, evidence)

    core = tmp_path / "core"
    native = tmp_path / "native"
    combined = tmp_path / "combined"
    core.mkdir()
    native.mkdir()
    (native / DIST).mkdir(parents=True)
    (native / DIST / "app.py").write_text("print(1)")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "1")
    data = distribution.input_inventory(native, source, stamp=True)
    files = {"app.py": sha256(b"print(1)").hexdigest()}
    assert data == {"source": source, "attempt": 1, "files": files}
    assert distribution.input_inventory(native, source) == data
    metadata = native / distribution.INPUTS
    raw = metadata.read_text()
    for invalid in (
        data | {"attempt": 0},
        data | {"source": {}},
        data | {"files": {}},
        data | {"files": {"app.py": "bad"}},
        data | {"files": {"../escape": "a" * 64}},
        data | {"files": {"guide-images/extra.png": "a" * 64}},
        data | {"files": {"/absolute": "a" * 64}},
    ):
        metadata.write_text(json.dumps(invalid))
        with expected_error(ValueError):
            distribution.input_inventory(native, source)
    metadata.write_text(raw)
    with expected_error(FileExistsError):
        distribution.input_inventory(native, source, stamp=True)
    (native / DIST / "release.json").write_text("{}")
    with expected_error(ValueError, match="混入"):
        distribution.input_inventory(native, source, stamp=True)
    (native / DIST / "release.json").unlink()
    full = files | {name: "b" * 64 for name in distribution.DERIVED}
    assert distribution.product_files(full) == files
    for invalid in (files, dict.fromkeys(distribution.DERIVED, "b" * 64)):
        with expected_error(ValueError):
            distribution.product_files(invalid)
    core_out = {"artifact": "11", "digest": "a" * 64, "attempt": 1}
    native_out = {"artifact": "12", "digest": "b" * 64, "attempt": 1}
    for invalid in ({}, core_out | {"artifact": "0"}, core_out | {"digest": "wrong"}, core_out | {"attempt": 2}):
        with expected_error(ValueError):
            distribution.producer(invalid, 1)
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "0")
    with expected_error(ValueError):
        distribution.attempt()
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "1")
    (native / native_spreadsheet_browser.REPORT).parent.mkdir(exist_ok=True, parents=True)
    (native / native_spreadsheet_browser.REPORT).write_text(json.dumps(receipt))
    received = []

    def native_check(actual, origin, product, repo, **kwargs):
        assert (actual, origin, product, repo) == (receipt, source, files, checkout)
        assert set(kwargs) == {"guide_directory", "print_directory"}
        received.append(origin)

    monkeypatch.setattr(distribution, "check_report", native_check)
    assert distribution.native_assets(native, source, checkout) == data and received == [source]
    (native / DIST / "app.py").write_text("modified")
    with expected_error(ValueError, match="実資材"):
        distribution.native_assets(native, source, checkout)
    (native / DIST / "app.py").write_text("print(1)")
    (core / "build").mkdir()
    (core / "build/frontend.json").write_text(json.dumps({"files": full}))
    from packages.tools.ci.core_capture import PROOF

    capture_out = {"artifact": "13", "digest": "c" * 64, "attempt": 1}
    proof = core / PROOF
    guide_out = {"artifact": "14", "digest": "d" * 64, "attempt": 1}
    proof.write_text(json.dumps({"producer": capture_out, "guides": {"producer": guide_out}}))
    distribution.distinct_capture(core, core_out, native_out, 1)
    for duplicate in (core_out, native_out, capture_out | {"digest": core_out["digest"]}):
        proof.write_text(json.dumps({"producer": duplicate, "guides": {"producer": guide_out}}))
        with expected_error(ValueError, match="成果物"):
            distribution.distinct_capture(core, core_out, native_out, 1)
    for duplicate in (core_out, native_out, capture_out, guide_out | {"digest": core_out["digest"]}):
        proof.write_text(json.dumps({"producer": capture_out, "guides": {"producer": duplicate}}))
        with expected_error(ValueError, match="成果物"):
            distribution.distinct_capture(core, core_out, native_out, 1)
    proof.write_text(json.dumps({"producer": capture_out, "guides": {"producer": guide_out}}))
    paths = {
        distribution.CORE: ("build/frontend.json", PROOF.as_posix()),
        distribution.NATIVE: (distribution.INPUTS.as_posix(),),
    }
    (core / f"{distribution.CORE}.json").write_text(json.dumps({"attempt": 1, "source": source}))
    (native / f"{distribution.NATIVE}.json").write_text(json.dumps({"attempt": 1, "source": source}))
    checked = []

    def manifest(group, root, origin, *, check=False, checkout=None):
        assert origin == source and checkout is not None
        if group == "distribution":
            assert not check and (root / distribution.PRODUCERS).is_file()
            checked.append(group)
            return []
        assert check and all((root / path).is_file() for path in paths[group])
        checked.append(group)
        return list(paths[group])

    # The manifest implementation has separate independent verification; this probes the distributor's composition/file moves.
    monkeypatch.setattr(provenance, "manifest", manifest)
    for parameters in (
        (core, native, combined, core_out, core_out),
        (core, core, combined, core_out, native_out),
        (core, native, core / "nested", core_out, native_out),
    ):
        with expected_error(ValueError):
            distribution.assemble(
                parameters[0], parameters[1], parameters[2], source, checkout, parameters[3], parameters[4], 1
            )
    distribution.assemble(core, native, combined, source, checkout, core_out, native_out, 1)
    assert (
        "distribution" in checked
        and (combined / "build/frontend.json").read_bytes() == (core / "build/frontend.json").read_bytes()
    )
    assert (
        distribution.combined_record(
            combined, source, checkout, expected_attempt=1, expected_producers=(core_out, native_out)
        )["source"]
        == source
    )
    with expected_error(ValueError, match="上書き"):
        distribution.assemble(core, native, combined, source, checkout, core_out, native_out, 1)
    producer = combined / distribution.PRODUCERS
    record = json.loads(producer.read_text())
    for invalid in (
        record | {"source": {}},
        record | {"attempt": 2},
        record | {"native": core_out},
        record | {"manifests": {}},
    ):
        producer.write_text(json.dumps(invalid))
        with expected_error(ValueError):
            distribution.combined_record(combined, source, checkout, expected_attempt=1)
    producer.write_text(json.dumps(record))
    with expected_error(ValueError, match="成果物"):
        distribution.combined_record(combined, source, checkout, expected_producers=(native_out, core_out))
    # CLI dispatch uses the exact local producer values; no actual Actions or cloud API.
    monkeypatch.setattr(provenance, "identity", lambda: source)
    monkeypatch.setenv("CORE_PRODUCER", json.dumps(core_out))
    monkeypatch.setenv("NATIVE_BROWSER_PRODUCER", json.dumps(native_out))
    monkeypatch.setattr(sys, "argv", ["native_distribution", str(core), str(native), str(tmp_path / "cli")])
    runpy.run_module("packages.tools.ci.native_distribution", run_name="__main__")
    assert (tmp_path / "cli" / distribution.PRODUCERS).is_file()


def test_lifecycle_rollout_types_unit(tmp_path, monkeypatch, expected_error, capsys):
    """本番検証の同版・失敗時片付け、引継ぎ案内、型検査の誤検出や起動失敗を独立境界で検査する。"""
    import io
    import json
    import runpy
    import subprocess
    import sys
    from pathlib import Path
    from unittest.mock import Mock

    import boto3

    from packages.tools.ci import lifecycle, rollout
    from packages.tools.testing import type_detection

    sha = "a" * 40
    checks = ["入口", "公開承認", "閲覧承認", "実ナビ", "失効", "別タブ"]
    native_checks = [*checks, "表計算の公開値・集計・棒グラフ・版指定の失効"]
    assert lifecycle.verify({"sha": sha, "checks": native_checks}, sha, native=True) == sha
    with expected_error(ValueError):
        lifecycle.verify({"sha": sha, "checks": checks}, sha, native=True)
    for invalid in (
        {"sha": "b" * 40, "checks": checks},
        {"sha": sha, "checks": checks[:-1]},
        {"sha": sha, "checks": checks + ["入口"]},
    ):
        with expected_error(ValueError):
            lifecycle.verify(invalid, sha)
    outputs = {
        "TestIdentityFunction": "identity-fixture",
        "TestDataCleanupFunction": "cleanup-fixture",
        "PortalUrl": "https://example.invalid",
        "OriginUrl": "https://origin.example.invalid",
    }
    diagnostic = tmp_path / "diagnostics"
    diagnostic.mkdir()
    for key, value in {
        "GITHUB_RUN_ID": "12",
        "GITHUB_RUN_ATTEMPT": "2",
        "GITHUB_SHA": sha,
        "DIAGNOSTICS": str(diagnostic),
        "GITHUB_OUTPUT": str(tmp_path / "github-output"),
    }.items():
        monkeypatch.setenv(key, value)
    client = Mock()
    calls = []
    accounts = {}
    counter = 0
    mode = "normal"

    def invoke(**kwargs):
        nonlocal counter
        payload = json.loads(kwargs["Payload"])
        calls.append((kwargs["FunctionName"], payload))
        if kwargs["FunctionName"] == outputs["TestDataCleanupFunction"]:
            assert set(payload["users"]) == {a["username"] for a in accounts.values()}
            assert payload["marker"].startswith("FT-")
            if mode in ("cleanup_fail", "dual_fail"):
                return {"FunctionError": "Unhandled"}
            result = {"removed": mode != "cleanup_empty"}
            if payload.get("native"):
                result["native_revisions"] = ("b" if mode == "cleanup_wrong" else "a") * 64
            return {"Payload": io.StringIO(json.dumps(result))}
        run = payload["run"]
        if payload["action"] == "create":
            if mode == "create_fail" and counter % 2 == 1:
                return {"FunctionError": "Unhandled"}
            counter += 1
            account = {
                "id": str(counter),
                "username": f"fixture-{counter}@example.invalid",
                "password": "synthetic",
            }
            accounts[run] = account
            return {"Payload": io.StringIO(json.dumps(account))}
        assert payload["id"] == accounts.pop(run)["id"]
        return {"Payload": io.StringIO(json.dumps({"removed": mode != "user_empty"}))}

    client.invoke.side_effect = invoke

    def node(command, **kwargs):
        assert command == ["node", "tests/e2e/lifecycle.cjs"]
        config = json.loads(kwargs["input"])
        assert (
            config["sha"] == sha
            and config["portal"] == outputs["PortalUrl"]
            and config["origin"] == outputs["OriginUrl"]
        )
        assert len(config["accounts"]) == 3 and len({a["id"] for a in config["accounts"]}) == 3
        assert kwargs["check"] and kwargs["text"] and kwargs["timeout"] == 360
        if mode in ("node_fail", "dual_fail"):
            raise subprocess.CalledProcessError(1, command)
        assert config["native"] is lifecycle.native_required()
        observed = {"sha": sha, "checks": native_checks if config["native"] else checks}
        if config["native"] and mode != "missing_revisions":
            observed["native_revisions"] = "a" * 64
        return subprocess.CompletedProcess(command, 0, stdout=json.dumps(observed))

    monkeypatch.setattr(subprocess, "run", node)
    assert lifecycle.run(outputs, client, sha) == sha and not accounts
    assert [p["action"] for name, p in calls if name == outputs["TestIdentityFunction"]] == ["create"] * 3 + [
        "remove"
    ] * 3
    assert json.loads((diagnostic / "片付け.json").read_text())["status"] == "成功"
    for mode, error in (
        ("node_fail", subprocess.CalledProcessError),
        ("cleanup_fail", RuntimeError),
        ("dual_fail", subprocess.CalledProcessError),
        ("create_fail", RuntimeError),
    ):
        counter = 0
        calls.clear()
        with expected_error(error):
            lifecycle.run(outputs, client, sha)
        assert not accounts
        assert json.loads((diagnostic / "片付け.json").read_text())["status"] == (
            "失敗" if mode in ("cleanup_fail", "dual_fail") else "成功"
        )
        assert json.loads((diagnostic / "利用者準備.json").read_text())["status"] == (
            "失敗" if mode == "create_fail" else "成功"
        )
    with monkeypatch.context() as live:
        live.setattr(lifecycle, "native_required", lambda: True)
        live.setattr("packages.infra.approval_graph_floor.deployment_identity", lambda: {"sha": sha})
        saved = tmp_path / "lifecycle.json"
        for mode, error in (
            ("missing_revisions", ValueError),
            ("cleanup_wrong", RuntimeError),
            ("cleanup_empty", RuntimeError),
            ("user_empty", RuntimeError),
        ):
            with expected_error(error):
                lifecycle.run(outputs, client, sha, receipt=saved)
            assert not saved.exists() and not accounts
        mode = "normal"
        assert lifecycle.run(outputs, client, sha, receipt=saved) == sha
        assert json.loads(saved.read_text()) == {
            "deployment": {"sha": sha},
            "sha": sha,
            "checks": native_checks,
            "native_revisions": "a" * 64,
            "users_removed": 3,
            "data_removed": True,
        }
    mode = "normal"
    counter = 0
    file = tmp_path / "outputs.json"
    file.write_text(json.dumps({"Fumitsugi": outputs}))
    monkeypatch.setattr(boto3, "client", lambda name: client)
    monkeypatch.setattr(sys, "argv", ["lifecycle", str(file)])
    runpy.run_module("packages.tools.ci.lifecycle", run_name="__main__")
    assert (tmp_path / "github-output").read_text() == f"lifecycle_sha={sha}\n" and not accounts
    monkeypatch.delenv("DIAGNOSTICS")
    lifecycle.diagnostic("test", "success", 0)
    monkeypatch.setenv("DIAGNOSTICS", str(tmp_path / "absent-folder"))
    lifecycle.diagnostic("test", "fail", 0)
    assert "工程の保存に失敗" in capsys.readouterr().err

    out = tmp_path / "handoff"
    out.mkdir()
    monkeypatch.setenv("VERIFIED_COMMIT", sha)
    rollout.handoff(out)
    raw = (out / "quality-gates.md").read_text()
    assert "G6" in raw and f"/blob/{sha}/" in raw and "共同床" in raw and "旧非対応API" in raw
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("VERIFIED_COMMIT")
    runpy.run_module("packages.tools.ci.rollout", run_name="__main__")
    assert "/blob/main/" in Path("build/evidence/quality-gates.md").read_text()

    # The two checker protocols are tested here; the actual executable test remains separately selected.
    root = tmp_path / "types"
    root.mkdir()
    mode = "valid"

    def fake_checker(command, **kwargs):
        assert kwargs["capture_output"] and kwargs["text"] and kwargs["timeout"] == 120
        target = Path(command[-1])
        assert len(list(target.glob("*.py"))) == 8
        files = ["typed_argument", "typed_result", "inferred_attribute"]
        if mode == "false_positive":
            files.append("typed_valid")
        if mode == "missing":
            files.remove("typed_result")
        if mode == "other_line":
            files.append("typed_attribute")
        if mode == "unknown":
            files.append("unregistered")
        if mode == "crash":
            return subprocess.CompletedProcess(command, 2, stdout="", stderr="fixture crash")
        if "pyright" in command[0]:
            data = {
                "generalDiagnostics": [
                    {
                        "file": str(target / (name + ".py")),
                        "severity": "error",
                        "range": {
                            "start": {
                                "line": 0 if name == "typed_attribute" else 4 if name.startswith("inferred") else 3
                            }
                        },
                    }
                    for name in files
                ]
            }
            data["generalDiagnostics"].append({"severity": "warning"})
        else:
            data = [
                {
                    "location": {
                        "path": str(target / (name + ".py")),
                        "positions": {
                            "begin": {
                                "line": 1 if name == "typed_attribute" else 5 if name.startswith("inferred") else 4
                            }
                        },
                    }
                }
                for name in files
            ]
        return subprocess.CompletedProcess(command, 1, stdout=json.dumps(data), stderr="")

    monkeypatch.setattr(subprocess, "run", fake_checker)
    assert type_detection.compare(root) == dict.fromkeys(
        ("Pyright", "ty"), ["inferred_attribute", "typed_argument", "typed_result"]
    )
    for mode, match, error in [
        ("false_positive", "正常例", ValueError),
        ("missing", "見逃", ValueError),
        ("other_line", "比較対象外", ValueError),
        ("unknown", "比較対象外", ValueError),
        ("crash", "起動", RuntimeError),
    ]:
        with expected_error(error, match=match):
            type_detection.compare(root)
    mode = "valid"
    summary = tmp_path / "type-summary"
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary))
    type_detection.main()
    assert "Pyright" in summary.read_text() and "未検出" in summary.read_text() and "ty" in summary.read_text()
    monkeypatch.delenv("GITHUB_STEP_SUMMARY")
    runpy.run_module("packages.tools.testing.type_detection", run_name="__main__")
    assert "| ty |" in capsys.readouterr().out


def test_quint_and_dependency_execution_unit(tmp_path, monkeypatch, expected_error, capsys):
    """全形式シャード・実装観測の版固定、固定依存監査の入力と取得失敗の拒否を独立した実ファイルと実行境界で検査する。"""
    import runpy
    import subprocess
    import sys
    from pathlib import Path
    from xml.etree import ElementTree as ET

    from packages.tools.ci import browser_download, dependencies, quint_checks
    from packages.tools.testing.condition_results import CHECKS, check_inventory
    from packages.tools.testing.storage_inventory import FORMAL

    source = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    monkeypatch.setenv("VERIFIED_COMMIT", source)
    models = sorted(Path("tests/formal").glob("*.qnt"))
    expected = {name: {test for model, _, test, _, _ in FORMAL.values() if name.name == model} for name in models}
    real_run = subprocess.run
    failure = None
    calls = []

    def run(args, **kwargs):
        if args[0] == "git":
            return real_run(args, **kwargs)
        if args[0] == sys.executable:
            assert args[:4] == [sys.executable, "-m", "pytest", "-q"] and kwargs["check"]
            target = Path(args[4].split("=")[1])
            assert args[5:] == quint_checks.implementation_nodes()
            suite = ET.Element("testsuite")
            for node in args[5:]:
                case = ET.SubElement(suite, "testcase")
                props = ET.SubElement(case, "properties")
                ET.SubElement(props, "property", name="nodeid", value=node)
                for kind, points in check_inventory(node, {}).items():
                    for line in points:
                        ET.SubElement(props, "property", name=CHECKS[kind], value=str(line))
            ET.ElementTree(suite).write(target)
            return subprocess.CompletedProcess(args, 0)
        assert args[0] == "quint-fixture"
        name = Path(args[2])
        assert name in expected
        calls.append((args[1], name))
        if args[1] == "run":
            assert args[3:] == ["--invariant=safe", "--max-steps=16", "--max-samples=1000", "--seed=42"]
            return subprocess.CompletedProcess(args, 1 if failure == "run" else 0)
        assert args[1] == "test" and kwargs["capture_output"] and kwargs["text"] and not kwargs["check"]
        stdout = "\n".join(f"ok {name} passed 1 test(s)" for name in expected[name])
        return subprocess.CompletedProcess(
            args,
            1 if failure == "test" else 0,
            stdout=stdout + "\n",
            stderr="fixture diagnostic" if failure else "",
        )

    monkeypatch.setattr(subprocess, "run", run)
    report = quint_checks.run_all(models, "quint-fixture", 2)
    assert report["sha"] == source and len(calls) == 2 * len(models) and len(report["shards"]) == len(models)
    assert report["storage"]["verified"].keys() == FORMAL.keys()
    for failure in ("test", "run"):
        with expected_error(ValueError, match="完走"):
            quint_checks.run_all(models, "quint-fixture", 1)
    failure = None
    # Actual implementation-binding extraction consumes the generated XML. The subprocess is a fixture, not a proof run.
    # Keep any preceding evidence immutable; test the execution path in a temporary checkout with the same fixture sources.
    work = tmp_path / "work"
    work.mkdir()
    old_cwd = Path.cwd()
    import shutil

    (work / "tests/formal").mkdir(parents=True)
    for model in models:
        shutil.copyfile(model, work / model)
    for _, _, _, filename, _ in FORMAL.values():
        target = work / filename
        target.parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(filename, target)
    # Git HEAD identity is a controlled subprocess boundary for this test only; actual artifacts are not published.
    real_check = subprocess.check_output
    heads = [source]

    def check(args, **kwargs):
        if args == ["git", "rev-parse", "HEAD"]:
            return heads[-1] + "\n"
        return real_check(args, **kwargs)

    monkeypatch.setattr(subprocess, "check_output", check)
    monkeypatch.chdir(work)
    result = quint_checks.run_implementation()
    assert result["sha"] == source and set(result["tests"]) == set(quint_checks.implementation_nodes())
    assert Path("build/model-storage-binding.json").is_file()
    monkeypatch.setenv("VERIFIED_COMMIT", "b" * 40)
    with expected_error(ValueError, match="SHA"):
        quint_checks.run_implementation()
    monkeypatch.setenv("VERIFIED_COMMIT", source)
    monkeypatch.setattr(sys, "argv", ["quint_checks", "--implementation-only"])
    with expected_error(SystemExit) as stopped:
        runpy.run_module("packages.tools.ci.quint_checks", run_name="__main__")
    assert stopped.value.code == 0
    for argv in (["quint_checks", "--implementation-only", "quint-fixture"], ["quint_checks"]):
        monkeypatch.setattr(sys, "argv", argv)
        with expected_error(SystemExit) as stopped:
            runpy.run_module("packages.tools.ci.quint_checks", run_name="__main__")
        assert stopped.value.code == 2
    monkeypatch.chdir(old_cwd)
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(tmp_path / "summary"))
    monkeypatch.setattr(sys, "argv", ["quint_checks", "quint-fixture", "--compare"])
    runpy.run_module("packages.tools.ci.quint_checks", run_name="__main__")
    assert "逐次" in (tmp_path / "summary").read_text() and "並列" in (tmp_path / "summary").read_text()
    assert "並列" in capsys.readouterr().out

    lock = '[[package]]\nname="example"\nversion="1.0"\n'
    assert dependencies.scope(lock, "# comment\n\nexample==1.0") == {"example": "1.0"}
    for invalid in (
        "example>=1.0",
        "example @ https://example.invalid",
        "example==2.0",
        "example==1.0\nexample==1.0",
        "",
    ):
        with expected_error(dependencies.AuditInputError):
            dependencies.scope(lock, invalid)
    for invalid in (
        {"dependencies": None},
        {"dependencies": [1]},
        {"dependencies": [{"name": "example", "version": None, "vulns": []}]},
        {"dependencies": [{"name": "example", "version": "1.0", "vulns": [{"id": "bad id", "fix_versions": []}]}]},
    ):
        with expected_error(dependencies.AuditInputError):
            dependencies.findings(invalid, {"example": "1.0"})
    assert dependencies.findings(
        {"dependencies": [{"name": "example", "version": "1.0", "vulns": []}]}, {"example": "1.0"}
    ) == [{"name": "example", "version": "1.0", "vulns": []}]
    browser_calls = []

    def browser(command, *, report):
        browser_calls.append((command, report))

    monkeypatch.setattr(browser_download, "browser", browser)
    monkeypatch.setattr(
        sys,
        "argv",
        ["dependencies", "/fixture/node_modules/.bin/playwright", "install", "chromium", "--with-deps"],
    )
    monkeypatch.setenv("BROWSER_DOWNLOAD_REPORT", str(tmp_path / "browser.json"))
    runpy.run_module("packages.tools.ci.dependencies", run_name="__main__")
    monkeypatch.delenv("BROWSER_DOWNLOAD_REPORT")
    runpy.run_module("packages.tools.ci.dependencies", run_name="__main__")
    assert browser_calls == [(sys.argv[1:], tmp_path / "browser.json"), (sys.argv[1:], None)]


def test_encoder_builder_unit(tmp_path, monkeypatch, expected_error):
    """検索モデルの配布を固定ロック・取得元とバイト指紋で照合し、誤取得やサイズ超過を独立した資材で拒否する。"""
    import subprocess
    from hashlib import sha256
    from pathlib import Path

    from packages.tools import build_encoder

    root = tmp_path / "encoder"
    root.mkdir()
    (root / "handler.py").write_text("def handler(event, context): return event")
    target = tmp_path / "target"
    assets = {
        "model.onnx": b"fixture-weights",
        "tokenizer.json": b"fixture-tokenizer",
        "test-only.bin": b"fixture-no-hash",
    }
    configured = [
        (
            "fixture/repo",
            "abc123",
            f"models/{name}",
            name,
            sha256(value).hexdigest() if not name.startswith("test-only") else None,
        )
        for name, value in assets.items()
    ]
    monkeypatch.setattr(build_encoder, "PACKAGE", root)
    monkeypatch.setattr(build_encoder, "TARGET", target)
    monkeypatch.setattr(build_encoder, "ASSETS", configured)
    calls = []
    mode = "normal"

    def command(args, **kwargs):
        assert kwargs["check"]
        calls.append(args)
        if args[:2] == ["uv", "export"]:
            assert "--locked" in args and "--no-dev" in args and "--no-emit-project" in args
            assert args[args.index("--project") + 1] == str(root)
            assert [args[i + 1] for i, arg in enumerate(args) if arg == "--no-emit-package"] == [
                "boto3",
                "botocore",
                "s3transfer",
            ]
            Path(args[-1]).write_text("fixture-package==1.0 --hash=sha256:" + "a" * 64)
        elif args[:3] == ["uv", "pip", "install"]:
            assert (
                "--require-hashes" in args
                and "--no-deps" in args
                and args[args.index("--only-binary") + 1] == ":all:"
            )
            assert args[args.index("--python-platform") + 1] == "x86_64-manylinux_2_34"
            assert args[args.index("--python-version") + 1] == "3.14" and args[args.index("--target") + 1] == str(
                target
            )
            assert "fixture-package" in Path(args[-1]).read_text()
            if mode == "oversize":
                with (target / "sparse-fixture").open("wb") as file:
                    file.truncate(251 * 1024**2)
        else:
            assert args[:4] == ["curl", "-fsSL", "--retry", "3"]
            path = Path(args[args.index("-o") + 1])
            assert args[-1] == f"https://huggingface.co/fixture/repo/resolve/abc123/models/{path.name}"
            if mode == "fetch-failure":
                raise subprocess.CalledProcessError(1, args)
            path.write_bytes(b"wrong" if mode == "corrupt" else assets[path.name])
        return subprocess.CompletedProcess(args, 0)

    monkeypatch.setattr(subprocess, "run", command)
    build_encoder.build()
    assert {p.name: p.read_bytes() for p in target.iterdir()} == assets | {
        "handler.py": (root / "handler.py").read_bytes()
    }
    assert len(calls) == 5
    mode = "corrupt"
    with expected_error(ValueError, match="ハッシュ"):
        build_encoder.build()
    mode = "fetch-failure"
    with expected_error(subprocess.CalledProcessError):
        build_encoder.build()
    mode = "oversize"
    with expected_error(ValueError, match="上限"):
        build_encoder.build()
    assert (target / "sparse-fixture").stat().st_size == 251 * 1024**2
    (target / "sparse-fixture").unlink()


def test_cli_build_receipt_orchestration_unit(tmp_path, monkeypatch, expected_error, capsys, coverage_samples):
    """Gitの実CLI正常・拒否・局面別測定の受領と画面配布の再生成、異なるソースの誤採用を独立単体で検査する。"""
    import json
    import runpy
    import subprocess
    import sys
    from pathlib import Path

    from packages.tools.build_frontend import BUNDLES, DIST, SOURCE
    from packages.tools.ci import provenance
    from packages.tools.testing import frontend_build_coverage as frontend
    from packages.tools.testing import tools_cli_coverage as cli

    checkout = Path.cwd()
    source = {"sha": subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip(), "run": "fixture"}
    # Real local Git CLI, executed in a disposable index and measured child source. No remote Git or prior-version checkout.
    directory = tmp_path / "text"
    directory.mkdir()
    (directory / "coverage.ini").write_text("[run]\nbranch=True\n")
    observed = cli.text_cases(checkout, directory)
    assert observed == {
        key: {"status": status, "diagnostics": sorted(reasons)}
        for key, (status, reasons) in cli.TEXT_CASES.items()
    }
    targets = dict.fromkeys(cli.TEXT_CASES, cli.TEXT)
    actual = cli.stage_details(checkout, directory, targets)
    assert cli.aggregate(actual, {"line": 90, "branch": 85}, targets)[cli.TEXT]["line"]["covered"] > 0
    with expected_error(ValueError, match="計測ファイル"):
        cli.stage_details(checkout, directory, {"missing": cli.TEXT})
    with expected_error(ValueError, match="別ソース"):
        cli.stage_details(checkout, directory, {"text-checkout": cli.VERSION})
    text_receipt = directory / "text-checkout"
    original = text_receipt.read_bytes()
    text_receipt.unlink()
    with expected_error(ValueError, match="計測ファイル"):
        cli.stage_details(checkout, directory, targets)
    text_receipt.write_bytes(original)
    # Same source/context using synthetic coverage details only, for producer orchestration.
    fixture = tmp_path / "checkout"
    fixture.mkdir()
    (fixture / "pyproject.toml").write_text("[tool.fumitsugi.coverage]\nline=90\nbranch=85\n")
    stages = {}

    def stage_map(items):
        result = {}
        for context, target in items.items():
            row = coverage_samples(
                {"num_statements": 100, "num_branches": 100, "covered_lines": 90, "covered_branches": 85}
            )
            row["contexts"] = {str(line): [context] for line in row["executed_lines"]}
            result[context] = {"meta": {"branch_coverage": True}, "files": {target: row}}
        return result

    stages = stage_map(cli.TARGETS)
    texts = observed
    version = {
        "previous": source["sha"],
        "current": source["sha"],
        "revisions": 3,
        "sequence": 7,
        "attachment": "verified",
    }
    real_run = subprocess.run

    def run(args, **kwargs):
        if args[0] == "git":
            return subprocess.CompletedProcess(args, 0)
        assert (
            "packages.tools.testing.version_compatibility" in args and kwargs["check"] and kwargs["timeout"] == 360
        )
        return subprocess.CompletedProcess(args, 0, stdout=json.dumps(version))

    monkeypatch.setattr(subprocess, "run", run)
    monkeypatch.setattr(cli, "git", lambda root, *args: source["sha"])
    monkeypatch.setattr(cli, "hashes", lambda *args: {"fixture": "a" * 64})
    monkeypatch.setattr(cli, "text_cases", lambda *args: texts)
    monkeypatch.setattr(cli, "stage_details", lambda *args: stages)
    record = cli.measure(source["sha"], fixture, source, 1)
    assert (
        record["source"] == source
        and record["version"] == version
        and record["text"] == texts
        and record["stages"] == stages
    )
    verdict = cli.verify_receipt(record, fixture, source, 1)
    assert "90 / 100" in "\n".join(cli.summary(verdict))
    with expected_error(ValueError, match="比較元"):
        cli.verify_receipt(record | {"base": "invalid"}, fixture, source, 1)
    with expected_error(ValueError, match="試行"):
        cli.verify_receipt(record, fixture, source, 2)
    with expected_error(ValueError, match="入力ハッシュ"):
        cli.verify_receipt(record | {"hashes": {}}, fixture, source, 1)
    # main() itself is exercised with its I/O boundaries; the delegated real CLI already has separate proof.
    monkeypatch.chdir(fixture)
    monkeypatch.setattr(cli, "identity", lambda: source)
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "1")
    monkeypatch.setattr(
        sys, "argv", ["tools_cli_coverage", "--base", source["sha"], "--report", str(tmp_path / "report.json")]
    )
    cli.main()
    assert json.loads((tmp_path / "report.json").read_text()) == record
    monkeypatch.setattr(
        sys, "argv", ["tools_cli_coverage", "--report", str(tmp_path / "report.json"), "--check-attempt", "1"]
    )
    cli.main()
    monkeypatch.setattr(
        sys, "argv", ["tools_cli_coverage", "--report", str(tmp_path / "report.json"), "--check-attempt", "2"]
    )
    with expected_error(ValueError, match="試行"):
        cli.main()
    # Restore actual hashing function and ensure main module branch via runpy with genuine CLI --check-attempt restriction.
    monkeypatch.setattr(provenance, "identity", lambda: source)
    with expected_error(ValueError, match="試行"):
        runpy.run_module("packages.tools.testing.tools_cli_coverage", run_name="__main__")
    monkeypatch.setattr(subprocess, "run", real_run)

    # Frontend fixture preparation uses fixed-format local dummy assets and exact expected failing contexts.
    vendor = fixture / "build/vendor"
    vendor.mkdir(parents=True)
    for name in BUNDLES:
        (vendor / (name + ".tgz")).write_bytes(name.encode())
    (fixture / "build/evidence/screenshots/guide-images").mkdir(parents=True)
    (fixture / "build/evidence/screenshots/guide-images/sample").write_bytes(b"fixture")
    (fixture / "build/guide-scenes").mkdir()
    (fixture / "build/guide-scenes/sample.json").write_text("{}")
    directory = tmp_path / "frontend"
    directory.mkdir()
    child_stages = stage_map(frontend.TARGETS)
    invocations = []
    mode = "normal"

    def child(args, **kwargs):
        context = next(x.split("=")[1] for x in args if x.startswith("--context="))
        run_root = kwargs["cwd"]
        assert kwargs["timeout"] == 90 and kwargs["text"] and kwargs["capture_output"]
        invocations.append(context)
        reason = frontend.NEGATIVE.get(context)
        if context == "frontend-bundle":
            assert (run_root / "build/vendor/pyscript.tgz").read_bytes() == "破損".encode()
        if context == "frontend-public":
            assert not (run_root / "packages/frontend/public/ui.css").exists()
        if context == "frontend-incomplete":
            assert not (run_root / SOURCE / "helper.py").exists()
        if context == "frontend-reserved":
            assert (run_root / SOURCE / "editor_contract.py").exists()
        if context == "frontend-link":
            assert (run_root / SOURCE / "link.py").is_symlink()
        if context == "frontend-difference":
            assert (run_root / DIST / "old.txt").is_file()
            assert (run_root / "build/guide-scenes/sample.json").read_text() == "{}"
        if context == "frontend-replace":
            (run_root / DIST / "old.txt").unlink()
            (run_root / DIST / "app.py").write_text("fixture")
        if mode != "no-data":
            Path(next(x.split("=")[1] for x in args if x.startswith("--data-file="))).write_text(
                "synthetic coverage data"
            )
        return subprocess.CompletedProcess(
            args,
            2 if mode == "wrong-exit" else int(reason is not None),
            stdout="",
            stderr="ValueError: " + reason if reason else "",
        )

    monkeypatch.setattr(subprocess, "run", child)
    frontend.invoke("frontend-build", fixture, fixture, directory, source, 1)
    frontend.invoke("frontend-reproduce", fixture, fixture, directory, source, 1, reproduce=True)
    frontend.fixture_cases(fixture, directory, source, 1)
    assert set(invocations) == set(frontend.TARGETS)
    for mode in ("wrong-exit", "no-data"):
        (directory / "frontend-build").unlink(missing_ok=True)
        with expected_error(ValueError):
            frontend.invoke("frontend-build", fixture, fixture, directory, source, 1)
    mode = "normal"
    monkeypatch.setattr(frontend, "stage_details", lambda *args: child_stages)
    monkeypatch.setattr(frontend, "hashes", lambda *args: {"fixture": "a" * 64})
    manifest = json.dumps({"sha": source["sha"], "files": {"app.py": "fixture"}}).encode()
    (fixture / "build/frontend.json").write_bytes(manifest)
    receipt = frontend.receipt(fixture, directory, source, 1, manifest)
    assert frontend.verify_receipt(receipt, fixture, source, manifest)["branch"]["covered"] == 85
    with expected_error(ValueError, match="ハッシュ"):
        frontend.verify_receipt(receipt | {"frontend_sha256": "bad"}, fixture, source)
    with expected_error(ValueError, match="試行"):
        frontend.verify_receipt(receipt | {"attempt": 0}, fixture, source)
    cli_directory = tmp_path / "cli-front"
    monkeypatch.setattr(frontend, "identity", lambda: source)
    for action in ("build", "reproduce", "finalize"):
        monkeypatch.setattr(sys, "argv", ["frontend_build_coverage", action, str(cli_directory)])
        frontend.main()
    assert json.loads(frontend.REPORT.read_text())["coverage"] == receipt["coverage"]
    # runpy imports the original shared reader, so explicitly bring the synthetic boundary through this module invocation.
    monkeypatch.setattr(cli, "stage_details", lambda *args: child_stages)
    monkeypatch.setattr(sys, "argv", ["frontend_build_coverage", "build", str(tmp_path / "another-build")])
    runpy.run_module("packages.tools.testing.frontend_build_coverage", run_name="__main__")
    assert (tmp_path / "another-build" / "frontend-build.receipt.json").is_file()


def test_lambda_builder_receipt_unit(tmp_path, monkeypatch, expected_error, coverage_samples):
    """Lambda生成計測のGit正本・単体・再生成・出力指紋を分離し、余剰資材・誤った版・失敗ケース・上書きを拒否する。"""
    import json
    import runpy
    import subprocess
    import sys
    from pathlib import Path
    from xml.etree import ElementTree as ET
    from zipfile import ZipFile, ZipInfo

    from packages.tools.testing import lambda_build_coverage as build

    root = tmp_path / "fixture"
    root.mkdir()
    files = {
        build.ENTRY: "from pathlib import Path\n",
        "pyproject.toml": "[tool.fumitsugi.coverage]\nline=90\nbranch=85\n",
        "uv.lock": "version = 1\n",
    }
    files.update({name + "/module.py": "value = 1\n" for name in build.RUNTIME})
    for name, raw in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(raw)

    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()

    git("init", "-q")
    git("add", ".")
    git("-c", "user.name=Fixture", "-c", "user.email=synthetic@example.invalid", "commit", "-qm", "fixture")
    stage = tmp_path / "source"
    stage.mkdir()
    revision, inventory = build.inputs(root, stage)
    assert revision == git("rev-parse", "HEAD") and set(inventory) == set(files)
    assert all((stage / name).read_text() == raw for name, raw in files.items())
    assert inventory[build.ENTRY]["role"] == "測定" and inventory["uv.lock"]["role"] == "ビルド設定・依存ロック"
    # Committed unsafe/generated input must be rejected, not simply excluded from the denominator.
    entry = root / build.ENTRY
    original = entry.read_text()
    entry.write_text("import requests\n")
    git("add", build.ENTRY)
    git("-c", "user.name=Fixture", "-c", "user.email=synthetic@example.invalid", "commit", "-qm", "unsafe")
    with expected_error(ValueError, match="生成コードの境界"):
        build.inputs(root)
    entry.write_text(original)
    git("add", build.ENTRY)
    git("-c", "user.name=Fixture", "-c", "user.email=synthetic@example.invalid", "commit", "-qm", "restored")
    revision, inventory = build.inputs(root)
    limits = {"line": 90, "branch": 85}
    coverage = {
        "meta": {"branch_coverage": True},
        "files": {
            build.ENTRY: coverage_samples(
                dict(num_statements=100, num_branches=100, covered_lines=95, covered_branches=90)
            )
        },
    }
    counts = build.classify(coverage, limits)
    assert counts["line"]["covered"] == 95 and counts["branch"]["covered"] == 90
    with expected_error(ValueError, match="分岐測定"):
        build.classify(coverage | {"meta": {}}, limits)
    zero = deepcopy(coverage)
    zero["files"][build.ENTRY] = coverage_samples(
        dict(num_statements=100, num_branches=0, covered_lines=95, covered_branches=0)
    )
    with expected_error(ValueError, match="分母"):
        build.classify(zero, limits)

    # Real local input/output file copies and ZIP parsing; the child process is synthetic, not an actual build receipt.
    real_run = subprocess.run
    mode = "normal"
    calls = []

    def run(args, **kwargs):
        if args[0] == "git":
            return real_run(args, **kwargs)
        calls.append(args)
        if "pytest" in args:
            assert all(f"{build.SUITE}::{case}" in args for case in build.CASES)
            data = Path(next(a.split(":", 1)[1] for a in args if a.startswith("--cov-report=json:")))
            xml = Path(next(a.split("=", 1)[1] for a in args if a.startswith("--junitxml=")))
            data.write_text(json.dumps(coverage))
            suite = ET.Element("testsuite")
            for case in build.CASES:
                row = ET.SubElement(suite, "testcase", name=case)
                if mode == "unit-failed":
                    ET.SubElement(row, "failure")
            if mode == "unit-incomplete":
                suite.remove(suite[-1])
            ET.ElementTree(suite).write(xml)
            return subprocess.CompletedProcess(args, 0)
        if "json" in args:
            Path(args[-1]).write_text(json.dumps(coverage))
            return subprocess.CompletedProcess(args, 0)
        if "-I" in args:
            assert args[1:5] == ["-I", "-S", "-B", "-c"]
            assert kwargs["env"] == {"AWS_EC2_METADATA_DISABLED": "true"}
            assert (kwargs["cwd"] / "task/packages").is_dir()
            assert (kwargs["cwd"] / "python/certifi/cacert.pem").exists()
            record = {
                "module": "task/packages/backend/src/api.py",
                "driver": "python/psycopg/__init__.py",
                "origin": 403,
                "anonymous": 401,
                "routes": 59,
                "office": ["post"],
            }
            if mode == "route":
                record["routes"] = 58
            if mode == "office":
                record["office"] = ["get"]
            return subprocess.CompletedProcess(
                args,
                int(mode == "missing-code"),
                stdout=json.dumps(record) if mode != "empty" else "",
                stderr="missing",
            )
        assert "-m" in args and "packages.tools.build_lambda" in args and "--branch" in args

        stage = kwargs["cwd"]
        payload = stage / "build/lambda"
        payload.mkdir(parents=True, exist_ok=True)
        for name in files:
            if name.startswith(build.RUNTIME):
                path = payload / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(files[name])
        if mode == "extra-module":
            (payload / "packages/agent/src/extra.py").write_text("unexpected")
        layer = stage / "build/dsql-layer.zip"
        with ZipFile(layer, "w") as archive:
            name = "python/certifi/cacert.pem" if mode != "no-ca" else "invalid.txt"
            archive.writestr(ZipInfo(name), "fixture-ca")
            if mode == "changed" and "--check-rebuild" in args:
                archive.writestr(ZipInfo("other"), "changed")
        digest = build.sha(layer.read_bytes())
        stdout = f"DSQL Layer SHA-256: {digest}\n" if "--check-rebuild" in args or mode == "early-result" else ""
        if mode == "missing-result":
            stdout = ""
        return subprocess.CompletedProcess(args, 0, stdout=stdout)

    monkeypatch.setattr(subprocess, "run", run)
    work = tmp_path / "work"
    work.mkdir()
    assert build.unit(root, work) == coverage
    for mode in ("unit-failed", "unit-incomplete"):
        with expected_error(ValueError, match="単体実行"):
            build.unit(root, work)
    mode = "normal"
    details, outputs = build.actual(stage, work, inventory)
    assert details == coverage and outputs["layer_members"] == 1 and outputs["modules"] == 4
    assert outputs["boot"]["anonymous"] == 401 and outputs["boot"]["office"] == ["post"]
    assert sum("-I" in cmd for cmd in calls) == 2
    for defect, reason in [
        ("missing-code", "起動失敗"),
        ("empty", "起動失敗"),
        ("route", "起動経路"),
        ("office", "起動経路"),
    ]:
        mode = defect
        with expected_error(ValueError, match=reason):
            build.actual(stage, work, inventory)
    with ZipFile(stage / "build/dsql-layer.zip") as archive:
        assert archive.infolist()[0].date_time == (1980, 1, 1, 0, 0, 0)
    for mode, match in [
        ("extra-module", "配布在庫"),
        ("no-ca", "Layerの内容"),
        ("early-result", "通常ビルド"),
        ("changed", "一致しません"),
        ("missing-result", "一致しません"),
    ]:
        with expected_error(ValueError, match=match):
            build.actual(stage, work, inventory)
        (stage / "build/lambda/packages/agent/src/extra.py").unlink(missing_ok=True)
    mode = "normal"
    details, outputs = build.actual(stage, work, inventory)
    package = tmp_path / "installed"
    package.mkdir()
    build.install_build(stage, package, outputs)
    assert (package / "build/dsql-layer.zip").read_bytes() == (stage / "build/dsql-layer.zip").read_bytes()
    with expected_error(ValueError, match="上書き"):
        build.install_build(stage, package, outputs)
    wrong = tmp_path / "wrong"
    wrong.mkdir()
    with expected_error(ValueError, match="入力Layer"):
        build.install_build(stage, wrong, outputs | {"layer_sha256": "a" * 64})
    # Run the real entry point with the committed tiny source and simulated subprocesses.
    monkeypatch.chdir(root)
    report = tmp_path / "receipt.json"
    monkeypatch.setattr(sys, "argv", ["lambda_build_coverage", str(report), "--install-build"])
    with expected_error(SystemExit) as stopped:
        runpy.run_module("packages.tools.testing.lambda_build_coverage", run_name="__main__")
    assert stopped.value.code == 0
    receipt = json.loads(report.read_text())
    assert receipt["source"] == revision and receipt["unit"]["coverage"] == receipt["build"]["coverage"] == counts
    # Remove the generated output from this temporary repo only, before comparing the committed source.
    build.verify_checkout_receipt(root, receipt, revision)
    with expected_error(ValueError, match="同じSHA"):
        build.verify_checkout_receipt(root, receipt, "b" * 40)
    for invalid in (receipt | {"outputs": {}}, receipt | {"unit": receipt["unit"] | {"cases": []}}):
        with expected_error(ValueError):
            build.verify_receipt(invalid, inventory, revision, limits)


def test_capacity_inventory_independent_unit(tmp_path, monkeypatch, expected_error):
    """CDK用途・保持タグ・実ZIP展開量と資源上限を独立した合成資材で照合し、未取得実績と偽の余裕を区別する。"""
    import json
    import runpy
    import shutil
    from zipfile import ZipFile, ZipInfo

    from packages.tools.ci import capacity, provenance
    from tests.distribution_fixtures import capacity_evidence

    source = {"sha": "a" * 40}
    record = capacity_evidence(tmp_path, source)
    directory = tmp_path / "capacity-fixture"
    template_path = tmp_path / capacity.TEMPLATE
    template = json.loads(template_path.read_text())
    assets = capacity.asset_index(directory)
    assert capacity.validate_report(template, record, source, capacity.sha_file(template_path)) == record
    with expected_error(ValueError, match="一致しません"):
        capacity.validate_report(template, record | {"source": {}}, source, record["template_sha256"])
    for key, value in [("DeletionPolicy", "Delete"), ("UpdateReplacePolicy", "Delete"), ("Type", "Other")]:
        wrong = deepcopy(template)
        wrong["Resources"]["Documents7E5B2978"][key] = value
        with expected_error(ValueError, match="保持方針"):
            capacity.retained_resources(wrong)
    assert capacity.ownership({"Type": "AWS::CDK::Metadata"})[2] == "CDK補助"
    assert (
        capacity.ownership(
            {
                "Type": "AWS::Lambda::Function",
                "Metadata": {"FumitsugiConstruct": "Fumitsugi/Custom::CDKBucketDeployment1/Resource"},
            }
        )[2]
        == "CDK補助"
    )
    assert capacity.ownership({"Type": "Unknown"})[1] == "用途未登録"
    with expected_error(ValueError, match="用途"):
        capacity.ownership({"Type": "Unknown"}, strict=True)
    for raw, expected in (
        ([{"Key": "Application"}], "管理タグ形式不明"),
        ([{"Key": "Application", "Value": "Fumitsugi"}] * 2, "管理タグ重複"),
        ({}, "管理タグ形式不明"),
        ([], "タグ対応・管理タグ未設定"),
    ):
        obj = {"Type": "AWS::S3::Bucket", "Properties": {"Tags": raw}}
        assert capacity.management(obj) == expected
        with expected_error(ValueError):
            capacity.management(obj, strict=True)
    obj = deepcopy(template["Resources"]["Documents7E5B2978"])
    obj["Properties"]["Tags"][-1]["Value"] = "portal"
    assert "用途タグ不一致" in capacity.management(obj)
    obj = deepcopy(template["Resources"]["Documents7E5B2978"])
    obj["Properties"]["Tags"].append({"Key": "Private", "Value": "unpublished-secret"})
    result = capacity.management(obj)
    assert "その他1件" in result and "unpublished-secret" not in result
    assert capacity.management({"Type": "AWS::Lambda::Alias"}) == "タグ非対応"
    assert capacity.management({"Type": "AWS::unknown"}) == "タグ対応未確認"
    with expected_error(ValueError, match="対応状況"):
        capacity.management({"Type": "AWS::unknown"}, strict=True)
    # Separate account quota and current usage from AWS public limit; no service API touched.
    limit = {"scope": "公式", "source": "https://example.invalid", "value": 10, "at": "2026-12-25T00:00:00+00:00"}
    assert (
        capacity.margin(11, limit) == -1
        and capacity.margin(None, limit) is None
        and capacity.margin(3, None) is None
    )
    for invalid in (
        {"scope": "wrong"},
        {"source": ""},
        {"value": -1},
        {"value": False},
        {"at": "2026-12-25T00:00:00"},
    ):
        with expected_error(ValueError):
            capacity.margin(1, limit | invalid)
    for usage in (-1, True, "wrong"):
        with expected_error(ValueError):
            capacity.margin(usage, limit)
    refs = {
        "Ref": "A",
        "Fn::GetAtt": ["B", "Arn"],
        "custom": [
            {"Fn::GetAtt": "C.Attr"},
            {"Fn::Sub": ["${D.Arn}/${E}/${AWS::Region}", {"E": {"Ref": "F"}}]},
            {"Fn::Sub": "${G}"},
            {"Fn::Sub": 42},
        ],
    }
    assert set(capacity.references(refs)) == {"A", "B", "C", "D", "F", "G", "AWS::Region"}
    wrong = record["limits"] + [record["limits"][0]]
    with expected_error(ValueError, match="割当が重複"):
        capacity.inventory(template, wrong, record["observations"])
    emitted = "\n".join(capacity.events(template))
    assert "同じ実行ID" in emitted and "GET /api/me" in emitted
    template2 = deepcopy(template)
    template2["Resources"]["Api"]["Properties"]["Handler"] = "packages.backend.src.api.handler"
    assert "要求IDから応答" in "\n".join(capacity.events(template2))
    template2["Resources"]["Api"]["Properties"]["Handler"] = "packages.backend.src.worker.consume"
    assert "相関IDから再試行" in "\n".join(capacity.events(template2))
    # Real asset data and manifest boundaries.
    folder = tmp_path / "files"
    folder.mkdir()
    (folder / "empty").mkdir()
    link = folder / "link"
    link.symlink_to(directory / "code")
    with expected_error(ValueError, match="リンク"):
        capacity.unpacked_size(link, "zip")
    with expected_error(ValueError, match="リンク"):
        capacity.unpacked_size(folder, "zip")
    link.unlink()
    invalid = folder / "bad.zip"
    invalid.write_bytes(b"not archive")
    with expected_error(ValueError, match="内容"):
        capacity.unpacked_size(invalid, "file")
    with ZipFile(invalid, "w") as archive:
        archive.writestr("folder/", b"")
    with expected_error(ValueError, match="空"):
        capacity.unpacked_size(invalid, "file")
    with ZipFile(invalid, "w") as archive:
        entry = ZipInfo("link")
        entry.external_attr = 0o120777 << 16
        archive.writestr(entry, b"outside")
    with expected_error(ValueError, match="参照先"):
        capacity.unpacked_size(invalid, "file")
    with expected_error(ValueError, match="展開方式"):
        capacity.unpacked_size(invalid, "unsupported")
    manifest = directory / "manifest.json"
    data = json.loads(manifest.read_text())
    item = next(iter(data["artifacts"].values()))
    before = manifest.read_text()
    item["properties"]["file"] = "../outside.json"
    manifest.write_text(json.dumps(data))
    with expected_error(ValueError, match="参照先"):
        capacity.asset_index(directory)
    manifest.write_text(before)
    original = directory / "files.json"
    raw = original.read_text()
    data = json.loads(raw)
    data["files"]["layer"]["destinations"]["fixture"]["objectKey"] = "code.zip"
    original.write_text(json.dumps(data))
    with expected_error(ValueError, match="重複"):
        capacity.asset_index(directory)
    original.write_text(raw)
    for update in (
        {"Code": {"S3Key": "unknown"}},
        {"Layers": [{"Ref": "unknown"}]},
        {"ReservedConcurrentExecutions": -1},
    ):
        bad = deepcopy(template)
        bad["Resources"]["Api"]["Properties"].update(update)
        with expected_error(ValueError):
            capacity.measure(bad, directory, assets)
    wrong = assets | {
        "code.zip": {"source": {"path": "../outside", "packaging": "file"}, "buckets": ["fixture-bucket"]}
    }
    with expected_error(ValueError, match="外を参照"):
        capacity.measure(template, directory, wrong)
    for update in ({"functions": {}}, {"layers": {}}, {"layers": {"Layer": capacity.LAMBDA_LIMIT + 1}}):
        with expected_error(ValueError):
            capacity.capacity_report(template, record["measurements"] | update, source, record["template_sha256"])
    for update in (
        {"code": -1},
        {"code": True},
        {"total": capacity.LAMBDA_LIMIT + 1},
        {"total": False},
        {"layers": []},
        {"reserved": 1},
    ):
        bad = deepcopy(record["measurements"])
        bad["functions"]["Api"].update(update)
        with expected_error(ValueError):
            capacity.capacity_report(template, bad, source, record["template_sha256"])
    bad = deepcopy(template)
    bad["Resources"]["Api"]["Metadata"] = bad["Resources"]["Layer"]["Metadata"]
    with expected_error(ValueError, match="重複"):
        capacity.capacity_report(bad, record["measurements"], source, record["template_sha256"])
    # The actual CLI reads a disposable synthesized-shaped template and existing tiny ZIP.
    for p in directory.iterdir():
        dst = template_path.parent / p.name
        if p.is_dir():
            shutil.copytree(p, dst)
        else:
            shutil.copyfile(p, dst)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(provenance, "identity", lambda: source)
    target = capacity.TEMPLATE.with_name("manifest.json")
    assembly = json.loads(target.read_text())
    with expected_error(ValueError, match="検証用CDKの合成先"):
        capacity.main()
    for env in ("aws://111111111111/us-west-2", "aws://222222222222/ap-northeast-1"):
        assembly["artifacts"]["Fumitsugi"] = {"type": "aws:cloudformation:stack", "environment": env}
        target.write_text(json.dumps(assembly))
        with expected_error(ValueError, match="検証用CDKの合成先"):
            capacity.main()
    assembly["artifacts"]["Fumitsugi"]["environment"] = "aws://111111111111/ap-northeast-1"
    target.write_text(json.dumps(assembly))
    runpy.run_module("packages.tools.ci.capacity", run_name="__main__")
    assert json.loads(capacity.REPORT.read_text()) == record


def test_scale_and_log_inventory_independent_unit(monkeypatch, expected_error, capsys, tmp_path):
    """SQLiteの合成件数・索引・検索順序・権限・ページ・予算とCLIの失敗境界を独立照合する。"""
    import json
    import runpy
    import sys

    from packages.backend.src.errors import Problem
    from packages.tools.testing import audit_scale, wiki_scale

    rows = list(wiki_scale.dataset(2, 2, 2, 2))
    assert [r[0] for r in rows].count("group") == 2
    assert [r[0] for r in rows].count("doc") == 4
    assert [r[0] for r in rows].count("rev") == 8
    assert [r[0] for r in rows].count("index") == 8
    assert [r[0] for r in rows].count("audit") == 8
    assert rows[1][1]["published"] == "p0000-d000-v2"
    assert rows[1][1]["request_access"] and not rows[8][1]["request_access"]
    audit = audit_scale.measure(8)
    assert audit["history_rows"] == 11 and audit["returned"] == 2
    assert audit["engine"] == "SQLite" and audit["vm_steps_under"] <= 600
    monkeypatch.setenv("VERIFIED_COMMIT", "a" * 40)
    result = wiki_scale.workload(1, 2)
    assert result["authorized"] == 18 and result["documents"] == 24 and result["audit_events"] == 288
    assert result["revisions"] == 72 and result["requires_approval"] == 6
    assert result["commit"] == "a" * 40 and len(result["dataset_sha256"]) == 64
    assert result["audit_index"]["history_rows"] == 291
    for key, allowed in result["budgets"].items():
        wiki_scale.enforce({key: allowed}, {key: allowed})
        with expected_error(ValueError, match=key):
            wiki_scale.enforce({key: allowed + 1}, {key: allowed})
    with monkeypatch.context() as changed:
        changed.setattr(audit_scale.Store, "document_audit", lambda *_: iter(()))
        with expected_error(ValueError, match="索引照会"):
            audit_scale.measure(8)
    actual = wiki_scale.Wiki.evidence_sections
    for transform in (lambda rows: rows[::-1], lambda rows: [rows[0] | {"revision": "wrong"}, *rows[1:]]):
        with monkeypatch.context() as changed:
            changed.setattr(wiki_scale.Wiki, "evidence_sections", lambda self: iter(transform(list(actual(self)))))
            with expected_error(ValueError, match="検索の順序"):
                wiki_scale.workload(1, 1)
    with monkeypatch.context() as changed:
        changed.setattr(wiki_scale, "document_page", lambda *_: (1, 1, []))
        with expected_error(ValueError, match="末尾ページ"):
            wiki_scale.workload(1, 1)
    real_metrics = wiki_scale.Wiki.metrics
    with monkeypatch.context() as changed:
        changed.setattr(wiki_scale.Wiki, "metrics", lambda *_args, **_kwargs: [])
        with expected_error(ValueError, match="監査明細の出力"):
            wiki_scale.workload(1, 1)

    def denied_as_wrong_status(self, *args, **kwargs):
        try:
            return real_metrics(self, *args, **kwargs)
        except Problem as error:
            raise Problem(404, "別の失敗") from error

    with monkeypatch.context() as changed:
        changed.setattr(wiki_scale.Wiki, "metrics", denied_as_wrong_status)
        with expected_error(Problem) as err:
            wiki_scale.workload(1, 1)
        assert err.value.code == 404
    with monkeypatch.context() as changed:
        changed.setattr(
            wiki_scale.Wiki,
            "metrics",
            lambda self, *args, **kwargs: real_metrics(self, *args, **kwargs) if self.auditor else [],
        )
        with expected_error(ValueError, match="監査担当者以外"):
            wiki_scale.workload(1, 1)
    monkeypatch.setattr(sys, "argv", ["audit_scale", "--rows", "0"])
    with expected_error(SystemExit) as err:
        runpy.run_module("packages.tools.testing.audit_scale", run_name="__main__")
    assert err.value.code == 2
    monkeypatch.setattr(sys, "argv", ["audit_scale", "--rows", "9"])
    runpy.run_module("packages.tools.testing.audit_scale", run_name="__main__")
    assert json.loads(capsys.readouterr().out)["history_rows"] == 12
    # Exercise the actual unscheduled CLI with real SQLite workload (eight projects).
    monkeypatch.setattr(sys, "argv", ["wiki_scale"])
    runpy.run_module("packages.tools.testing.wiki_scale", run_name="__main__")
    assert json.loads(capsys.readouterr().out)["projects"] == 8
    check_log_inventory_independent_unit(tmp_path, monkeypatch, expected_error)


def check_log_inventory_independent_unit(tmp_path, monkeypatch, expected_error):
    """合成テンプレートの受け口・通知対象・実出力式・秘密非転載を正負で照合する。"""
    import json
    from pathlib import Path

    from packages.tools import log_inventory as logs

    def resource(kind, **props):
        return {"Type": kind, "Properties": props}

    def function(handler, enabled=True):
        props = {"Handler": handler}
        if enabled:
            props["LoggingConfig"] = {"LogGroup": {"Ref": "Group"}, "LogFormat": "JSON"}
        return resource("AWS::Lambda::Function", **props)

    template = {
        "Resources": {
            "Api": function("packages.backend.src.api.handler"),
            "Worker": function("packages.backend.src.worker.consume"),
            "Encoder": function("handler.handler"),
            "Migration": function("packages.backend.src.worker.migrate"),
            "Invitation": function("packages.backend.src.directory.provision"),
            "Report": function("packages.backend.src.operations.notify", False),
            "Group": resource("AWS::Logs::LogGroup"),
            "Sub": resource(
                "AWS::Logs::SubscriptionFilter",
                DestinationArn={"Fn::GetAtt": ["Report", "Arn"]},
                LogGroupName={"Ref": "Group"},
                FilterPattern='{ ($.level = "ERROR") || ($.record.status = "error") || ($.record.status = "timeout") }',
            ),
            "Alias": resource("AWS::Lambda::Alias", FunctionName={"Ref": "Api"}),
            "Integration": resource(
                "AWS::ApiGatewayV2::Integration", IntegrationType="AWS_PROXY", IntegrationUri={"Ref": "Alias"}
            ),
            "Route": resource(
                "AWS::ApiGatewayV2::Route",
                RouteKey="ANY /api/{proxy+}",
                Target={"Fn::Join": ["", ["integrations/", {"Ref": "Integration"}]]},
            ),
        }
    }
    records = template["Resources"]
    records["Report"]["Properties"]["Environment"] = {
        "Variables": {"FAILURE_LOG_GROUP": {"Ref": "Group"}, "DELIVERY_ARN": {"Ref": "Flow"}}
    }
    records["Report"]["Properties"]["Role"] = {"Fn::GetAtt": ["ReportRole", "Arn"]}
    records["Report"]["Properties"]["Code"] = {"S3Bucket": "cdk-fixture-assets-111111111111-ap-northeast-1"}
    delivery = {
        "StartAt": "SendFailure",
        "States": {
            "SendFailure": {
                "End": True,
                "Retry": [{"ErrorEquals": ["SNS.InternalError", "SNS.Throttled"], "MaxAttempts": 3}],
                "Type": "Task",
                "Resource": "arn:PARTITION:states:::sns:publish",
                "Parameters": {
                    "TopicArn": "TOPIC",
                    "Message.$": "$.message",
                    "Subject": "文継の処理で障害が発生しました",
                },
            }
        },
    }
    before, rest = json.dumps(delivery, ensure_ascii=False).split("PARTITION")
    middle, after = rest.split("TOPIC")
    records.update(
        {
            "Permission": resource(
                "AWS::Lambda::Permission",
                Action="lambda:InvokeFunction",
                FunctionName={"Fn::GetAtt": ["Report", "Arn"]},
                Principal="logs.amazonaws.com",
                SourceArn={"Fn::GetAtt": ["Group", "Arn"]},
            ),
            "Flow": resource(
                "AWS::StepFunctions::StateMachine",
                StateMachineType="STANDARD",
                RoleArn={"Fn::GetAtt": ["FlowRole", "Arn"]},
                DefinitionString={
                    "Fn::Join": ["", [before, {"Ref": "AWS::Partition"}, middle, {"Ref": "Topic"}, after]]
                },
            ),
            "Topic": resource("AWS::SNS::Topic"),
            "ReportRole": resource(
                "AWS::IAM::Role",
                AssumeRolePolicyDocument={
                    "Statement": [
                        {
                            "Action": "sts:AssumeRole",
                            "Effect": "Allow",
                            "Principal": {"Service": "lambda.amazonaws.com"},
                        }
                    ],
                    "Version": "2012-10-17",
                },
                ManagedPolicyArns=[
                    {
                        "Fn::Join": [
                            "",
                            [
                                "arn:",
                                {"Ref": "AWS::Partition"},
                                ":iam::aws:policy/service-role/AWSLambdaBasicExecutionRole",
                            ],
                        ]
                    }
                ],
            ),
            "FlowRole": resource(
                "AWS::IAM::Role",
                AssumeRolePolicyDocument={
                    "Statement": [
                        {
                            "Action": "sts:AssumeRole",
                            "Effect": "Allow",
                            "Principal": {"Service": "states.amazonaws.com"},
                            "Condition": {
                                "ArnLike": {
                                    "aws:SourceArn": {
                                        "Fn::Join": [
                                            "",
                                            [
                                                "arn:",
                                                {"Ref": "AWS::Partition"},
                                                ":states:ap-northeast-1:111111111111:stateMachine:*",
                                            ],
                                        ]
                                    }
                                },
                                "StringEquals": {"aws:SourceAccount": "111111111111"},
                            },
                        }
                    ],
                    "Version": "2012-10-17",
                },
            ),
            "ReportPolicy": resource(
                "AWS::IAM::Policy",
                Roles=[{"Ref": "ReportRole"}],
                PolicyDocument={
                    "Statement": [
                        {"Action": "states:StartExecution", "Effect": "Allow", "Resource": {"Ref": "Flow"}}
                    ]
                },
            ),
            "FlowPolicy": resource(
                "AWS::IAM::Policy",
                Roles=[{"Ref": "FlowRole"}],
                PolicyDocument={
                    "Statement": [{"Action": "sns:Publish", "Effect": "Allow", "Resource": {"Ref": "Topic"}}]
                },
            ),
        }
    )
    records["Api"]["Properties"]["Environment"] = {"Variables": {"SECRET": "synthetic-not-a-log-value"}}
    spec = {"paths": {"/api/example": {"get": {}, "post": {}}, "/api/other": {"head": {}}}}
    root = Path.cwd()
    sites = logs.writer_sites(root)
    assert len(sites) == 9 and sum(map(len, sites.values())) == 10
    logs.write_log_inventory(tmp_path, template, spec)
    report = (tmp_path / "log-inventory.md").read_text()
    for route in ("GET /api/example", "POST /api/example", "HEAD /api/other"):
        assert f"| `{route}` | `Api` |" in report
    assert "synthetic-not-a-log-value" not in report and "配送関数" in report
    assert "実環境のログ" in report and "不正な相関" in report
    assert all(f"`{key[0]}:{line}`" in report for key, lines in sites.items() for line in lines)
    assert logs.applies("POST /api/{proxy+}", "post", "/api/nested/path")
    assert not logs.applies("POST /api/{proxy+}", "get", "/api/nested/path")
    assert not logs.applies("ANY /api/{proxy+}", "get", "/api/")
    assert (
        logs.operation_functions(spec, {"GET /api/example": "Exact", "ANY /api/{proxy+}": "Api"})[
            "GET /api/example"
        ]
        == "Exact"
    )
    with expected_error(ValueError, match="重複"):
        logs.operation_functions(spec, {"GET /api/{proxy+}": "Exact", "ANY /api/{proxy+}": "Api"})
    with expected_error(ValueError, match="参照先"):
        logs.ref({"Fn::GetAtt": ["Api", "Name"]})
    with expected_error(ValueError, match="参照先"):
        logs.ref("Api")
    for pattern in (None, "{ }", records["Sub"]["Properties"]["FilterPattern"].replace(" || ", " && ")):
        with expected_error(ValueError, match="購読条件"):
            logs.subscription_terms(pattern)

    def invalid(edit, match):
        fixture = deepcopy(template)
        edit(fixture["Resources"])
        with expected_error(ValueError, match=match):
            logs.write_log_inventory(tmp_path, fixture, spec)
        assert (tmp_path / "log-inventory.md").read_text() == report

    invalid(lambda r: r.pop("Sub"), "一意")
    invalid(lambda r: r["Sub"]["Properties"].update(DestinationArn={"Ref": "Absent"}), "不明")
    invalid(lambda r: r["Api"]["Properties"].pop("LoggingConfig"), "通知対象")
    invalid(lambda r: r["Api"]["Properties"]["LoggingConfig"].update(LogFormat="Text"), "JSON")
    invalid(
        lambda r: r["Report"]["Properties"].update(LoggingConfig=r["Api"]["Properties"]["LoggingConfig"]),
        "配送関数",
    )
    invalid(lambda r: r["Worker"]["Properties"].pop("LoggingConfig"), "掲載先")
    for name in ("Encoder", "Migration", "Invitation"):
        invalid(lambda r: r[name]["Properties"].pop("LoggingConfig"), "AWS実行ログ専用")
    invalid(lambda r: r["Report"]["Properties"].pop("Environment"), "通知元グループ")
    invalid(lambda r: r.pop("Permission"), "配送権限")
    invalid(lambda r: r["Permission"]["Properties"].update(SourceArn="*"), "配送権限")
    invalid(lambda r: r["Flow"]["Properties"].update(StateMachineType="EXPRESS"), "配送権限")
    invalid(lambda r: r["Report"]["Properties"]["Code"].update(S3Bucket="unbound"), "配送権限")
    invalid(
        lambda r: r["FlowRole"]["Properties"]["AssumeRolePolicyDocument"]["Statement"][0].pop("Condition"),
        "配送権限",
    )
    invalid(
        lambda r: r["ReportRole"]["Properties"]["AssumeRolePolicyDocument"]["Statement"][0].update(Principal="*"),
        "配送権限",
    )
    invalid(lambda r: r["FlowRole"]["Properties"].update(ManagedPolicyArns=["*"]), "配送権限")
    invalid(
        lambda r: r["ReportPolicy"]["Properties"]["PolicyDocument"]["Statement"][0].update(Resource="*"),
        "配送権限",
    )
    invalid(
        lambda r: r["FlowPolicy"]["Properties"]["PolicyDocument"]["Statement"][0].update(Action="sns:*"),
        "配送権限",
    )
    invalid(lambda r: r["Route"]["Properties"].update(Target={"Ref": "Integration"}), "統合先")
    invalid(lambda r: r["Integration"]["Properties"].update(IntegrationType="HTTP"), "統合先")
    invalid(lambda r: r["Alias"]["Properties"].update(FunctionName={"Ref": "Absent"}), "関数が不明")
    invalid(lambda r: r.update(Route2=deepcopy(r["Route"])), "重複")
    direct = deepcopy(template)
    direct["Resources"]["Integration"]["Properties"]["IntegrationUri"] = {"Ref": "Api"}
    logs.write_log_inventory(tmp_path, direct, spec)
    assert (tmp_path / "log-inventory.md").read_text() == report
    with monkeypatch.context() as changed:
        changed.setattr(logs, "API_LOGS", {"packages.backend.src.api.handler": (logs.Operation.API,)})
        with expected_error(ValueError, match="掲載先"):
            logs.write_log_inventory(tmp_path, template, spec)
    backend = tmp_path / "packages/backend/src"
    backend.mkdir(parents=True)
    fixture = backend / "fixture.py"
    for source, error in (
        ("from event_log import emit as alias\nalias(Operation.API)\n", "出力式"),
        ("emit('api', 200)", "種別"),
        ("emit(Operation.UNKNOWN, 200)", "種別"),
        ("from operations import api_result as result\nresult(200)\n", "出力式"),
        ("import mod\nmod.emit(Operation.API, 200)\n", "実出力箇所"),
    ):
        fixture.write_text(source)
        with expected_error(ValueError, match=error):
            logs.writer_sites(tmp_path)
    fixture.write_text("emit(Operation.API, 200)")
    with monkeypatch.context() as changed:
        changed.setattr(logs, "WRITERS", {("fixture.py", "", "api", "200", ""): (1, "", "", "")})
        with expected_error(ValueError, match="ログ型"):
            logs.writer_sites(tmp_path)


def test_browser_coverage_orchestration_unit(tmp_path, monkeypatch, expected_error):
    """専用ブラウザー計測器は隔離起動・固定資材・全導線の証跡を拒否条件込みで一件ずつ処理する。"""
    import hashlib
    import json
    import subprocess
    from contextlib import contextmanager
    from io import BytesIO
    from pathlib import Path
    from types import SimpleNamespace
    from unittest.mock import MagicMock

    from packages.tools.ci import browser_coverage as browser
    from tests.architecture.test_frontend_coverage_report import (
        input_validation_fixture,
        membership_move_fixture,
        receipt,
    )

    # Server process/HTTP response are dependency boundaries of this unit.
    probe = MagicMock()
    probe.__enter__.return_value = probe
    probe.connect_ex.return_value = 0
    monkeypatch.setattr(browser.socket, "socket", lambda: probe)
    with expected_error(RuntimeError, match="既に使われ"):
        with browser.fixture(tmp_path, 8044):
            pytest.fail("occupied port accepted")
    probe.connect_ex.return_value = 1
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "not-a-browser-credential")
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "external")
    processes = []
    process = MagicMock()
    process.poll.return_value = None

    def start(args, **kwargs):
        processes.append((args, kwargs["env"]))
        return process

    monkeypatch.setattr(browser.subprocess, "Popen", start)
    opener = MagicMock()
    opener.open.return_value.__enter__.return_value = SimpleNamespace(status=200)
    monkeypatch.setattr(browser, "LOCAL_SERVER", opener)
    with browser.fixture(tmp_path, 8044) as env:
        assert env["WIKI_DB"] == str(tmp_path / "fixture.sqlite")
        assert "AWS_SECRET_ACCESS_KEY" not in env and "FUMITSUGI_APPROVAL_GRAPH_ENABLED" not in env
        assert env["AWS_EC2_METADATA_DISABLED"] == "true"
    assert processes[-1][0][-1] == "tests.e2e.server"
    process.terminate.assert_called_once()
    process.wait.assert_called_once_with(timeout=5)
    process.wait.side_effect = [subprocess.TimeoutExpired("fixture", 5), None]
    with browser.fixture(tmp_path, 8044, approval_graph=True) as env:
        assert env["FUMITSUGI_APPROVAL_GRAPH_ENABLED"] == "1"
    process.kill.assert_called_once()
    process.wait.side_effect = None
    process.poll.return_value = 1
    with expected_error(RuntimeError, match="起動できません"):
        with browser.fixture(tmp_path, 8044):
            pytest.fail("dead process accepted")
    process.poll.return_value = None
    opener.open.side_effect = OSError("offline")
    monkeypatch.setattr(browser.time, "sleep", lambda _: None)
    with expected_error(RuntimeError, match="応答しません"):
        with browser.fixture(tmp_path, 8044):
            pytest.fail("unresponsive process accepted")
    opener.open.side_effect = None
    monkeypatch.undo()
    # A tiny fixed local asset, no network or actual browser.
    data = b"fixture-wheel"
    digest = hashlib.sha256(data).hexdigest()
    lock = {
        "info": {"version": "0.27.7"},
        "packages": {name: {"file_name": name + ".whl", "sha256": digest} for name in browser.WHEEL_NAMES},
    }
    wheels = tmp_path / "wheels"
    for bad in ("../x", "0.27.x"):
        with expected_error(ValueError, match="配布版"):
            browser.prepare_wheels(wheels, lock | {"info": {"version": bad}})
    wheels.mkdir()
    (wheels / "linked.whl").symlink_to(tmp_path / "different")
    altered = deepcopy(lock)
    altered["packages"]["coverage"]["file_name"] = "linked.whl"
    with expected_error(ValueError, match="リンク"):
        browser.prepare_wheels(wheels, altered, lambda *_args, **_kwargs: BytesIO(data))
    initial = browser.prepare_wheels(wheels, lock, lambda *_args, **_kwargs: BytesIO(data))
    assert all(not row["cache_hit"] for row in initial.values())

    dist = tmp_path / "dist"
    fixed = dist / browser.LOCK
    fixed.parent.mkdir(parents=True)
    fixed.write_text(json.dumps(lock))
    files = {"reader.py": "c" * 64, "workspace.py": "c" * 64}
    fingerprint = hashlib.sha256(
        "\n".join(f"{p} {value}" for p, value in sorted(files.items())).encode()
    ).hexdigest()
    sha = "a" * 40
    receipts = {}
    for mode, phases in browser.WORKFLOWS.items():
        row = receipt(mode, {1, 2}, {(2, 3)}) | {
            "workflow": mode,
            "distribution": fingerprint,
            "production_gate": "not evaluated",
        }
        if mode == "usage" or mode in browser.EXTENDED_PHASES:
            row["baseline_matched"] = True
        if mode == "usage":
            row["observations"] = membership_move_fixture()
        if mode == "input-validation":
            # The independent browser receipt fixture includes the separately authenticated
            # outsider and role-specific real HTTP/write observations, not only phase names.
            row["observations"] = input_validation_fixture()
        receipts[mode] = row if mode == "reader" else row | {"phases": dict.fromkeys(phases, row)}

    @contextmanager
    def fixture(root, port, **options):
        assert root.is_dir()
        yield {"PORT": str(port), "CLOUD": "off", **options}

    called = []

    def child(args, **kwargs):
        called.append((args[-1], kwargs["env"]["PORT"]))
        assert args[:2] == ["node", browser.HARNESS]
        assert args[2] == str(wheels) and kwargs["check"] and kwargs["timeout"] == 180
        Path(args[3]).write_text(json.dumps(receipts[args[-1]]))
        # Real elapsed timing is recorded, rather than pre-filling intervals.
        import threading

        threading.Event().wait(0.004)

    monkeypatch.setattr(browser, "DIST", dist)
    monkeypatch.setattr(browser, "inventory", lambda path: files)
    monkeypatch.setattr(browser, "verify_checkout", lambda value, *, checkout: None)
    monkeypatch.setattr(browser.subprocess, "check_output", lambda *_args, **_kwargs: sha + "\n")
    monkeypatch.setattr(browser.subprocess, "run", child)
    output = tmp_path / "receipt.json"
    with expected_error(ValueError, match="ディレクトリ"):
        browser.measure(tmp_path / "missing", output, 8044, server=fixture)
    (wheels / lock["packages"]["coverage"]["file_name"]).unlink()
    with expected_error(ValueError, match="キャッシュ"):
        browser.measure(wheels, output, 8044, server=fixture)
    assert not output.exists()
    (wheels / lock["packages"]["coverage"]["file_name"]).write_bytes(data)
    measured = browser.measure(wheels, output, 8044, server=fixture)
    stored = json.loads(output.read_text())
    assert measured == stored["report"] and browser.check_report(stored, sha, files, Path.cwd()) == measured
    observed = stored["receipts"]["input-validation"]["observations"]
    assert observed == input_validation_fixture()
    outsider = observed["document-recovery-reader"]
    assert outsider["subject"] == "document-recovery-outsider" and outsider["writes"] == []
    assert outsider["outcome"] == {
        "createControls": 0,
        "directStatus": 403,
        "documentDelta": 0,
        "deniedPage": True,
        "projectMemberships": 0,
        "workspaceRows": 0,
        "workAvailable": False,
        "admin": False,
        "auditor": False,
    }
    # A receipt produced by the old shared reader (or an omitted/forged outsider field)
    # must still fail through the real orchestration report validator.
    for change in (
        lambda row: row.update(subject="reader"),
        lambda row: row["outcome"].pop("projectMemberships"),
        lambda row: row["outcome"].update(projectMemberships=1),
        lambda row: row["outcome"].update(workspaceRows=False),
    ):
        broken = deepcopy(stored)
        change(broken["receipts"]["input-validation"]["observations"]["document-recovery-reader"])
        with expected_error(ValueError, match="役割別HTTP"):
            browser.check_report(broken, sha, files, Path.cwd())
    assert called == [(key, str(port)) for key, port in browser.scenario_plan(8044, 1).items()]
    assert "C0（行）" in "\n".join(browser.markdown(measured))
    with expected_error(ValueError, match="新しい保存先"):
        browser.measure(wheels, output, 8044, server=fixture)
    with expected_error(ValueError, match="欠け"):
        browser.check_report({"report": measured}, sha, files, Path.cwd())
    changed = deepcopy(stored["timing"])
    names = list(changed["stages"])
    changed["stages"][names[1]]["start_ms"] = changed["stages"][names[0]]["start_ms"]
    with expected_error(ValueError, match="並列数"):
        browser.check_timing(changed, measured)


def test_native_coverage_collection_unit(tmp_path, monkeypatch, expected_error):
    """表計算専用計測のすべての分割・局面・幅・試行の配送と、別観測の取り違え拒否を照合する。"""
    import json
    import threading
    from contextlib import contextmanager
    from hashlib import sha256
    from pathlib import Path

    from packages.tools.ci import native_spreadsheet_coverage as coverage

    native = coverage.native
    browser = coverage.browser_coverage
    wheels = tmp_path / "wheels"
    wheels.mkdir()
    data = b"tiny-wheel"
    digest = sha256(data).hexdigest()
    lock = {
        "info": {"version": "0.27.7"},
        "packages": {name: {"file_name": name + ".whl", "sha256": digest} for name in browser.WHEEL_NAMES},
    }
    for name in browser.WHEEL_NAMES:
        (wheels / (name + ".whl")).write_bytes(data)
    dist = tmp_path / "dist"
    location = dist / browser.LOCK
    location.parent.mkdir(parents=True)
    location.write_text(json.dumps(lock))
    monkeypatch.setattr(coverage, "DIST", dist)
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "not-for-browser")
    monkeypatch.setattr(native, "free_port", lambda: 8123)
    calls = []
    roots = []

    @contextmanager
    def server(env, log):
        assert env["FUMITSUGI_TEST_PORT"] == "8123"
        assert env["FUMITSUGI_NATIVE_SPREADSHEETS"] == "1" and env["FUMITSUGI_NATIVE_GUIDE_ATOMIC"] == "1"
        assert "AWS_SECRET_ACCESS_KEY" not in env
        assert env["AWS_EC2_METADATA_DISABLED"] == "true"
        roots.append(log.parent)
        yield

    broken_stage = None

    def observe(script, env):
        stage = env["FUMITSUGI_NATIVE_STAGE"]
        assert env["FUMITSUGI_NATIVE_COVERAGE_WHEELS"] == str(wheels.resolve())
        assert "AWS_SECRET_ACCESS_KEY" not in env
        family = stage.split("-")[0]
        expected_runners = {
            "review": native.REVIEW_RUNNER,
            "evidence": native.EVIDENCE_RUNNER,
            "rules": native.RULES_RUNNER,
            "sheets": native.SHEETS_RUNNER,
            "import": native.IMPORT_RUNNER,
            "export": native.EXPORT_RUNNER,
            "travel": native.TRAVEL_RUNNER,
            "perf": native.PERF_RUNNER,
        }
        assert script == expected_runners.get(family, native.SCRIPT)
        if family == "perf":
            _, width, phase = stage.split("-")
            assert env["FUMITSUGI_NATIVE_PERF_WIDTH"] == width and env["FUMITSUGI_NATIVE_PERF_PHASE"] == phase
        elif family == "travel":
            case, segment = stage.rsplit("-", 1)
            assert env["FUMITSUGI_NATIVE_TRAVEL_CASE"] == case.removeprefix("travel-")
            assert env["FUMITSUGI_NATIVE_TRAVEL_SEGMENT"] == segment
        elif family in expected_runners:
            assert env["FUMITSUGI_NATIVE_" + family.upper() + "_WIDTH"] == stage.split("-")[1]
        output = Path(env["FUMITSUGI_NATIVE_COVERAGE_OUTPUT"])
        assert output.name == stage + ".json" and output.parent == roots[-1]
        observation = {"stage": stage, "fixture": "not browser evidence"}
        output.write_text(json.dumps({"observations": observation if stage != broken_stage else {}}))
        calls.append(stage)
        threading.Event().wait(0.002)
        return observation

    monkeypatch.setattr(native, "server_at", server)
    monkeypatch.setattr(native, "observed_cases", observe)
    full = coverage.partition()
    assert full == set(coverage.PHASES)
    assert len(full) == 33 and sum(map(len, coverage.PHASES.values())) == 196
    assert set(coverage.PARTS) == {"a", "b", "c"}
    partitions = [coverage.partition(part) for part in ("a", "b", "c")]
    assert [len(rows) for rows in partitions] == [10, 12, 11]
    assert partitions[2] == {"batch", "functions", "data", "pivot", "chart"} | {
        f"perf-{width}-{operation}" for width in (1280, 768) for operation in ("input", "derived", "recovery")
    }
    assert set.union(*partitions) == full and sum(map(len, partitions)) == len(full)
    assert set(coverage.TRAVEL_STAGES) == {
        "travel-parent-before",
        "travel-parent-after",
        "travel-independent-before",
        "travel-independent-after",
    }
    for part in ("a", "b", "c"):
        calls.clear()
        stages, timings = coverage.collect(wheels, part)
        assert set(stages) == coverage.partition(part) == set(calls) and len(calls) == len(stages)
        coverage.check_timing(timings, lock, coverage.partition(part))
        assert all(row["observations"]["stage"] == stage for stage, row in stages.items())
        assert all(row["cache_hit"] for row in timings["wheels"].values())
        assert not roots[-1].exists()
    broken_stage = "base"
    with expected_error(ValueError, match="独立して保存した結果"):
        coverage.collect(wheels, "a")
    assert not roots[-1].exists()
    with expected_error(ValueError, match="分割"):
        coverage.partition("d")


def test_native_browser_runner_independent_unit(tmp_path, monkeypatch, expected_error):
    """隔離表計算の全工程、各幅、共同OFF、配布指紋と失敗時の証跡拒否を単体で独立照合する。"""
    import itertools
    import json
    import subprocess
    from contextlib import contextmanager
    from pathlib import Path
    from types import SimpleNamespace
    from unittest.mock import MagicMock

    from packages.tools.ci import native_spreadsheet_browser as native
    from tests.architecture.test_frontend_coverage_report import chart_presentation_fixture

    with monkeypatch.context() as patch:
        process = MagicMock()
        process.poll.return_value = None
        patch.setattr(native.subprocess, "Popen", lambda *_args, **_kwargs: process)
        opener = MagicMock()
        opener.open.return_value.__enter__.return_value = SimpleNamespace(status=200)
        patch.setattr(native, "build_opener", lambda *_: opener)
        logfile = tmp_path / "server.log"
        env = {"FUMITSUGI_TEST_PORT": "8123"}
        with native.server_at(env, logfile):
            assert logfile.is_file()
        process.terminate.assert_called_once()
        process.wait.side_effect = [subprocess.TimeoutExpired("fixture", 5), None]
        with native.server_at(env, logfile):
            pass
        process.kill.assert_called_once()
        process.wait.side_effect = None
        process.poll.return_value = 1
        with expected_error(RuntimeError, match="終了"):
            with native.server_at(env, logfile):
                pytest.fail("dead process accepted")
        process.poll.return_value = None
        opener.open.side_effect = OSError("unreachable")
        patch.setattr(native.time, "sleep", lambda _: None)
        with expected_error(RuntimeError, match="応答"):
            with native.server_at(env, logfile):
                pytest.fail("unresponsive process accepted")
        sock = MagicMock()
        sock.__enter__.return_value = sock
        sock.getsockname.return_value = ("127.0.0.1", 8123)
        patch.setattr(native.socket, "socket", lambda: sock)
        assert native.free_port() == 8123
        sock.bind.assert_called_once_with(("127.0.0.1", 0))
        calls = []

        def child(args, **kwargs):
            calls.append((args, kwargs))
            return SimpleNamespace(returncode=0, stdout='log\n{"result": 200}', stderr="")

        patch.setattr(native.subprocess, "run", child)
        assert native.observed_cases(Path("fixture.cjs"), env) == {"result": 200}
        assert calls[0][0] == ["node", "fixture.cjs"]
        for script, option in [(native.PORTAL, "--native-lifecycle"), (native.TRAVEL_RUNNER, "--native-travel")]:
            native.observed_cases(script, env)
            assert calls[-1][0] == ["node", "tests/e2e/portal.cjs", option]
        assert calls[0][1]["timeout"] == 180 and calls[0][1]["env"]["FUMITSUGI_BROWSER_PYTHON"]
        patch.setattr(
            native.subprocess,
            "run",
            lambda *_args, **_kwargs: SimpleNamespace(returncode=1, stderr="fixture failed"),
        )
        with expected_error(RuntimeError, match="fixture failed"):
            native.observed_cases(Path("fixture.cjs"), env)

    # Child observations are fixed synthetic boundary values, not actual Chromium evidence.
    chromium = "Chromium 141.0.7390.37"
    stages = {
        "base": {
            "capability": "native-spreadsheet-187-206",
            "browser": chromium,
            "cases": native.CASES,
            "http": {"personalSaved": 200, "personalConflict": 409, "publicationConflict": 409},
            "externalRequests": 0,
            "pageErrors": 0,
            "guideGapCases": native.GUIDE_GAP_CASES,
        },
        "advanced": {
            "browser": chromium,
            "gridCases": native.GRID_CASES,
            "gridObservations": {
                "touchHandles": "both-ends-CDP",
                "ime": "trusted-composition-start-and-Enter; synthetic-insertText-end",
                "inlineEditor": "1280/390/320; literal/IME/cancel/pending/no-write/revoked/expand-position",
                "pasteBounds": "5000 sparse/5002 reject; 5000 dense bytes reject; 100000/100001 input bytes; atomic/readback",
                "revokedWrite": 403,
                "restore": "new-version-same-table-and-body",
            },
        },
    }
    for kind in ("border", "merge", "format", "batch"):
        stages["advanced"][kind + "Cases"] = getattr(native, kind.upper() + "_CASES")
        stages["advanced"][kind + "Observations"] = getattr(native, kind.upper() + "_OBSERVATIONS")
    for kind, prefix in (
        ("formula", "formula"),
        ("functions", "function"),
        ("data", "data"),
        ("pivot", "pivot"),
        ("chart", "chart"),
        ("review", "review"),
        ("evidence", "evidence"),
        ("rules", "rules"),
        ("sheets", "sheet"),
        ("import", "import"),
        ("export", "export"),
    ):
        key = "SHEETS" if kind == "sheets" else prefix.upper()
        row = {
            "browser": chromium,
            prefix + "Cases": getattr(native, key + "_CASES"),
            prefix + "Observations": getattr(native, key + "_OBSERVATIONS"),
        }
        if kind in {"review", "evidence", "rules", "sheets", "import", "export"}:
            row[prefix + "Browser"] = chromium
        if kind == "chart":
            row["chartPresentation"] = chart_presentation_fixture()
        stages[kind] = row
    source = {"sha": "a" * 40, "run_id": "1"}
    from hashlib import sha256

    models = [
        native.SHARED_CHART,
        native.SHARED_DISPLAY,
        native.SHARED_EXPORT,
        native.SHARED_FORMULA,
        native.SHARED_FUNCTIONS,
        native.SHARED_IMPORT,
        native.SHARED_LAYOUT,
        native.SHARED_LIMITS,
        native.SHARED_PIVOT,
        native.SHARED_RULES,
        native.SHARED_TABLES,
        native.SHARED_WORKBOOK,
    ]
    files = {path.name: sha256(path.read_bytes()).hexdigest() for path in models}
    active = {}
    observed = []
    ports = itertools.count(8123)
    monkeypatch.setattr(native, "free_port", lambda: next(ports))
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "not-for-browser")
    error = None

    @contextmanager
    def server(env, logfile):
        port = env["FUMITSUGI_TEST_PORT"]
        assert port not in active and "AWS_SECRET_ACCESS_KEY" not in env
        active[port] = env
        try:
            yield
        finally:
            del active[port]

    def child(script, env):
        assert "AWS_SECRET_ACCESS_KEY" not in env
        if script == native.SCRIPT:
            stage = env["FUMITSUGI_NATIVE_STAGE"]
            observed.append(stage)
            assert env["FUMITSUGI_TEST_PORT"] in active
            assert env["FUMITSUGI_NATIVE_SPREADSHEETS"] == "1" and env["FUMITSUGI_NATIVE_GUIDE_ATOMIC"] == "1"
            if stage == "base":
                for name in ("FUMITSUGI_NATIVE_GUIDE_DIR", "FUMITSUGI_EXPORT_PDF_DIR"):
                    path = Path(env[name])
                    path.mkdir()
                    (path / "marker").write_text("synthetic, not evidence")
            row = deepcopy(stages[stage])
            if error == stage:
                row["browser"] = "Chromium 140.0"
            if stage == "base" and error == "capability":
                row["capability"] = "native-spreadsheet-187-204"
            if stage == "chart" and error == "chart-presentation":
                row["chartPresentation"][0]["fullLabel"] = False
            return row
        if script == native.EMPHASIS_RUNNER:
            from tests.distribution_fixtures import native_emphasis_fixture

            width = int(env["FUMITSUGI_EMPHASIS_WIDTH"])
            observed.append(f"emphasis-{width}")
            assert env["FUMITSUGI_TEST_PORT"] in active
            assert env["FUMITSUGI_NATIVE_SPREADSHEETS"] == "1"
            return {
                "emphasisBrowser": chromium,
                "emphasisCases": [f"emphasis-{width}"],
                "emphasisObservations": native.EMPHASIS_OBSERVATIONS,
                "emphasisMeasurements": native_emphasis_fixture(widths=(width,)),
                "externalRequests": 1 if error == "emphasis" else 0,
                "pageErrors": 0,
            }
        if script == native.PERF_RUNNER:
            width = env["FUMITSUGI_NATIVE_PERF_WIDTH"]
            observed.append("perf-" + width)
            return {
                "perfBrowser": chromium,
                "perfCases": [f"perf-{width}"],
                "perfObservations": native.PERF_OBSERVATIONS,
                "perfMeasurements": [{"width": int(width), "fixture": True}],
                "externalRequests": 1 if error == "perf" else 0,
                "pageErrors": 0,
            }
        if script == native.PORTAL:
            observed.append("lifecycle")
            return {"browser": chromium, "nativeLifecycle": "failed" if error == "lifecycle" else "verified"}
        if script == native.TRAVEL_RUNNER:
            case = "travel-" + env["FUMITSUGI_NATIVE_TRAVEL_CASE"]
            observed.append(case)
            return {
                "journeyBrowser": chromium,
                "journeyCases": [case],
                "journeyObservations": native.TRAVEL_OBSERVATIONS,
                "journeyMeasurements": [{"case": case, "fixture": True}],
                "externalRequests": 0,
                "pageErrors": 1 if error == "travel" else 0,
            }
        assert script == native.JOINT_SCRIPT
        observed.append("joint")
        on, off = active[env["FUMITSUGI_JOINT_ON_PORT"]], active[env["FUMITSUGI_JOINT_OFF_PORT"]]
        assert on["WIKI_DB"] == off["WIKI_DB"] and on["WIKI_OBJECTS"] == off["WIKI_OBJECTS"]
        assert [on["FUMITSUGI_NATIVE_SPREADSHEETS"], off["FUMITSUGI_NATIVE_SPREADSHEETS"]] == ["1", "0"]
        assert [on["FUMITSUGI_APPROVAL_GRAPH_ENABLED"], off["FUMITSUGI_APPROVAL_GRAPH_ENABLED"]] == ["1", "0"]
        return {"jointCases": native.JOINT_CASES, "jointExternalRequests": 0, "jointPageErrors": 0}

    def hashes(directory):
        result = {"marker": sha256((directory / "marker").read_bytes()).hexdigest()}
        if directory.name in ("native-print", "print", "print-changed"):
            result.update(
                {
                    f"emphasis-print-{width}.{kind}": digest * 64
                    for width in native.EMPHASIS_WIDTHS
                    for kind, digest in (("pdf", "a"), ("txt", "b"))
                }
            )
        return result

    monkeypatch.setattr(native, "server_at", server)
    monkeypatch.setattr(native, "observed_cases", child)
    monkeypatch.setattr(native, "capture_native", lambda directory, _root: {"stage": directory.name})
    monkeypatch.setattr(native, "hashes", hashes)
    monkeypatch.setattr(native, "print_hashes", hashes)
    monkeypatch.setattr(native, "inventory", lambda _path: files)
    monkeypatch.setattr(native, "check_guide", lambda *_args: None)
    monkeypatch.setattr(native.perf, "check", lambda *_args: None)
    monkeypatch.setattr(native.perf, "require_targets", lambda report: report["perfMeasurements"])
    monkeypatch.setattr(native.perf, "check_perf_measurements", lambda *_args: None)
    monkeypatch.setattr(native.travel, "check_measurements", lambda *_args: None)
    check_report = native.check_report
    monkeypatch.setattr(
        native,
        "check_report",
        lambda report, source, files: check_report(
            report, source, files, guide_directory=native.DIRECTORY, print_directory=native.PRINT_DIRECTORY
        ),
    )
    monkeypatch.setattr(native, "DIRECTORY", tmp_path / "guides")
    monkeypatch.setattr(native, "PRINT_DIRECTORY", tmp_path / "print")
    output = tmp_path / "receipt.json"
    result = native.run(source, output)
    assert json.loads(output.read_text()) == result
    assert (
        observed
        == [*stages, *native.EMPHASIS_CASES, *native.PERF_CASES, "lifecycle", *native.TRAVEL_CASES, "joint"]
        and not active
    )
    assert result["source"] == source and result["scope"] == "isolated-synthetic-only"
    assert result["input_ranges"] == {"stage": "input-ranges"}
    assert result["distribution"] == native.fingerprint(files) and result["feature_flag"] == "on-for-fixture"
    assert result["print_artifacts"] == hashes(native.PRINT_DIRECTORY)
    for key, value in (
        ("source", {}),
        ("capability", "old"),
        ("externalRequests", 1),
        ("print_artifacts", {}),
        ("emphasisCases", []),
        ("emphasisMeasurements", []),
        ("emphasis_script", "bad"),
        ("emphasis_runner", "bad"),
        ("emphasisBrowser", "Chromium 140.0"),
        ("emphasisObservations", {}),
    ):
        bad = result | {key: value}
        with expected_error(ValueError):
            native.check_report(bad, source, files)
    with expected_error(ValueError, match="上書き"):
        native.run(source, tmp_path / "other.json")
    monkeypatch.setattr(native, "DIRECTORY", tmp_path / "guides-new")
    with expected_error(ValueError, match="隔離印刷"):
        native.run(source, tmp_path / "other.json")
    error = "capability"
    with expected_error(ValueError, match="能力世代"):
        native.run(source, tmp_path / "other.json")
    assert not active
    error = "chart-presentation"
    with expected_error(ValueError, match="グラフ表示"):
        native.run(source, tmp_path / "other.json")
    assert not active
    for error in [*list(stages)[1:], "emphasis", "perf", "lifecycle", "travel"]:
        with expected_error(ValueError, match="異なるブラウザー|配布元"):
            native.run(source, tmp_path / "other.json")
        assert not active
    error = None
    monkeypatch.setattr(native, "DIRECTORY", tmp_path / "guides-changed")
    monkeypatch.setattr(native, "PRINT_DIRECTORY", tmp_path / "print-changed")
    measures = iter((files, files | {"bad": "c" * 64}))
    monkeypatch.setattr(native, "inventory", lambda _: next(measures))
    with expected_error(ValueError, match="配布資材が検証中"):
        native.run(source, tmp_path / "other.json")
    assert not (tmp_path / "other.json").exists()


def test_item_evidence_cli_independent_unit(tmp_path, monkeypatch, expected_error, capsys):
    """受入項目の全収集・正しい対応・同じSHAの目次を、別版・余分・不正画像・CLIでも拒否確認する。"""
    import base64
    import json
    import runpy
    import sys
    from xml.etree import ElementTree

    from packages.tools.testing import evidence
    from tests.architecture.test_http_evidence import add_case, operation_sample, portal_responses

    out = tmp_path / "build/evidence"
    out.mkdir(parents=True)
    screens = tmp_path / "tests/e2e/screens.json"
    screens.parent.mkdir(parents=True)
    links = screens.with_name("evidence-links.json")
    node = "tests/test_api.py::test_portal_journey"
    plain = "tests/test_demo.py::test_plain"
    requirements = {node: "画面と通信", plain: "純粋検査"}
    (out / "requirements.json").write_text(json.dumps(requirements))
    screens.write_text(json.dumps({"document": "公開文書", "unlinked": "別工程"}))
    links.write_text(json.dumps({node: ["document"]}))
    (out / "test-plan.json").write_text(json.dumps(list(requirements)))
    rows = ElementTree.Element("testsuite")
    sample = operation_sample(node, outputs=portal_responses())
    sample["command"] = ["python -m pytest"]
    add_case(rows, sample)
    add_case(rows, {"nodeid": [plain], "command": ["fixture"], "observation": ["result = 2"]})
    result = out / "tests.xml"
    ElementTree.ElementTree(rows).write(result)
    image = base64.b64decode(
        "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+j1WQAAAAASUVORK5CYII="
    )
    (out / "screenshots").mkdir()
    for name in ("document", "unlinked"):
        (out / "screenshots" / (name + ".png")).write_bytes(image)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("VERIFIED_COMMIT", "a" * 40)
    monkeypatch.setenv("GITHUB_REPOSITORY", "fixture/repository")
    monkeypatch.setenv("GITHUB_RUN_ID", "42")
    monkeypatch.setattr(sys, "argv", ["evidence", "--cases-only"])
    runpy.run_module("packages.tools.testing.evidence", run_name="__main__")
    assert "2 件" in capsys.readouterr().out
    monkeypatch.setattr(sys, "argv", ["evidence"])
    runpy.run_module("packages.tools.testing.evidence", run_name="__main__")
    evidence.report(out, check=True)
    index = (out / "evidence.md").read_text()
    assert "/commit/" + "a" * 40 in index and "/actions/runs/42" in index
    assert len(list((out / "items").glob("*.md"))) == 4
    assert "関連するHTTP検査" not in (out / "items" / evidence.item_name("browser-unlinked")).read_text()
    assert "関連する実ブラウザー" not in (out / "items" / evidence.item_name(plain)).read_text()
    assert evidence.block("text", "a" + "`" * 4).startswith("`" * 5 + "text\n")
    assert evidence.item_name("日本語/a") != evidence.item_name("日本語?a")
    (out / "evidence.md").write_text("wrong")
    with expected_error(ValueError, match="目次"):
        evidence.report(out, check=True)
    (out / "evidence.md").write_text(index)
    extra = out / "items" / "extra.md"
    extra.write_text("not collected")
    with expected_error(ValueError, match="実行結果のない"):
        evidence.report(out, check=True)
    extra.unlink()
    for failure in ("failure", "error", "skipped"):
        added = ElementTree.SubElement(rows[1], failure)
        ElementTree.ElementTree(rows).write(result)
        with expected_error(ValueError, match="未成功"):
            evidence.validate_cases(out)
        rows[1].remove(added)
    rows.append(deepcopy(rows[0]))
    ElementTree.ElementTree(rows).write(result)
    with expected_error(ValueError, match="重複"):
        evidence.validate_cases(out)
    del rows[-1]
    ElementTree.ElementTree(rows).write(result)
    with expected_error(ValueError, match="未実行"):
        list(evidence.cases(out, requirements | {"missing": "未実施"}))
    for broken in ({}, [], {node: "document"}, {node: []}, {node: [1]}, {"missing": ["document"]}):
        links.write_text(json.dumps(broken))
        with expected_error(ValueError, match="対応"):
            evidence.screen_links(requirements, {"document": "公開"})
    links.write_text(json.dumps({node: ["document"]}))
    with expected_error(ValueError, match="不正|対応|画面"):
        list(evidence.pages(out, requirements, {}))
    with expected_error(ValueError, match="BAD"):
        list(evidence.pages(out, requirements, {"document": "公開", "BAD": "不正"}))


def test_core_capture_independent_unit(tmp_path, monkeypatch, expected_error):
    """通常撮影の全バイト・実行試行・生成元を照合し、実OCRの未完了や配布原本の変更を拒否する。"""
    import json
    import runpy
    import sys
    from copy import deepcopy
    from pathlib import Path
    from unittest.mock import Mock

    from packages.tools.build_frontend import DIST, inventory
    from packages.tools.ci import (
        browser_runs,
        browser_trace,
        core_capture,
        native_distribution,
        provenance,
        screen_privacy,
    )
    from packages.tools.ci import guide_stage_ranges as ranges
    from packages.tools.testing import frontend_build_coverage
    from tests.distribution_fixtures import guide_range_fixture, synthetic_guide_range_plan

    c = core_capture
    source = {"sha": "a" * 40, "run": "1", "repository": "fixture/wiki", "event": "push", "pr": ""}
    current = 1
    origin = {"artifact": "17", "digest": "b" * 64, "attempt": "1"}
    origin_normalized = origin | {"attempt": 1}
    guide_origin = {"artifact": "18", "digest": "c" * 64, "attempt": "1"}
    primary_receipt = {
        "source": source,
        "workers": 2,
        "stages": [{"id": name, "result": "成功", "elapsed_ms": 1} for name in browser_runs.CAPTURE_STAGES],
    }
    primary_trace = {
        "source": source,
        "inventory": {},
        "stages": {name: {} for name in browser_runs.CAPTURE_STAGES},
    }
    guide_receipt = {
        "source": source,
        "workers": 1,
        "stages": [{"id": "guides", "result": "成功", "elapsed_ms": 2}],
    }
    guide_trace = primary_trace | {"stages": {"guides": {}}}
    guide_http = '["initial","GET","/api/me",200,[]]\n'
    root, staged, checkout = (tmp_path / name for name in ("capture-source", "artifact", "consumer"))
    root.mkdir()
    staged.mkdir()
    checkout.mkdir()
    expected_ranges = synthetic_guide_range_plan()
    monkeypatch.setattr(ranges, "plan", lambda _: expected_ranges)
    monkeypatch.setattr(ranges, "source_guard", lambda *_: None)
    raw = {
        "build/verified-site/app.py": b"print('fixture')",
        "build/verified-site/release.json": json.dumps({"sha": source["sha"]}).encode(),
        "build/verified-site/guide-images/example.png": b"fixture guide",
        "build/verified-site/guide-pages/example.html": b"fixture example",
        **{f"{folder}/example.png": f"fixture {folder}".encode() for folder in c.IMAGE_DIRS},
        str(c.CONTROL): b"synthetic positive",
        "build/evidence/browser.jsonl": b'["initial","GET","/api/catalog",200,[]]\n',
        str(browser_runs.RUN_RECEIPT): c.encoded(primary_receipt, sort=False),
        str(browser_trace.REPORT): c.encoded(primary_trace, ascii=True),
        str(ranges.REPORT): c.encoded(
            guide_range_fixture(
                source, root, c.encoded(primary_receipt, sort=False), part="capture", expected=expected_ranges
            )
        ),
        str(frontend_build_coverage.REPORT): b'{"attempt":1}',
        "build/evidence/recovery.json": json.dumps(
            {
                "source": source,
                "environment": "ローカル配布E2E",
                "observations": ["配布版一致", "版不一致を拒否", "切り戻し後の版一致"],
                "browser_job": "distribution-capture",
            }
        ).encode(),
    }
    for name, data in raw.items():
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    report_path = root / "build/frontend.json"
    raw["build/frontend.json"] = json.dumps({"sha": source["sha"], "files": inventory(root / c.SITE)}).encode()
    report_path.write_bytes(raw["build/frontend.json"])
    monkeypatch.setattr(
        native_distribution, "DERIVED", {"release.json", "guide-images/example.png", "guide-pages/example.html"}
    )
    listed = set(raw) - {c.CONTROL} | c.FINAL_ONLY
    monkeypatch.setattr(c, "files", lambda *args, **kwargs: sorted(listed))
    monkeypatch.setattr(provenance, "files", c.files)
    from packages.tools.ci import portal_shards

    shard_check = Mock()
    monkeypatch.setattr(portal_shards, "check_capture", shard_check)
    browser = Mock()
    trace = Mock()
    receipt = Mock()
    monkeypatch.setattr(browser_runs, "check_receipt", browser)
    monkeypatch.setattr(browser_trace, "check_report", trace)
    monkeypatch.setattr(frontend_build_coverage, "verify_receipt", receipt)
    monkeypatch.setattr(provenance, "identity", lambda: source)
    monkeypatch.setattr(native_distribution, "attempt", lambda: current)
    monkeypatch.setenv("CAPTURE_PRODUCER", json.dumps(origin))
    monkeypatch.setenv("GUIDES_PRODUCER", json.dumps(guide_origin))

    def cli(action, argument, directory):
        with monkeypatch.context() as local:
            local.chdir(directory)
            local.setattr(sys, "argv", ["core_capture", action, str(argument)])
            runpy.run_module("packages.tools.ci.core_capture", run_name="__main__")

    cli("seal", ".", root)
    record = json.loads((root / c.CAPTURE).read_text())
    assert record["source"] == source and record["attempt"] == current
    assert set(record["files"]) == set(raw)
    shard_check.assert_called_once_with(Path("."), root, source, current)
    browser.assert_called_once()
    trace.assert_called_once()
    receipt.assert_called_once()
    with expected_error(ValueError, match="版が異なります"):
        report_path.write_text(json.dumps({"sha": "c" * 40, "files": {}}))
        c.validate_browser(root, root, source, current)
    report_path.write_bytes(raw["build/frontend.json"])
    recovery = root / "build/evidence/recovery.json"
    recovery.write_text("{}")
    with expected_error(ValueError, match="復旧実測"):
        c.validate_browser(root, root, source, current)
    recovery.write_bytes(raw["build/evidence/recovery.json"])
    frontend_receipt = root / frontend_build_coverage.REPORT
    frontend_receipt.write_text('{"attempt":2}')
    with expected_error(ValueError, match="再生成の試行"):
        c.validate_browser(root, root, source, current)
    frontend_receipt.write_bytes(raw[str(frontend_build_coverage.REPORT)])
    link = tmp_path / "linked-capture"
    link.symlink_to(root, target_is_directory=True)
    with expected_error(ValueError, match="リンク"):
        c.captured(link, root, source, current)
    with expected_error(ValueError, match="実原本"):
        c.file_hashes(root, ["missing.png"])
    (root / "linked.png").symlink_to(root / c.CONTROL)
    with expected_error(ValueError, match="実原本"):
        c.file_hashes(root, ["linked.png"])
    c.copy_verified(root, staged, {c.CAPTURE.as_posix(), *record["files"]})
    with expected_error(ValueError, match="上書き"):
        c.copy_verified(root, staged, {c.CAPTURE.as_posix()})
    capture_path = staged / c.CAPTURE
    contents = capture_path.read_bytes()
    capture_path.unlink()
    capture_path.symlink_to(root / c.CAPTURE)
    with expected_error(ValueError, match="リンク"):
        c.check_capture(staged, root, source, current, extracted=True)
    capture_path.unlink()
    capture_path.write_bytes(contents)
    other = staged / "extra.txt"
    other.touch()
    with expected_error(ValueError, match="欠落・余剰"):
        c.check_capture(staged, root, source, current, extracted=True)
    other.unlink()
    changed = deepcopy(record)
    changed["files"][c.CONTROL] = "0" * 64
    capture_path.write_text(json.dumps(changed))
    with expected_error(ValueError, match="原本・SHA・試行"):
        c.check_capture(staged, root, source, current, extracted=True)
    capture_path.write_bytes(contents)
    with expected_error(ValueError, match="分離"):
        c.import_capture(staged, staged, source, origin, current)
    native_checkout = tmp_path / "native-consumer"
    native_checkout.mkdir()
    cli("native-input", staged, native_checkout)
    shard_check.assert_called_with(staged, native_checkout, source, current)
    assert inventory(native_checkout / DIST) == inventory(root / c.SITE)
    shard_check.side_effect = ValueError("撮影範囲の欠測")
    with expected_error(ValueError, match="撮影範囲の欠測"):
        cli("import", staged, checkout)
    assert not (checkout / DIST).exists()
    shard_check.side_effect = None
    cli("import", staged, checkout)
    assert inventory(checkout / DIST) == {"app.py": inventory(root / c.SITE)["app.py"]}
    guide_checkout = tmp_path / "guide-consumer"
    guide_checkout.mkdir()
    guide_archive = tmp_path / "guide-archive"
    guide_archive.mkdir()
    cli("guide-input", staged, guide_checkout)
    assert (guide_checkout / DIST / "guide-pages/example.html").read_bytes() == b"fixture example"
    shard_check.assert_called_with(staged, guide_checkout, source, current)
    guide_image = guide_checkout / DIST / "guide-images/example.png"
    guide_image.parent.mkdir()
    guide_image.write_bytes(raw["build/verified-site/guide-images/example.png"])
    guide_reports = tmp_path / "guide-reports"
    guide_reports.mkdir()
    (guide_reports / browser_runs.RUN_RECEIPT.name).write_bytes(c.encoded(guide_receipt, sort=False))
    (guide_reports / browser_trace.REPORT.name).write_bytes(c.encoded(guide_trace, ascii=True))
    (guide_reports / c.HTTP_LOG.name).write_text(guide_http)
    (guide_reports / ranges.REPORT.name).write_bytes(
        c.encoded(
            guide_range_fixture(
                source, root, c.encoded(guide_receipt, sort=False), part="guides", expected=expected_ranges
            )
        )
    )
    guide_image.write_bytes(b"wrong")
    with expected_error(ValueError, match="配布原本"):
        c.seal_guides(guide_checkout, guide_checkout, source, origin, current, guide_reports)
    guide_image.write_bytes(raw["build/verified-site/guide-images/example.png"])
    cli("seal-guides", guide_reports, guide_checkout)
    guide_file = guide_archive / c.GUIDES
    guide_file.write_bytes((guide_checkout / c.GUIDES).read_bytes())
    guide_bytes = guide_file.read_bytes()
    guide_file.unlink()
    guide_file.symlink_to(guide_checkout / c.GUIDES)
    with expected_error(ValueError, match="実ファイル"):
        c.read_guides(guide_archive, record, origin_normalized, guide_origin, source, current)
    guide_file.unlink()
    guide_file.write_bytes(guide_bytes + b" ")
    with expected_error(ValueError, match="原本"):
        c.read_guides(guide_archive, record, origin_normalized, guide_origin, source, current)
    guide_file.write_bytes(guide_bytes)
    guide_data = json.loads(guide_bytes)
    for changed in (
        guide_data | {"extra": "invalid"},
        guide_data | {"imported": guide_data["imported"] | {"source": source | {"run": "wrong"}}},
    ):
        guide_file.write_bytes(c.encoded(changed))
        with expected_error(ValueError, match="原本"):
            c.read_guides(guide_archive, record, origin_normalized, guide_origin, source, current)
    guide_file.write_bytes(guide_bytes)
    imported_receipt = checkout / c.IMPORTED
    imported_bytes = imported_receipt.read_bytes()
    assert json.loads(imported_bytes) == c.import_record(record, origin_normalized)
    for different in (origin | {"artifact": "18"}, origin | {"digest": "c" * 64}):
        with expected_error(ValueError, match="取得時と検査時"):
            c.verify(checkout, checkout, source, different, current, guide_archive, guide_origin)
    imported_receipt.unlink()
    with expected_error(ValueError, match="取得時と検査時"):
        c.verify(checkout, checkout, source, origin, current, guide_archive, guide_origin)
    imported_receipt.symlink_to(root / c.CAPTURE)
    with expected_error(ValueError, match="取得時と検査時"):
        c.verify(checkout, checkout, source, origin, current, guide_archive, guide_origin)
    imported_receipt.unlink()
    imported_receipt.write_bytes(imported_bytes)
    capture_bytes = (checkout / c.CAPTURE).read_bytes()
    (checkout / c.CAPTURE).write_bytes(capture_bytes + b" ")
    with expected_error(ValueError, match="取得時と検査時"):
        c.verify(checkout, checkout, source, origin, current, guide_archive, guide_origin)
    (checkout / c.CAPTURE).write_bytes(capture_bytes)
    with expected_error(ValueError, match="上書き"):
        c.import_capture(staged, checkout, source, origin, current)
    app = checkout / DIST / "app.py"
    app.write_bytes(b"changed")
    with expected_error(ValueError, match="合成後"):
        c.verify(checkout, checkout, source, origin, current, guide_archive, guide_origin)
    app.write_bytes(raw["build/verified-site/app.py"])
    blocked = Mock(side_effect=ValueError("OCR refused"))
    monkeypatch.setattr(c, "verify_privacy", blocked)
    with expected_error(ValueError, match="OCR refused"):
        c.verify(checkout, checkout, source, origin, current, guide_archive, guide_origin)
    assert not (checkout / c.PROOF).exists()
    ocr = Mock()
    monkeypatch.setattr(screen_privacy, "verify", ocr)
    cli("verify", guide_archive, checkout)
    assert [call.args for call in ocr.call_args_list] == [
        (checkout / folder, checkout / c.CONTROL) for folder in c.IMAGE_DIRS
    ]
    assert inventory(checkout / DIST) == inventory(root / c.SITE)
    c.check_proof(checkout, checkout, source, current)
    proof_file = checkout / c.PROOF
    proof = json.loads(proof_file.read_text())
    assert proof["producer"] == origin_normalized and proof["capture"] == record
    assert proof["imported"] == json.loads(imported_bytes)
    assert set(proof["privacy"]["images"]) == {f"{folder}/example.png" for folder in c.IMAGE_DIRS}
    for changed in (
        proof | {"extra": "bad"},
        proof | {"guides": proof["guides"] | {"producer": origin_normalized}},
        proof | {"guides": proof["guides"] | {"sha256": "a" * 64}},
        proof | {"guides": proof["guides"] | {"data": proof["guides"]["data"] | {"extra": "invalid"}}},
        proof | {"producer": origin | {"artifact": "0"}},
        proof | {"imported": proof["imported"] | {"capture_sha256": "0" * 64}},
        proof | {"capture": record | {"extra": "bad"}},
        proof | {"capture": record | {"source": source | {"run": "2"}}},
        proof | {"capture": record | {"attempt": current + 1}},
        proof | {"capture": record | {"files": record["files"] | {c.CONTROL: "not a digest"}}},
        proof | {"capture": record | {"files": record["files"] | {"build/frontend.json": "0" * 64}}},
        proof | {"privacy": proof["privacy"] | {"images": {}}},
    ):
        proof_file.write_text(json.dumps(changed))
        with expected_error(ValueError, match="結合証跡|成果物ID"):
            c.check_proof(checkout, checkout, source, current)
    proof_file.write_text(json.dumps(proof))
    proof_file.unlink()
    proof_file.symlink_to(root / c.CAPTURE)
    with expected_error(ValueError, match="リンク"):
        c.check_proof(checkout, checkout, source, current)
    proof_file.unlink()
    proof_file.write_text(json.dumps(proof))
    c.check_proof(checkout, checkout, source, current)

    # コピー後の原本・CDK入力・OCR実行中・配布復元時の独立境界。成功時の別実ファイルを保ち、
    # 各境界で返る観測の不一致だけを注入する。
    for failure, pattern in (
        ("copy", "取得後の原本"),
        ("existing-dist", "合成入力を上書き"),
        ("base-inventory", "合成入力が撮影元"),
        ("manifest-byte", "manifestのバイト"),
    ):
        consumer = tmp_path / failure
        consumer.mkdir()
        with monkeypatch.context() as local:
            if failure == "copy":
                local.setattr(c, "check_capture", Mock(side_effect=[record, record | {"attempt": 2}]))
            elif failure == "existing-dist":
                (consumer / DIST).mkdir(parents=True)
            elif failure == "base-inventory":
                local.setattr(c, "inventory", Mock(return_value={}))
            else:
                # 同じJSONでも、取得したmanifestの実バイトが違えば拒否する。
                (staged / c.CAPTURE).write_bytes(contents + b" ")
            with expected_error(ValueError, match=pattern):
                c.import_capture(staged, consumer, source, origin, current)
            if failure == "manifest-byte":
                (staged / c.CAPTURE).write_bytes(contents)
    for failure, pattern in (
        ("ocr-changed", "OCR後の原本"),
        ("full-inventory", "独立ブラウザー計測の配布資材"),
    ):
        consumer = tmp_path / failure
        consumer.mkdir()
        c.import_capture(staged, consumer, source, origin, current)
        base = inventory(consumer / DIST)
        with monkeypatch.context() as local:
            local.setattr(c, "verify_privacy", Mock())
            if failure == "ocr-changed":
                local.setattr(c, "check_capture", Mock(side_effect=[record, record | {"attempt": 2}]))
            else:
                local.setattr(c, "inventory", Mock(side_effect=[base, {}]))
            with expected_error(ValueError, match=pattern):
                c.verify(consumer, consumer, source, origin, current, guide_archive, guide_origin)
        assert not (consumer / c.PROOF).exists()


def test_cedar_policy_unit_registration(monkeypatch):
    """並列・表計算の認可証跡受領器の実ソースを独立単体へ明示し、未登録の分類と区別する。"""
    import hashlib
    import tomllib
    from pathlib import Path

    from packages.tools.testing import coverage_gate

    registered = {
        "packages/tools/testing/graph_policy96.py",
        "packages/tools/testing/native_policy96.py",
    }
    selected = coverage_gate.independent_unit_files()
    assert registered <= selected <= coverage_gate.coverage_inventory(True)
    settings = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["unit"]
    assert "tests/architecture/test_expanded_unit88.py" in settings["tests"]
    assert not registered & set(coverage_gate.branchless_unit_files())
    # 分類入口の構造検査専用ダミー集計。実網羅率として報告しない。
    all_files = dict.fromkeys(
        coverage_gate.coverage_inventory(False),
        {"summary": {"num_statements": 1, "covered_lines": 0, "num_branches": 0, "covered_branches": 0}},
    )
    report = coverage_gate.scope_inventory(all_files)
    for name in registered:
        row = report["files"][name]
        assert row["classification"] == "independent"
        assert row["source_sha256"] == hashlib.sha256(Path(name).read_bytes()).hexdigest()
        assert row["evidence"] == [
            {"producer": "acceptance", "artifact": "build/unit-coverage.json", "reason": "独立ファイル下限"}
        ]
    # 対象を外すと実ソースの分類が独立から未登録へ変わり、同じ測定として数えられない。
    before = coverage_gate.unit_modules()
    monkeypatch.setattr(
        coverage_gate,
        "unit_modules",
        lambda: [module for module in before if module.replace(".", "/") + ".py" not in registered],
    )
    changed = coverage_gate.scope_inventory(all_files)
    assert changed["counts"]["independent"] == report["counts"]["independent"] - 2
    assert changed["counts"]["unregistered"] == report["counts"]["unregistered"] + 2
    for name in registered:
        assert changed["files"][name]["classification"] == "unregistered"
        assert not changed["files"][name]["evidence"]


def test_registered_coverage_scope_is_required(monkeypatch, expected_error, capsys):
    """正式の全体計測は独立単体・専用の未登録を拒否し、全生産元・成果物を必須検証へ接続する。"""
    import sys
    from pathlib import Path

    import yaml

    from packages.tools.ci.design_check import INPUTS
    from packages.tools.ci.evidence_inputs import artifact_paths, check_declared
    from packages.tools.testing import coverage_gate

    # 分母の分類だけを検査する合成集計。実位置の測定合格とは別に判定する。
    files = {
        name: {"summary": {"num_statements": 1, "covered_lines": 0, "num_branches": 0, "covered_branches": 0}}
        for name in coverage_gate.coverage_inventory(False)
    }
    current = coverage_gate.scope_inventory(files)
    assert current["counts"]["unregistered"] == 0
    lines = coverage_gate.scope_rows(files, require_registered=True)
    assert "未登録・全体観測では完了しない" not in "\n".join(lines)

    omitted = "packages/tools/testing/failure_delivery.py"
    with monkeypatch.context() as incomplete:
        incomplete.delitem(coverage_gate.DEDICATED_COVERAGE, omitted)
        diagnostic = coverage_gate.scope_rows(files)
        assert any(omitted in row and "未登録・全体観測では完了しない" in row for row in diagnostic)
        with expected_error(ValueError, match="未登録の正本.*failure_delivery.py"):
            coverage_gate.scope_rows(files, require_registered=True)

    observed = []

    def full_report(**options):
        observed.append(options)
        return ["正式計測"]

    with monkeypatch.context() as local:
        local.setattr(sys, "argv", ["coverage_gate"])
        local.setattr(coverage_gate, "coverage_report", full_report)
        coverage_gate.main()
        assert observed == [{"require_registered": True}]
        assert capsys.readouterr().out == "正式計測\n"

    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    inputs = check_declared(INPUTS, jobs)
    required = set()
    pending = ["test"]
    while pending:
        job = pending.pop()
        if job in required:
            continue
        required.add(job)
        needs = jobs[job].get("needs", [])
        pending.extend([needs] if isinstance(needs, str) else needs)

    dedicated = {
        (entry["producer"], entry["artifact"]) for row in current["files"].values() for entry in row["evidence"]
    }
    assert dedicated
    assert all(producer in required for producer, _ in dedicated)
    for producer, artifact in dedicated:
        produced = set(artifact_paths(jobs, producer))
        if producer == "distribution":
            # 合成directoryへの受け渡しは、実配布の両原本・結合工程・raw入力を照合する。
            owners = set(jobs["distribution"]["needs"])
            assert {"distribution-core", "native-browser"} <= owners
            assert any(artifact in artifact_paths(jobs, owner) for owner in owners)
            assert artifact.removeprefix("build/evidence/") in inputs
        elif producer == "replay" and artifact.startswith("build/evidence/"):
            assert "build/" + artifact.removeprefix("build/evidence/") in produced
            assert artifact.removeprefix("build/evidence/") in inputs
        else:
            assert artifact in produced, (producer, artifact)
    assert {"acceptance", "architecture", "replay", "native-coverage", "native-pyodide-unit", "distribution"} <= {
        producer for producer, _ in dedicated
    }


def test_native_emphasis_required_receipt(expected_error, tmp_path):
    """二幅の部分強調・同版・値と実PDFの照合、旧案内分母を保った独立stageを欠測・偽観測から守る。"""
    import copy
    import json
    import subprocess
    from pathlib import Path

    from packages.tools.ci import native_spreadsheet_browser as native
    from tests.distribution_fixtures import native_emphasis_fixture, native_print_fixture

    printed = native_print_fixture(tmp_path / "print")["print_artifacts"]
    rows = native_emphasis_fixture(printed)
    native.check_emphasis_measurements(rows, printed=printed)
    native.check_emphasis_measurements(rows[:1], widths=(1280,), printed=printed)
    native.check_emphasis_measurements(rows[1:], widths=(320,), printed=printed)
    for invalid in (None, [], rows[:1], rows + rows[:1], rows[::-1]):
        with expected_error(ValueError, match="部分強調"):
            native.check_emphasis_measurements(invalid, printed=printed)
    for key, bad in (
        ("case", "emphasis-320"),
        ("width", True),
        ("id", "wrong"),
        ("revision", "invalid"),
        ("printRevision", "f" * 32),
        ("marked", 1),
        ("literal", False),
        ("formulaRaw", False),
        ("print", False),
        ("pdf", False),
        ("save", "200"),
        ("publish", 200),
        ("intent", "text"),
        ("sourceKept", False),
        ("raw", rows[0]["raw"] | {"numeric": "12.5"}),
        ("rendered", rows[0]["rendered"] | {"formula": "前重要後"}),
        ("printed", rows[0]["printed"] | {"literal": "通常値"}),
        ("pdfSha", "f" * 64),
        ("pdfTextSha", "f" * 64),
    ):
        damaged = copy.deepcopy(rows)
        damaged[0][key] = bad
        with expected_error(ValueError, match="部分強調"):
            native.check_emphasis_measurements(damaged, printed=printed)
    for key in ("raw", "printed", "pdfSha", "sourceKept"):
        damaged = copy.deepcopy(rows)
        del damaged[0][key]
        with expected_error(ValueError, match="部分強調"):
            native.check_emphasis_measurements(damaged, printed=printed)
    damaged = copy.deepcopy(rows)
    damaged[0]["extra"] = True
    with expected_error(ValueError, match="部分強調"):
        native.check_emphasis_measurements(damaged, printed=printed)
    damaged = copy.deepcopy(rows)
    damaged[1]["id"] = damaged[0]["id"]
    with expected_error(ValueError, match="重複"):
        native.check_emphasis_measurements(damaged, printed=printed)
    damaged = copy.deepcopy(rows)
    damaged[1]["revision"] = damaged[1]["printRevision"] = damaged[0]["revision"]
    with expected_error(ValueError, match="重複"):
        native.check_emphasis_measurements(damaged, printed=printed)
    # Nodeの実scope集合を全件照合。既存画像は一つも欠測・重複させず、新画像は両専用scopeだけ。
    script = """
const assert=require("node:assert/strict");
const {expectedCaptures}=require("./tests/e2e/native_guide_capture.cjs");
const rows=require("./tests/e2e/native_guide_map.json");
const scopes=["base","advanced","formula","functions","data","pivot","chart","review","evidence",
 "rules","sheets","import","export","perf-1280","perf-768","travel-parent","travel-independent","joint",
 "emphasis-1280","emphasis-320"];
const all=Object.values(rows).flatMap(row=>row.images);
const collected=scopes.flatMap(scope=>[...expectedCaptures(scope)]);
assert.equal(collected.length,new Set(collected).size);
assert.deepEqual(collected.sort(),all.sort());
for(const width of [1280,320]){
 const values=[...expectedCaptures("emphasis-"+width)];
 assert.deepEqual(values.sort(),["convert","inline","grid","reader","print-preview"].map(stage=>"emphasis-"+stage+"-"+width).sort());
}
for(const scope of ["base","export","native"])assert.ok([...expectedCaptures(scope)].every(v=>!v.startsWith("emphasis-")));
"""
    subprocess.run(["node", "-e", script], check=True)
    source = Path(".github/workflows/check.yml").read_text(encoding="utf-8")
    import yaml

    from packages.tools.ci.gates import GATES

    jobs = yaml.safe_load(source)["jobs"]
    assert "python -m packages.tools.ci.native_spreadsheet_browser" in source
    assert jobs["native-browser"]["timeout-minutes"] == 25
    assert "native-browser" in jobs["distribution"]["needs"]
    assert "distribution" in jobs["reports"]["needs"]
    assert {"native-browser", "distribution"} <= set(GATES["G4"])
    assert (
        json.loads(Path("tests/e2e/native_guide_map.json").read_text())["UI-262"]["cases"][-2:]
        == native.EMPHASIS_CASES
    )


def test_operations96_receipt_facts(tmp_path, expected_error):
    """旧168認可ケースの実属性取得元・物理行版・拒否時差分を受領し、欠落・付替え・過剰変更を拒否する。"""
    import json
    from copy import deepcopy
    from xml.etree.ElementTree import Element, ElementTree, SubElement

    from packages.tools.testing import operations_policy96 as policy
    from tests.operations_policy96 import synthetic_receipt

    cases = policy.expected_cases()
    assert len(cases) == 168
    original = [synthetic_receipt(actor, operation) for actor, operation in cases]
    path = tmp_path / "operations.xml"

    def write(rows):
        xml = Element("testsuite")
        SubElement(xml, "property", name="operation_observations96", value=json.dumps(rows))
        ElementTree(xml).write(path)

    def invalid(actor, operation, mutate):
        copy = deepcopy(original)
        row = next(item for item in copy if (item["actor"], item["operation"]) == (actor, operation))
        mutate(row)
        write(copy)
        with expected_error(ValueError, match="追加認可"):
            policy.extract_operations96(path)

    write(original)
    report = policy.extract_operations96(path)
    assert report["rows"] == original and report["attribute_sources"] == policy.ATTRIBUTE_SOURCES
    for malformed in (None, {}, [None], original[:-1], original + [original[0]]):
        write(malformed)
        with expected_error(ValueError, match="追加認可"):
            policy.extract_operations96(path)
    for mutation in (
        lambda r: r.pop("facts"),
        lambda r: r.pop("changed"),
        lambda r: r.pop("delta"),
        lambda r: r.update(extra=True),
        lambda r: r.update(actor=[]),
        lambda r: r.update(actor="unknown"),
        lambda r: r.update(route="GET /unknown"),
        lambda r: r.update(condition="wrong"),
        lambda r: r.update(expected=False),
        lambda r: r.update(allowed=False),
        lambda r: r.update(status=True),
        lambda r: r.update(status=403),
        lambda r: r.update(facts=[]),
        lambda r: r["facts"].pop("currentAdmin"),
        lambda r: r["facts"].update(extra="unknown"),
        lambda r: r["facts"].update(disabled=0),
        lambda r: r["facts"].update(projectLeaders=["leader"]),
        lambda r: r["facts"].update(currentAdmin=False),
        lambda r: r["facts"].update(authObserved=False),
        lambda r: r["facts"].update(reporter="other"),
        lambda r: r["facts"].update(approved=True),
        lambda r: r["facts"].update(receiptOwner="admin"),
        lambda r: r["facts"].update(receiptId="b" * 64),
        lambda r: r.update(delta=None),
        lambda r: r.update(delta=[None]),
        lambda r: r.update(delta=[["doc", "doc"]]),
        lambda r: r.update(delta=[["doc", "", None, 1]]),
        lambda r: r.update(delta=[["doc", "doc", True, 2]]),
        lambda r: r.update(delta=[["doc", "doc", 0, 2]]),
        lambda r: r.update(delta=[["doc", "doc", 1, True]]),
        lambda r: r.update(delta=[["doc", "doc", 1, 0]]),
        lambda r: r.update(delta=[["doc", "doc", 1, 2]]),
        lambda r: r.update(changed=[["doc", "doc"]]),
    ):
        invalid("admin", "policy_read", mutation)
    for mutation in (
        lambda r: r["facts"].update(receiptOwner="assigned"),
        lambda r: r["facts"].update(receiptId=None),
        lambda r: r["facts"].update(receiptId="bad"),
        lambda r: r["facts"].update(receiptId="c" * 64),
        lambda r: r["delta"][0].__setitem__(3, 3),
        lambda r: r["changed"].pop(),
    ):
        invalid("admin", "move_commit", mutation)
    invalid(
        "stale-admin",
        "policy_write",
        lambda r: r.update(changed=[["policy", "workflow"]], delta=[["policy", "workflow", None, 1]]),
    )
    invalid("reporter", "answer", lambda r: r.update(delta=[["inquiry-notice", "ticket", None, 1]]))
    invalid("admin", "policy_write", lambda r: r.update(changed=[], delta=[]))
    invalid("admin", "audit_export", lambda r: r.update(delta=[]))
    invalid("outside-auditor", "audit_export", lambda r: r["delta"][0].__setitem__(1, "wrong"))
    invalid("outsider", "unknown", lambda r: r["facts"].update(authObserved=True))
