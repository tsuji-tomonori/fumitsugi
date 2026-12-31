"""#188: 原文の指定表だけを安全に表計算へ置き換える。"""

import copy
from itertools import product

from packages.frontend.src.web_app.editor import (
    cells,
    encode_table_cell,
    markdown_emphasis_runs,
    source_blocks,
    table_quotes,
    visual_blocks,
)
from packages.frontend.src.web_app.native_tables import (
    candidates,
    change_table,
    collect,
    empty_book,
    from_markdown,
    line_insert,
    markdown,
    marker,
    new_table,
    replace_table,
    source_with_markers,
    split_cells,
)

DOC = "a" * 32
TABLE = "|項目|値|数|\n|:---|---:|:---:|\n|**日本語**|001|15|\n|A\\|B|=1+2||"
SECOND = "|別表|値|\n|---|---|\n|残す|2|"
SOURCE = "## 明細\n前文\n" + TABLE + "\n\n" + SECOND + "\n後文"


def test_native_table_conversion():
    """選択した表だけを変換し、列揃え、文字列001・式に見える文字、強調、空欄とエスケープを保つ。"""
    first, second = candidates(SOURCE)
    assert first["raw"] == TABLE and second["raw"] == SECOND
    table = from_markdown(DOC, "旅費", first, [3])
    data = {**empty_book(DOC), "tables": [table]}
    converted = replace_table(SOURCE, first, table)
    assert converted == SOURCE.replace(TABLE, marker(table["id"]))
    assert SECOND in converted
    cells = table["sheets"][0]["cells"]
    assert cells[3]["input"] == {"kind": "text", "value": "**日本語**"}
    assert cells[4]["input"] == {"kind": "text", "value": "001"}
    assert cells[5]["input"] == {"kind": "number", "value": 15}
    assert cells[6]["input"] == {"kind": "text", "value": "A|B"}
    assert cells[7]["input"] == {"kind": "text", "value": "=1+2"}
    assert cells[8]["input"] == {"kind": "blank", "value": None}
    assert cells[4]["style"]["alignment"] == "right" and cells[5]["style"]["alignment"] == "center"
    sections, saved = collect(converted, data, DOC)
    assert saved["placements"] == [{"section": 1, "table": table["id"]}]
    assert source_with_markers(sections, saved) == converted
    assert markdown(table) == TABLE
    assert data["tables"] == [table]


def test_native_table_placement_operations():
    """表の移動・複製・削除は個別のIDを操作し、複製した表の編集が元表に影響しない。"""
    source = "## 一\n本文\n## 二\n別文"
    table = new_table(DOC, "表", 2, 2)
    source = line_insert(source, source.index("\n"), table["id"])
    book = {**empty_book(DOC), "tables": [table]}
    _, saved = collect(source, book, DOC)
    assert saved["placements"] == [{"section": 1, "table": table["id"]}]
    moved, moved_book = change_table(source, book, table["id"], "move", len(source))
    _, saved = collect(moved, moved_book, DOC)
    assert saved["placements"][0]["section"] == 2
    duplicated, duplicated_book = change_table(moved, moved_book, table["id"], "duplicate")
    duplicate = duplicated_book["tables"][1]
    assert duplicate["id"] != table["id"]
    duplicate["sheets"][0]["rows"][0]["id"] = "changed"
    assert duplicated_book["tables"][0]["sheets"][0]["rows"][0]["id"] == "r1"
    removed, remaining = change_table(duplicated, duplicated_book, duplicate["id"], "delete")
    assert marker(duplicate["id"]) not in removed and marker(table["id"]) in removed
    assert remaining["tables"] == [table]


