"""版と一緒に保存する表計算データ v1 の契約。計算・実行は行わない。"""

import hashlib
import json
import math
import os
import re
from datetime import date, datetime, time, timedelta, timezone
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, StringConstraints, ValidationError, model_validator

from packages.backend.src.errors import Problem, require
from packages.model.src import spreadsheet_layout as layout
from packages.model.src import spreadsheet_limits as limits
from packages.model.src import spreadsheet_rules as rules
from packages.model.src import spreadsheet_workbook as table_calculation
from packages.model.src.spreadsheet_chart import observation as chart_observation
from packages.model.src.spreadsheet_chart import validate as validate_chart
from packages.model.src.spreadsheet_data_table import validate_filter, validate_tables
from packages.model.src.spreadsheet_formula import equivalent, has_clock_formula
from packages.model.src.spreadsheet_limits import capacity
from packages.model.src.spreadsheet_pivot import observations as pivot_observations
from packages.model.src.spreadsheet_pivot import validate as validate_pivot

# 本文・添付の上限とは独立。#205で実環境の容量と性能を測定する。
MAX_BYTES = capacity()["workbook_bytes"]
Key = Annotated[str, StringConstraints(pattern=r"^[a-zA-Z0-9_-]{1,64}$")]
DocumentID = Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{32}$")]
TableID = Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{32}/[a-zA-Z0-9_-]{1,64}$")]
Label = Annotated[str, StringConstraints(min_length=1, max_length=200)]
Color = Annotated[str, StringConstraints(pattern=r"^#[0-9a-fA-F]{6}$")]
TIME_PATTERN = r"^(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?$"
DATETIME_PATTERN = r"^\d{4}-\d{2}-\d{2}T(?:[01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?$"
VALUE_TYPES = {
    "blank": {"type": "null"},
    "text": {"type": "string", "maxLength": limits.CELL_TEXT},
    "number": {"type": "number", "minimum": -(10**15), "maximum": 10**15},
    "boolean": {"type": "boolean"},
    "date": {
        "type": "string",
        "maxLength": limits.CELL_TEXT,
        "description": "Python date.fromisoformatが受理する実在ISO日付。従来の基本形式・週日付も許可。",
        "x-calendar-validation": "date.fromisoformat",
        "examples": ["2024-02-29", "20240229", "2024-W09-4"],
    },
    "time": {"type": "string", "maxLength": limits.CELL_TEXT, "pattern": TIME_PATTERN},
    "datetime": {
        "type": "string",
        "maxLength": limits.CELL_TEXT,
        "pattern": DATETIME_PATTERN,
        "x-calendar-validation": "datetime.fromisoformat",
    },
    "error": {"type": "string", "maxLength": limits.CELL_TEXT},
}


class Data(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)


class Value(Data):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "allOf": [
                {
                    "if": {"properties": {"kind": {"const": kind}}, "required": ["kind"]},
                    "then": {"properties": {"value": contract}, "required": ["value"]},
                }
                for kind, contract in VALUE_TYPES.items()
            ]
        },
    )

    kind: Literal["blank", "text", "number", "boolean", "date", "time", "datetime", "error"]
    value: str | int | float | bool | None

    @model_validator(mode="after")
    def typed(self):
        types = {
            "blank": (type(None),),
            "text": (str,),
            "number": (int, float),
            "boolean": (bool,),
            "date": (str,),
            "time": (str,),
            "datetime": (str,),
            "error": (str,),
        }
        if type(self.value) not in types[self.kind]:
            raise ValueError("セルの型と値が一致しません。")
        if isinstance(self.value, str) and len(self.value) > limits.CELL_TEXT:
            raise ValueError("セルの入力は8,000文字以内です。")
        if self.kind == "date":
            date.fromisoformat(self.value)
        if self.kind == "time":
            if not re.fullmatch(TIME_PATTERN, self.value):
                raise ValueError("時刻の形式を確認してください。")
            time.fromisoformat(self.value)
        if self.kind == "datetime":
            if not re.fullmatch(DATETIME_PATTERN, self.value):
                raise ValueError("日時の形式を確認してください。")
            datetime.fromisoformat(self.value)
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
    font: Literal["sans", "serif", "mono"] | None = Field(default=None, exclude_if=lambda value: value is None)
    font_size: Annotated[int, Field(ge=8, le=40)] | None = Field(
        default=None, exclude_if=lambda value: value is None
    )
    italic: bool | None = Field(default=None, exclude_if=lambda value: value is None)
    underline: bool | None = Field(default=None, exclude_if=lambda value: value is None)
    strikethrough: bool | None = Field(default=None, exclude_if=lambda value: value is None)
    vertical: Literal["top", "middle", "bottom"] | None = Field(
        default=None, exclude_if=lambda value: value is None
    )
    indent: Annotated[int, Field(ge=0, le=10)] | None = Field(default=None, exclude_if=lambda value: value is None)
    wrap: bool | None = Field(default=None, exclude_if=lambda value: value is None)
    orientation: Literal["horizontal", "vertical", "rotated"] | None = Field(
        default=None, exclude_if=lambda value: value is None
    )
    negative: Literal["minus", "parentheses"] | None = Field(default=None, exclude_if=lambda value: value is None)
    zero: Literal["zero", "blank", "dash"] | None = Field(default=None, exclude_if=lambda value: value is None)
    borders: dict[Literal["top", "right", "bottom", "left", "diagonal_down", "diagonal_up"], Border] = Field(
        default_factory=dict
    )


