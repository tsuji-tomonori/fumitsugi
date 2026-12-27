"""表計算の許可式言語。純粋な字句・構文解析、依存順評価、参照の移動だけを行う。

式をPythonとして実行しない。URL・シート外・任意関数・外部I/Oは言語に存在しない。
演算順: 括弧・参照 → 割合・単項符号 → 右結合のべき乗 → 乗除 → 加減 → 連結 → 比較。
数値と文字列・真偽値を暗黙変換しない。算術での空欄は0、比較の空欄は独立した型。
コピーは相対成分を移動、絶対成分を保持。切り取りは範囲内の参照先だけを移し、
一部が移動する範囲参照は拒否する。行列操作は参照先IDを新しい表示位置へ写し、
消えた端点・セルは#REF!とする。結合範囲は起点を一度だけ評価する。
端末間で同じ入力から同じ有限の結果を得る。資源上限到達は未完了であり保存しない。
"""

import copy
import re
from decimal import Decimal, DecimalException, localcontext
from time import monotonic

if __package__:
    from . import spreadsheet_limits as limits
    from .spreadsheet_data_table import filtered_rows
    from .spreadsheet_functions import FUNCTIONS, evaluate_function
else:
    import spreadsheet_limits as limits
    from spreadsheet_data_table import filtered_rows
    from spreadsheet_functions import FUNCTIONS, evaluate_function

MAX_FORMULA = limits.FORMULA_TEXT
MAX_TOKENS = limits.FORMULA_TOKENS
MAX_DEPTH = limits.FORMULA_DEPTH
MAX_OPERATIONS = limits.FORMULA_OPERATIONS
MAX_SECONDS = limits.FORMULA_SECONDS
MAX_REFERENCE = limits.FORMULA_REFERENCES
MAX_FORMULAS = limits.FORMULAS
MAX_ABS = 10**15
TOKEN = re.compile(
    r'(?P<space>\s+)|(?P<string>"(?:[^"]|"")*")|(?P<error>\#REF!)|'
    r"(?P<qualified>'(?:[^'\r\n]|'')+'!(?:\$?[A-Za-z]{1,3}\$?[1-9][0-9]{0,3}|'(?:[^'\r\n]|'')+'))|"
    r"(?P<ref>\$?[A-Za-z]{1,3}\$?[1-9][0-9]{0,3})(?![A-Za-z0-9_.])|"
    r"(?P<number>(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]{1,3})?)|"
    r"(?P<name>[A-Za-z_][A-Za-z0-9_.]*)|(?P<op><=|>=|<>|[=<>+*/^%&():,-])"
)
QUALIFIED = re.compile(r"'((?:[^'\r\n]|'')+)'!(\$?[A-Za-z]{1,3}\$?[1-9][0-9]{0,3}|'(?:[^'\r\n]|'')+')")
REF = re.compile(r"(\$?)([A-Za-z]{1,3})(\$?)([1-9][0-9]{0,3})")
PRECEDENCE = {
    "=": 10,
    "<>": 10,
    "<": 10,
    "<=": 10,
    ">": 10,
    ">=": 10,
    "&": 20,
    "+": 30,
    "-": 30,
    "*": 40,
    "/": 40,
    "^": 50,
}
BLANK = {"kind": "blank", "value": None}


class FormulaProblem(ValueError):
    def __init__(self, code, detail):
        super().__init__(detail)
        self.code, self.detail = code, detail


class FormulaLimit(ValueError):
    """計算が完了しなかったことを示す。保存を拒否し中間結果を確定させない。"""


def calculation_deadline():
    return monotonic() + MAX_SECONDS


def check_deadline(deadline):
    if monotonic() >= deadline:
        raise FormulaLimit("計算時間の上限です。変更を確定しません。")


def fault(code, detail):
    raise FormulaProblem(code, detail)


def tokens(formula):
    if not formula.startswith("="):
        fault("#PARSE!", "数式は=から始めてください。")
    if len(formula) > MAX_FORMULA:
        raise FormulaLimit("数式の長さは2,000文字以内です。")
    result = []
    position = 1
    while position < len(formula):
        match = TOKEN.match(formula, position)
        if not match:
            fault("#PARSE!", f"許可されていない文字（{position + 1}文字目）")
        if match.lastgroup != "space":
            result.append((match.lastgroup, match.group(), match.start(), match.end()))
            if len(result) > MAX_TOKENS:
                raise FormulaLimit("数式の構成要素が上限を超えました。")
        position = match.end()
    return result