def test_native_table_conversion_guards(expected_error):
    """コードブロック・壊れた表・異文書・不明な参照と表名・行列の範囲外入力を拒否する。"""
    assert candidates("```md\n" + TABLE + "\n```") == []
    assert candidates(TABLE + "\n|列|ずれ|") == []
    first = candidates(SOURCE)[0]
    table = from_markdown(DOC, "表", first)
    changed = SOURCE.replace("前文", "別の前文")
    with expected_error(ValueError, match="本文が変化"):
        replace_table(changed, first, table)
    source = replace_table(SOURCE, first, table)
    book = {**empty_book(DOC), "tables": [table]}
    for invalid in (source.replace(marker(table["id"]), ""), source + "\n" + marker(table["id"])):
        with expected_error(ValueError, match="位置"):
            collect(invalid, book, DOC)
    with expected_error(ValueError, match="別文書"):
        collect(source, {**book, "tables": [{**table, "id": "b" * 32 + "/x"}]}, DOC)
    with expected_error(ValueError, match="文書"):
        collect(source, book, "b" * 32)
    with expected_error(ValueError, match="コード"):
        line_insert("```md\n" + TABLE + "\n```", 10, table["id"])
    # A blank document receives the default heading; an invalid placement
    # must not split another table or attach a marker inside an open fence.
    assert line_insert("", 0, table["id"]) == "## 概要\n" + marker(table["id"])
    for position in (-1, len(SOURCE) + 1):
        with expected_error(ValueError, match="挿入位置"):
            line_insert(SOURCE, position, table["id"])
    with expected_error(ValueError, match="Markdown表の途中"):
        line_insert(SOURCE, SOURCE.index("|項目"), table["id"])
    open_fence = "```md\n本文\n"
    with expected_error(ValueError, match="コード"):
        line_insert(open_fence, len(open_fence), table["id"])
    assert split_cells("missing pipes") == []
    assert split_cells(r"|A\x|B|") == [r"A\x", "B"]
    assert split_cells("|dangling\\|") == []
    assert collect("## 通常\n本文", None, DOC) is None
    with expected_error(ValueError, match="対応する表"):
        collect(marker(table["id"]), None, DOC)
    with expected_error(ValueError, match="列"):
        from_markdown(DOC, "表", first, [9])
    with expected_error(ValueError, match="表名"):
        new_table(DOC, "", 3, 3)
    with expected_error(ValueError, match="200文字"):
        new_table(DOC, "😀" * 201, 1, 1)
    assert new_table(DOC, "😀" * 200, 1, 1)["name"] == "😀" * 200
    for rows in (0, 1001):
        with expected_error(ValueError, match="行数"):
            new_table(DOC, "表", rows, 1)
    for columns in (0, 101):
        with expected_error(ValueError, match="列数"):
            new_table(DOC, "表", 1, columns)
    maximum = new_table(DOC, "表", 1000, 100)["sheets"][0]
    assert len(maximum["rows"]) == 1000 and len(maximum["columns"]) == 100

    def source(rows, columns, value="x"):
        line = "|" + "|".join([value] * columns) + "|"
        separator = "|" + "|".join(["---"] * columns) + "|"
        return "\n".join([line, separator, *([line] * (rows - 1))])

    assert len(candidates(source(1000, 1))[0]["rows"]) == 1000
    assert not candidates(source(1001, 1))
    assert len(candidates(source(1, 100))[0]["rows"][0]) == 100
    assert not candidates(source(1, 101))
    valid = from_markdown(DOC, "5,000セル", candidates(source(50, 100))[0])
    assert len(valid["sheets"][0]["cells"]) == 5000
    too_many = candidates(source(51, 100))[0]
    with expected_error(ValueError, match="5,000個"):
        from_markdown(DOC, "5,100セル", too_many)
    with expected_error(ValueError, match="8,000文字"):
        from_markdown(DOC, "長すぎる値", candidates(source(1, 1, "😀" * 8001))[0])
    valid_text = from_markdown(DOC, "8,000文字", candidates(source(1, 1, "😀" * 8000))[0])
    assert valid_text["sheets"][0]["cells"][0]["input"]["value"] == "😀" * 8000


def test_native_table_export_preserves_original():
    """数式は表示値としてMarkdownに書き出し、ネイティブ表のデータは変更しない。"""
    table = from_markdown(DOC, "表", candidates(SOURCE)[0])
    cell = table["sheets"][0]["cells"][5]
    cell.update(formula="=1+2", result={"kind": "number", "value": 3})
    original = copy.deepcopy(table)
    assert "|**日本語**|001|3|" in markdown(table)
    assert table == original