class Axis(Data):
    id: Key
    size: Annotated[int, Field(ge=1, le=2000)] | None = None
    frozen: bool = False
    hidden: bool | None = Field(default=None, exclude_if=lambda value: value is None)


class Cell(Data):
    row: Key
    column: Key
    input: Value
    formula: Annotated[str, StringConstraints(pattern=r"^=", max_length=limits.FORMULA_TEXT)] | None = None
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


class Protection(Data):
    id: Key
    range: Range


class ValidationRule(Protection):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "allOf": [
                {
                    "if": {"required": ["kind"], "properties": {"kind": {"const": kind}}},
                    "then": {
                        "properties": {
                            "choices": {
                                "minItems": 1,
                                "uniqueItems": True,
                                "items": {
                                    "properties": {
                                        "kind": {"enum": ["text", "number", "boolean", "date", "time", "datetime"]}
                                    }
                                },
                            }
                            if kind == "list"
                            else {"maxItems": 0},
                            "formula": {"type": "string"} if kind == "formula" else {"type": "null"},
                            **{
                                bound: (
                                    {
                                        "type": "object",
                                        "properties": {
                                            "kind": {"const": "date" if kind == "date" else "number"},
                                            **(
                                                {"value": {"type": "integer", "minimum": 0, "maximum": 8000}}
                                                if kind == "length"
                                                else {"value": {"type": "integer"}}
                                                if kind == "integer"
                                                else {}
                                            ),
                                        },
                                    }
                                    if kind in ("integer", "number", "date", "length")
                                    else {"type": "null"}
                                )
                                for bound in ("minimum", "maximum")
                            },
                        },
                        **(
                            {"required": ["choices"]}
                            if kind == "list"
                            else {"required": ["formula"]}
                            if kind == "formula"
                            else {"required": ["minimum", "maximum"]}
                        ),
                    },
                }
                for kind in ("list", "integer", "number", "date", "length", "formula")
            ],
            "x-rule-constraints": "上下限は同型・昇順。数式条件は解析可能で時刻依存関数を含まない。選択肢は型と値が重複しない。",
        },
    )

    kind: Literal["list", "integer", "number", "date", "length", "formula"]
    choices: list[Value] = Field(default_factory=list, max_length=100)
    minimum: Value | None = None
    maximum: Value | None = None
    formula: Annotated[str, StringConstraints(pattern=r"^=", max_length=limits.FORMULA_TEXT)] | None = None
    allow_blank: bool = True
    mode: Literal["reject", "warn"] = "reject"

    @model_validator(mode="after")
    def condition(self):
        rules.valid_config(self.model_dump(), "validation_rules")
        return self


class ConditionalRule(Protection):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "allOf": [
                {
                    "if": {"required": ["kind"], "properties": {"kind": {"const": kind}}},
                    "then": {
                        "properties": {
                            "value": {
                                "type": "object",
                                "properties": {
                                    "kind": {"enum": ["text", "number", "boolean", "date", "time", "datetime"]}
                                },
                            }
                            if kind == "value"
                            else {"type": "null"},
                            "formula": {"type": "string"} if kind == "formula" else {"type": "null"},
                        },
                        **(
                            {"required": ["value"]}
                            if kind == "value"
                            else {"required": ["formula"]}
                            if kind == "formula"
                            else {}
                        ),
                    },
                }
                for kind in ("value", "duplicate", "blank", "formula")
            ],
            "anyOf": [
                {"required": [key], "properties": {key: {"type": "string"}}}
                for key in ("foreground", "background", "icon")
            ]
            + [{"required": ["bar"], "properties": {"bar": {"const": True}}}],
            "x-rule-constraints": "比較値または解析可能な数式のみ条件に従って指定する。時刻依存関数を含まない。書式を一つ以上指定する。",
        },
    )

    kind: Literal["value", "duplicate", "blank", "formula"]
    operator: Literal["eq", "ne", "gt", "ge", "lt", "le"] = "eq"
    value: Value | None = None
    formula: Annotated[str, StringConstraints(pattern=r"^=", max_length=limits.FORMULA_TEXT)] | None = None
    foreground: Color | None = None
    background: Color | None = None
    icon: Literal["check", "warning", "dot"] | None = None
    bar: bool = False

    @model_validator(mode="after")
    def condition(self):
        rules.valid_config(self.model_dump(), "format_rules")
        return self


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


