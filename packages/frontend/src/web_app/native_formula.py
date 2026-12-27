"""ブラウザーとAPIで同じ数式正本を使う。旧未検証式を暗黙に再計算しない。"""

import copy
from datetime import datetime, timezone
from decimal import getcontext

if __package__:
    from packages.model.src import spreadsheet_formula as engine
else:
    import spreadsheet_formula as engine


def protected(sheet):
    return (
        sheet.get("pivots")
        or sheet.get("charts")
        or (not engine.managed(sheet) and any(cell.get("formula") for cell in sheet["cells"]))
    )


def calculated_details(sheet, *, defer=False, owned=False, syntax_cache=None, value_cache=None):
    if not engine.managed(sheet):
        return sheet, {}, {}
    if engine.has_clock_formula(sheet):
        sheet["calculation_at"] = (
            datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
        )
        sheet["calculation_zone"] = "Asia/Tokyo"
    if defer or sheet.get("table_formula") or engine.has_qualified_formula(sheet):
        return sheet, {}, {}
    return engine.recalculate_owned(sheet, syntax_cache, value_cache) if owned else engine.recalculate(sheet)


def calculated(sheet):
    return calculated_details(sheet)[0]


def formula_text(item):
    return item.get("formula") or ""


def diagnostics(sheet, table=None):
    if not engine.managed(sheet):
        return {}, {}
    if table and table.get("layout_version"):
        if __package__:
            from .native_data_model import workbook_engine
        else:
            from native_data_model import workbook_engine
        _, problems, dependencies = workbook_engine.recalculate(table)
        identifier = sheet["id"]
        local = {
            key[1:]: {dep[1:] for dep in deps if dep[0] == identifier}
            for key, deps in dependencies.items()
            if key[0] == identifier
        }
        return problems.get(identifier, {}), local
    _, problems, dependencies = engine.recalculate(sheet)
    return problems, dependencies


def arithmetic_context():
    context = getcontext()
    return (
        engine.MAX_FORMULA,
        engine.MAX_TOKENS,
        engine.MAX_DEPTH,
        engine.MAX_FORMULAS,
        engine.MAX_ABS,
        context.prec,
        context.rounding,
        context.Emin,
        context.Emax,
        context.clamp,
        tuple(context.traps.items()),
    )


class NumericDependencies:
    """完全再計算済みの単一シートで、生の数値だけに依存する四則式を追跡する。"""

    @classmethod
    def prepare(cls, table, syntax, values):
        if table.get("layout_version") or len(table["sheets"]) != 1:
            return None
        sheet = table["sheets"][0]
        if (
            len(sheet["cells"]) < 200
            or not engine.managed(sheet)
            or any(sheet.get(k) for k in ("merges", "data_tables", "table_formula", "calculation_at"))
        ):
            return None
        calc = engine.Calculator(sheet, syntax, values)
        state = cls()
        state.calc = calc
        state.context = arithmetic_context()
        state.readers = {}
        state.costs = {}
        state.indices = {p: i for i, p in enumerate(calc.cells)}
        for pos, expression in calc.formulas.items():
            entry = calc.simple_inputs(pos, calc.parse_formula(expression), getcontext())
            if entry is None:
                return None
            for ref in entry[2]:
                state.readers.setdefault(ref, []).append(pos)
            state.costs[pos] = entry[3]
        state.cost = sum(state.costs.values())
        return state

    def edit(self, pos, value):
        before = self.calc.cells.get(pos, {})
        if (
            pos in self.calc.formulas
            or before.get("input", {}).get("kind") != "number"
            or self.context != arithmetic_context()
        ):
            return None
        affected = self.readers.get(pos, ())
        calc = copy.copy(self.calc)
        calc.deadline = engine.calculation_deadline()
        calc.value_cache = self.calc.value_cache.copy()
        calc.operations = 0
        calc.spend(self.cost - sum(self.costs[p] for p in affected))
        calc.memo, calc.dependencies, calc.diagnostics, calc.depths, calc.stack = {}, {}, {}, {}, []
        calc.cells = self.calc.cells.copy()
        calc.sheet = {**self.calc.sheet, "cells": self.calc.sheet["cells"].copy()}
        item = {**before, "input": value}
        item.pop("formula", None)
        item.pop("result", None)
        calc.cells[pos] = item
        for target in affected:
            try:
                result = calc.lookup(target)
            except engine.FormulaProblem:
                return None
            calc.cells[target] = {**calc.cells[target], "result": result}
        replaced = {}
        for key in (pos, *affected):
            i = self.indices[key]
            replaced[i] = calc.sheet["cells"][i]
            calc.sheet["cells"][i] = calc.cells[key]
        calc.check_time()
        return calc, replaced