def test_native_table_export_display_contract():
    """Markdown書出しは実表示と同じ値を出し、通貨・ゼロ表示・式エラー・縦棒と逆斜線でも原本と書式を変更しない。"""
    table = from_markdown(DOC, "表", candidates(SOURCE)[0])
    cell = table["sheets"][0]["cells"][5]
    cell.update(formula="=1234", result={"kind": "number", "value": 1234})
    cell["style"]["number_format"] = "currency:JPY:0"
    original = copy.deepcopy(table)
    # The exported value must equal the actual cell display, not the unformatted result.
    assert "|**日本語**|001|¥1,234|" in markdown(table)
    assert table == original
    cell.update(formula="=0", result={"kind": "number", "value": 0})
    cell["style"]["zero"] = "dash"
    original = copy.deepcopy(table)
    assert "|**日本語**|001|—|" in markdown(table)
    assert table == original
    cell.update(formula="=1/0", result={"kind": "error", "value": "#DIV/0!"})
    original = copy.deepcopy(table)
    assert "|**日本語**|001|#DIV/0!|" in markdown(table)
    assert table == original

    # Escape a literal backslash before a pipe and at the end of a cell;
    # escaping the pipe alone could shift the adjacent 001 into the wrong cell.
    table["sheets"][0]["cells"][3]["input"]["value"] = "前\\|後\\"
    original = copy.deepcopy(table)
    exported = markdown(table)
    assert candidates(exported)[0]["rows"][1] == ["前\\|後\\", "001", "#DIV/0!"]
    assert table == original

    # Native conversion and ordinary Markdown display use the same column boundaries,
    # including text containing escaped slash+pipe followed by another cell.
    assert cells(exported.splitlines()[2]) == ["前\\|後\\", "001", "#DIV/0!"]
    view = list(visual_blocks(exported))
    assert len(view) == 1 and view[0][0] == "table"
    assert view[0][2][1][1] == ["前\\|後\\", "001", "#DIV/0!"]
    for raw in ("前\\|後\\", r"普通\x", r"二\\重", "A|B", "", "日本語**強調**"):
        assert cells("|" + encode_table_cell(raw) + "|") == [raw]
        assert split_cells("|" + encode_table_cell(raw) + "|") == [raw]

    for separator in ("\n", "\r\n", "\r", "\v", "\f", "\x1c", "\x1d", "\x1e", "\x85", "\u2028", "\u2029"):
        line = "|" + encode_table_cell("前" + separator + "後|確認\\") + "|隣の列|"
        assert line.splitlines() == [line]
        assert cells(line) == ["前 後|確認\\", "隣の列"]
        assert split_cells(line) == ["前 後|確認\\", "隣の列"]

    # Reader and editor use strict zip of values and source citation boundaries.
    # They must agree even without a citation, and reject cutting an escape in half.
    escaped = encode_table_cell("前\\|後\\")
    line = "|" + escaped + "|001|"
    assert table_quotes(line, None) == [None, None]
    assert table_quotes(line, escaped) == [(0, 5), None]
    assert table_quotes(line, r"\|後") == [(2, 4), None]
    assert table_quotes(line, "|後") == [None, None]
    assert table_quotes(line, "001") == [None, (0, 3)]
    tagged = source_blocks("|別表|値|\n|---|---|\n" + line)
    assert len(tagged) == 1 and tagged[0][0] == "table"
    for values, raw in zip(tagged[0][1], tagged[0][2], strict=True):
        assert len(list(zip(values, table_quotes(raw, None), strict=True))) == 2

    assert table_quotes(r"  |A\x|B|  ", r"\x") == [(1, 3), None]
    assert table_quotes("|A|A|", "A") == [None, None]
    assert table_quotes("|A|B|", "旧版にしかない引用") == [None, None]

    # Independent exhaustive short values: encoder/decoder and citation row arity
    # cannot silently merge the sentinel adjacent column for any escape parity.
    for size in range(5):
        for chars in product(("字", "\\", "|", " ", "x"), repeat=size):
            raw = "".join(chars)
            line = "|" + encode_table_cell(raw) + "|別セル|"
            assert cells(line) == [raw.strip(), "別セル"]
            assert split_cells(line) == [raw.strip(), "別セル"]
            assert table_quotes(line, "別セル") == [None, (0, 3)]