class Parser:
    def __init__(self, formula):
        self.items = tokens(formula)
        self.position = 0

    def peek(self):
        return self.items[self.position][1] if self.position < len(self.items) else None

    def pop(self):
        if self.position >= len(self.items):
            fault("#PARSE!", "数式が途中で終わっています。")
        item = self.items[self.position]
        self.position += 1
        return item

    def expect(self, value):
        if self.pop()[1] != value:
            fault("#PARSE!", f"{value} が必要です。")

    def expression(self, minimum=0, depth=0):
        if depth > MAX_DEPTH:
            raise FormulaLimit("数式の入れ子が上限を超えました。")
        kind, text, _, _ = self.pop()
        if kind == "number":
            value = Decimal(text)
            if not value.is_finite() or abs(value) > MAX_ABS:
                fault("#NUM!", "数値が範囲外です。")
            left = ("value", "number", value)
        elif kind == "string":
            left = ("value", "text", text[1:-1].replace('""', '"'))
        elif kind == "error":
            left = ("error", "#REF!")
        elif kind == "qualified":
            name, target, named = qualified(text)
            if named:
                left = ("sheet_named", name, target)
            else:
                left = ("sheet_ref", name, target)
                if self.peek() == ":":
                    self.pop()
                    end = self.pop()
                    if end[0] == "qualified":
                        end_name, end_ref, end_named = qualified(end[1])
                        if end_name != name or end_named:
                            fault("#PARSE!", "範囲の両端は同じシートのセルにしてください。")
                    elif end[0] == "ref":
                        end_ref = end[1]
                    else:
                        fault("#PARSE!", "範囲の終点はセル参照にしてください。")
                    left = ("sheet_range", name, target, end_ref)
        elif kind == "ref":
            left = ("ref", text)
            if self.peek() == ":":
                self.pop()
                other = self.pop()
                if other[0] != "ref":
                    fault("#PARSE!", "範囲の終点はセル参照にしてください。")
                left = ("range", text, other[1])
        elif kind == "name":
            name = text.upper()
            if name in ("TRUE", "FALSE") and self.peek() != "(":
                left = ("value", "boolean", name == "TRUE")
            elif name not in FUNCTIONS:
                fault("#NAME?", f"許可されていない名前: {text}")
            else:
                self.expect("(")
                args = [] if self.peek() == ")" else [self.expression(0, depth + 1)]
                while self.peek() == ",":
                    self.pop()
                    args.append(self.expression(0, depth + 1))
                self.expect(")")
                left = ("call", name, args)
        elif text in ("+", "-"):
            left = ("unary", text, self.expression(60, depth + 1))
        elif text == "(":
            left = self.expression(0, depth + 1)
            self.expect(")")
        else:
            fault("#PARSE!", "数式の項を確認してください。")
        while (operator := self.peek()) is not None:
            if operator == "%" and minimum <= 70:
                self.pop()
                left = ("percent", left)
            elif operator in PRECEDENCE and PRECEDENCE[operator] >= minimum:
                self.pop()
                priority = PRECEDENCE[operator]
                right = self.expression(priority if operator == "^" else priority + 1, depth + 1)
                left = ("binary", operator, left, right)
            else:
                break
        return left

    def parse(self):
        tree = self.expression()
        if self.peek() is not None:
            fault("#PARSE!", "数式の終わりに不要な要素があります。")
        return tree


def qualified(text):
    match = QUALIFIED.fullmatch(text)
    if not match:
        fault("#PARSE!", "シートと参照名を確認してください。")
    name, target = match.groups()
    named = target.startswith("'")
    return name.replace("''", "'"), target[1:-1].replace("''", "'") if named else target, named


def quote_name(name):
    return "'" + name.replace("'", "''") + "'"


def has_qualified_text(text):
    if len(text) <= min(MAX_FORMULA, MAX_TOKENS) and "!" not in text:
        return False
    try:
        return any(kind == "qualified" for kind, *_ in tokens(text))
    except FormulaProblem:
        return False


def has_qualified_formula(sheet):
    return any(has_qualified_text(c["formula"]) for c in sheet["cells"] if c.get("formula"))


