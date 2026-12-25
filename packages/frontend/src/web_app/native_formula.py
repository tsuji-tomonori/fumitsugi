"""ブラウザーとAPIで同じ数式正本を使う。旧未検証式を暗黙に再計算しない。"""

from datetime import datetime, timezone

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