class DataFilter(Data):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "allOf": [
                {
                    "if": {"properties": {"mode": {"const": mode}}, "required": ["mode"]},
                    "then": {
                        "properties": {
                            **({} if mode == "values" else {"values": {"maxItems": 0}}),
                            "text": {"type": "string"} if mode == "contains" else {"type": "null"},
                            **{
                                bound: (
                                    {
                                        "anyOf": [
                                            {"type": "null"},
                                            {"type": "object", "properties": {"kind": {"const": mode}}},
                                        ]
                                    }
                                    if mode in ("number", "date")
                                    else {"type": "null"}
                                )
                                for bound in ("lower", "upper")
                            },
                        },
                        **({"required": ["text"]} if mode == "contains" else {}),
                        **(
                            {
                                "anyOf": [
                                    {"required": [bound], "properties": {bound: {"type": "object"}}}
                                    for bound in ("lower", "upper")
                                ]
                            }
                            if mode in ("number", "date")
                            else {}
                        ),
                    },
                }
                for mode in ("values", "contains", "number", "date", "blank", "nonblank")
            ],
            "x-data-filter-constraints": "値の重複、逆順の範囲、範囲外列、数式入力列を拒否する。",
        },
    )

    column: Key
    mode: Literal["values", "contains", "number", "date", "blank", "nonblank"]
    values: list[Value] = Field(default_factory=list, max_length=1000)
    text: Annotated[str, StringConstraints(min_length=1, max_length=8000)] | None = None
    lower: Value | None = None
    upper: Value | None = None

    @model_validator(mode="after")
    def condition(self):
        validate_filter(self.model_dump())
        return self


class NamedDataTable(Data):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "x-data-table-constraints": "見出しと明細1行以上。空欄・重複・数式の列名、結合、別テーブルと重複する行を拒否する。",
        },
    )

    id: Key
    name: Label
    range: Range
    filters: list[DataFilter] = Field(default_factory=list, max_length=100)


class PivotAxis(Data):
    column: Key
    group: Literal["value", "month"] = "value"
    direction: Literal["asc", "desc"] = "asc"


class PivotValue(Data):
    column: Key
    aggregate: Literal["sum", "count", "count_numbers", "average", "min", "max"]
    ratio: Literal["none", "row", "column"] = "none"


class PivotDestination(Data):
    row: Key
    column: Key


class PivotView(Data):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "oneOf": [
                {"required": [key], "properties": {key: {"type": kind}, other: {"type": "null"}}}
                for key, kind, other in (("source", "object", "table"), ("table", "string", "source"))
            ],
            "allOf": [
                {
                    "properties": {
                        "filters": {
                            "type": "array",
                            "maxItems": 3,
                            "items": {
                                "properties": {
                                    "mode": {"enum": ["contains", "number", "date", "blank", "nonblank"]}
                                }
                            },
                        }
                    }
                }
            ],
            "x-pivot-constraints": "行・列軸の列IDは重複不可、展開階層数は軸長以下、出力上限5000セル。出力・式参照の衝突は拒否。保存済み定義は元の変更による集計失敗を保持して移動可能。",
        },
    )
    id: Key
    source: Range | None = None
    table: Key | None = None
    source_sheet: Key | None = Field(default=None, exclude_if=lambda v: v is None)
    destination: PivotDestination
    rows: list[PivotAxis] = Field(max_length=3)
    columns: list[PivotAxis] = Field(max_length=3)
    values: list[PivotValue] = Field(min_length=1, max_length=6)
    filters: list[DataFilter] = Field(default_factory=list, max_length=3)
    scope: Literal["all", "visible"]
    row_depth: Annotated[int, Field(ge=0, le=3)]
    column_depth: Annotated[int, Field(ge=0, le=3)]