def test_native_markdown_emphasis_contract(expected_error):
    """変換した文字列だけの部分強調を表示片にし、原本・数式・引用用文字列・再書出しを変えない。"""
    from packages.frontend.src.web_app.native_format import (
        MARKDOWN_EMPHASIS,
        append_marked_runs,
        display,
        markdown_cell_intent,
        marked_text_runs,
        raw_text,
        validate_style,
    )
    from packages.frontend.src.web_app.native_grid import Grid

    values = [
        "旅費**重要**前後",
        "先==確認==後",
        "**==同時==**",
        r"\**文字**",
        "`**code**`",
        "[**リンク**](https://example.invalid/)",
        "001",
        "=1+2",
        "15",
        "",
        "**<img onerror=試験>**",
    ]
    source = (
        "|"
        + "|".join(f"列{i}" for i in range(len(values)))
        + "|\n"
        + "|"
        + "|".join("---" for _ in values)
        + "|\n"
        + "|"
        + "|".join(encode_table_cell(v) for v in values)
        + "|"
    )
    candidate = candidates(source)[0]
    table = from_markdown(DOC, "部分強調", candidate, [9])
    original = copy.deepcopy(table)
    cells = table["sheets"][0]["cells"][len(values) :]
    assert [markdown_cell_intent(cell) for cell in cells] == [
        True,
        True,
        True,
        False,
        False,
        False,
        False,
        False,
        False,
        False,
        True,
    ]
    assert marked_text_runs(cells[0]) == [("span", "旅費"), ("strong", "重要"), ("span", "前後")]
    assert marked_text_runs(cells[1]) == [("span", "先"), ("mark", "確認"), ("span", "後")]
    assert marked_text_runs(cells[2]) == [("strong_mark", "同時")]
    assert marked_text_runs(cells[-1]) == [("strong", "<img onerror=試験>")]
    captured = []

    def text_only(parent, tag, text="", **attrs):
        captured.append((tag, text, attrs))
        return tag

    append_marked_runs(
        "parent", marked_text_runs(cells[1]) + marked_text_runs(cells[2]) + marked_text_runs(cells[-1]), text_only
    )
    assert captured == [
        ("span", "先", {}),
        ("mark", "確認", {"data_native_emphasis": "mark"}),
        ("span", "後", {}),
        ("mark", "", {"data_native_emphasis": "mark"}),
        ("strong", "同時", {}),
        ("strong", "<img onerror=試験>", {}),
    ]
    assert all(not marked_text_runs(cell) for cell in cells[3:-1])
    assert [display(cell) for cell in cells] == values
    assert [raw_text(cell) for cell in cells] == values
    assert cells[6]["input"] == {"kind": "text", "value": "001"}
    assert cells[7]["input"] == {"kind": "text", "value": "=1+2"}
    assert cells[8]["input"] == {"kind": "number", "value": 15}
    assert markdown(table) == source
    assert table == original
    # Plain old cells with identical content and typed formula results never gain implicit intent.
    old = {"input": {"kind": "text", "value": values[0]}}
    assert display(old) == values[0] and not marked_text_runs(old)
    formula = {
        "input": {"kind": "blank", "value": None},
        "formula": "=A1",
        "result": {"kind": "text", "value": values[0]},
        "style": {"number_format": MARKDOWN_EMPHASIS},
    }
    assert display(formula) == values[0] and not marked_text_runs(formula)
    number = {"input": {"kind": "number", "value": 12.5}, "style": {"number_format": MARKDOWN_EMPHASIS}}
    assert display(number) == "12.5" and not marked_text_runs(number)
    assert not markdown_emphasis_runs("**壊れた")
    assert validate_style({"number_format": MARKDOWN_EMPHASIS}) == {"number_format": MARKDOWN_EMPHASIS}
    with expected_error(ValueError, match="書式"):
        validate_style({"number_format": MARKDOWN_EMPHASIS + "-unknown"})
    # Explicit format selection, reset, copy and undo are ordinary style operations, never text rewrites.
    grid = Grid(table)
    grid.select(1, 0)
    copied = grid.copy_format()
    grid.format({"number_format": "text"})
    assert not marked_text_runs(grid.cell()) and raw_text(grid.cell()) == values[0]
    grid.undo()
    assert marked_text_runs(grid.cell()) == marked_text_runs(cells[0])
    grid.select(1, 6)
    grid.paste_format(copied)
    assert markdown_cell_intent(grid.cell()) and not marked_text_runs(grid.cell())
    assert raw_text(grid.cell()) == "001"
    grid.clear_format()
    assert not markdown_cell_intent(grid.cell())
    assert table == original


