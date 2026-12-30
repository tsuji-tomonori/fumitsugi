"""ゴールシーク、シナリオ、感度表と式の評価過程を扱う。"""

from decimal import Decimal, localcontext

from packages.model.src.office_book import as_value, input_value
from packages.model.src.office_create import address, child, coords
from packages.model.src.office_elements import WORKSHEET, integer, limited, ordered
from packages.model.src.office_formula import BLANK, Calculator, number
from packages.model.src.office_sensitivity import calculate, isolated
from packages.model.src.office_styles import protection

SCENARIOS = {"save": "名前を付けて現在の入力を保存", "restore": "保存した入力に戻す", "delete": "削除"}
WATCH = {"add": "ウォッチに追加", "delete": "ウォッチを解除"}


def normalize(ref):
    return address(*coords(ref.strip()))


def numeric_input(book, key):
    kind, v = book.values.get(key, BLANK)
    if (
        kind != "number"
        or key in book.formulas
        or key in book.data_cells
        or book.hidden_position(key)
        or protection(book, key)[0]
    ):
        raise ValueError("変更可能な数値の入力セルを指定してください。")
    return v


def goal(book, sheet, target, value, opts):
    source = sheet, normalize(target)
    pos = sheet, normalize(opts["input"])
    if source not in book.formulas or book.iterative:
        raise ValueError("反復計算を使わない数式セルを指定してください。")
    desired = input_value(value, "number")[1]
    if not isinstance(desired, Decimal):
        raise ValueError("目標値には数値を指定してください。")
    x = numeric_input(book, pos)
    limit = integer(opts.get("limit", "50"), 1, 100)
    y = None
    previous = x
    with localcontext() as ctx:
        ctx.prec = 15
        for _ in range(limit):
            trial = isolated(book, {pos: number(x)})
            current = calculate(book, trial, source)[1] - desired
            if abs(current) <= Decimal("1E-9") * max(Decimal(1), abs(desired)):
                book.put(pos, as_value(number(x)), "number")
                return
            if y is not None and current == y:
                break
            next_value = x + 1 if y is None else x - current * (x - previous) / (current - y)
            if abs(next_value) > Decimal("1E100"):
                break
            previous, x, y = x, next_value, current
    raise ValueError("ゴールシークが上限までに収束しませんでした。入力を変更していません。")


def scenario(book, sheet, target, value, opts):
    action = opts["action"]
    name = limited(target, 32)
    root = book.pkg.edit(book.sheets[sheet])
    items = ordered(root, "scenarios", WORKSHEET)
    index = next((i for i, n in enumerate(items) if n.get("name", "").casefold() == name.casefold()), None)
    if action == "save":
        refs = list(map(normalize, value.split(",")))
        if index is not None or len(set(refs)) != len(refs) or len(refs) > 32:
            raise ValueError("名前と入力セルの重複、入力数の上限32件を確認してください。")
        entry = child(items, "scenario", name=name, count=len(refs), locked=1)
        for ref in refs:
            child(entry, "inputCells", r=ref, val=as_value(number(numeric_input(book, (sheet, ref)))))
    elif index is None:
        raise ValueError("指定したシナリオが見つかりません。")
    elif action == "restore":
        inputs = items[index].findall("{*}inputCells")
        if not 1 <= len(inputs) <= 32 or len(inputs) != int(items[index].get("count", len(inputs))):
            raise ValueError("シナリオの入力セルを確認してください。")
        for n in inputs:
            pos = sheet, normalize(n.attrib["r"])
            numeric_input(book, pos)
            book.put(pos, n.attrib["val"], "number")
        items.set("current", str(index))
        items.set("show", str(index))
    elif action == "delete":
        items.remove(items[index])
        if not len(items):
            root.remove(items)
        for prop in ("current", "show"):
            items.attrib.pop(prop, None)
    else:
        raise ValueError("シナリオの操作を指定してください。")


