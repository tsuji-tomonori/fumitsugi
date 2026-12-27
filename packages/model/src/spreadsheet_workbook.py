"""同じ表のシート間だけで式を解決し、依存グラフ・計算量を表全体で制限する。"""

import copy

if __package__:
    from packages.model.src import spreadsheet_data_table as data
    from packages.model.src import spreadsheet_formula as formula
    from packages.model.src import spreadsheet_layout as layout
else:
    import spreadsheet_data_table as data
    import spreadsheet_formula as formula
    import spreadsheet_layout as layout


class Context:
    def __init__(self, table, *, deadline=None):
        self.deadline = formula.calculation_deadline() if deadline is None else deadline
        self.stack = []
        self.links = {}
        self.depths = {}
        self.operations = 0
        self.sheets = {layout.name_key(s["name"]): SheetCalculator(s, self) for s in table["sheets"]}
        if sum(len(calc.formulas) for calc in self.sheets.values()) > formula.MAX_FORMULAS:
            raise formula.FormulaLimit("表全体の式のセル数が上限を超えました。")

    def find(self, name):
        calc = self.sheets.get(layout.name_key(name))
        if not calc:
            formula.fault("#REF!", "同じ表にあるシート名を指定してください。")
        return calc


class SheetCalculator(formula.Calculator):
    def __init__(self, sheet, context):
        self.context = context
        self.identifier = sheet["id"]
        self.name = sheet["name"]
        super().__init__(sheet, deadline=context.deadline)

    def spend(self, count=1):
        self.check_time()
        self.context.operations += count
        if self.context.operations > formula.MAX_OPERATIONS:
            raise formula.FormulaLimit("表全体の計算量が上限です。")

    def lookup(self, pos):
        self.check_time()
        pos = self.check(*pos)
        key = (self.identifier, *pos)
        ctx = self.context
        if ctx.stack:
            ctx.links.setdefault(ctx.stack[-1], set()).add(key)
        if key in ctx.stack:
            formula.fault(
                "#CYCLE!",
                "シート間の循環参照: "
                + " → ".join(k[0] + ":" + formula.address(*k[1:]) for k in ctx.stack + [key]),
            )
        if len(ctx.stack) + ctx.depths.get(key, 1) > formula.MAX_DEPTH:
            raise formula.FormulaLimit("シート間の依存関係の深さが上限です。")
        if pos not in self.formulas:
            return super().lookup(pos)
        if not formula.managed(self.sheet):
            formula.fault("#REF!", "旧検証前の数式を別シートから参照できません。")
        ctx.stack.append(key)
        try:
            return super().lookup(pos)
        finally:
            ctx.stack.pop()
            if pos in self.memo:
                result = self.memo[pos]
                ctx.depths[key] = (
                    1
                    if result == formula.result_value("error", "#CYCLE!")
                    else 1 + max((ctx.depths.get(d, 0) for d in ctx.links.get(key, set())), default=0)
                )
                if ctx.depths[key] + len(ctx.stack) > formula.MAX_DEPTH:
                    raise formula.FormulaLimit("シート間の依存関係の深さが上限です。")

    def external_reference(self, tree):
        kind, name, target, *other = tree
        calc = self.context.find(name)
        if kind == "sheet_ref":
            return calc.evaluate(("ref", target))
        if kind == "sheet_named":
            named = next(
                (
                    n
                    for n in calc.sheet.get("data_tables", [])
                    if layout.name_key(n["name"]) == layout.name_key(target)
                ),
                None,
            )
            if not named:
                formula.fault("#REF!", "同じシートにある明細範囲名を指定してください。")
            r1, r2, c1, c2 = data.bounds(calc.sheet, named)
            return calc.evaluate(("range", formula.address(r1, c1), formula.address(r2, c2)))
        return calc.evaluate(("range", target, other[0]))


def recalculate(table):
    deadline = formula.calculation_deadline()
    copied = copy.deepcopy(table)
    layout.validate(copied)
    if copied.get("layout_version") is None:
        raise ValueError("表の管理計算にはシート配置を設定してください。")
    ctx = Context(copied, deadline=deadline)
    problems = {}
    completed = []
    for calc in ctx.sheets.values():
        if formula.managed(calc.sheet):
            results, diagnostics, _ = calc.calculate()
            completed.append((calc, results))
            problems[calc.identifier] = diagnostics
    formula.check_deadline(deadline)
    for calc, results in completed:
        for pos in calc.formulas:
            calc.cells[pos]["result"] = results[pos]
    return copied, problems, ctx.links


