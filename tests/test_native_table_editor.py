"""#188: 原文の指定表だけを安全に表計算へ置き換える。"""

import copy

import pytest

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


def test_native_table_conversion_guards():
    """コードブロック・壊れた表・異文書・不明な参照と表名・行列の範囲外入力を拒否する。"""
    assert candidates("```md\n" + TABLE + "\n```") == []
    assert candidates(TABLE + "\n|列|ずれ|") == []
    first = candidates(SOURCE)[0]
    table = from_markdown(DOC, "表", first)
    changed = SOURCE.replace("前文", "別の前文")
    with pytest.raises(ValueError, match="本文が変化"):
        replace_table(changed, first, table)
    source = replace_table(SOURCE, first, table)
    book = {**empty_book(DOC), "tables": [table]}
    for invalid in (source.replace(marker(table["id"]), ""), source + "\n" + marker(table["id"])):
        with pytest.raises(ValueError, match="位置"):
            collect(invalid, book, DOC)
    with pytest.raises(ValueError, match="別文書"):
        collect(source, {**book, "tables": [{**table, "id": "b" * 32 + "/x"}]}, DOC)
    with pytest.raises(ValueError, match="文書"):
        collect(source, book, "b" * 32)
    with pytest.raises(ValueError, match="コード"):
        line_insert("```md\n" + TABLE + "\n```", 10, table["id"])
    with pytest.raises(ValueError, match="列"):
        from_markdown(DOC, "表", first, [9])
    with pytest.raises(ValueError, match="表名"):
        new_table(DOC, "", 3, 3)
    with pytest.raises(ValueError, match="200文字"):
        new_table(DOC, "😀" * 201, 1, 1)
    assert new_table(DOC, "😀" * 200, 1, 1)["name"] == "😀" * 200
    for rows in (0, 1001):
        with pytest.raises(ValueError, match="行数"):
            new_table(DOC, "表", rows, 1)
    for columns in (0, 101):
        with pytest.raises(ValueError, match="列数"):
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
    with pytest.raises(ValueError, match="5,000個"):
        from_markdown(DOC, "5,100セル", too_many)
    with pytest.raises(ValueError, match="8,000文字"):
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