def test_editor_nested_styles():
    """本文と表で書式を重ね、チェックリストの完了状態を切り替えても引用箇所や添付名、コードの原文を保てる。"""
    from packages.frontend.src.web_app import editor

    sentence = "帰着後**_++==5営業日==++_**以内"
    assert editor.body_inline(sentence) == [
        ("span", "帰着後"),
        ("strong_em_u_mark", "5営業日"),
        ("span", "以内"),
    ]
    assert editor.quote_range(sentence, "営業日") == (4, 7)
    assert editor.inline("**太字++下線++太字**") == [("strong", "太字"), ("strong_u", "下線"), ("strong", "太字")]
    assert list(editor.visual_inline("++[_資料_](./a_b_c.xlsx)++")) == [("link_u", "_資料_", "./a_b_c.xlsx")]
    assert editor.combined_markup("u", "em") == "em_u"
    assert editor.inline("a_b_c `_変数_++`") == [("span", "a_b_c "), ("code", "_変数_++")]
    table, *other = editor.blocks("|費目|額|\n|---|---|\n|_旅費_|++実費++|")
    assert not other and table[1][1] == [[("em", "旅費")], [("u", "実費")]]
    items = "- [ ] **申請**\n* [X] 提出\n+ [x](./x)\n2. 確認"
    unordered, ordered = editor.source_blocks(items)
    assert unordered[0] == "ul" and ordered[0] == "ol"
    assert [editor.list_kind(raw) for raw in items.splitlines()] == ["todo", "done", "bullet", "number"]
    marked, numbered = editor.blocks(items, list_markers=True)
    assert [kind for kind, _ in marked[1]] == ["todo", "done", "bullet"]
    assert numbered == ("ol", [("number", [("span", "確認")])])
    fenced = "## 手順\n~~~\n## コード内\n~~~\n\n|項目|\n|---|\n|値|\n## 資料\n本文"
    assert list(editor.outline(fenced)) == [(0, "手順"), (8, "資料")]
    assert unordered[1][:2] == [[("strong", "申請")], [("span", "提出")]]
    assert editor.structured_quote("- [ ] **申請**", "申請", "ul") == (0, 2)