class Sheet(Data):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "allOf": [
                {
                    "if": {"required": [field], "properties": {field: {"type": "string"}}},
                    "then": {
                        "required": [other, "calculation_version"],
                        "properties": {
                            other: {"type": "string"},
                            "calculation_version": {"type": "integer", "const": 1},
                        },
                    },
                }
                for field, other in (
                    ("calculation_at", "calculation_zone"),
                    ("calculation_zone", "calculation_at"),
                )
            ]
            + [
                {
                    "if": {"required": ["table_formula"], "properties": {"table_formula": {"const": True}}},
                    "then": {
                        "required": ["calculation_version"],
                        "properties": {"calculation_version": {"type": "integer", "const": 1}},
                    },
                },
            ],
            "x-native-rule-constraints": {
                "max_cells_per_range": 5000,
                "max_cells_per_sheet_rules_total": 20000,
                "range": "存在する安定行列ID、結合範囲の全体、長方形、昇順。",
                "identity": "全規則間でID重複禁止。解除済みIDを再使用しない。",
                "transition": "規則の削除・種類変更及び保護範囲や保護セルの値・数式変更は明示解除が必要。既存解除IDも保持する。",
                "validation": "rejectは保存拒否、warnは警告で保存可。保護や非表示は閲覧認可を付与しない。",
            },
            "x-clock-formula": {
                "functions": ["TODAY", "NOW"],
                "required_context": ["calculation_at", "calculation_zone", "calculation_version"],
                "future_tolerance_seconds": 300,
                "timezone": "Asia/Tokyo",
                "evaluation": "解析した式に時計関数を含む管理シートは記録済みUTC時点で再計算する。",
            },
        },
    )

    id: Key
    name: Label
    hidden: bool = Field(default=False, exclude_if=lambda v: not v)
    table_formula: bool = Field(default=False, exclude_if=lambda v: not v)
    rows: list[Axis] = Field(min_length=1, max_length=limits.ROWS)
    columns: list[Axis] = Field(min_length=1, max_length=limits.COLUMNS)
    cells: list[Cell] = Field(max_length=limits.CELLS)
    merges: list[Range] = Field(default_factory=list, max_length=limits.MERGES)
    pivots: list[Pivot] = Field(default_factory=list, max_length=20)
    charts: list[Chart] = Field(default_factory=list, max_length=20)
    calculation_version: Annotated[int, Field(strict=True, ge=1, le=1)] | None = Field(
        default=None, exclude_if=lambda value: value is None
    )
    calculation_at: (
        Annotated[str, StringConstraints(pattern=r"^\d{4}-\d{2}-\d{2}T(?:[01]\d|2[0-3]):[0-5]\d:[0-5]\dZ$")] | None
    ) = Field(default=None, exclude_if=lambda value: value is None)
    calculation_zone: Literal["Asia/Tokyo"] | None = Field(default=None, exclude_if=lambda value: value is None)
    pivot_views: list[PivotView] = Field(default_factory=list, max_length=20, exclude_if=lambda value: not value)
    data_tables: list[NamedDataTable] = Field(
        default_factory=list, max_length=20, exclude_if=lambda value: not value
    )

    validation_rules: list[ValidationRule] = Field(default_factory=list, max_length=20, exclude_if=lambda v: not v)
    format_rules: list[ConditionalRule] = Field(default_factory=list, max_length=20, exclude_if=lambda v: not v)
    protections: list[Protection] = Field(default_factory=list, max_length=20, exclude_if=lambda v: not v)
    removed_rules: list[Key] = Field(default_factory=list, max_length=100, exclude_if=lambda v: not v)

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
        validate_tables(self.model_dump())
        unique([p.id for p in self.pivot_views])
        for pivot in self.pivot_views:
            validate_pivot(self.model_dump(), pivot.model_dump())
        if (self.calculation_at is None) != (self.calculation_zone is None) or (
            self.calculation_at is not None and self.calculation_version != 1
        ):
            raise ValueError("計算時点・時刻帯は管理数式の組で保存してください。")
        if self.table_formula and self.calculation_version != 1:
            raise ValueError("シート間の式は管理計算で保存してください。")
        if self.calculation_version == 1:
            if has_clock_formula(self.model_dump()) and self.calculation_at is None:
                raise ValueError("計算時点と時刻帯を記録してください。")
            if self.calculation_at is not None:
                datetime.fromisoformat(self.calculation_at.replace("Z", "+00:00"))
            if any(cell.formula is not None and cell.input.kind != "blank" for cell in self.cells):
                raise ValueError("数式と入力値は別々に保存してください。")
            if not self.table_formula and not equivalent(self.model_dump()):
                raise ValueError("数式の計算結果が入力からの再計算と一致しません。")
        rules.validate(self.model_dump())
        return self


