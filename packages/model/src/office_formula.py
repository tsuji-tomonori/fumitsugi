"""Excel用の限定式評価。式、計算済みの値、再計算不能を独立に持つ。"""

import re
from decimal import Decimal, DecimalException, localcontext
from itertools import pairwise

from packages.model.src import spreadsheet_functions as shared
from packages.model.src.office_create import address, bounds, coords, quoted
from packages.model.src.office_functions import (
    EXTRA,
    array,
    cartesian,
    extra,
    number,
    sort_key,
    specifications,
    string,
)
from packages.model.src.office_package import external_formula, guard
from packages.model.src.spreadsheet_formula import PRECEDENCE, FormulaLimit, FormulaProblem, fault

NAME = r"(?:[^\W\d]|\\)[\w.\\]*"
REF = r"\$?[A-Za-z]{1,3}\$?[1-9][0-9]{0,6}"
TOKEN = re.compile(
    r'(?P<space>\s+)|(?P<text>"(?:[^"]|"")*")|'
    r"(?P<error>#(?:REF!|DIV/0!|VALUE!|NAME\?|N/A|NUM!|NULL!|SPILL!|CALC!))|"
    rf"(?P<qualifier>'(?:[^']|'')+'!|{NAME}!)|"
    rf"(?P<cell>{REF})(?![\w.(\[])|"
    r"(?P<literal>(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]{1,3})?)|"
    r"(?P<table>(?:[^\W\d][\w.]*)?\[(?:[^\[\]]|\[[^\[\]]*\])*\])|"
    rf"(?P<name>{NAME})|(?P<op><=|>=|<>|[=<>+*/^%&():,;@#{{}}-])"
)
BLANK = ("blank", None)
VOLATILE = {"NOW", "TODAY", "RAND", "RANDARRAY", "RANDBETWEEN", "OFFSET", "INDIRECT", "CELL", "INFO"}
ARITY = specifications()


def tokens(formula):
    if len(formula) > 8192 or external_formula(formula):
        raise FormulaLimit("外部参照・実行式または長すぎる数式です。")
    index = 0
    result: list[tuple] = []
    while index < len(formula):
        match = TOKEN.match(formula, index)
        if not match or len(result) >= 1024:
            raise FormulaLimit("式の構文または長さを確認してください。")
        if match.lastgroup != "space":
            result.append((match.lastgroup, match[0], index, match.end()))
        index = match.end()
    return result


def qualifier(value):
    return value[1:-2].replace("''", "'") if value.startswith("'") else value[:-1]


def rewrite(formula, *, rename=None, shift=None, table=None):
    result = []
    last = 0
    for kind, text, a, b in tokens(formula):
        result.append(formula[last:a])
        if kind == "qualifier" and rename and qualifier(text).casefold() == rename[0].casefold():
            text = quoted(rename[1])
        elif kind == "cell" and shift:
            r, c = coords(text)
            fixed_col = text.startswith("$")
            fixed_row = "$" in text[1:]
            target = address(r if fixed_row else r + shift[0], c if fixed_col else c + shift[1])
            text = ("$" if fixed_col else "") + (re.sub(r"([0-9]+)$", r"$\1", target) if fixed_row else target)
        elif table and kind == "table":
            label, columns = text.split("[", 1)
            if label.casefold() == table[0].casefold():
                text = table[1] + "[" + columns
        result.append(text)
        last = b
    return "".join(result) + formula[last:]