def reference(text):
    match = REF.fullmatch(text)
    if match is None:
        fault("#REF!", "セル参照が不正です。")
    fixed_col, name, fixed_row, row = match.groups()
    col = 0
    for char in name.upper():
        col = col * 26 + ord(char) - 64
    return int(row) - 1, col - 1, bool(fixed_row), bool(fixed_col)


def column_name(index):
    value = ""
    n = index + 1
    while n > 0:
        n, remain = divmod(n - 1, 26)
        value = chr(65 + remain) + value
    return value


def address(r, c, fix_r=False, fix_c=False):
    return ("$" if fix_c else "") + column_name(c) + ("$" if fix_r else "") + str(r + 1)


def canonical_number(value):
    if not value.is_finite() or abs(value) > MAX_ABS:
        fault("#NUM!", "計算結果が数値範囲を超えました。")
    # ブラウザーとバックエンドのJSONで同じ有限値を持つ。表示の丸めとは独立。
    result = int(value) if value == int(value) else float(value)
    if value != 0 and result == 0:
        fault("#NUM!", "計算結果が保存できる最小値より小さいです。")
    return result


def result_value(kind, value):
    if kind == "number":
        value = canonical_number(value if isinstance(value, Decimal) else Decimal(str(value)))
    if kind == "text" and len(value) > limits.CELL_TEXT:
        raise FormulaLimit("計算結果の文字数が上限を超えました。")
    return {"kind": kind, "value": value}


def managed(sheet):
    return sheet.get("calculation_version") == 1