class Table(Data):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "allOf": [
                {
                    "if": {
                        "required": ["layout_version"],
                        "properties": {"layout_version": {"type": "integer", "const": 1}},
                    },
                    "then": {
                        "required": ["initial_sheet"],
                        "properties": {
                            "initial_sheet": {"type": "string"},
                            "sheets": {"contains": {"properties": {"hidden": {"const": False}}}},
                            "removed_sheets": {"uniqueItems": True},
                        },
                    },
                    "else": {
                        "properties": {
                            "initial_sheet": {"type": "null"},
                            "removed_sheets": {"maxItems": 0},
                            "sheets": {
                                "items": {
                                    "properties": {
                                        "hidden": {"const": False},
                                        "table_formula": {"const": False},
                                        "pivot_views": {
                                            "items": {"properties": {"source_sheet": {"type": "null"}}}
                                        },
                                    },
                                }
                            },
                        },
                    },
                },
            ],
            "x-native-layout-constraints": {
                "max_sheets": 10,
                "max_removed_sheets": 100,
                "initial_sheet": "配置版1は存在する可視シートIDを必須とし、最低1シート可視。",
                "identity": "安定IDは一意。名前はtrim・NFC・casefold後に空でなく一意。解除済みIDの再使用禁止。",
                "transition": "配置版の降格・シートの暗黙削除・解除履歴の消失を拒否する。",
                "formula": "管理された同一表内のシート・セル範囲・明細名への参照。表全体の依存計算と一致するキャッシュだけを保存する。",
                "visibility": "非表示は表示制御で閲覧権限とは別。許可された閲覧者の原本を維持し、非表示シート及び非表示集計元を含む集計・グラフは検索・回答の引用候補から除外する。",
                "pivot_source": "集計元の別シートID指定は配置版1の同じ表内に限り、旧同シートは省略する。別集計の出力範囲を直接集計元にしない。",
            },
        },
    )

    id: TableID
    name: Label
    sheets: list[Sheet] = Field(min_length=1, max_length=limits.SHEETS)
    layout_version: Annotated[int, Field(strict=True, ge=1, le=1)] | None = Field(
        default=None, exclude_if=lambda v: v is None
    )
    initial_sheet: Key | None = Field(default=None, exclude_if=lambda v: v is None)
    removed_sheets: list[Key] = Field(default_factory=list, max_length=100, exclude_if=lambda v: not v)

    @model_validator(mode="after")
    def distinct_sheets(self):
        unique([sheet.id for sheet in self.sheets])
        table = self.model_dump()
        layout.validate(table)
        if any(sheet.table_formula for sheet in self.sheets) and self.layout_version is None:
            raise ValueError("シート間の式には表配置形式の記録が必要です。")
        if any(
            p.source_sheet and (self.layout_version is None or p.source_sheet not in {s.id for s in self.sheets})
            for s in self.sheets
            for p in s.pivot_views
        ):
            raise ValueError("集計元は同じ表のシートを指定してください。")
        if self.layout_version is not None:
            if any(
                table_calculation.formula.has_qualified_formula(s) and not s.get("table_formula")
                for s in table["sheets"]
            ):
                raise ValueError("シート間の式を旧単独シート形式で保存できません。")
            if not table_calculation.equivalent(table):
                raise ValueError("シート間の式と依存計算結果が一致しません。")
        return self


class Placement(Data):
    section: Annotated[int, Field(ge=1, le=50)]
    table: TableID


ChartField = Annotated[str, StringConstraints(min_length=1, max_length=1000)]


class ChartSeries(Data):
    field: ChartField
    name: Label
    color: Color
    stroke: Literal["solid", "dash", "dot"] = "solid"
    marker: Literal["circle", "square", "none"] = "circle"


class ChartView(Data):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "oneOf": [
                {
                    "required": [key],
                    "properties": {
                        key: {"type": "object" if key == "range" else "string"},
                        **{other: {"type": "null"} for other in ("range", "named", "pivot") if other != key},
                    },
                }
                for key in ("range", "named", "pivot")
            ],
            "x-chart-constraints": "参照先は同じ文書の版。項目・系列は重複不可。点上限1000。円は1系列・負値と合計0と軸範囲禁止。更新時に参照切れや欠測を区別。",
        },
    )
    id: TableID
    table: TableID
    sheet: Key
    range: Range | None = None
    named: Key | None = None
    pivot: Key | None = None
    kind: Literal["bar", "horizontal", "stacked", "line", "pie", "area", "scatter"]
    orientation: Literal["columns", "rows"] = "columns"
    scope: Literal["all", "visible"] = "all"
    category: ChartField
    series: list[ChartSeries] = Field(min_length=1, max_length=6)
    title: Label
    alt: Annotated[str, StringConstraints(min_length=1, max_length=500)]
    x_label: Annotated[str, StringConstraints(max_length=200)] = ""
    y_label: Annotated[str, StringConstraints(max_length=200)] = ""
    unit: Annotated[str, StringConstraints(max_length=50)] = ""
    x_min: Annotated[float, Field(ge=-(10**15), le=10**15)] | None = None
    x_max: Annotated[float, Field(ge=-(10**15), le=10**15)] | None = None
    y_min: Annotated[float, Field(ge=-(10**15), le=10**15)] | None = None
    y_max: Annotated[float, Field(ge=-(10**15), le=10**15)] | None = None
    legend: bool = True
    labels: bool = True
    width: Annotated[int, Field(ge=240, le=1200)] = 640
    height: Annotated[int, Field(ge=180, le=900)] = 360

    @model_validator(mode="after")
    def settings(self):
        validate_chart(self.model_dump())
        return self