class Expression:
    def __init__(self, formula):
        self.remaining = list(reversed(tokens(formula)))

    def take(self, expected=None):
        if not self.remaining or expected and self.remaining[-1][1] != expected:
            raise FormulaLimit("数式の構文が不正です。")
        return self.remaining.pop()[:2]

    def peek(self):
        return self.remaining[-1][1] if self.remaining else ""

    def args(self, depth):
        self.take("(")
        args = []
        if self.peek() != ")":
            while True:
                args.append(("value", BLANK) if self.peek() in {",", ")"} else self.expression(0, depth + 1))
                if self.peek() != ",":
                    break
                self.take(",")
        self.take(")")
        return args

    def atom(self, depth):
        kind, value = self.take()
        sheet = None
        if kind == "qualifier":
            sheet = qualifier(value)
            kind, value = self.take()
            if kind not in ("name", "cell"):
                raise FormulaLimit("参照名を確認してください。")
        if kind == "literal":
            return "value", number(value)
        if kind == "text":
            return "value", string(value[1:-1].replace('""', '"'))
        if kind == "error":
            return "error", value
        if kind == "table":
            return "table", value
        if kind == "cell":
            first = value.replace("$", "").upper()
            if self.peek() == ":":
                self.take()
                k, last = self.take()
                if k == "qualifier" and qualifier(last) == sheet:
                    k, last = self.take()
                if k != "cell":
                    raise FormulaLimit("範囲の終点が不正です。")
                return "range", sheet, first + ":" + last
            return "cell", sheet, first
        if kind == "name":
            name = value.upper().removeprefix("_XLFN.").removeprefix("_XLWS.").removeprefix("_XLPM.")
            if self.peek() == "(":
                return "call", name, self.args(depth)
            if name in ("TRUE", "FALSE"):
                return "value", ("boolean", name == "TRUE")
            return "name", sheet, name
        if value in ("+", "-", "@"):
            return "prefix", value, self.expression(70, depth + 1)
        if value == "(":
            result = self.expression(0, depth + 1)
            self.take(")")
            return result
        if value == "{":
            rows: list[list[tuple]] = [[]]
            while True:
                rows[-1].append(self.expression(0, depth + 1))
                separator = self.take()[1]
                if separator == "}":
                    return "array", rows
                if separator == ";":
                    rows.append([])
                elif separator != ",":
                    raise FormulaLimit("配列定数が不正です。")
        raise FormulaLimit("数式の先頭が不正です。")

    def expression(self, minimum=0, depth=0):
        if depth > 48:
            raise FormulaLimit("数式の深さを超えました。")
        left = self.atom(depth)
        while self.remaining:
            op = self.peek()
            if op == "(":
                left = ("invoke", left, self.args(depth))
            elif op in ("#", "%") and minimum <= 60:
                left = ("postfix", self.take()[1], left)
            elif PRECEDENCE.get(op, -1) >= minimum:
                self.take()
                left = ("binary", op, left, self.expression(PRECEDENCE[op] + 1, depth + 1))
            else:
                break
        return left

    def parse(self):
        result = self.expression()
        if self.remaining:
            raise FormulaLimit("未処理の数式があります。")
        return result


def scalar(value):
    return value[1]["matrix"][0][0] if value[0] == "range" else value


def comparison(left, right):
    if left[0] == "blank":
        left = {"text": ("text", ""), "boolean": ("boolean", False)}.get(right[0], number(0))
    if right[0] == "blank":
        right = {"text": ("text", ""), "boolean": ("boolean", False)}.get(left[0], number(0))
    a, b = sort_key(left), sort_key(right)
    return (a > b) - (a < b)


def checked(value):
    if value[0] == "error":
        fault(value[1], "入力値にエラーがあります。")
    return value


def matches(ctx, item, wanted):
    if item[0] == "error" and wanted[0] == "text":
        return shared.criterion(ctx, ("text", item[1]), wanted)
    return shared.criterion(ctx, item, wanted)