class Calculator:
    problem = staticmethod(fault)
    problem_type = FormulaProblem

    @staticmethod
    def limit(message):
        raise FormulaLimit(message)

    def __init__(self, sheet, syntax_cache=None, value_cache=None, *, deadline=None):
        self.deadline = calculation_deadline() if deadline is None else deadline
        self.sheet = sheet
        self.syntax_cache = syntax_cache
        self.value_cache = value_cache
        self.filtered = filtered_rows(sheet)
        self.rows = {r["id"]: i for i, r in enumerate(sheet["rows"])}
        self.cols = {c["id"]: i for i, c in enumerate(sheet["columns"])}
        self.cells = {(self.rows[item["row"]], self.cols[item["column"]]): item for item in sheet["cells"]}
        self.formulas = {pos: item["formula"] for pos, item in self.cells.items() if item.get("formula")}
        if len(self.formulas) > MAX_FORMULAS:
            raise FormulaLimit("式のセル数が上限を超えました。")
        self.merges = [
            (
                self.rows[m["first_row"]],
                self.rows[m["last_row"]],
                self.cols[m["first_column"]],
                self.cols[m["last_column"]],
            )
            for m in sheet.get("merges", [])
        ]
        if any(self.check(*pos) != pos for pos in self.formulas):
            raise ValueError("結合の起点以外に数式を保存できません。")
        self.memo = {}
        self.diagnostics = {}
        self.dependencies = {}
        self.depths = {}
        self.stack = []
        self.operations = 0
        self.check_time()

    def check_time(self):
        check_deadline(self.deadline)

    def parse_formula(self, text):
        if self.syntax_cache is None:
            return Parser(text).parse()
        key = (MAX_FORMULA, MAX_TOKENS, MAX_DEPTH, MAX_ABS, text)
        if key not in self.syntax_cache:
            parsed = Parser(text).parse()
            # 編集中の一つの表だけに保持し、参照値・計算結果をキャッシュしない。
            if len(self.syntax_cache) >= MAX_FORMULAS:
                self.syntax_cache.clear()
            self.syntax_cache[key] = parsed
        return self.syntax_cache[key]

    def simple_inputs(self, pos, tree, context):
        """明示数値・生セルだけの二項四則式を識別する。呼出・範囲・式依存は通常計算。"""
        if (
            self.value_cache is None
            or self.merges
            or not self.sheet.get("id")
            or tree[0] != "binary"
            or tree[1] not in ("+", "-", "*", "/")
        ):
            return None
        refs = set()
        inputs = []
        cost = 1
        for leaf in tree[2:]:
            if leaf[0] == "value" and leaf[1] == "number":
                cost += 1
            elif leaf[0] == "ref":
                try:
                    ref = self.check(*reference(leaf[1])[:2])
                except FormulaProblem:
                    return None
                if ref in self.formulas:
                    return None
                data = self.cells.get(ref, {}).get("input", BLANK)
                if data["kind"] not in ("number", "blank"):
                    return None
                refs.add(ref)
                inputs.append((ref, data["kind"], type(data["value"]).__name__, repr(data["value"])))
                cost += 2
            else:
                return None
        if not refs:
            return None
        return (
            (self.sheet["id"], pos),
            (
                MAX_FORMULA,
                MAX_TOKENS,
                MAX_DEPTH,
                MAX_ABS,
                self.formulas[pos],
                tuple(inputs),
                context.rounding,
                context.Emin,
                context.Emax,
                context.clamp,
                tuple(context.traps.items()),
            ),
            refs,
            cost,
        )

    def simple_cached(self, entry):
        if entry is None:
            return None
        cache_id, signature, refs, cost = entry
        hit = self.value_cache.get(cache_id)
        if hit is None or hit[0] != signature:
            return None
        # Full evaluation would spend once for the binary operator, once for each literal,
        # twice for each raw reference. Charge exactly that amount even on a hit.
        self.spend(cost)
        self.dependencies[cache_id[1]] = refs
        return dict(hit[1])

    def remember_simple(self, entry, result):
        if entry is None:
            return
        cache_id, signature, _, _ = entry
        if cache_id not in self.value_cache and len(self.value_cache) >= MAX_FORMULAS:
            self.value_cache.clear()
        self.value_cache[cache_id] = (signature, dict(result))

    def spend(self, count=1):
        self.check_time()
        self.operations += count
        if self.operations > MAX_OPERATIONS:
            raise FormulaLimit("計算量の上限です。変更を確定しません。")

    def check(self, r, c):
        if not 0 <= r < len(self.rows) or not 0 <= c < len(self.cols):
            fault("#REF!", "参照先がシートの範囲外です。")
        for r1, r2, c1, c2 in self.merges:
            if r1 <= r <= r2 and c1 <= c <= c2:
                return r1, c1
        return r, c

    def lookup(self, pos):
        self.check_time()
        pos = self.check(*pos)
        if self.stack:
            self.dependencies.setdefault(self.stack[-1], set()).add(pos)
        if pos in self.memo:
            if len(self.stack) + self.depths[pos] > MAX_DEPTH:
                raise FormulaLimit("依存関係の深さが上限を超えました。")
            data = self.memo[pos]
            if data["kind"] == "error":
                fault(data["value"], self.diagnostics.get(pos, data["value"]))
            return data
        if pos not in self.formulas:
            if pos in self.cells:
                data = self.cells[pos]["input"]
                if data["kind"] == "error":
                    fault("#VALUE!", data["value"])
                return data
            return BLANK
        if pos in self.stack:
            cycle = self.stack[self.stack.index(pos) :]
            start = cycle.index(min(cycle))
            cycle = cycle[start:] + cycle[:start]
            fault("#CYCLE!", " → ".join(address(*p) for p in cycle + [cycle[0]]))
        if len(self.stack) >= MAX_DEPTH:
            raise FormulaLimit("依存関係の深さが上限を超えました。")
        self.stack.append(pos)
        try:
            try:
                with localcontext() as ctx:
                    ctx.prec = 34
                    tree = self.parse_formula(self.formulas[pos])
                    entry = self.simple_inputs(pos, tree, ctx)
                    cached = self.simple_cached(entry)
                    if cached is not None:
                        self.memo[pos] = cached
                    else:
                        kind, value = self.evaluate(tree)
                        self.check_time()
                        if kind == "range":
                            fault("#VALUE!", "範囲そのものをセルの結果にはできません。")
                        result = result_value(kind, value)
                        self.memo[pos] = result
                        self.remember_simple(entry, result)
            except FormulaProblem as problem:
                self.memo[pos] = result_value("error", problem.code)
                self.diagnostics[pos] = problem.detail
            except DecimalException:
                self.memo[pos] = result_value("error", "#NUM!")
                self.diagnostics[pos] = "計算結果が数値範囲を超えました。"
        finally:
            self.stack.pop()
        data = self.memo[pos]
        self.depths[pos] = (
            1 + max((self.depths.get(p, 0) for p in self.dependencies.get(pos, set())), default=0)
            if data["kind"] != "error" or data["value"] != "#CYCLE!"
            else 1
        )
        if self.depths[pos] > MAX_DEPTH:
            raise FormulaLimit("依存関係の深さが上限を超えました。")
        self.check_time()
        if data["kind"] == "error":
            fault(data["value"], self.diagnostics[pos])
        return data

    @staticmethod
    def numeric(item):
        kind, value = item
        if kind == "blank":
            return Decimal(0)
        if kind != "number":
            fault("#VALUE!", "数値と文字列・真偽値・範囲は別の型です。")
        return Decimal(str(value))

    @staticmethod
    def string(item):
        kind, value = item
        if kind == "blank":
            return ""
        if kind == "range":
            fault("#VALUE!", "範囲は文字列として連結できません。")
        if kind == "boolean":
            return "TRUE" if value else "FALSE"
        return str(canonical_number(value) if kind == "number" else value)

    def eval_ref(self, text):
        pos = self.check(*reference(text)[:2])
        self.spend()
        data = self.lookup(pos)
        return data["kind"], data["value"]

    def external_reference(self, _tree):
        # 旧単独シートに保存された未対応な式のエラーコードは変えない。
        fault("#PARSE!", "別シート参照には表全体の管理計算が必要です。")

    def evaluate(self, tree, depth=0):
        self.spend()
        if depth > MAX_DEPTH:
            raise FormulaLimit("演算木の深さが上限を超えました。")
        op = tree[0]
        if op == "value":
            return tree[1], tree[2]
        if op == "error":
            fault("#REF!", "参照先は削除されています。")
        if op in ("sheet_ref", "sheet_named", "sheet_range"):
            return self.external_reference(tree)
        if op == "ref":
            return self.eval_ref(tree[1])
        if op == "range":
            r1, c1 = reference(tree[1])[:2]
            r2, c2 = reference(tree[2])[:2]
            self.check(r1, c1)
            self.check(r2, c2)
            area = (abs(r2 - r1) + 1) * (abs(c2 - c1) + 1)
            if area > MAX_REFERENCE:
                raise FormulaLimit("一つの参照範囲は5,000セル以内です。")
            self.spend(area)
            grid = [
                [self.check(r, c) for c in range(min(c1, c2), max(c1, c2) + 1)]
                for r in range(min(r1, r2), max(r1, r2) + 1)
            ]
            positions = dict.fromkeys(pos for row in grid for pos in row)
            data = {pos: (item["kind"], item["value"]) for pos, item in ((p, self.lookup(p)) for p in positions)}
            nested = {
                pos for pos in positions if re.match(r"^=\s*SUBTOTAL\s*\(", self.formulas.get(pos, ""), re.I)
            }
            filtered_visible = {
                pos for i, row in enumerate(grid, min(r1, r2)) if i not in self.filtered for pos in row
            }
            visible = {
                pos
                for i, row in enumerate(grid, min(r1, r2))
                if i not in self.filtered and not self.sheet["rows"][i].get("hidden")
                for pos in row
            }
            return "range", {
                "matrix": [[data[pos] for pos in row] for row in grid],
                "anchors": grid,
                "unique": list(data.values()),
                "subtotal_all": [data[pos] for pos in positions if pos not in nested and pos in filtered_visible],
                "subtotal_visible": [data[pos] for pos in positions if pos not in nested and pos in visible],
            }
        if op == "unary":
            value = self.numeric(self.evaluate(tree[2], depth + 1))
            return "number", value if tree[1] == "+" else -value
        if op == "percent":
            return "number", self.numeric(self.evaluate(tree[1], depth + 1)) / 100
        if op == "call":
            return evaluate_function(self, tree[1], tree[2], depth)
        left, right = self.evaluate(tree[2], depth + 1), self.evaluate(tree[3], depth + 1)
        operator = tree[1]
        if operator == "&":
            text = self.string(left) + self.string(right)
            if len(text) > limits.CELL_TEXT:
                raise FormulaLimit("計算結果の文字数が上限を超えました。")
            return "text", text
        if operator in ("=", "<>", "<", "<=", ">", ">="):
            if left[0] != right[0] or left[0] == "range":
                fault("#VALUE!", "比較する値の型が一致しません。")
            a, b = left[1], right[1]
            if left[0] == "number":
                a, b = Decimal(str(a)), Decimal(str(b))
            if operator in ("=", "<>"):
                return "boolean", (a == b) if operator == "=" else (a != b)
            if a is None or b is None or left[0] == "boolean":
                fault("#VALUE!", "値の順序を比較できません。")
            return "boolean", {"<": lambda: a < b, "<=": lambda: a <= b, ">": lambda: a > b, ">=": lambda: a >= b}[
                operator
            ]()
        a, b = self.numeric(left), self.numeric(right)
        if operator == "/" and b == 0:
            fault("#DIV/0!", "ゼロによる除算です。")
        if operator == "^":
            if b != int(b) or abs(b) > 100:
                fault("#NUM!", "べき乗の指数は-100〜100の整数です。")
            value = a ** int(b)
        else:
            value = {"+": lambda: a + b, "-": lambda: a - b, "*": lambda: a * b, "/": lambda: a / b}[operator]()
        canonical_number(value)
        return "number", value

    def calculate(self):
        for pos in self.formulas:
            try:
                data = self.lookup(pos)
                if data["kind"] == "range":
                    fault("#VALUE!", "範囲そのものはセルの計算結果にできません。")
            except FormulaProblem:
                pass
        self.check_time()
        return self.memo, self.diagnostics, self.dependencies