def equivalent(table):
    calculated, _, _ = recalculate(table)
    return all(
        a.get("result") == b.get("result")
        for left, right in zip(table["sheets"], calculated["sheets"], strict=True)
        for a, b in zip(left["cells"], right["cells"], strict=True)
    )


def mark(table):
    for sheet in table["sheets"]:
        if formula.has_qualified_formula(sheet):
            if not formula.managed(sheet):
                raise ValueError("旧検証前の数式をシート間参照として扱えません。")
            sheet["table_formula"] = True
    return table


def rename_refs(table, before, after, *, only_sheet=None):
    for sheet in table["sheets"]:
        if only_sheet and sheet["id"] != only_sheet:
            continue
        for cell in sheet["cells"]:
            if cell.get("formula") and formula.has_qualified_text(cell["formula"]):
                cell["formula"] = formula.rewrite_qualified(
                    cell["formula"],
                    lambda name, target, named, last: (
                        formula.qualified_address(after, target, named, last)
                        if layout.name_key(name) == layout.name_key(before)
                        else None
                    ),
                )
    return table


def structure_refs(table, before, after):
    name = before["name"]
    for sheet in table["sheets"]:
        for cell in sheet["cells"]:
            if cell.get("formula") and formula.has_qualified_text(cell["formula"]):

                def update(ref, target, named, last):
                    if named or layout.name_key(ref) != layout.name_key(name):
                        return None
                    raw = "=" + target + (":" + last if last else "")
                    rewritten = formula.structural_formula(raw, before, after)[1:]
                    return rewritten if rewritten == "#REF!" else formula.quote_name(name) + "!" + rewritten

                cell["formula"] = formula.rewrite_qualified(cell["formula"], update)
    return table


def impacts(table, identifier):
    name = layout.require_sheet(table, identifier)["name"]
    result = []
    for sheet in table["sheets"]:
        if sheet["id"] == identifier:
            continue
        row, col = data.indices(sheet)
        for cell in sheet["cells"]:
            if not cell.get("formula") or not formula.has_qualified_text(cell["formula"]):
                continue
            references = []

            def inspect(ref, *_):
                if layout.name_key(ref) == layout.name_key(name):
                    references.append(ref)

            formula.rewrite_qualified(cell["formula"], inspect)
            if references:
                result.append(sheet["name"] + "!" + data.cell_address(row[cell["row"]], col[cell["column"]]))
    return result


def delete_refs(table, name):
    for sheet in table["sheets"]:
        for cell in sheet["cells"]:
            if cell.get("formula") and formula.has_qualified_text(cell["formula"]):
                cell["formula"] = formula.rewrite_qualified(
                    cell["formula"],
                    lambda ref, *_: "#REF!" if layout.name_key(ref) == layout.name_key(name) else None,
                )
    return table


def copy_refs(expression, table, source, destination):
    dr, dc = destination[0] - source[0], destination[1] - source[1]

    def update(name, target, named, last):
        if named:
            return None
        target_sheet = next(
            (s for s in table["sheets"] if layout.name_key(s["name"]) == layout.name_key(name)), None
        )
        if not target_sheet:
            return "#REF!"

        def offset(ref):
            r, c, fr, fc = formula.reference(ref)
            r, c = r + (0 if fr else dr), c + (0 if fc else dc)
            return (
                formula.address(r, c, fr, fc)
                if 0 <= r < len(target_sheet["rows"]) and 0 <= c < len(target_sheet["columns"])
                else "#REF!"
            )

        a, b = offset(target), offset(last) if last else None
        if a == "#REF!" or b == "#REF!":
            return "#REF!"
        return formula.qualified_address(name, a, False, b)

    return formula.rewrite_qualified(expression, update)


def move_refs(table, source_sheet, rectangle, destination):
    name = source_sheet["name"]
    for sheet in table["sheets"]:
        for cell in sheet["cells"]:
            if cell.get("formula") and formula.has_qualified_text(cell["formula"]):

                def update(ref, target, named, last):
                    if named or layout.name_key(ref) != layout.name_key(name):
                        return None
                    raw = "=" + target + (":" + last if last else "")
                    rewritten = formula.moved_formula(raw, rectangle, destination, source_sheet)[1:]
                    return rewritten if rewritten == "#REF!" else formula.quote_name(name) + "!" + rewritten

                cell["formula"] = formula.rewrite_qualified(cell["formula"], update)
    return table