class Calculator:
    problem = staticmethod(fault)
    problem_type = FormulaProblem

    def __init__(
        self,
        sheets,
        values,
        formulas,
        start,
        *,
        definitions=None,
        tables=None,
        since1904=False,
        hidden=None,
        filtered=None,
    ):
        self.sheets = {name.casefold(): name for name in sheets}
        self.values = values
        self.formulas = formulas
        self.start = start
        self.definitions = definitions or {}
        self.tables = tables or {}
        self.since1904 = since1904
        self.hidden = hidden or set()
        self.filtered = filtered or set()
        self.position = (sheets[0], "A1")
        self.variables = {}
        self.cache = {}
        self.active = set()
        self.spills = {}
        self.origins = {}
        self.expected = {}
        self.dependencies = {}
        self.dependents = {}
        self.operations = 0

    @staticmethod
    def limit(detail):
        raise FormulaLimit(detail)

    def spend(self, n=1):
        self.operations += n
        if self.operations > 2_000_000:
            raise FormulaLimit("計算量の上限を超えました。")
        if self.operations % 512 < n:
            guard(self.start)

    @staticmethod
    def numeric(item):
        kind, value = checked(scalar(item))
        if kind == "blank":
            return Decimal(0)
        if kind == "boolean":
            return Decimal(int(value))
        if kind in ("number", "text"):
            try:
                return number(value.strip() if kind == "text" else value)[1]
            except DecimalException:
                fault("#VALUE!", "数値に変換できません。")
        raise FormulaProblem("#VALUE!", "数値に変換できない型です。")

    @staticmethod
    def string(item):
        kind, value = checked(scalar(item))
        if kind == "blank":
            return ""
        if kind == "boolean":
            return "TRUE" if value else "FALSE"
        if kind == "number":
            return format(value.normalize(), "f") if isinstance(value, Decimal) else str(value)
        return str(value)

    def resolve(self, name):
        if not name:
            return self.position[0]
        if name.casefold() not in self.sheets:
            fault("#REF!", "参照先シートがありません。")
        return self.sheets[name.casefold()]

    def cell(self, position):
        if self.active:
            self.dependencies.setdefault(self.position, set()).add(position)
            self.dependents.setdefault(position, set()).add(self.position)
        if position in self.expected and position not in self.origins:
            self.cell(self.expected[position])
        if position not in self.formulas:
            return checked(self.values.get(position, BLANK))
        if position in self.cache:
            return checked(self.cache[position])
        if position in self.active or len(self.active) > 48:
            raise FormulaLimit("循環・反復または依存の深さを解決できません。")
        old, self.position = self.position, position
        previous, self.variables = self.variables, {}
        self.active.add(position)
        try:
            value = self.compute(self.formulas[position])
            if value[0] == "range":
                self.expand(position, value)
                value = scalar(value)
            if value[0] == "blank":
                value = number(0)
            if value[0] == "number":
                value = number(value[1])
            self.cache[position] = value
        except FormulaProblem as exc:
            self.cache[position] = ("error", exc.code)
            raise
        finally:
            self.active.remove(position)
            self.position = old
            self.variables = previous
        return checked(value)

    def invalidate(self, position):
        changed = {position}
        queue = [position]
        while queue:
            target = queue.pop()
            for next_cell in self.dependents.get(target, ()):
                if next_cell not in changed:
                    changed.add(next_cell)
                    queue.append(next_cell)
            self.cache.pop(target, None)
            for source in self.dependencies.pop(target, ()):
                self.dependents[source].discard(target)
        self.operations = 0
        return changed & self.formulas.keys()

    def expand(self, pos, value):
        sheet, origin = pos
        row, col = coords(origin)
        rows = shared.matrix(value)
        cartesian(len(rows), len(rows[0]))
        self.spend(len(rows) * len(rows[0]))
        pending = {}
        for i, values in enumerate(rows):
            for j, item in enumerate(values):
                target = (sheet, address(row + i, col + j))
                if target == pos:
                    continue
                if target in self.formulas or self.values.get(target, BLANK) != BLANK or target in self.origins:
                    raise FormulaLimit("展開先が塞がれています。#SPILL! " + target[1])
                pending[target] = item
        self.spills[pos] = value
        self.origins.update(dict.fromkeys(pending, pos))
        self.values.update(pending)

    def range(self, sheet, ref, *, errors=False):
        r1, c1, r2, c2 = bounds(ref)
        self.spend((r2 - r1 + 1) * (c2 - c1 + 1))
        rows = []
        visible = []
        subtotal = []
        for r in range(r1, r2 + 1):
            row = []
            for c in range(c1, c2 + 1):
                pos = (sheet, address(r, c))
                try:
                    item = self.cell(pos)
                except FormulaProblem as exc:
                    if not errors:
                        raise
                    item = ("error", exc.code)
                row.append(item)
                if (sheet, r) not in self.filtered and not self.formulas.get(pos, "").upper().startswith(
                    "SUBTOTAL("
                ):
                    subtotal.append(item)
                    if (sheet, r) not in self.hidden:
                        visible.append(item)
            rows.append(row)
        return array(rows, visible=visible, subtotal=subtotal)

    def table(self, ref):
        name, parts = ref.split("[", 1)
        sheet, origin = self.position
        row, col = coords(origin)
        for key, (tab, region, headers, totals) in self.tables.items():
            top, left, bottom, right = bounds(region)
            if (
                key.casefold() == name.casefold()
                if name
                else sheet == tab and top <= row <= bottom and left <= col <= right
            ):
                flags = parts.replace("[", "").replace("]", "").split(",")
                wanted = flags[-1].removeprefix("@")
                if wanted and not wanted.startswith("#"):
                    if wanted not in headers:
                        fault("#REF!", "列名を確認してください。")
                    left = right = left + headers.index(wanted)
                if parts.startswith("@") or "#This Row" in flags:
                    if not top < row <= bottom - totals:
                        fault("#VALUE!", "表のデータ行ではありません。")
                    return self.cell((tab, address(row, left)))
                if "#Headers" in flags:
                    bottom = top
                elif "#Totals" in flags:
                    if not totals:
                        fault("#REF!", "集計行がありません。")
                    top = bottom
                elif "#All" not in flags:
                    top += 1
                    bottom -= totals
                return self.range(tab, address(top, left) + ":" + address(bottom, right))
        raise FormulaLimit("未定義のテーブル参照です。")

    def binary(self, op, left, right):
        if left[0] == "range" or right[0] == "range":
            a, b = shared.matrix(left), shared.matrix(right)
            height, width = max(len(a), len(b)), max(len(a[0]), len(b[0]))
            cartesian(height, width)
            self.spend(height * width)
            if any(len(v) not in (1, height) or len(v[0]) not in (1, width) for v in (a, b)):
                fault("#N/A", "配列の寸法が違います。")
            return array(
                [
                    [
                        self.binary(op, a[i % len(a)][j % len(a[0])], b[i % len(b)][j % len(b[0])])
                        for j in range(width)
                    ]
                    for i in range(height)
                ]
            )
        if op in ("=", "<>", "<", ">", "<=", ">="):
            cmp = comparison(left, right)
            return "boolean", {
                "=": cmp == 0,
                "<>": cmp != 0,
                "<": cmp < 0,
                ">": cmp > 0,
                "<=": cmp <= 0,
                ">=": cmp >= 0,
            }[op]
        if op == "&":
            return string(self.string(left) + self.string(right))
        x, y = self.numeric(left), self.numeric(right)
        if op == "/" and not y:
            fault("#DIV/0!", "ゼロ除算です。")
        if op == "^" and (abs(y) > 10000 or x == 0 and y == 0):
            fault("#NUM!", "指数を確認してください。")
        return number(
            {"+": lambda: x + y, "-": lambda: x - y, "*": lambda: x * y, "/": lambda: x / y, "^": lambda: x**y}[
                op
            ]()
        )

    def definition(self, tab, key, depth):
        if tab is None and key in self.variables:
            return self.variables[key]
        source = self.definitions.get((self.resolve(tab), key), self.definitions.get((None, key)))
        if source is None:
            raise FormulaLimit("未検証の名前または関数です。")
        return self.evaluate(Expression(source).parse(), depth + 1)

    def invoke(self, fn, args, depth):
        if fn[0] != "lambda" or len(fn[1]) != len(args):
            fault("#VALUE!", "引数と定義が一致しません。")
        values = [self.evaluate(arg, depth + 1) for arg in args]
        previous = self.variables
        self.variables = fn[3] | dict(zip(fn[1], values, strict=True))
        try:
            return self.evaluate(fn[2], depth + 1)
        finally:
            self.variables = previous

    def argument(self, node, depth):
        if node[0] == "range":
            return self.range(self.resolve(node[1]), node[2], errors=True)
        try:
            return self.evaluate(node, depth + 1)
        except FormulaProblem as exc:
            return ("error", exc.code)

    def aggregate(self, name, args, depth):
        values = []
        tally = name in {"COUNT", "COUNTA", "COUNTBLANK"}
        for node in args:
            item = self.argument(node, depth) if tally else self.evaluate(node, depth + 1)
            if item is None:
                raise FormulaLimit("集計に使う式の結果を確定できません。")
            if item[0] == "range":
                values.extend(shared.flatten([item]))
                continue
            if node == ("value", BLANK):
                item = number(0)
            if not tally or name == "COUNT":
                if node[0] not in {"cell", "name", "table"} and item[0] in {"boolean", "text"}:
                    try:
                        item = number(self.numeric(item))
                    except FormulaProblem:
                        if name != "COUNT":
                            raise
            values.append(item)
        if name in {"MIN", "MAX"} and all(item[0] != "number" for item in values):
            return number(0)
        if name in {"MEDIAN", "STDEV.S"}:
            return extra(self, name, values)
        return shared.aggregates(self, name, values)

    def conditional(self, name, nodes, depth):
        args = [self.argument(node, depth) for node in nodes]
        if name in {"SUMIF", "COUNTIF", "AVERAGEIF"}:
            target = args[-1] if len(args) == 3 else args[0]
            pairs = [(args[0], args[1])]
        else:
            target = args[0]
            tests = args if name == "COUNTIFS" else args[1:]
            if len(tests) % 2:
                fault("#VALUE!", "比較条件と範囲を対にしてください。")
            pairs = list(zip(tests[::2], tests[1::2], strict=True))
        shape = shared.matrix(target)
        checks = []
        for item, wanted in pairs:
            rows = shared.matrix(item)
            if len(rows) != len(shape) or len(rows[0]) != len(shape[0]) or wanted[0] == "range":
                fault("#VALUE!", "比較条件と範囲が不一致です。")
            checks.append((shared.flatten([item]), wanted))
        values = []
        for i, item in enumerate(shared.flatten([target])):
            self.spend(len(checks))
            if all(matches(self, series[i], wanted) for series, wanted in checks):
                values.append(item if name.startswith("COUNT") else checked(item))
        if name.startswith("COUNT"):
            return number(len(values))
        if name in {"MAXIFS", "MINIFS"}:
            fn = max if name == "MAXIFS" else min
            return number(fn((v for kind, v in values if kind == "number"), default=0))
        return shared.aggregates(self, "SUM" if name.startswith("SUM") else "AVERAGE", values)

    def indexed(self, name, nodes, depth):
        values = [self.argument(node, depth) for node in nodes]
        table = shared.matrix(values[0 if name == "INDEX" else 1])
        sizes = {1: len(table), 2: len(table[0])} if name == "INDEX" else {2: len(table[0])}
        for i, maximum in sizes.items():
            if i >= len(values):
                continue
            index = int(self.numeric(values[i]))
            if index > maximum:
                fault("#REF!", "指定した行または列が参照範囲を超えています。")
            values[i] = number(index)
        return checked(shared.lookup(self, name, values))

    def intersection(self, node, depth):
        if node[0] != "range":
            return scalar(self.evaluate(node, depth + 1))
        top, left, bottom, right = bounds(node[2])
        row, col = coords(self.position[1])
        r = top if top == bottom else row
        c = left if left == right else col
        if not (top <= r <= bottom and left <= c <= right) or (top != bottom and left != right):
            fault("#VALUE!", "同じ行か列に交差する値がありません。")
        return self.cell((self.resolve(node[1]), address(r, c)))

    def lookup(self, name, args, depth):
        def argument(index):
            return self.evaluate(args[index], depth + 1)

        def choice(index, minimum, default):
            if len(args) <= index or args[index] == ("value", BLANK):
                return default
            return shared.integer(self, argument(index), minimum, 2)

        needle = argument(0)
        values = shared.vector(self, argument(1)) or []
        xlookup = name == "XLOOKUP"
        mode = choice(4 if xlookup else 2, -1, 0)
        direction = choice(5 if xlookup else 3, -2, 1)
        if not direction:
            fault("#VALUE!", "検索方向が不正です。")
        if abs(direction) == 2:
            if mode == 2:
                fault("#VALUE!", "二分検索でワイルドカードは使用できません。")
            order = 1 if direction == 2 else -1
            if any(comparison(a, b) * order > 0 for a, b in pairwise(values)):
                raise FormulaLimit("二分検索の並び順を確認してください。")
        loc = shared.lookup_index(self, needle, values, mode, direction)
        if loc is None:
            if xlookup and len(args) > 3 and args[3] != ("value", BLANK):
                return argument(3)
            raise FormulaProblem("#N/A", "一致する項目がありません。")
        if not xlookup:
            return number(loc + 1)
        returns = shared.vector(self, argument(2)) or []
        if len(returns) != len(values):
            fault("#VALUE!", "検索範囲と戻り範囲の長さが一致しません。")
        return returns[loc]

    def call(self, name, args, depth):
        if name in VOLATILE:
            raise FormulaLimit("揮発性または間接参照のため、承認値を固定できません。")
        if name not in ARITY:
            return self.invoke(self.definition(None, name, depth), args, depth)
        low, high = ARITY[name]
        if not low <= len(args) <= high:
            fault("#VALUE!", "関数の引数数が不正です。")
        if name in {"INDEX", "VLOOKUP"}:
            return self.indexed(name, args, depth)
        if name in {"SUMIF", "COUNTIF", "AVERAGEIF", "SUMIFS", "COUNTIFS", "AVERAGEIFS", "MINIFS", "MAXIFS"}:
            return self.conditional(name, args, depth)
        if name in {"SUM", "AVERAGE", "MIN", "MAX", "COUNT", "COUNTA", "COUNTBLANK", "MEDIAN", "STDEV.S"}:
            return self.aggregate(name, args, depth)
        if name in {"XMATCH", "XLOOKUP"}:
            return self.lookup(name, args, depth)
        if name == "IFNA":
            try:
                return self.evaluate(args[0], depth + 1)
            except FormulaProblem as exc:
                if exc.code != "#N/A":
                    raise
                return self.evaluate(args[1], depth + 1)
        if name == "LET":
            if not len(args) % 2 or any(arg[0] != "name" for arg in args[:-1:2]):
                fault("#VALUE!", "名前と値を対にしてください。")
            previous = self.variables
            self.variables = previous.copy()
            try:
                for i in range(0, len(args) - 1, 2):
                    self.variables[args[i][2]] = self.evaluate(args[i + 1], depth + 1)
                return self.evaluate(args[-1], depth + 1)
            finally:
                self.variables = previous
        if name == "LAMBDA":
            if any(a[0] != "name" for a in args[:-1]):
                fault("#VALUE!", "変数名が不正です。")
            return "lambda", [a[2] for a in args[:-1]], args[-1], self.variables.copy()
        if name == "ANCHORARRAY":
            return self.evaluate(("postfix", "#", args[0]), depth + 1)
        if name == "SINGLE":
            return self.intersection(args[0], depth)
        if name in EXTRA or name in {"DATE", "YEAR", "MONTH", "DAY"}:
            return extra(self, name, [self.evaluate(arg, depth + 1) for arg in args])
        value = shared.evaluate_function(self, name, args, depth)
        return number(0) if name in {"IF", "IFS"} and value == BLANK else value

    def evaluate(self, node, depth=0):
        self.spend()
        if depth > 60:
            raise FormulaLimit("数式の再帰上限です。")
        op = node[0]
        if op == "value":
            return node[1]
        if op == "error":
            fault(node[1], "式内のエラーです。")
        if op == "cell":
            return self.cell((self.resolve(node[1]), node[2]))
        if op == "range":
            return self.range(self.resolve(node[1]), node[2])
        if op == "table":
            return self.table(node[1])
        if op == "name":
            return self.definition(node[1], node[2], depth)
        if op == "call":
            return self.call(node[1], node[2], depth + 1)
        if op == "invoke":
            return self.invoke(self.evaluate(node[1], depth + 1), node[2], depth)
        if op == "array":
            return array([[self.evaluate(arg, depth + 1) for arg in row] for row in node[1]])
        if op == "prefix" and node[1] == "@":
            return self.intersection(node[2], depth)
        left = self.evaluate(node[2], depth + 1)
        if op == "prefix":
            return self.binary(node[1], number(0), left)
        if op == "postfix":
            if node[1] == "%":
                return self.binary("/", left, number(100))
            source = node[2]
            if source[0] != "cell" or (key := (self.resolve(source[1]), source[2])) not in self.spills:
                fault("#REF!", "スピル先がありません。")
            return self.spills[key]
        return self.binary(node[1], left, self.evaluate(node[3], depth + 1))

    def compute(self, text) -> tuple:
        try:
            with localcontext() as context:
                context.prec = 15
                result = self.evaluate(Expression(text).parse())
                if result is None:
                    raise FormulaLimit("数式の結果を確定できません。")
                return result
        except (OverflowError, DecimalException, ZeroDivisionError) as exc:
            raise FormulaProblem("#NUM!", "数値の範囲を超えました。") from exc


FORMULAS = tuple(
    "{*}" + tag
    for tag in (
        "f",
        "formula",
        "formula1",
        "formula2",
        "definedName",
        "calculatedColumnFormula",
        "totalsRowFormula",
    )
)


def formula_parts(book):
    for path, root in book.pkg.trees.items():
        for node in root.iter(*FORMULAS):
            if node.text:
                yield path, node, node.text
        guard(book.pkg.start)