def recalculate(sheet):
    deadline = calculation_deadline()
    return recalculate_owned(copy.deepcopy(sheet), deadline=deadline)


def recalculate_owned(copy_sheet, syntax_cache=None, value_cache=None, *, deadline=None):
    """独立した作業コピーのみ変更する。計算完了前は元の結果とキャッシュを更新しない。"""
    syntax = syntax_cache.copy() if syntax_cache is not None else None
    values = value_cache.copy() if value_cache is not None else None
    calculator = Calculator(copy_sheet, syntax, values, deadline=deadline)
    memo, diagnostics, dependencies = calculator.calculate()
    calculator.check_time()
    for pos in calculator.formulas:
        calculator.cells[pos]["result"] = memo[pos]
    if syntax_cache is not None:
        syntax_cache.clear()
        syntax_cache.update(syntax)
    if value_cache is not None:
        value_cache.clear()
        value_cache.update(values)
    return copy_sheet, diagnostics, dependencies


def equivalent(sheet):
    expected, _, _ = recalculate(sheet)
    return all(a.get("result") == b.get("result") for a, b in zip(sheet["cells"], expected["cells"], strict=True))


def cached_tokens(formula, cache):
    if cache is None:
        return tokens(formula)
    key = (MAX_FORMULA, MAX_TOKENS, formula)
    if key not in cache:
        parsed = tuple(tokens(formula))
        if len(cache) >= MAX_FORMULAS:
            cache.clear()
        cache[key] = parsed
    return cache[key]