class ChartPlacement(Data):
    section: Annotated[int, Field(ge=1, le=50)]
    chart: TableID


class Workbook(Data):
    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        json_schema_extra={
            "x-normalized-max-bytes": MAX_BYTES,
            "description": f"正規化したmodel_dump_json()のUTF-8バイト数が{MAX_BYTES:,}以内。",
        },
    )

    format_version: Annotated[int, Field(strict=True, ge=1, le=1)]
    document: DocumentID
    tables: list[Table] = Field(max_length=limits.TABLES)
    placements: list[Placement] = Field(max_length=limits.TABLES)
    chart_views: list[ChartView] = Field(default_factory=list, max_length=20, exclude_if=lambda value: not value)
    chart_placements: list[ChartPlacement] = Field(
        default_factory=list, max_length=20, exclude_if=lambda value: not value
    )
    removed_charts: list[TableID] = Field(default_factory=list, max_length=100, exclude_if=lambda value: not value)
    removed_tables: list[TableID] = Field(default_factory=list, max_length=100, exclude_if=lambda value: not value)

    @model_validator(mode="after")
    def integrated(self):
        ids = [table.id for table in self.tables]
        unique(ids)
        placed = [item.table for item in self.placements]
        unique(placed)
        if any(not ident.startswith(self.document + "/") for ident in ids) or set(ids) != set(placed):
            raise ValueError("文書と表の参照が一致しません。")
        chart_ids = [chart.id for chart in self.chart_views]
        chart_placed = [item.chart for item in self.chart_placements]
        unique(chart_ids + ids)
        unique(chart_placed)
        unique(self.removed_charts)
        unique(self.removed_tables)
        if set(self.removed_tables) & set(ids + chart_ids + self.removed_charts) or any(
            not ident.startswith(self.document + "/") for ident in self.removed_tables
        ):
            raise ValueError("削除済みの表IDは再利用できません。")
        if (
            set(chart_ids) != set(chart_placed)
            or set(chart_ids) & set(self.removed_charts)
            or any(
                not ident.startswith(self.document + "/")
                for ident in [*chart_ids, *self.removed_charts, *[chart.table for chart in self.chart_views]]
            )
        ):
            raise ValueError("文書とグラフの参照が一致しません。")
        if len(self.model_dump_json().encode()) > MAX_BYTES:
            raise ValueError(f"表計算データは{MAX_BYTES // 1000} KB以内にしてください。")
        return self


def validate_sections(sections, workbook):
    if (
        not isinstance(sections, list)
        or not sections
        or any(not isinstance(section, dict) or not isinstance(section.get("text"), str) for section in sections)
    ):
        raise ValueError("節の形式を確認してください。")
    placed = {item["section"] for item in workbook["placements"]} if workbook is not None else set()
    refs = []
    chart_refs = []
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
            if fence is None and (
                match := re.fullmatch(r"<!--グラフ:([0-9a-f]{32}/[A-Za-z0-9_-]{1,64})-->", line)
            ):
                chart_refs.append({"section": i, "chart": match[1]})
    if refs and (workbook is None or refs != workbook["placements"]):
        raise ValueError("本文の表計算参照と表の位置が一致しません。")

    if chart_refs != (workbook or {}).get("chart_placements", []):
        raise ValueError("本文のグラフ参照とグラフの位置が一致しません。")
    placed |= {item["section"] for item in chart_refs}
    if any(i > len(sections) for i in placed) or any(
        not section["text"] and i not in placed for i, section in enumerate(sections, 1)
    ):
        raise ValueError("節の本文または同じ節の表を指定してください。")


