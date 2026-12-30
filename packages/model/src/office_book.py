"""ブックのセル、名前、参照、表示状態を版内の実部品と結ぶ。"""

import re
from decimal import Decimal, DecimalException

from lxml import etree as xml

from packages.model.src import office_sensitivity
from packages.model.src.office_arrays import enclosing_table, metadata, native_formula, unavailable
from packages.model.src.office_create import address, bounds, child, coords, inline, sheet_title
from packages.model.src.office_filter import load_filters
from packages.model.src.office_formula import BLANK, Calculator, number, rewrite, string
from packages.model.src.office_functions import VERSION_NOTICE, from_serial
from packages.model.src.office_package import LIMITS, guard, local, q
from packages.model.src.office_rules import Rules, contains
from packages.model.src.office_styles import appearance, protection
from packages.model.src.spreadsheet_formula import FormulaLimit, FormulaProblem


def flag(node, attribute, default="0"):
    return node is not None and node.get(attribute, default) in {"true", "1", "on"}


def rich(item):
    return "".join(node.text or "" for node in item.iter("{*}t") if local(node.getparent()) != "rPh")


def typed(cell, strings):
    kind = cell.get("t", "n")
    v = cell.findtext("{*}v")
    if kind == "inlineStr":
        return string(rich(cell))
    if v is None or v == "" and kind != "str":
        return BLANK
    if kind == "s" and v.isdigit() and int(v) < len(strings):
        return string(strings[int(v)])
    if kind == "b" and v in {"0", "1", "true", "false"}:
        return "boolean", v in {"1", "true"}
    if kind == "n":
        try:
            return number(v)
        except (DecimalException, FormulaProblem) as exc:
            raise ValueError("セル数値の範囲または型が不正です。") from exc
    if kind in {"d", "str", "e"}:
        return {"d": "date", "str": "text", "e": "error"}[kind], v
    raise ValueError("セル型または共有文字列の参照を確認してください。")


def as_value(item):
    kind, value = item
    if kind == "number":
        value = Decimal(value)
        return (
            str(value.normalize())
            if value.adjusted() < -15 or value.adjusted() > 20
            else format(value.normalize(), "f")
        )
    if kind == "blank":
        return ""
    if kind == "boolean":
        return "TRUE" if value else "FALSE"
    return value


def input_value(text, kind):
    if kind == "number":
        if not re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[Ee][+-]?[0-9]{1,3})?", text):
            raise ValueError("数値を確認してください。")
        if len(Decimal(text).normalize().as_tuple().digits) > 15:
            raise ValueError("16桁以上の識別子は文字列を選んでください。")
        return number(text)
    if kind == "boolean":
        if text.upper() not in {"TRUE", "FALSE", "1", "0"}:
            raise ValueError("TRUE または FALSE を指定してください。")
        return "boolean", text.upper() in {"1", "TRUE"}
    if kind == "text":
        return string(text)
    if kind == "blank":
        return BLANK
    raise ValueError("セルの型を確認してください。")


def cache(cell, item):
    kind, value = item
    cell.set("t", {"number": "n", "blank": "n", "boolean": "b", "text": "str", "error": "e", "date": "d"}[kind])
    node = cell.find("{*}v")
    if node is None:
        node = child(cell, "v")
    node.text = as_value(item) if kind != "boolean" else str(int(value))


def positions(area, maximum=5000):
    r1, c1, r2, c2 = bounds(area, maximum)
    return [[address(r, c) for c in range(c1, c2 + 1)] for r in range(r1, r2 + 1)]


def date_display(value, fmt, since1904):
    elapsed = Decimal(value) * 86400
    seconds = round(elapsed) % 86400
    clock = f"{seconds // 3600:02}:{seconds // 60 % 60:02}:{seconds % 60:02}"
    if "[h]" in fmt.lower():
        return f"{int(elapsed // 3600)}:{seconds // 60 % 60:02}:{seconds % 60:02}"
    if not re.search("(?i)[dyge]", fmt):
        return clock
    iso = from_serial(value, since1904)
    if "ggg" in fmt.lower():
        for first, era in (
            ("2019-05-01", "令和"),
            ("1989-01-08", "平成"),
            ("1926-12-25", "昭和"),
            ("1912-07-30", "大正"),
            ("1868-01-25", "明治"),
        ):
            if iso >= first:
                y, m, d = map(int, iso.split("-"))
                iso = f"{era}{y - int(first[:4]) + 1}年{m}月{d}日"
                break
    return iso + " " + clock if "h" in fmt.lower() else iso