def rewrite(formula, transform, range_transform=None, *, token_cache=None):
    pieces = []
    cursor = 0
    items = cached_tokens(formula, token_cache)
    for i, (kind, text, start, end) in enumerate(items):
        if start < cursor:
            continue
        if kind == "qualified":
            if i + 2 < len(items) and items[i + 1][1] == ":" and items[i + 2][0] in ("ref", "qualified"):
                pieces.append(formula[cursor : items[i + 2][3]])
                cursor = items[i + 2][3]
            continue
        if kind == "ref":
            value = transform(*reference(text))
            # 削除端のある範囲は一つの#REF!へ置き換える。
            if i + 2 < len(items) and items[i + 1][1] == ":" and items[i + 2][0] == "ref":
                if range_transform is not None:
                    pieces.append(
                        formula[cursor:start] + range_transform(reference(text), reference(items[i + 2][1]))
                    )
                    cursor = items[i + 2][3]
                    continue
                other = transform(*reference(items[i + 2][1]))
                if value == "#REF!" or other == "#REF!":
                    pieces.append(formula[cursor:start] + "#REF!")
                    cursor = items[i + 2][3]
                    continue
            pieces.append(formula[cursor:start] + value)
            cursor = end
    pieces.append(formula[cursor:])
    return "".join(pieces)


def copied_formula(formula, source, destination, sheet):
    dr, dc = destination[0] - source[0], destination[1] - source[1]

    def transform(r, c, fr, fc):
        r, c = r + (0 if fr else dr), c + (0 if fc else dc)
        return address(r, c, fr, fc) if 0 <= r < len(sheet["rows"]) and 0 <= c < len(sheet["columns"]) else "#REF!"

    return rewrite(formula, transform)


