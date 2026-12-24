"""版と一緒に保存する表計算データ v1 の契約。計算・実行は行わない。"""

import hashlib
import json
import math
import os
import re
from datetime import date
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, ValidationError, model_validator

from packages.backend.src.errors import Problem, require

# 本文・添付の上限とは独立。#205で実環境の容量と性能を測定する。
MAX_BYTES = 100_000
Key = Annotated[str, StringConstraints(pattern=r"^[a-zA-Z0-9_-]{1,64}$")]
DocumentID = Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{32}$")]
TableID = Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{32}/[a-zA-Z0-9_-]{1,64}$")]
Label = Annotated[str, StringConstraints(min_length=1, max_length=200)]
Color = Annotated[str, StringConstraints(pattern=r"^#[0-9a-fA-F]{6}$")]


class Data(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Value(Data):
    kind: Literal["blank", "text", "number", "boolean", "date", "error"]
    value: str | int | float | bool | None

    @model_validator(mode="after")
    def typed(self):
        types = {
            "blank": (type(None),),
            "text": (str,),
            "number": (int, float),
            "boolean": (bool,),
            "date": (str,),
            "error": (str,),
        }
        if type(self.value) not in types[self.kind]:
            raise ValueError("セルの型と値が一致しません。")
        if isinstance(self.value, str) and len(self.value) > 8000:
            raise ValueError("セルの入力は8,000文字以内です。")
        if self.kind == "date":
            date.fromisoformat(self.value)
        if self.kind == "number" and (abs(self.value) > 10**15 or not math.isfinite(self.value)):
            raise ValueError("数値の範囲を確認してください。")
        return self


class Border(Data):
    line: Literal["solid", "double", "dashed", "dotted"]
    width: Annotated[int, Field(ge=1, le=6)]
    color: Color


class Style(Data):
    number_format: Annotated[str, StringConstraints(max_length=200)] | None = None
    alignment: Literal["left", "center", "right"] | None = None
    background: Color | None = None
    foreground: Color | None = None
    bold: bool = False
    borders: dict[Literal["top", "right", "bottom", "left"], Border] = Field(default_factory=dict)


class Axis(Data):
    id: Key
    size: Annotated[int, Field(ge=1, le=2000)] | None = None
    frozen: bool = False
    hidden: bool | None = Field(default=None, exclude_if=lambda value: value is None)


class Cell(Data):
    row: Key
    column: Key
    input: Value
    formula: Annotated[str, StringConstraints(pattern=r"^=", max_length=2000)] | None = None
    result: Value | None = None
    style: Style | None = None

    @model_validator(mode="after")
    def result_contract(self):
        if (self.formula is None) != (self.result is None):
            raise ValueError("数式と計算結果を組にしてください。")
        return self


class Range(Data):
    first_row: Key
    last_row: Key
    first_column: Key
    last_column: Key


class Pivot(Data):
    id: Key
    source: Range
    rows: list[Key] = Field(max_length=100)
    columns: list[Key] = Field(max_length=100)
    value_column: Key
    aggregate: Literal["sum", "count", "average", "min", "max"]


class Chart(Data):
    id: Key
    kind: Literal["bar", "line", "pie", "scatter"]
    title: Label
    source: Range | None = None
    pivot: Key | None = None

    @model_validator(mode="after")
    def one_source(self):
        if (self.source is None) == (self.pivot is None):
            raise ValueError("グラフの範囲または集計を一つ指定してください。")
        return self


def unique(values):
    if len(set(values)) != len(values):
        raise ValueError("識別子が重複しています。")


class Sheet(Data):
    id: Key
    name: Label
    rows: list[Axis] = Field(min_length=1, max_length=1000)
    columns: list[Axis] = Field(min_length=1, max_length=100)
    cells: list[Cell] = Field(max_length=5000)
    merges: list[Range] = Field(default_factory=list, max_length=100)
    pivots: list[Pivot] = Field(default_factory=list, max_length=20)
    charts: list[Chart] = Field(default_factory=list, max_length=20)

    @model_validator(mode="after")
    def references(self):
        unique([axis.id for axis in self.rows])
        unique([axis.id for axis in self.columns])
        for axes in (self.rows, self.columns):
            if all(axis.hidden for axis in axes):
                raise ValueError("表示する行と列を一つ以上残してください。")
            frozen = [axis.frozen for axis in axes]
            if frozen != sorted(frozen, reverse=True):
                raise ValueError("固定する行と列は先頭から連続して指定してください。")
        unique([(cell.row, cell.column) for cell in self.cells])
        unique([item.id for item in self.pivots + self.charts])
        rows = {axis.id: i for i, axis in enumerate(self.rows)}
        columns = {axis.id: i for i, axis in enumerate(self.columns)}
        if any(cell.row not in rows or cell.column not in columns for cell in self.cells):
            raise ValueError("セルの行列が存在しません。")

        def bounds(rect):
            if (
                rect.first_row not in rows
                or rect.last_row not in rows
                or rect.first_column not in columns
                or rect.last_column not in columns
            ):
                raise ValueError("表の範囲が存在しません。")
            bounds = (
                rows[rect.first_row],
                rows[rect.last_row],
                columns[rect.first_column],
                columns[rect.last_column],
            )
            if bounds[0] > bounds[1] or bounds[2] > bounds[3]:
                raise ValueError("表の範囲の順序を確認してください。")
            return bounds

        merges = [bounds(item) for item in self.merges]
        for i, (r1, r2, c1, c2) in enumerate(merges):
            if any(r1 <= b and a <= r2 and c1 <= d and c <= c2 for a, b, c, d in merges[:i]):
                raise ValueError("結合範囲が重複しています。")
        for pivot in self.pivots:
            _, _, left, right = bounds(pivot.source)
            unique(pivot.rows + pivot.columns)
            if any(
                col not in columns or not left <= columns[col] <= right
                for col in [*pivot.rows, *pivot.columns, pivot.value_column]
            ):
                raise ValueError("集計の列が集計範囲に含まれていません。")
        pivot_ids = {p.id for p in self.pivots}
        for chart in self.charts:
            if chart.source:
                bounds(chart.source)
            elif chart.pivot not in pivot_ids:
                raise ValueError("グラフの集計先が存在しません。")
        return self


class Table(Data):
    id: TableID
    name: Label
    sheets: list[Sheet] = Field(min_length=1, max_length=10)

    @model_validator(mode="after")
    def distinct_sheets(self):
        unique([sheet.id for sheet in self.sheets])
        return self


class Placement(Data):
    section: Annotated[int, Field(ge=1, le=50)]
    table: TableID


class Workbook(Data):
    format_version: Annotated[int, Field(strict=True, ge=1, le=1)]
    document: DocumentID
    tables: list[Table] = Field(max_length=20)
    placements: list[Placement] = Field(max_length=20)

    @model_validator(mode="after")
    def integrated(self):
        ids = [table.id for table in self.tables]
        unique(ids)
        placed = [item.table for item in self.placements]
        unique(placed)
        if any(not ident.startswith(self.document + "/") for ident in ids) or set(ids) != set(placed):
            raise ValueError("文書と表の参照が一致しません。")
        if len(self.model_dump_json().encode()) > MAX_BYTES:
            raise ValueError("表計算データは100 KB以内にしてください。")
        return self


def validate_sections(sections, workbook):
    if not isinstance(sections, list) or any(
        not isinstance(section, dict) or not isinstance(section.get("text"), str) for section in sections
    ):
        raise ValueError("節の形式を確認してください。")
    placed = {item["section"] for item in workbook["placements"]} if workbook is not None else set()
    refs = []
    fence = None
    for i, section in enumerate(sections, 1):
        for line in section["text"].splitlines():
            opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
            if opening:
                mark = opening[1]
                if fence is None:
                    fence = mark
                elif mark[0] == fence[0] and len(mark) >= len(fence) and not line[opening.end() :].strip():
                    fence = None
                continue
            if fence is None and (
                match := re.fullmatch(r"<!--表計算:([0-9a-f]{32}/[A-Za-z0-9_-]{1,64})-->", line)
            ):
                refs.append({"section": i, "table": match[1]})
    if refs and (workbook is None or refs != workbook["placements"]):
        raise ValueError("本文の表計算参照と表の位置が一致しません。")

    if any(i > len(sections) for i in placed) or any(
        not section["text"] and i not in placed for i, section in enumerate(sections, 1)
    ):
        raise ValueError("節の本文または同じ節の表を指定してください。")


def digest(data):
    return hashlib.sha256(
        json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    ).hexdigest()


def verified(data, document, *, stored_digest=None, sections=None):
    """未知の形式・別文書・欠損・内容不一致を空表に戻さない。"""
    try:
        if data is None:
            if stored_digest is not None:
                raise ValueError("missing")
            return None
        workbook = Workbook.model_validate(data).model_dump()
        if workbook["document"] != document or (stored_digest is not None and digest(workbook) != stored_digest):
            raise ValueError("binding")
        if sections is not None:
            validate_sections(sections, workbook)
        return workbook
    except (ValidationError, ValueError) as exc:
        raise Problem(
            409, "表計算データを復元できません。公開版を保持したまま最新の版を再取得してください。"
        ) from exc


def native_enabled():
    """共同互換性床を配備するまでは、明示した隔離データだけで有効化する。"""
    return (
        os.environ.get("FUMITSUGI_NATIVE_SPREADSHEETS") == "1"
        and bool(os.environ.get("WIKI_DB"))
        and bool(os.environ.get("WIKI_OBJECTS"))
        and not any(os.environ.get(key) for key in ("DSQL_HOST", "BODY_BUCKET", "FUMITSUGI_SOURCE_SHA"))
    )


def new_data(document, proposed, previous, *, sections=None):
    """旧クライアント・互換性確認前の配備による暗黙の削除を拒否する。"""
    if previous is not None:
        require(proposed is not None, 409, "表計算対応の編集画面で最新版を再取得してください。")
    if proposed is None:
        return None
    require(native_enabled(), 409, "表計算の編集は互換性の確認後に利用できます。")
    require(proposed["document"] == document, 422, "表は同じ文書に所属させてください。")
    return verified(proposed, document, sections=sections)


def read_data(body, document, marker=None):
    # 旧形式では表もダイジェストも存在しない。途中破損を空表として扱わない。
    require(isinstance(body, dict), 409, "版の形式が不明です。公開版を保持したまま再取得してください。")
    stored = marker
    data = body.get("spreadsheet")
    require(
        (stored is None) == (data is None),
        409,
        "表計算データが不足しています。公開版を保持したまま再取得してください。",
    )
    return verified(data, document, stored_digest=stored, sections=body.get("sections"))


def load_body(objects, revision):
    try:
        return objects.read(revision)
    except (OSError, ValueError) as exc:
        raise Problem(409, "表計算データを復元できません。公開版を保持したまま再取得してください。") from exc