def display(item, fmt, since1904):
    if not fmt or fmt == "General":
        return as_value(item)
    parts = fmt.split(";")
    kind, value = item
    if kind != "number":
        return (
            parts[3].replace("@", as_value(item)).replace('"', "")
            if len(parts) > 3 and kind == "text"
            else as_value(item)
        )
    index = 2 if value == 0 and len(parts) > 2 else 1 if value < 0 and len(parts) > 1 else 0
    section = parts[index]
    if not section:
        return ""
    if section == "General":
        return as_value(item)
    literal = re.sub(r'\[[^\]]+\]|"[^"]*"|\\.', "", section)
    if not re.search(r"[0#?]|[ymdhsg]|\[h\]", literal, re.IGNORECASE) and "[h]" not in section.casefold():
        return re.sub(r'\[[^\]]+\]|["\\]', "", section)
    if (
        re.search(r"(?i)(?:[ymdhsg]{1,4}|ggge)", re.sub(r'\[[^\]]+\]|"[^"]+"', "", section))
        or "[h]" in section.lower()
    ):
        try:
            return date_display(value, section, since1904)
        except ValueError, OverflowError:
            return "####"
    if "?" in section and "/" in section:
        from fractions import Fraction

        f = Fraction(abs(value) % 1).limit_denominator(max(1, 10 ** min(5, section.split("/")[-1].count("?")) - 1))
        return f"{int(value)} {f}" if f else str(int(value))
    digits = len(re.findall(r"^[0#]*", section.partition(".")[2])[0])
    if digits > 30:
        return as_value(item)
    factor = 100 if "%" in section else 1
    n = abs(value) if index == 1 else value
    result = format(
        n * factor,
        ("," if "#," in section else "") + "." + str(digits) + ("E" if "E+" in section.upper() else "f"),
    )
    if "E+" in section.upper():
        whole, exp = result.split("E")
        result = whole + "E" + f"{int(exp):+03d}"
    currency = next((mark for mark in ("¥", "￥", "$", "€", "£") if mark in section), "")
    result = currency + result + ("%" if factor == 100 else "")
    if index == 1 and "(" in section:
        result = "(" + result + ")"
    return result


def ensure(sheet, tag, order):
    current = sheet.find("{*}" + tag)
    if current is not None:
        return current
    current = child(sheet, tag)
    for index, node in enumerate(sheet.iterchildren("*")):
        if local(node) in order:
            sheet.insert(index, current)
            break
    return current