def structural_formula(formula, old, new):
    rows = {item["id"]: i for i, item in enumerate(new["rows"])}
    cols = {item["id"]: i for i, item in enumerate(new["columns"])}

    def transform(r, c, fr, fc):
        if not 0 <= r < len(old["rows"]) or not 0 <= c < len(old["columns"]):
            return "#REF!"
        nr, nc = rows.get(old["rows"][r]["id"]), cols.get(old["columns"][c]["id"])
        return "#REF!" if nr is None or nc is None else address(nr, nc, fr, fc)

    def axis_range(a, b, axis, positions):
        before, after = old[axis], new[axis]
        if not (0 <= a < len(before) and 0 <= b < len(before)):
            return None
        if before[a]["id"] not in positions or before[b]["id"] not in positions:
            return None
        original = {item["id"] for item in before[min(a, b) : max(a, b) + 1]}
        retained = {positions[id_] for id_ in original if id_ in positions}
        low, high = min(retained), max(retained)
        old_ids = {item["id"] for item in before}
        if any(after[i]["id"] in old_ids - original for i in range(low, high + 1)):
            raise ValueError("並べ替えまたは移動により参照範囲が分割されます。範囲全体を操作してください。")
        return (low, high) if a <= b else (high, low)

    def range_transform(a, b):
        rr = axis_range(a[0], b[0], "rows", rows)
        cc = axis_range(a[1], b[1], "columns", cols)
        if rr is None or cc is None:
            return "#REF!"
        return address(rr[0], cc[0], a[2], a[3]) + ":" + address(rr[1], cc[1], b[2], b[3])

    return rewrite(formula, transform, range_transform)


def moved_formula(formula, source, destination, sheet):
    """切り取りは式の相対位置ではなく、実際に移された参照先だけを変更する。"""
    r1, r2, c1, c2 = source
    dr, dc = destination[0] - r1, destination[1] - c1

    def inside(r, c):
        return r1 <= r <= r2 and c1 <= c <= c2

    items = tokens(formula)
    for i, item in enumerate(items[:-2]):
        if item[0] != "ref" or items[i + 1][1] != ":" or items[i + 2][0] != "ref":
            continue
        a, b = reference(item[1])[:2], reference(items[i + 2][1])[:2]
        low_r, high_r = sorted((a[0], b[0]))
        low_c, high_c = sorted((a[1], b[1]))
        intersects = r1 <= high_r and low_r <= r2 and c1 <= high_c and low_c <= c2
        if intersects and not (inside(low_r, low_c) and inside(high_r, high_c)):
            raise ValueError("範囲参照の一部だけを切り取れません。範囲全体を選択してください。")

    def transform(r, c, fr, fc):
        if inside(r, c):
            r, c = r + dr, c + dc
        return address(r, c, fr, fc) if 0 <= r < len(sheet["rows"]) and 0 <= c < len(sheet["columns"]) else "#REF!"

    return rewrite(formula, transform)


def rewrite_qualified(expression, transform):
    """文字列の中を触らず、シート参照と範囲を一単位として置き換える。"""
    items = tokens(expression)
    pieces = []
    cursor = 0
    for i, (kind, text, start, end) in enumerate(items):
        if kind != "qualified" or start < cursor:
            continue
        name, target, named = qualified(text)
        last = None
        if not named and i + 2 < len(items) and items[i + 1][1] == ":" and items[i + 2][0] in ("ref", "qualified"):
            other = items[i + 2]
            if other[0] == "qualified":
                other_name, last, other_named = qualified(other[1])
                if other_name != name or other_named:
                    fault("#PARSE!", "範囲の両端は同じシートのセルにしてください。")
            else:
                last = other[1]
            end = other[3]
        changed = transform(name, target, named, last)
        pieces.append(expression[cursor:start] + (changed if changed is not None else expression[start:end]))
        cursor = end
    pieces.append(expression[cursor:])
    return "".join(pieces)


def qualified_address(name, target, named=False, last=None):
    return quote_name(name) + "!" + (quote_name(target) if named else target) + (":" + last if last else "")


def has_clock_formula(sheet):
    for cell in sheet["cells"]:
        if not (raw := cell.get("formula")):
            continue
        if len(raw) <= min(MAX_FORMULA, MAX_TOKENS) and "TODAY" not in raw.upper() and "NOW" not in raw.upper():
            continue
        try:
            items = tokens(raw)
        except FormulaProblem:
            continue
        if any(
            kind == "name" and text.upper() in ("TODAY", "NOW") and items[i + 1][1] == "("
            for i, (kind, text, _, _) in enumerate(items[:-1])
        ):
            return True
    return False