def test_editor_pure_render_and_response_contract(expected_error):
    """共通Markdown・引用の原文対応、安全リンク、下書き保存応答の純境界を実表示文字と独立期待値で照合する。"""
    from packages.frontend.src.web_app import editor

    assert editor.inline("") == []
    assert editor.inline("前 **==強調==** ==**両方**== **太字** ==印== `コード` 後") == [
        ("span", "前 "),
        ("strong_mark", "強調"),
        ("span", " "),
        ("strong_mark", "両方"),
        ("span", " "),
        ("strong", "太字"),
        ("span", " "),
        ("mark", "印"),
        ("span", " "),
        ("code", "コード"),
        ("span", " 後"),
    ]
    assert editor.inline(r"\**原文**") == [("span", r"\**原文**")]
    safe = "https://example.invalid/a?b=c"
    assert (
        editor.markup_source("前 [**題**](" + safe + ") 後")
        == "前 " + " " * (len("[**題**](" + safe + ")")) + " 後"
    )
    assert editor.body_inline("前 **[題](" + safe + ")** 後") == [
        ("span", "前 "),
        ("strong", "[題](" + safe + ")"),
        ("span", " 後"),
    ]
    assert list(editor.visual_inline("前 **[題](" + safe + ")** [添付](<./a b>) 後")) == [
        ("span", "前 ", None),
        ("link_strong", "題", safe),
        ("span", " ", None),
        ("link", "添付", "./a b"),
        ("span", " 後", None),
    ]
    assert list(editor.visual_inline("`[raw](" + safe + ")` [拒否](javascript:x)")) == [
        ("code", "[raw](" + safe + ")", None),
        ("span", " ", None),
        ("span", "[拒否](javascript:x)", None),
    ]
    assert not list(editor.unmasked_links("`[raw](" + safe + ")`"))
    assert editor.combined_markup("span", "strong") == "strong"
    assert editor.combined_markup("strong", "code") == "code"
    assert editor.combined_markup("mark", "span") == "mark"
    assert editor.combined_markup("strong", "strong") == "strong"
    assert editor.combined_markup("mark", "strong") == "strong_mark"
    for url in (safe, "http://example.invalid:80/", "https://[::1]:443/"):
        assert editor.external_href(url) == url
    for url in (
        None,
        "javascript:alert(1)",
        "https://",
        "https://example.invalid/a b",
        "https://example.invalid/\\x",
        "https://example.invalid/<x>",
        "https://example.invalid/\x00",
        "https://example.invalid/\x7f",
        "https://user@example.invalid/",
        "https://user:secret@example.invalid/",
        "https://example.invalid:zero/",
        "https://example.invalid:0/",
        "https://example.invalid:65536/",
        "https://[::1/",
        "https://:443/",
    ):
        assert editor.external_href(url) is None
    assert editor.inline_link("添付", "./a b(1)") == "[添付](<./a b(1)>)"
    assert editor.inline_link("外部", safe) == "[外部](" + safe + ")"
    for label, target in (
        (" ", safe),
        ("a]", safe),
        ("a\nb", safe),
        ("a", ""),
        ("a", "./."),
        ("a", "./.."),
        ("a", "./dir/file"),
        ("a", "./file?q"),
        ("a", "javascript:x"),
        ("a", "./a\\b"),
        ("a", "./a\nb"),
    ):
        assert editor.inline_link(label, target) is None

    source = (
        "## 概要\n本文\n\n- 一\n+ 二\n1. 三\n###### 深い見出し\n"
        "~~~raw\n## これは節ではない\n```\n~~~続き\n~~~\n"
        "|項目|値|\n|---|:---:|\n|**確認**|A\\|B|\n|列だけ|\n|壊れた|表|\n|--|--|\n"
        "> 注記\n<img src=x>\n## 次\n次の本文"
    )
    nodes = list(editor.visual_blocks(source))
    assert "\n".join(raw for _, raw, _ in nodes) == source
    assert [kind for kind, _, _ in nodes] == [
        "h2",
        "p",
        "blank",
        "list",
        "list",
        "list",
        "h6",
        "raw",
        "table",
        "raw",
        "raw",
        "raw",
        "raw",
        "raw",
        "h2",
        "p",
    ]
    tags = [tag for tag, _ in editor.blocks(source)]
    assert tags == ["h3", "p", "ul", "ol", "h6", "pre", "table", "p", "p", "p", "p", "p", "h3", "p"]
    assert editor.blocks("|項目|値|\n|---|:---:|\n|**確認**|A\\|B|")[0][1][1] == [
        [("strong", "確認")],
        [("span", "A|B")],
    ]
    assert list(editor.visual_blocks("```md\n## 内部")) == [("raw", "```md\n## 内部", None)]
    parts = editor.sections(source)
    assert [part["heading"] for part in parts] == ["概要", "次"]
    assert "## これは節ではない" in parts[0]["text"]
    assert parts[1]["text"] == "次の本文"
    for invalid in ("", "## 見出し", "## \n本文", "## 題\n\n"):
        with expected_error(ValueError, match="見出しと本文"):
            editor.sections(invalid)
    assert editor.validate_title(" 題名 ", 2) == "題名"
    for invalid in ("  ", "題名長"):
        with expected_error(ValueError, match="文書名"):
            editor.validate_title(invalid, 2)

    # Quote only the exact source occurrence, not merely matching styled display text.
    for text, excerpt, expected in (
        ("本文", "", None),
        ("aaa", "aa", None),
        ("別の文", "本文", None),
        ("前本文後", "本文", (1, 3)),
    ):
        assert editor.unique_quote(text, excerpt) == expected
    assert editor.structured_quote("期限 **期限**", "**期限**", "p") == (3, 5)
    assert editor.structured_quote("- **確認** 次", "- **確認**", "ul") == (0, 2)
    assert editor.structured_quote("1. 確認書", "確認書", "ol") == (0, 3)
    assert editor.structured_quote("## 見出し", "見出し", "h3") == (0, 3)
    assert editor.structured_quote("```\n**原文**\n```", "**原文**", "pre") == (4, 10)
    assert editor.structured_quote("文字", "文字", "ul") == (0, 2)
    assert editor.structured_quote("**確認**", "**", "p") is None
    assert editor.quote_range("abcdef", "ab", 3, 5) is None
    assert editor.quote_range("前 **確認** 後", "確認") == (2, 4)
    assert editor.link_label_projection("**題**名") == ([("strong", "題"), ("span", "名")], None)
    assert editor.link_label_projection("**題**名", (2, 3)) == ([("strong", "題"), ("span", "名")], (0, 1))
    assert editor.link_label_projection("**題**名", (0, 2)) == ([("strong", "題"), ("span", "名")], None)
    assert editor.table_quotes(" | A\\|B |別| ", "A\\|B") == [(0, 3), None]
    assert editor.table_quotes("| A\\|B |別|", "\\") == [None, None]

    groups = [
        {"id": "dept", "kind": "部署", "name": "ＰＬＡＮ"},
        {"id": "project", "kind": "プロジェクト", "name": "ＰＬＡＮ"},
        {"id": "tag1", "kind": "タグ", "name": "ＰＬＡＮ", "aliases": ["plan"], "keywords": ["企画"]},
        {"id": "tag2", "kind": "タグ", "name": "別名", "aliases": [" ", "企画"], "keywords": ["旅費"]},
        {"id": "excluded", "kind": "タグ", "name": "企画", "exclusions": ["中止"]},
    ]
    assert editor.suggestions("plan と企画は中止", groups) == {"tag1": "ＰＬＡＮ", "tag2": "企画"}
    assert editor.suggestions("旅費", groups) == {"tag2": "旅費"}
    assert editor.suggestions("該当なし", groups) == {}

    assert not editor.submitted_content_matches({"value": None}, {})
    assert not editor.submitted_content_matches({"hidden": True}, {})
    assert not editor.submitted_content_matches({"chart_views": [{}]}, {})
    assert not editor.submitted_content_matches({"a": 1}, [])
    assert not editor.submitted_content_matches([1], {})
    assert not editor.submitted_content_matches([1], [True])
    assert not editor.submitted_content_matches([1], [1, 2])
    assert editor.submitted_content_matches({"hidden": False, "font": None, "removed_sheets": []}, {})
    assert editor.submitted_content_matches({"value": 1}, {"value": 1.0})
    assert editor.submitted_content_matches(True, True)
    body = {
        "title": "合成",
        "text": "本文",
        "reason": None,
        "expected": 3,
        "generation": 0,
        "attachments": [{"name": "a.txt", "data": "eA=="}],
        "metadata": ["tag"],
        "cover_attachment": None,
        "retry_id": "a" * 32,
    }
    saved = {k: v for k, v in body.items() if k != "retry_id"} | {"generation": 1}
    assert editor.draft_response_matches(body, saved)
    for wrong in (
        None,
        saved | {"generation": True},
        saved | {"generation": 0},
        saved | {"expected": True},
        saved | {"expected": 4},
        saved | {"title": "別"},
        saved | {"text": "別"},
        saved | {"reason": "別"},
        saved | {"attachments": None},
        saved | {"attachments": [{"name": "a.txt", "data": "eQ=="}]},
        saved | {"metadata": []},
        saved | {"cover_attachment": "a.txt"},
        saved | {"spreadsheet": {}},
    ):
        assert not editor.draft_response_matches(body, wrong)
    native = {"document": "synthetic", "tables": [{"name": "表"}]}
    sent = body | {"spreadsheet": native}
    assert editor.draft_response_matches(sent, saved | {"spreadsheet": native | {"chart_views": []}})
    assert not editor.draft_response_matches(sent, saved)
    assert not editor.draft_response_matches(sent, saved | {"spreadsheet": native | {"tables": [{"name": "別"}]}})
