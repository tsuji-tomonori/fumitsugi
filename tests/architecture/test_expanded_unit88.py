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
    with expected_error(SystemExit):
        invoke(browser_runs, "--part", "guides", "--guide-ranges")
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


def test_native_perf_receipt_boundaries(expected_error, tmp_path):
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
    markdown = perf.markdown(report)
    assert "| 1280 | 100.0 | 1000.0 | 達成 (100ms) | 達成 (1000ms) |" in markdown
    assert "| 768 | 101.0 | 1000.0 | 未達 (100ms) | 達成 (1000ms) |" in markdown
    assert any("達成判定なし" in row for row in markdown)
    one = {
        key: value
        for key, value in report["perfMeasurements"][0].items()
        if key not in ("derived", "derivedP95", "thresholdMetWithinLegalFixture")
    }
    one["operation"] = "input"
    assert perf.check_perf_measurements([one], ["perf-1280"], report["browser"], operation="input") == [one]
    with expected_error(ValueError, match="計測範囲"):
        perf.check_perf_measurements(
            [one | {"operation": "derived"}], ["perf-1280"], report["browser"], operation="input"
        )
    with expected_error(ValueError, match="計測範囲"):
        perf.check_perf_measurements([one], ["perf-1280"], report["browser"], operation="unknown")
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
            "rev": [{"id": "published", "title": "公開"}],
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

    from packages.backend.src import api, browser_session, schemas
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

        def renew_read(self):
            self.renewals += 1

        def window(self, kind, after, limit, *, memberships=None):
            self.windows.append((kind, after, limit, memberships))
            return [r for r in sorted(self.rows(kind), key=lambda r: r["id"]) if r["id"] > after][:limit]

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
    assert api.jwt_claims(request(claims=claims)) == claims
    for groups, expected in (
        (["admins", "auditors"], ("owner", True, True)),
        ('["admins"]', ("owner", False, True)),
        ("[auditors]", ("owner", True, False)),
        ([], ("owner", False, False)),
    ):
        assert api.principal(request(headers=headers, claims=claims | {"cognito:groups": groups})) == expected
    for supplied in ({}, claims | {"token_use": "id"}, claims | {"sub": ""}):
        with expected_error(Problem, match="ログイン"):
            api.principal(request(headers=headers, claims=supplied))
    for bad in (
        [],
        headers[:1],
        headers[1:],
        [(b"authorization", b"Basic bad"), headers[1]],
        [headers[0], (b"cookie", (browser_session.COOKIE + "=bad").encode())],
    ):
        with expected_error(Problem, match="再度ログイン"):
            api.principal(request(headers=bad, claims=claims))

    transactions = []
    dispatched = []

    @contextmanager
    def transaction(*, write=True):
        transactions.append(("enter", write))
        try:
            yield db
        finally:
            transactions.append(("exit", write))

    monkeypatch.setattr(api, "transaction", transaction)
    monkeypatch.setattr(api, "Objects", lambda: objects)
    monkeypatch.setattr(
        api.outbox, "dispatch", lambda items: dispatched.append(("dispatch", deepcopy(items), transactions[-1]))
    )
    monkeypatch.setattr(api.outbox, "recover", lambda: dispatched.append(("recover", transactions[-1])))
    for method, pattern, write, handoff in (
        ("GET", "/api/me", False, False),
        ("POST", "/api/search", False, True),
        ("POST", "/api/answers", False, True),
        ("GET", "/api/documents/{key}", False, True),
        ("GET", "/api/documents/{key}/attachments/{name}", False, True),
        ("GET", "/api/documents/{key}/versions/{revision}", False, True),
        ("GET", "/api/profile", False, True),
        ("POST", "/api/documents/{key}/approval-preview", False, False),
        ("PUT", "/api/profile", True, False),
        ("GET", "/api/documents/{key}/metrics", True, False),
    ):
        session = api.session(request(method, pattern), ("admin", False, True))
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
    assert db.renewals == 6
    assert dispatched == [
        ("recover", ("exit", False)),
        ("dispatch", [{"id": "synthetic-revision", "trace": "synthetic-trace"}], ("exit", True)),
    ]
    db.put("governance", {"id": "administrators", "generation": 3, "roles": {}, "disabled": ["owner"]})
    with expected_error(Problem, match="利用は停止"):
        next(api.session(request(), ("owner", False, False)))
    db.put("governance", {"id": "administrators", "generation": 4, "roles": {}, "disabled": []})
    active = api.session(request("GET", "/api/profile"), ("owner", False, False))
    context = next(active)
    db.put("governance", {"id": "administrators", "generation": 5, "roles": {}, "disabled": ["owner"]})
    with expected_error(Problem, match="利用は停止"):
        context.refresh()
    active.close()
    db.put("governance", {"id": "administrators", "generation": 6, "roles": {}, "disabled": []})
    assert api.me(owner)["admin"] is False
    monkeypatch.setenv("FUMITSUGI_APPROVAL_GRAPH_ENABLED", "1")
    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    monkeypatch.setenv("WIKI_DB", "isolated")
    monkeypatch.setenv("WIKI_OBJECTS", "isolated")
    observed = api.me(owner, catalog=True)
    assert (
        observed["native_spreadsheets"] is True
        and observed["approval_graph_enabled"] is True
        and observed["catalog_paging"]
    )
    monkeypatch.delenv("FUMITSUGI_NATIVE_SPREADSHEETS", raising=False)

    # FastAPI handlers are invoked directly; domain and storage primitives are real except for isolated I/O.
    assert (
        api.save_profile(schemas.ProfileUpdate(name="所有者", display_name="所有", expected=0), owner)[
            "generation"
        ]
        == 1
    )
    response = Response()
    assert api.my_profile(request(claims=claims), response, w=owner)["name"] == "所有者"
    assert response.headers["Cache-Control"] == "private, no-store"

    def contact(wiki, username):
        assert (wiki.me, username) == ("owner", "owner-login")
        return "owner@example.test"

    monkeypatch.setattr(api.directory, "verified_contact", contact)
    owner.refresh = lambda: db.renew_read()
    assert (
        api.my_profile(request(claims=claims), Response(), True, owner)["verified_contact"] == "owner@example.test"
    )
    monkeypatch.setattr(api.directory, "verified_contact", lambda wiki, username: None)
    assert api.my_profile(request(claims=claims), Response(), True, owner)["contact_status"] == "未確認"
    owner.refresh = None
    assert sorted(x["id"] for x in api.metadata(admin)) == ["プロジェクト", "部署"]
    assert (
        api.configure_metadata("tag", schemas.MetadataField(label="分類", visibility="全員"), admin)["generation"]
        == 1
    )
    with expected_error(Problem, match="管理者"):
        api.approval_policy(owner)
    assert api.approval_policy(admin)["steps"] == []
    assert api.set_policy(schemas.RouteSettings(), admin)["generation"] == 1
    department = api.group_new(
        schemas.Group(kind="部署", name="部", leaders=["admin", "reviewer"], members=["owner"]), admin
    )
    project = api.group_new(
        schemas.Group(
            kind="プロジェクト",
            name="プロジェクト",
            parent=department["id"],
            leaders=["owner", "reviewer"],
            members=["writer"],
        ),
        admin,
    )
    tag = api.group_new(schemas.Group(kind="tag", name="分類", leaders=["admin"], members=["owner"]), admin)
    assert [g["name"] for g in api.groups(owner) if g["id"] == project["id"]] == ["プロジェクト"]
    assert [p["subject"] for p in api.group_members(project["id"], admin)] == ["owner", "reviewer", "writer"]
    updated = schemas.Group.model_validate(
        {k: v for k, v in project.items() if k in schemas.Group.model_fields}
        | {"expected": 1, "name": "新プロジェクト"}
    )
    assert api.group_edit(project["id"], updated, admin)["generation"] == 2
    with expected_error(Problem, match="更新"):
        api.group_edit(project["id"], updated, admin)
    with expected_error(Problem, match="権限"):
        api.doc_new(schemas.Document(project=project["id"]), outsider)
    created = api.doc_new(schemas.Document(project=project["id"]), owner)
    key = created["id"]
    assert created["sequence"] == 1 and created["publication_plan"] == []
    assert api.documents(workspace=True, w=owner)[0]["title"] == "未執筆の文書"
    assert api.documents(w=reader) == []
    assert api.draft_read(key, owner) == {"draft": None}
    draft = schemas.PersonalDraft(
        title="作業中",
        text="下書き",
        expected=1,
        generation=0,
        retry_id="a" * 32,
        attachments=[schemas.Attachment(name="手順.txt", data="YQ==")],
    )
    stored = api.draft_store(key, draft, owner)
    assert stored["generation"] == 1 and stored["attachments"] == [{"name": "手順.txt", "data": "YQ=="}]
    writes = list(db.writes)
    assert api.draft_store(key, draft, owner) == stored and db.writes == writes
    with expected_error(Problem, match="再試行ID"):
        api.draft_store(key, draft.model_copy(update={"text": "別下書き"}), owner)
    with expected_error(Problem, match="権限"):
        api.draft_read(key, reader)
    removed = api.draft_store(
        key, draft.model_copy(update={"generation": 1, "retry_id": "b" * 32, "attachments": []}), owner
    )
    assert removed["attachments"] == [] and removed["generation"] == 2
    assert api.draft_read(key, owner)["draft"] == removed

    body = schemas.Revision(
        title="手順",
        expected=1,
        sections=[schemas.Section(heading="手順", text="申請締切は8営業日以内。")],
        metadata=[tag["id"]],
        attachments=[schemas.Attachment(name="手順.txt", data="YQ==")],
    )
    published = api.revision(key, body, owner)
    first = published["published"]
    assert published["draft"] is None and objects.saved[first]["sections"][0]["text"] == "申請締切は8営業日以内。"
    assert api.doc_read(key, w=reader)["id"] == first
    attachment = api.download(key, "手順.txt", revision=first, w=reader)
    assert attachment.body == b"a" and attachment.headers["cache-control"] == "private, no-store"
    assert attachment.headers["content-disposition"] == "attachment; filename*=UTF-8''%E6%89%8B%E9%A0%86.txt"
    with expected_error(Problem, match="添付"):
        api.download(key, "missing.txt", w=reader)
    with expected_error(Problem, match="カバー"):
        api.download(key, "手順.txt", purpose="cover", w=reader)
    assert api.documents(metadata=tag["id"], w=reader)[0]["metadata"] == {tag["id"]: "分類"}
    assert api.documents(document=key, w=reader)[0]["id"] == key
    assert api.documents(document="b" * 32, w=reader) == []
    assert api.documents(limit=1, w=reader)[0]["id"] == key
    assert api.documents(after=key, w=reader) == []
    assert api.catalog_page(w=reader, number=1)["total"] == 1
    db.put("notice", {"id": first})
    assert api.notices(w=reader)[0]["revision"] == first
    assert api.change_shelf(key, schemas.ShelfChange(action="追加", revision=first), reader) == {"favorite": True}
    assert api.personal_shelf("お気に入り", reader)[0]["id"] == key
    assert api.change_shelf(key, schemas.ShelfChange(action="解除", revision=first), reader) == {"favorite": False}
    assert api.personal_shelf("お気に入り", reader) == []
    assert api.search(schemas.Query(query="申請締切"), reader)[0]["revision"] == first
    answer = api.answer(schemas.AnswerQuery(query="申請締切はいつまで", document=key), reader)
    assert "8営業日" in answer["answer"] and answer["citations"][0]["revision"] == first
    assert api.metrics(key, w=owner)["citations"] == 1
    assert api.metrics(key, by_group=True, w=owner)["views"] == 1
    with expected_error(Problem, match="権限"):
        api.metrics(key, w=reader)
    assert any(r["kind"] == "回答参照" for r in api.audit(key, w=auditor))
    assert api.usage_summary(w=owner)[0]["views"] == 0  # 閲覧者は名簿に登録されるまで集計対象外。
    assert api.audit_records(document=key, w=auditor)["total"] > 0
    assert api.audit_export(document=key, w=auditor)
    activity_rows = api.activity_list(w=reader)
    trace = UUID(activity_rows[0]["trace"])
    assert api.activity_detail(trace, w=reader)
    for hdr in ([(b"content-length", b"1")], [(b"transfer-encoding", b"chunked")]):
        with expected_error(Problem, match="本文"):
            api.submit_inquiry(trace, request(headers=hdr), w=reader)
    ticket = api.submit_inquiry(trace, request(), w=reader)
    assert api.operator_inbox(admin)[0]["id"] == ticket["id"]
    assert api.inquiry_threads(reader)[0]["status"] == "受付"
    assert (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="引受", expected=0), admin)["status"]
        == "対応中"
    )
    assert (
        api.inquiry_action(ticket["id"], schemas.InquiryAction(action="回答", expected=1, answer="回答"), admin)[
            "status"
        ]
        == "回答済み"
    )
    feed = api.messages_list(reader)
    assert feed["pending"] == 1 and any(x["kind"] == "問い合わせ回答" for x in feed["items"])
    mark = next(x["id"] for x in feed["items"] if x["kind"] == "問い合わせ回答")
    assert api.read_message(mark, reader)["unread"] == feed["unread"] - 1
    bulletin = schemas.Bulletin(target=department["id"], title="連絡", nonce="one")
    preview = api.send_bulletin(bulletin, admin)
    assert preview["sent"] is False and preview["count"] == 3
    assert api.send_bulletin(bulletin.model_copy(update={"receipt": preview["receipt"]}), admin)["sent"]

    document = api.doc_settings(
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
    assert api.approval_preview(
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
    assert api.documents(w=reader)[0]["requires_request"]
    with expected_error(Problem, match="文書が"):
        api.doc_read(key, w=reader)
    req = api.request_access(key, reader)
    assert api.requests(reader)[0]["status"] == "承認待ち"
    denied = api.withdraw_access(req["id"], schemas.ExpectedGeneration(expected=req["generation"]), reader)
    assert denied["status"] == "取下げ"
    req = api.request_access(key, reader)
    grant = api.access_vote(req["id"], schemas.AccessVote(expected=req["generation"], accept=True), reviewer)
    assert grant["status"] == "承認済み"
    assert api.doc_read(key, w=reader)["id"] == first
    new_body = body.model_copy(
        update={
            "expected": document["sequence"],
            "title": "新版",
            "reason": "更新",
            "sections": [schemas.Section(heading="新版", text="申請締切は2営業日以内。")],
        }
    )
    waiting = api.revision(key, new_body, owner)
    assert waiting["published"] == first and api.doc_read(key, w=reader)["id"] == first
    assert api.doc_read(key, workspace=True, w=reviewer)["id"] == waiting["draft"]
    assert (
        api.doc_read(key, workspace=True, w=owner)["publication_comparison"]["base_number"]
        == published["sequence"]
    )
    with expected_error(Problem, match="権限"):
        api.vote(key, schemas.Vote(revision=waiting["draft"], expected=waiting["sequence"], accept=True), owner)
    old = api.vote(
        key,
        schemas.Vote(revision=waiting["draft"], expected=waiting["sequence"], accept=False, reason="修正"),
        reviewer,
    )
    assert old["published"] == first and old["draft"] is None
    assert api.doc_read(key, workspace=True, w=owner)["decision"]["reason"] == "修正"
    assert api.doc_read(key, w=reader)["id"] == first
    withdrawn = api.revision(key, new_body.model_copy(update={"expected": old["sequence"]}), owner)
    result = api.withdraw_publication(key, schemas.ExpectedGeneration(expected=withdrawn["sequence"]), owner)
    assert result["draft"] is None and result["published"] == first
    waiting = api.revision(key, new_body.model_copy(update={"expected": result["sequence"]}), owner)
    final = api.vote(
        key,
        schemas.Vote(revision=waiting["draft"], expected=waiting["sequence"], accept=True, reason="承認"),
        reviewer,
    )
    second = final["published"]
    assert second != first and "2営業日" in api.doc_read(key, w=reader)["sections"][0]["text"]
    assert [r["id"] for r in api.public_history(key, owner)] == [second, first]
    assert api.archived_version(key, first, owner)["sections"][0]["text"] == "申請締切は8営業日以内。"
    with expected_error(Problem, match="公開履歴"):
        api.archived_version(key, first, reader)
    with expected_error(Problem, match="版"):
        api.download(key, "手順.txt", revision=first, w=reader)
    assert (
        api.revoke_access(grant["id"], schemas.ExpectedGeneration(expected=grant["generation"]), owner)["status"]
        == "取消済み"
    )
    assert api.search(schemas.Query(query="申請締切"), reader) == []
    status = api.publication_control(
        key, schemas.PublicationControl(expected=final["sequence"], action="掲載停止"), owner
    )
    assert status["paused"] is True and api.documents(w=reader) == []
    status = api.publication_control(
        key, schemas.PublicationControl(expected=status["sequence"], action="再公開"), owner
    )
    assert status["paused"] is False
    status = api.publication_control(
        key, schemas.PublicationControl(expected=status["sequence"], action="受付停止"), owner
    )
    assert status["closed"] is True
    status = api.publication_control(
        key, schemas.PublicationControl(expected=status["sequence"], action="受付再開"), owner
    )
    assert status["closed"] is False

    rule = api.new_rule(schemas.Rule(project=project["id"], title="規程", checks=["期限"]), owner)
    assert api.rules(owner)[0]["id"] == rule["id"]
    assert api.approve_rule(rule["id"], reviewer)["approved_by"] == "reviewer"
    evaluation = api.evaluate(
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
    assert api.replay(evaluation["id"], owner)["verdict"] == evaluation["verdict"]
    # 同じ実原本で版、添付、索引の引渡し境界を照合する。
    from datetime import date, datetime, timedelta, timezone

    from packages.agent.src.retrieval import UNKNOWN
    from packages.backend.src import native_evidence, spreadsheet

    monkeypatch.setenv("FUMITSUGI_NATIVE_SPREADSHEETS", "1")
    native_doc = api.doc_new(schemas.Document(project=project["id"]), owner)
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
    pd = api.draft_store(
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
    pd = api.draft_store(
        nk, schemas.PersonalDraft(title="下書き2", text="在庫", expected=1, generation=1, spreadsheet=book), owner
    )
    assert pd["cover_attachment"] == "cover.png" and pd["attachments"][0]["data"] == png
    nd = api.revision(nk, native_body, owner)
    nr = nd["published"]
    original_row = db.get("rev", nr)
    assert original_row["spreadsheet_digest"] == spreadsheet.digest(objects.saved[nr]["spreadsheet"])
    assert api.doc_read(nk, w=reader)["spreadsheet"]["document"] == nk
    assert api.download(nk, "cover.png", revision=nr, purpose="cover", w=reader).body == base64.b64decode(png)
    assert api.archived_version(nk, nr, owner)["spreadsheet"] == objects.saved[nr]["spreadsheet"]
    with expected_error(Problem, match="最新版"):
        api.revision(nk, native_body.model_copy(update={"expected": nd["sequence"], "spreadsheet": None}), owner)
    with expected_error(Problem, match="最新版"):
        api.draft_store(
            nk, schemas.PersonalDraft(title="旧", text="旧", expected=nd["sequence"], generation=0), reviewer
        )
    with expected_error(Problem, match="作業内容"):
        api.draft_store(
            nk, schemas.PersonalDraft(title="古いUI", text="旧", expected=1, generation=0, spreadsheet=book), owner
        )
    old_book = deepcopy(objects.saved[nr])
    scores = {}
    evidence = list(reader.evidence_sections(scores, nk))
    native_hits = [r for r in evidence if r.get("native")]
    assert any("12" in r["text"] for r in native_hits) and all("表計算:" not in r["text"] for r in evidence)
    assert api.current_hits(reader, evidence) == evidence
    assert all("_native_stamp" not in api.public_hit(r) for r in evidence)
    previous = deepcopy(original_row)
    db.put("rev", original_row | {"native_derivation": {"version": 99, "digest": "bad"}})
    assert api.current_hits(reader, native_hits) == []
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
        api.doc_read(nk, w=reader)
    assert api.current_hits(reader, native_hits) == []
    db.put("doc", nd)
    reader.refresh = None

    def change_stamp():
        db.put("rev", previous | {"native_derivation": {"version": 99, "digest": "bad"}})

    reader.refresh = change_stamp
    with expected_error(Problem, match="表計算を再取得"):
        api.doc_read(nk, w=reader)
    db.put("rev", previous)
    reader.refresh = None
    owner.refresh = change_stamp
    with expected_error(Problem, match="公開履歴の版"):
        api.archived_version(nk, nr, owner)
    db.put("rev", previous)
    owner.refresh = None
    # Untrusted ranking IDs may neither manufacture references nor duplicate them.
    from packages.agent.src.candidates import section_key

    with monkeypatch.context() as patch:
        patch.setattr(
            api,
            "rank_keys",
            lambda query, sections, scores: [
                section_key(evidence[0]),
                ("foreign", "missing", 99),
                section_key(evidence[0]),
            ],
        )
        assert api.matches(reader, "在庫", nk) == [evidence[0]]
    # Use real answer matching again, now with a known public text and a refresh that removes visibility.
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-secret")
    old = db.get("doc", key)
    db.put("doc", old | {"request_access": False, "access_steps": []})
    reader.refresh = lambda: db.put("doc", old | {"paused": True})
    denied_answer = api.answer(schemas.AnswerQuery(query="申請締切はいつまで", document=key), reader)
    assert denied_answer["answer"] == UNKNOWN and denied_answer["citations"] == []
    reader.refresh = None
    db.put("doc", old)
    # Current-time metrics, explicit source and filtered page boundaries.
    viewed = next(r for r in db.document_audit(nk) if r["kind"] == "閲覧")
    today = datetime.fromisoformat(viewed["time"]).astimezone(timezone(timedelta(hours=9))).date()
    assert api.metrics(nk, start=today, end=today, w=owner)["views"] == 1
    with expected_error(Problem, match="開始日"):
        api.metrics(nk, start=date(2028, 1, 1), end=date(2027, 1, 1), w=owner)
    assert api.doc_read(nk, source="検索", w=reader)["id"] == nr
    assert db.rows("audit")[-1]["source"] == "検索"
    assert api.notices(w=reader, limit=1) == []
    assert api.documents(metadata=tag["id"], w=reader) == []
    assert api.documents(workspace=True, w=outsider) == []

    # 管理変更も実組織状態に対して確認結果を照合する。
    empty = api.group_new(schemas.Group(kind="部署", name="一時組織", leaders=["admin"]), admin)
    change = schemas.OrganizationChange(action="削除", target=empty["id"])
    impact = api.preview_change(change, admin)
    assert impact["documents"] == [] and impact["references"] == 0
    answer = api.commit_change(schemas.ConfirmChange(change=change, receipt=impact["receipt"]), admin)
    assert answer["command"]["target"] == empty["id"] and db.get("group", empty["id"]) is None

    def invite_transport(payload, unavailable):
        assert payload == {"email": "new@example.test", "name": "新規", "display_name": "新"}
        return {"subject": "invited"}

    monkeypatch.setattr(api.directory, "directory_request", invite_transport)
    assert (
        api.invite_member(schemas.Invitation(email="new@example.test", name="新規", display_name="新"), admin)[
            "id"
        ]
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
        ("packages/tools/build_lambda.py", "distribution", "build/evidence/lambda-build-coverage.json"),
        ("packages/tools/build_frontend.py", "distribution", "build/evidence/frontend-build-coverage.json"),
        ("packages/tools/ci/provenance.py", "architecture", "build/provenance-coverage.json"),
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
    assert result["packages/tools/ci/history.py"]["classification"] == "unregistered"
    assert result["packages/tools/ci/history.py"]["evidence"] == []
    assert all(row["evidence"] == [] for path, row in result.items() if row["classification"] == "unregistered")
    infra = result["packages/infra/app.py"]
    assert infra["classification"] == "package_unit" and {entry["producer"] for entry in infra["evidence"]} == {
        "acceptance",
        "architecture",
    }
    assert any("未登録・全体観測では完了しない" in line for line in scope_rows(rows))
    with expected_error(ValueError, match="欠落"):
        scope_inventory({k: v for k, v in rows.items() if k != "packages/tools/ci/history.py"})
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
    assert len(expected) == 8 and printing.hashes(directory) == expected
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
        checkpoint_fingerprint="a" * 64,
        template_fingerprint="b" * 64,
        configuration_fingerprint="c" * 64,
        begin=stamp,
        point=stamp + 1,
        latest_acknowledged=stamp + 2,
        start=stamp + 3,
        resumed=stamp + 4,
        deleted=stamp + 5,
        monotonic_ticks={"point": 1, "latest": 2, "start": 3, "resumed": 4},
        rpo_ns=1,
        rto_ns=1,
        real_rpo_ns=None,
        real_rto_ns=None,
        unavailable=["実災害時の独立した失効台帳・RPO/RTO"],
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
            browser_download.browser(invalid, run)
    run.assert_not_called()
    run.side_effect = OSError("fixture-only")
    proof = tmp_path / "failure.json"
    with expected_error(OSError):
        browser_download.browser(command, run, report=proof)
    recorded = json.loads(proof.read_text())
    assert recorded["error"] == "OSError" and recorded["status"] == "取得失敗" and recorded["stage"] == "OS依存"
    assert recorded["attempts"][0]["result"] == "実行失敗" and recorded["attempts"][0]["exit"] is None
    run.side_effect = [subprocess.CompletedProcess([], 0, "ok\n"), subprocess.CompletedProcess([], 0, "ok\n")]
    browser_download.browser(command, run)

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


def check_core_capture_independent_unit(tmp_path, monkeypatch, expected_error):
    """通常撮影の全バイト・実行試行・生成元を照合し、実OCRの未完了や配布原本の変更を拒否する。"""
    import json
    import runpy
    import sys
    from copy import deepcopy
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
    from packages.tools.testing import frontend_build_coverage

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
    raw = {
        "build/verified-site/app.py": b"print('fixture')",
        "build/verified-site/release.json": json.dumps({"sha": source["sha"]}).encode(),
        "build/verified-site/guide-images/example.png": b"fixture guide",
        **{f"{folder}/example.png": f"fixture {folder}".encode() for folder in c.IMAGE_DIRS},
        str(c.CONTROL): b"synthetic positive",
        "build/evidence/browser.jsonl": b'["initial","GET","/api/catalog",200,[]]\n',
        str(browser_runs.RUN_RECEIPT): c.encoded(primary_receipt, sort=False),
        str(browser_trace.REPORT): c.encoded(primary_trace, ascii=True),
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
    monkeypatch.setattr(native_distribution, "DERIVED", {"release.json", "guide-images/example.png"})
    listed = set(raw) - {c.CONTROL} | c.FINAL_ONLY
    monkeypatch.setattr(c, "files", lambda *args, **kwargs: sorted(listed))
    monkeypatch.setattr(provenance, "files", c.files)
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
    cli("import", staged, checkout)
    assert inventory(checkout / DIST) == {"app.py": inventory(root / c.SITE)["app.py"]}
    guide_checkout = tmp_path / "guide-consumer"
    guide_checkout.mkdir()
    guide_archive = tmp_path / "guide-archive"
    guide_archive.mkdir()
    cli("guide-input", staged, guide_checkout)
    guide_image = guide_checkout / DIST / "guide-images/example.png"
    guide_image.parent.mkdir()
    guide_image.write_bytes(raw["build/verified-site/guide-images/example.png"])
    guide_reports = tmp_path / "guide-reports"
    guide_reports.mkdir()
    (guide_reports / browser_runs.RUN_RECEIPT.name).write_bytes(c.encoded(guide_receipt, sort=False))
    (guide_reports / browser_trace.REPORT.name).write_bytes(c.encoded(guide_trace, ascii=True))
    (guide_reports / c.HTTP_LOG.name).write_text(guide_http)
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