def data_table(book, sheet, target, value, opts):
    row, col = coords(target)
    source = normalize(value)
    if (sheet, source) not in book.formulas:
        raise ValueError("計算する式のセルを指定してください。")
    inputs: list[tuple[str, list[str]]] = []
    for axis in ("row", "column"):
        values = opts.get(axis + "Values", "")
        if not values and not opts.get(axis):
            inputs.append(("", []))
            continue
        name = normalize(opts.get(axis, ""))
        numeric_input(book, (sheet, name))
        entries = [str(as_value(input_value(t.strip(), "number"))) for t in values.split(",")]
        inputs.append((name, entries))
    (x, top), (y, left) = inputs
    both = bool(top and left)
    width, height = max(1, len(top)), max(1, len(left))
    if x == y or width * height > 1000:
        raise ValueError("1〜2個の異なる入力セルと1,000件以内の結果を指定してください。")
    for i in range(height + 1):
        for j in range(width + 1):
            pos = sheet, address(row + i, col + j)
            if pos in book.values or pos in book.formulas or book.hidden_position(pos) or protection(book, pos)[0]:
                raise ValueError("感度表は見出しを含めて空白の範囲に作成してください。")
    anchor = address(row + int(not left), col + int(not top))
    book.put((sheet, anchor), "=" + source, "formula")
    for j, text in enumerate(top, 1):
        book.put((sheet, address(row, col + j)), text, "number")
    for i, text in enumerate(left, 1):
        book.put((sheet, address(row + i, col)), text, "number")
    ref = address(row + 1, col + 1) + ":" + address(row + height, col + width)
    node = child(
        book.ensure_cell((sheet, address(row + 1, col + 1))),
        "f",
        t="dataTable",
        ref=ref,
        dt2D=int(both),
        dtr=int(bool(top)),
        r1=x or y,
    )
    if both:
        node.set("r2", y)


def watch(book, sheet, target, opts):
    ref = normalize(target)
    root = book.pkg.edit(book.sheets[sheet])
    holder = ordered(root, "cellWatches", WORKSHEET)
    found = holder.find('{*}cellWatch[@r="' + ref + '"]')
    if opts["action"] == "add" and found is None and len(holder) < 100:
        child(holder, "cellWatch", r=ref)
    elif opts["action"] == "delete" and found is not None:
        holder.remove(found)
        if not len(holder):
            root.remove(holder)
    else:
        raise ValueError("ウォッチの登録状態と100件の上限を確認してください。")


class Steps(Calculator):
    def __init__(self, book):
        self.book = book
        super().__init__(
            list(book.sheets),
            book.values.copy(),
            book.formulas,
            book.pkg.start,
            definitions=book.names,
            tables=book.tables,
            since1904=book.since1904,
            hidden=book.hidden,
            filtered=book.filtered,
        )

    def evaluate(self, node, depth=0):
        value = super().evaluate(node, depth)
        if value is not None and len(self.steps) < 200:
            op = node[0]
            if op in ("cell", "name", "range"):
                label = self.resolve(node[1]) + "!" + str(node[2])
            elif op in ("call", "prefix", "binary", "postfix"):
                label = str(node[1])
            else:
                label = {"value": "定数", "table": "表", "array": "配列", "invoke": "呼び出し"}.get(op, "演算")
            result = {"lambda": "関数", "range": "範囲"}.get(value[0]) or str(as_value(value))[:120]
            self.steps.append(f"{label} → {result}")
        return value

    def trace(self, position):
        self.steps: list[str] = []
        try:
            self.cell(position)
        except ValueError, ArithmeticError, RecursionError:
            self.steps.append("評価を中止しました。")
        if any(protection(self.book, k)[1] or self.book.hidden_position(k) for k in {*self.dependents, position}):
            return ["非表示・保護された参照を含むため過程を表示できません。"]
        return self.steps


def diagnose(book, sheet, target):
    key = sheet, normalize(target)
    if sheet not in book.sheets:
        raise ValueError("対象のシートを選んでください。")
    book.evaluate(explicit=True)
    calc = book.calc
    trial = Steps(book)
    trace = trial.trace(key)
    formula = "" if protection(book, key)[1] else book.formulas.get(key, "")
    lines = ["!".join(key) + "　" + ("=" + formula if formula else "入力値または非表示の式")]
    for label, graph in (("参照元", calc.dependencies), ("参照先", calc.dependents)):
        refs = graph.get(key, set())
        lines.append(f"{label} {len(refs)}件　" + "、".join("!".join(pos) for pos in sorted(refs)[:100]))
    lines.append("段階評価（先頭200段階）")
    lines.extend(trace)
    lines.append(f"計算エラー {len(book.problems)}件")
    lines.extend("!".join(k) + "　" + str(v) for k, v in list(book.problems.items())[:100])
    for name, path in book.sheets.items():
        root = book.pkg.trees[path]
        for node in root.findall("{*}cellWatches/{*}cellWatch")[:100]:
            pos = (name, node.attrib["r"])
            if not book.hidden_position(pos):
                item = calc.cache.get(pos, book.values.get(pos, BLANK))
                lines.append("ウォッチ　" + "!".join(pos) + "　" + str(as_value(item))[:128])
        for node in root.findall("{*}scenarios/{*}scenario")[:100]:
            lines.append(f"シナリオ　{name}　" + node.attrib["name"][:32])
    return {"source": "\n".join(lines)[:32768]}


ACTIONS = {"goal": goal, "scenario": scenario, "sensitivity": data_table}