class Book:
    def __init__(self, pkg):
        self.pkg = pkg
        self.root = pkg.trees[pkg.main]
        self.x = pkg.namespaces["x"]
        self.rid = q(pkg.namespaces["r"], "id")
        self.since1904 = flag(self.root.find("{*}workbookPr"), "date1904")
        mode = self.root.find("{*}calcPr")
        self.manual = mode is not None and mode.get("calcMode") == "manual"
        self.iterative = flag(mode, "iterate")
        if self.manual or self.iterative:
            pkg.warn(
                pkg.main,
                "手動計算" if self.manual else "反復計算",
                "変更せず保持",
                "再計算条件を確認してください。",
            )
        self.sheets: dict[str, str] = {}
        self.hidden: set[tuple[str, int]] = set()
        self.hidden_cols = {}
        self.filtered: set[tuple[str, int]] = set()
        self.cells = {}
        self.rows = {}
        self.values: dict[tuple[str, str], tuple] = {}
        self.formulas: dict[tuple[str, str], str] = {}
        self.formula_types = {}
        self.data_cells = {}
        self.spill_cells: dict[tuple[str, str], tuple[str, str]] = {}
        self.tables: dict[str, tuple] = {}
        self.names: dict[tuple[str | None, str], str] = {}
        self.hidden_sheets = set()
        self.problems = {}
        self.styles = []
        self.formats = {
            14: "yyyy-mm-dd",
            15: "d-mmm-yy",
            16: "d-mmm",
            17: "mmm-yy",
            18: "h:mm",
            19: "h:mm:ss",
            20: "h:mm",
            21: "h:mm:ss",
            22: "yyyy-mm-dd h:mm",
            46: "[h]:mm:ss",
            3: "#,##0",
            4: "#,##0.00",
            9: "0%",
            10: "0.00%",
            11: "0.00E+00",
            12: "# ?/?",
        }
        for path in pkg.targets(pkg.main, "styles"):
            styles = pkg.trees[path]
            self.formats.update(
                {int(n.attrib["numFmtId"]): n.attrib["formatCode"] for n in styles.findall("{*}numFmts/{*}numFmt")}
            )
            self.styles = [int(x.get("numFmtId", "0")) for x in styles.findall("{*}cellXfs/{*}xf")]
        strings = [
            rich(s)
            for name in pkg.targets(pkg.main, "sharedStrings")
            for s in pkg.trees[name].iterchildren("{*}si")
        ]
        sheets = self.root.findall(q(self.x, "sheets") + "/" + q(self.x, "sheet"))
        if not 1 <= len(sheets) <= LIMITS["sheets"]:
            raise ValueError("シート数を確認してください。")
        for sheet in sheets:
            name = sheet_title(sheet.get("name", ""))
            kind, path = pkg.links.get(pkg.main, {}).get(sheet.get(self.rid), ("", ""))
            if (
                kind != "worksheet"
                or path in self.sheets.values()
                or name.casefold() in {s.casefold() for s in self.sheets}
            ):
                raise ValueError("シート名または関連先が不正です。")
            self.sheets[name] = path
            if sheet.get("state", "visible") != "visible":
                self.hidden_sheets.add(name)
                pkg.warn(name, "非表示シート", "変更せず保持", "配布には選択できません。")
            self.read_sheet(name, path, strings)
        if self.hidden_sheets == self.sheets.keys():
            raise ValueError("表示できるシートがありません。")
        for entry in self.root.findall("{*}definedNames/{*}definedName"):
            scope = (
                list(self.sheets)[int(entry.attrib["localSheetId"])] if "localSheetId" in entry.attrib else None
            )
            key = (scope, entry.attrib["name"].upper())
            if key in self.names:
                raise ValueError("同じ範囲に重複する名前があります。")
            self.names[key] = entry.text or ""
        if len(self.formulas) > LIMITS["formulas"]:
            raise ValueError("数式数が上限を超えました。")
        self.calc = Calculator(
            list(self.sheets),
            self.values.copy(),
            self.formulas,
            pkg.start,
            definitions=self.names,
            tables=self.tables,
            since1904=self.since1904,
            hidden=self.hidden,
            filtered=self.filtered,
        )
        self.calc.expected = self.spill_cells
        load_filters(self)
        self.calculated = False
        self.written = False
        self.invalidated = None

    def read_sheet(self, name, path, strings):
        root = self.pkg.trees[path]
        if root.tag != q(self.x, "worksheet") or len(root.findall(q(self.x, "sheetData"))) != 1:
            raise ValueError("シート本体の構成が不正です。")
        self.hidden_cols[name] = [
            (int(c.get("min")), int(c.get("max")))
            for c in root.findall("{*}cols/{*}col")
            if flag(c, "hidden") or c.get("width") == "0"
        ]
        for part in self.pkg.targets(path, "table"):
            table = self.pkg.trees[part]
            headers = [c.attrib["name"] for c in table.findall("{*}tableColumns/{*}tableColumn")]
            table_name = table.attrib["displayName"]
            if (
                table_name in self.tables
                or len(headers) != bounds(table.attrib["ref"])[3] - bounds(table.attrib["ref"])[1] + 1
            ):
                raise ValueError("テーブル名と列定義を確認してください。")
            self.tables[table_name] = (name, table.attrib["ref"], headers, int(table.get("totalsRowCount", "0")))
        shared: dict[str, tuple[str, int, int]] = {}
        previous_row = 0
        row_tag, cell_tag, value_tag, formula_tag = (q(self.x, t) for t in ("row", "c", "v", "f"))
        labels = [address(1, c)[:-1] for c in range(1, 101)]
        numbers: dict[str, tuple[str, Decimal]] = {}
        for row in root.find(q(self.x, "sheetData")).iterchildren(row_tag):
            r = int(row.get("r", str(previous_row + 1)))
            if not previous_row < r <= 1048576:
                raise ValueError("行位置が不正または重複しています。")
            self.rows[name, r] = row
            previous_row = r
            if flag(row, "hidden") or row.get("ht") == "0":
                self.hidden.add((name, r))
            column = 0
            suffix = str(r)
            for cell in row.iterchildren(cell_tag):
                guess = labels[column] + suffix if column < len(labels) else address(r, column + 1)
                ref = cell.get("r", guess)
                if ref == guess:
                    column += 1
                else:
                    row_number, col = coords(ref)
                    if row_number != r or col <= column or ref != address(r, col):
                        raise ValueError("行とセルの位置が不正または重複しています。")
                    column = col
                key = (name, ref)
                self.cells[key] = cell
                first = cell[0] if len(cell) else None
                if (
                    first is not None
                    and first.tag == value_tag
                    and first.getnext() is None
                    and cell.get("t", "n") == "n"
                    and (v := first.text)
                    and v.isascii()
                    and v.isdecimal()
                    and len(v) <= 15
                ):
                    if v not in numbers:
                        if len(numbers) > 32768:
                            numbers.clear()
                        numbers[v] = ("number", Decimal(v))
                    self.values[key] = numbers[v]
                    continue
                f = first if first is not None and first.tag == formula_tag else cell.find(formula_tag)
                value = BLANK if f is not None and len(cell) == 1 else typed(cell, strings)
                if value != BLANK:
                    self.values[key] = value
                if f is not None:
                    self.read_formula(key, f, r, column, shared)
            if len(self.cells) > LIMITS["cells"]:
                raise ValueError("ブックのセル数が上限を超えました。")
            if r % 128 == 0:
                guard(self.pkg.start)
        if self.hidden_cols[name] or any(s == name for s, _ in self.hidden):
            self.pkg.warn(name, "非表示の行・列", "変更せず保持", "配布時は除外します。")

    def read_formula(self, key, f, r, c, shared):
        kind = f.get("t", "normal")
        text = f.text or ""
        if kind == "dataTable":
            try:
                office_sensitivity.register(self, key[0], key[1], f)
            except ValueError:
                self.pkg.warn("!".join(key), "未検証のデータテーブル")
            return
        if kind == "shared":
            index = f.attrib["si"]
            if text:
                shared[index] = (text, r, c)
            elif index in shared:
                original, x, y = shared[index]
                text = rewrite(original, shift=(r - x, c - y))
        if kind == "array" and f.get("ref"):
            for row in positions(f.attrib["ref"], 20000):
                for ref in row:
                    target = (key[0], ref)
                    if target != key:
                        if target in self.spill_cells or len(self.spill_cells) >= LIMITS["cells"]:
                            raise ValueError("重複した配列または展開先の上限を確認してください。")
                        self.spill_cells[target] = key
        if not text or len(text) > 8192 or kind not in {"normal", "array", "shared"}:
            self.pkg.warn("!".join(key), "未検証の数式構造")
        self.formulas[key] = text
        self.formula_types[key] = kind

    def hidden_position(self, key):
        name, ref = key
        r, c = coords(ref)
        return (
            name in self.hidden_sheets
            or (name, r) in self.hidden
            or any(a <= c <= b for a, b in self.hidden_cols[name])
        )

    def format_code(self, key):
        cell = self.cells.get(key)
        index = int(cell.get("s", "0")) if cell is not None else 0
        return self.formats.get(self.styles[index], "General") if 0 <= index < len(self.styles) else "General"

    def evaluate(self, *, explicit=False):
        if self.calculated:
            return
        if self.iterative or (self.manual and not explicit):
            self.problems = dict.fromkeys(self.formulas, "反復または手動計算待ち")
            return
        self.problems = {}
        try:
            office_sensitivity.refresh(self)
        except ValueError, ArithmeticError, RecursionError:
            message = "データテーブルを再計算できません。元の値を保持しました。"
            self.problems = dict.fromkeys(self.data_cells, message)
            self.pkg.warn(self.pkg.main, message, "変更せず保持")
            return
        for key in self.spill_cells:
            self.calc.values.pop(key, None)
        pending = self.formulas if self.invalidated is None else self.invalidated
        arrays = [
            key
            for key in pending
            if self.formula_types[key] == "array"
            or re.search(
                r"(?i)\b(?:SEQUENCE|FILTER|SORTBY|UNIQUE|SORT|TRANSPOSE|TEXTSPLIT)\(|\{", self.formulas[key]
            )
        ]
        for key in dict.fromkeys([*arrays, *pending]):
            try:
                self.calc.cell(key)
            except FormulaProblem as exc:
                self.problems[key] = exc.code
            except (FormulaLimit, ValueError, OverflowError, RecursionError) as exc:
                self.problems[key] = str(exc)
            if key in self.problems:
                self.pkg.warn(
                    "!".join(key),
                    self.problems[key],
                    "変更せず保持",
                    "Excelで再計算し、式と参照先を確認してください。",
                )
        guard(self.pkg.start)
        self.calculated = True

    def ensure_cell(self, key, *, cell_value=False):
        sheet, ref = key
        root = self.pkg.edit(self.sheets[sheet], cell_value=cell_value)
        if key in self.cells:
            return self.cells[key]
        row, column = coords(ref)
        if (sheet, row) not in self.rows:
            data = root.find(q(self.x, "sheetData"))
            line = xml.Element(q(self.x, "row"), r=str(row))
            if len(data) and int(data[-1].get("r", "0")) >= row:
                data.insert(next(i for i, e in enumerate(data) if int(e.get("r", "0")) >= row), line)
            else:
                data.append(line)
            self.rows[sheet, row] = line
        line = self.rows[sheet, row]
        cell = xml.Element(q(self.x, "c"), r=ref)
        idx = next((i for i, e in enumerate(line) if local(e) != "c" or coords(e.get("r"))[1] > column), len(line))
        line.insert(idx, cell)
        line.attrib.pop("spans", None)
        self.cells[key] = cell
        dimension = root.find("{*}dimension")
        if dimension is not None:
            a, b, c, d = bounds(dimension.get("ref"), 1048576 * 16384)
            dimension.set("ref", address(min(row, a), min(column, b)) + ":" + address(max(row, c), max(column, d)))
        return cell

    def put(self, key, text, kind):
        if key in self.data_cells:
            raise ValueError("データテーブルの結果を直接変更できません。")
        if key in self.spill_cells or self.formula_types.get(key) == "shared":
            raise ValueError("配列の展開先や共有数式の一部は変更できません。")
        if protection(self, key)[0]:
            raise ValueError("保護されたセルは変更できません。文継の編集権限とは別の制限です。")
        sheet, ref = key
        root = self.pkg.trees[self.sheets[sheet]]
        if any(
            contains(n.attrib["ref"], ref) and n.attrib["ref"].split(":")[0] != ref
            for n in root.findall("{*}mergeCells/{*}mergeCell")
        ):
            raise ValueError("結合セルの左上を選択してください。")
        self.pkg.inputs.add(key)
        cell = self.ensure_cell(key, cell_value=True)
        if cell.find("{*}extLst") is not None:
            raise ValueError("拡張付きセルの変更は未検証です。")
        for node in list(cell):
            if local(node) in {"v", "is", "f"}:
                cell.remove(node)
        if "t" in cell.attrib:
            del cell.attrib["t"]
        if "cm" in cell.attrib:
            if self.formula_types.get(key) != "array":
                raise ValueError("メタデータ付きのセルは変更できません。")
            del cell.attrib["cm"]
        if kind == "formula":
            if not text.startswith("=") or len(text) < 2:
                raise ValueError("数式は = から入力してください。")
            expression, dynamic = native_formula(text[1:], enclosing_table(self, key))
            formula = child(cell, "f")
            formula.text = expression
            if dynamic:
                cell.set("cm", metadata(self))
                formula.attrib.update({"t": "array", "ref": key[1]})
        else:
            inline(cell, input_value(text, kind)[1])
        if kind == "formula" or key in self.formulas:
            for chain in self.pkg.targets(self.pkg.main, "calcChain"):
                self.pkg.remove_part(self.pkg.main, chain)
        for target, owner in self.spill_cells.items():
            if owner == key:
                item = self.cells.get(target)
                if item is not None:
                    for v in list(item):
                        if local(v) in {"v", "is"}:
                            item.remove(v)
                    item.attrib.pop("t", None)

    def change_value(self, key, value, kind):
        self.put(key, value, kind)
        if kind == "formula" or key in self.formulas or self.calc.spills or self.spill_cells or self.data_cells:
            return Book(self.pkg)
        item = input_value(value, kind)
        invalidated = self.calc.invalidate(key)
        self.invalidated = invalidated if self.written and self.calculated else None
        self.values[key] = self.calc.values[key] = item
        self.calculated = False
        return self

    def update(self):
        self.evaluate(explicit=True)
        if self.problems:
            key = next(iter(self.problems))
            raise ValueError("!".join(key) + " の計算が完了しません。" + self.problems[key])
        updated = self.calc.cache if self.invalidated is None else self.invalidated
        for key in updated:
            value = self.calc.cache[key]
            if value[0] == "lambda":
                raise ValueError("LAMBDAに引数を指定してください。")
            if value != self.values.get(key, BLANK):
                cache(self.ensure_cell(key, cell_value=key in self.formulas), value)
            self.values[key] = value
            if key in self.calc.spills:
                area = self.calc.spills[key][1]["matrix"]
                r, c = coords(key[1])
                last = address(r + len(area) - 1, c + len(area[0]) - 1)
                formula = self.ensure_cell(key).find("{*}f")
                if formula is None:
                    raise ValueError("配列の起点に式がありません。")
                formula.attrib.update({"ref": key[1] + ":" + last, "t": "array"})
        for key in self.calc.origins:
            self.values[key] = self.calc.values[key]
            cache(self.ensure_cell(key), self.values[key])
        for key in self.spill_cells.keys() - self.calc.origins.keys():
            self.values.pop(key, None)
            if key in self.cells:
                cell = self.ensure_cell(key)
                for node in list(cell):
                    if local(node) in {"v", "is"}:
                        cell.remove(node)
                cell.attrib.pop("t", None)
        if self.formulas and self.pkg.main not in self.pkg.protected:
            mode = ensure(self.pkg.edit(self.pkg.main), "calcPr", ("pivotCaches", "extLst"))
            mode.set("fullCalcOnLoad", "1")
            if self.manual:
                mode.set("calcCompleted", "1")
        self.written = True

    def report(self):
        report = self.pkg.report()
        findings = list(report["findings"])
        counts = report["counts"].copy()
        for key, formula in self.formulas.items():
            if "(" not in formula or self.hidden_position(key) or protection(self, key)[1]:
                continue
            try:
                names = unavailable(formula)
            except FormulaLimit:
                continue
            for name in names:
                reason = f"{name} の旧版での再計算"
                label = "変更せず保持・" + reason
                counts[label] = counts.get(label, 0) + 1
                if len(findings) < 150:
                    findings.append(
                        dict(position="!".join(key), reason=reason, mode="変更せず保持", remedy=VERSION_NOTICE)
                    )
        return report | {"counts": counts, "findings": findings}

    def view(self, sheet, region):
        if sheet not in self.sheets:
            raise ValueError("シートを選択してください。")
        self.evaluate()
        rules = Rules(self, sheet)
        rows = []
        length = 0
        for line in positions(region, 1000):
            row = []
            for ref in line:
                key = (sheet, ref)
                item = self.values.get(key, BLANK)
                result = self.calc.cache.get(key, self.calc.values.get(key, BLANK))
                shown = display(result, self.format_code(key), self.since1904)
                locked, hidden_formula = protection(self, key)
                formula = "=" + self.formulas[key] if key in self.formulas and not hidden_formula else ""
                style = appearance(self, key, self.format_code(key), result) | rules.view(ref)
                length += len(shown) + len(formula)
                if length > 180000:
                    raise ValueError("表示するセル範囲を絞ってください。")
                row.append(
                    dict(
                        target=ref,
                        kind=item[0],
                        value=as_value(item),
                        text=shown,
                        formula=formula,
                        locked=locked,
                        style=style,
                        hidden=self.hidden_position(key),
                        problem=self.problems.get(key, ""),
                        format=self.format_code(key),
                    )
                )
            rows.append(row)
        return dict(
            sheets=list(self.sheets),
            hidden=sorted(self.hidden_sheets),
            sheet=sheet,
            rows=rows,
            area=region,
            cells=len(self.cells),
            formulas=len(self.formulas),
            since1904=self.since1904,
            manual=self.manual,
            names=[dict(sheet=s, name=n) for s, n in list(self.names)[:100]],
            tables=list(self.tables),
            charts=sum(local(t) == "chartSpace" for t in self.pkg.trees.values()),
            pivots=sum(local(t) == "pivotTableDefinition" for t in self.pkg.trees.values()),
        )

    def projection(self, sheet, region):
        if sheet not in self.sheets or sheet in self.hidden_sheets:
            raise ValueError("公開できるシートを選択してください。")
        self.evaluate(explicit=self.manual and flag(self.root.find("{*}calcPr"), "calcCompleted"))
        if self.problems:
            raise ValueError("未計算の式を含むブックは申請できません。")
        rows = []
        for line in positions(region):
            row = []
            for ref in line:
                key = (sheet, ref)
                if self.hidden_position(key):
                    continue
                item = self.calc.cache.get(key, self.calc.values.get(key, BLANK))
                if (key in self.formulas or key in self.data_cells) and item != self.values.get(key, BLANK):
                    raise ValueError("保存値と再計算結果が違います。再計算を確定してください。")
                if not display(item, self.format_code(key), self.since1904):
                    item = BLANK
                row.append(item[1])
            if row:
                rows.append(row)
        if not rows or not any(x is not None for row in rows for x in row):
            raise ValueError("公開できる値がありません。")
        return rows