def validate_draft_references(source, workbook):
    """明示参照を持つ個人下書きは配置と一致させ、参照なしの旧原文は変更しない。"""
    section = 0
    fence = None
    refs, charts = [], []
    for raw in source.splitlines(keepends=True):
        line = raw.rstrip("\r\n")
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        active = fence is None and opening is None
        if opening:
            mark = opening[1]
            if fence is None:
                fence = mark
            elif mark[0] == fence[0] and len(mark) >= len(fence) and not line[opening.end() :].strip():
                fence = None
        if active and line.startswith("## "):
            section += 1
            continue
        table = re.fullmatch(r"<!--表計算:([0-9a-f]{32}/[A-Za-z0-9_-]{1,64})-->", line) if active else None
        chart = re.fullmatch(r"<!--グラフ:([0-9a-f]{32}/[A-Za-z0-9_-]{1,64})-->", line) if active else None
        if section == 0:
            if table or chart:
                raise ValueError("表計算やグラフは節の本文に置いてください。")
            section = 1
        elif table:
            refs.append({"section": section, "table": table[1]})
        elif chart:
            charts.append({"section": section, "chart": chart[1]})
    if not (refs or charts):
        # 参照を本文に持たない従来の下書きと、コード例内の文字列を保持する。
        return False
    if refs != (workbook or {}).get("placements", []) or charts != (workbook or {}).get("chart_placements", []):
        raise ValueError("下書き本文の表計算・グラフ参照と配置が一致しません。編集画面で再取得してください。")

    return True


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
            if sections is not None:
                validate_sections(sections, None)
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
    """隔離データ、または共同床と登録後のG6を照合したAPI版に限り編集を許可する。"""
    env = os.environ
    if env.get("FUMITSUGI_NATIVE_SPREADSHEETS") != "1":
        return False
    local = (env.get("WIKI_DB"), env.get("WIKI_OBJECTS"))
    remote = (env.get("DSQL_HOST"), env.get("BODY_BUCKET"), env.get("FUMITSUGI_SOURCE_SHA"))
    if any(local):
        return all(local) and not any(remote)
    floor = env.get("FUMITSUGI_NATIVE_SPREADSHEET_FLOOR_RUN", "")
    activation = env.get("FUMITSUGI_NATIVE_SPREADSHEET_ACTIVATION_RUN", "")
    return bool(
        all(remote)
        and env.get("FUMITSUGI_NATIVE_SPREADSHEET_FORMAT") == "2"
        and re.fullmatch("[a-f0-9]{40}", env["FUMITSUGI_SOURCE_SHA"])
        and re.fullmatch("[a-f0-9]{64}", env.get("FUMITSUGI_SHARED_READER_SHA256", ""))
        and re.fullmatch("[1-9][0-9]*", floor)
        and re.fullmatch("[1-9][0-9]*", activation)
        and floor != activation
    )


def new_data(document, proposed, previous, *, sections=None):
    """旧クライアント・互換性確認前の配備による暗黙の削除を拒否する。"""
    if previous is not None:
        require(proposed is not None, 409, "表計算対応の編集画面で最新版を再取得してください。")
    if proposed is None:
        return None
    require(native_enabled(), 409, "表計算の編集は互換性の確認後に利用できます。")
    require(proposed["document"] == document, 422, "表は同じ文書に所属させてください。")
    result = verified(proposed, document, sections=sections)
    old_tables = {table["id"]: table for table in (previous or {}).get("tables", [])}
    new_tables = {table["id"]: table for table in result["tables"]}
    require(
        all(chart["table"] in new_tables for chart in result.get("chart_views", [])),
        422,
        "グラフの元の表がありません。",
    )
    removed_tables = set(result.get("removed_tables", []))
    require(
        set((previous or {}).get("removed_tables", [])) <= removed_tables,
        409,
        "表の削除記録がなくなりました。最新版を再取得してください。",
    )
    try:
        for identifier, old in old_tables.items():
            if identifier not in new_tables:
                if identifier in removed_tables:
                    continue
                if any(
                    sheet.get("calculation_version") == 1
                    or sheet.get("table_formula")
                    or sheet.get("data_tables")
                    or sheet.get("pivot_views")
                    for sheet in old["sheets"]
                ):
                    raise ValueError("管理表は明示的に削除してください。最新版を再取得してください。")
            layout.transition(old, new_tables.get(identifier))
    except ValueError as exc:
        raise Problem(409, str(exc)) from exc
    old_rule_sheets = {
        (table["id"], sheet["id"]): sheet
        for table in (previous or {}).get("tables", [])
        for sheet in table["sheets"]
    }
    try:
        current = {(table["id"], sheet["id"]): sheet for table in result["tables"] for sheet in table["sheets"]}
        for ref, old in old_rule_sheets.items():
            if (
                ref not in current
                and ref[0] not in removed_tables
                and (any(old.get(g) for g in rules.GROUPS) or old.get("removed_rules"))
            ):
                raise ValueError("規則付きの表・シートを暗黙に削除できません。")
        for ref, sheet in current.items():
            old = old_rule_sheets.get(ref)
            if old and old.get("table_formula") and not sheet.get("table_formula"):
                raise ValueError("管理したシート間の式を旧形式へ戻せません。")
            rules.check_transition(old, sheet)
            rules.require_valid(sheet)
    except ValueError as exc:
        raise Problem(422, str(exc)) from exc
    for table in result["tables"]:
        for sheet in table["sheets"]:
            if sheet.get("calculation_at"):
                require(
                    datetime.fromisoformat(sheet["calculation_at"].replace("Z", "+00:00"))
                    <= datetime.now(timezone.utc) + timedelta(minutes=5),
                    422,
                    "計算時点がサーバー時刻より未来です。",
                )
    previous_charts = {c["id"]: c for c in (previous or {}).get("chart_views", [])}
    charts = {c["id"]: c for c in result.get("chart_views", [])}
    require(
        previous_charts.keys() - charts.keys() <= set(result.get("removed_charts", [])),
        409,
        "旧クライアントによるグラフ定義の消失を拒否しました。",
    )
    for identifier, chart in charts.items():
        if chart != previous_charts.get(identifier):
            observed = chart_observation(result, chart)
            require(not observed["error"], 422, observed["error"] or "グラフの参照を確認してください。")
    if previous is None:
        for table in result["tables"]:
            for sheet in table["sheets"]:
                for observed in pivot_observations(sheet, table)[0].values():
                    require(not observed["error"], 422, observed["error"] or "集計範囲を確認してください。")
    if previous is not None:
        active = {
            (table["id"], sheet["id"])
            for table in previous["tables"]
            for sheet in table["sheets"]
            if sheet.get("calculation_version") == 1
        }
        named = {
            (table["id"], sheet["id"]): {item["id"] for item in sheet.get("data_tables", [])}
            for table in previous["tables"]
            for sheet in table["sheets"]
        }
        old_sheets = {
            (table["id"], sheet["id"]): sheet for table in previous["tables"] for sheet in table["sheets"]
        }
        previous_pivots = {
            (table["id"], sheet["id"]): {p["id"]: p for p in sheet.get("pivot_views", [])}
            for table in previous["tables"]
            for sheet in table["sheets"]
        }
        for table in result["tables"]:
            for sheet in table["sheets"]:
                old_pivots = previous_pivots.get((table["id"], sheet["id"]), {})
                new_pivots = {p["id"]: p for p in sheet.get("pivot_views", [])}
                require(
                    old_pivots.keys() <= new_pivots.keys(),
                    409,
                    "集計定義を旧形式で失わないよう再読込してください。",
                )
                if (old_sheet := old_sheets.get((table["id"], sheet["id"]))) and old_pivots:
                    old_overlay = pivot_observations(old_sheet, old_tables[table["id"]])[1]
                    old_keys = {
                        (old_sheet["rows"][r]["id"], old_sheet["columns"][c]["id"]) for r, c in old_overlay
                    }
                    before = {(c["row"], c["column"]): c for c in old_sheet["cells"]}
                    after = {(c["row"], c["column"]): c for c in sheet["cells"]}
                    require(
                        all(before.get(key) == after.get(key) for key in old_keys),
                        422,
                        "集計出力を直接編集できません。",
                    )
                for identifier, observed in pivot_observations(sheet, table)[0].items():
                    if identifier not in old_pivots or old_pivots[identifier] != new_pivots[identifier]:
                        require(not observed["error"], 422, observed["error"] or "集計範囲を確認してください。")
                require(
                    (table["id"], sheet["id"]) not in active or sheet.get("calculation_version") == 1,
                    409,
                    "計算済みシートを旧形式へ戻せません。",
                )
                require(
                    named.get((table["id"], sheet["id"]), set())
                    <= {item["id"] for item in sheet.get("data_tables", [])},
                    409,
                    "明細テーブルの定義を旧形式で失わないよう再読込してください。",
                )
    return result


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
    native = verified(data, document, stored_digest=stored, sections=body.get("sections"))
    if native is not None:
        tables = {table["id"] for table in native["tables"]}
        require(
            all(chart["table"] in tables for chart in native.get("chart_views", [])),
            409,
            "グラフの元の表を復元できません。公開版を保持したまま再取得してください。",
        )
    return native


def read_revision_data(body, document, marker=None):
    """版は個人下書きと異なり、節・見出し・本文を必ず備える。欠損した版は部分返却しない。"""
    require(
        isinstance(body, dict)
        and isinstance(body.get("sections"), list)
        and bool(body["sections"])
        and all(
            isinstance(section, dict) and isinstance(section.get("heading"), str) for section in body["sections"]
        ),
        409,
        "版の本文を復元できません。公開版を保持したまま再取得してください。",
    )
    return read_data(body, document, marker)


def load_body(objects, revision):
    try:
        return objects.read(revision)
    except (OSError, ValueError) as exc:
        raise Problem(409, "表計算データを復元できません。公開版を保持したまま再取得してください。") from exc
