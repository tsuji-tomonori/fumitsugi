"""独立した業務例、判定表、実行された保存結果の三者を照合する。"""

import ast
import json
from collections import Counter
from pathlib import Path

from packages.tools.ci import decision_examples as examples
from packages.tools.ci import decision_space as space
from packages.tools.ci.obligation_scope import digest, unique
from packages.tools.design_docs import save

TEST = Path("tests/test_business_decisions.py")
EXAMPLES = Path("packages/tools/ci/decision_examples.py")
CLAIM = "QA-516"


def verify_expressions(test_source, example_source):
    if any(isinstance(node, (ast.Import, ast.ImportFrom)) for node in ast.walk(ast.parse(example_source))):
        raise ValueError("期待値を実装・モデルから導出できません。")
    syntax = ast.parse(test_source)
    [test] = [n for n in syntax.body if isinstance(n, ast.FunctionDef) and n.name == "test_business_decisions"]
    if any(
        isinstance(n, (ast.Return, ast.Continue, ast.Break, ast.Yield, ast.Try, ast.If)) for n in ast.walk(test)
    ):
        raise ValueError("早期終了または条件による観測の迂回です。")
    for node in ast.walk(syntax):
        if isinstance(node, ast.Call) and (
            ast.unparse(node.func).split(".")[-1]
            in {"Mock", "MagicMock", "patch", "setattr", "setitem", "skip", "xfail", "exec", "eval"}
        ):
            raise ValueError("実行経路の置換または常成功の代替です。")
    [loop] = [n for n in test.body if isinstance(n, ast.For) and isinstance(n.target, ast.Tuple)]
    expressions = {ast.unparse(n.test): n.lineno for n in loop.body if isinstance(n, ast.Assert)}
    assignments = [ast.unparse(n) for n in loop.body if isinstance(n, ast.Assign)]
    if expressions.keys() != set(examples.ASSERTIONS) or assignments != [
        "point = case['input']",
        "expected = examples.expected(operation, point)",
        "actual = run_case(tmp_path / str(index), monkeypatch, operation, point)",
        "mismatch = examples.difference(operation, point, expected, case['status'], actual)",
    ]:
        raise ValueError("実測値の転記、業務分岐の共有または必須検査式の欠落です。")
    return expressions


def compare(graph, tables, expressions):
    claims = graph["inventory"]["claims"]
    suite = claims[CLAIM]
    required = {f"{suite['test']}[{name}]": name for name in space.BOUNDS}
    registered = {node for node, event in graph["observations"].items() if event["decision_cases"]}
    if (
        suite["test"] != f"{TEST}::test_business_decisions"
        or Counter(suite["cases"]) != Counter(required.keys())
        or registered != required.keys()
        or space.SCOPE != examples.CLAIMS
    ):
        raise ValueError("判定表と主張・実行ケースの分母が一致しません。")
    for node, operation in required.items():
        table = tables[operation]
        event = graph["observations"][node]
        [raw] = event["decision_cases"]
        name, observations = json.loads(raw, object_pairs_hook=unique)
        if (
            name != operation
            or not set(table["claims"]) <= claims.keys()
            or len(observations) != table["denominator"]
            or not set(expressions.values()) <= set(event["checked"]["assertions"])
        ):
            raise ValueError(f"業務例の実測・検査位置が欠落しています。{operation}")
        for (point, status, actual), row in zip(observations, table["decisions"], strict=True):
            if digest([point, status]) != digest([row["input"], row["status"]]):
                raise ValueError(f"入力と規則の判定が異なります。{operation} {point}")
            reference = examples.expected(operation, point)
            mismatch = examples.difference(operation, point, reference, status, actual)
            if mismatch or digest(actual) != digest(reference):
                raise ValueError(f"業務例とモデル・実装の差分です。{mismatch or point}")
            row.update(expected=reference, actual=actual)
        table.update(case=node, item=event["item"], verified=len(observations))


def write(out, graph):
    model = space.check()
    expressions = verify_expressions(TEST.read_text(), EXAMPLES.read_text())
    tables = model["tables"]
    compare(graph, tables, expressions)
    model.update(
        source=graph["source"],
        attempt=graph["attempt"],
        assertions=expressions,
        claim=CLAIM,
        axes=space.BOUNDS,
        rules={k: [vars(r) for r in v] for k, v in space.RULES.items()},
    )
    (out / "decision-space.json").write_text(
        json.dumps(model, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
    )
    total = sum(table["verified"] for table in tables.values())
    lines = [
        "# 判定表と独立した業務例",
        "",
        f"対象版 `{graph['source']['sha']}`　実行 {graph['source']['run']}　試行 {graph['attempt']}",
        "",
        f"入力 {total} 件。未分類・未決・矛盾・到達不能・実測との差分はいずれも0件。",
        "",
        "各軸の直積を順に列挙し、同順位の複数判定を拒否する。世代・版・確認時点の差は −1、0、+1。状態が成立しない入力も拒否を検査する。",
        "",
        "合成SQLiteの確定行と送信待ち、ローカル保存物を観測する。外部キューへの配信や実環境の記録は対象外。",
        "",
        "[全入力・優先規則・期待値・実測](decision-space.json) ・ [主張と検証義務](obligations.md)",
        "",
    ]
    for name, table in tables.items():
        lines.extend(
            [
                f"## {name}　{table['example']}",
                "",
                table["scope"],
                "",
                f"関連条件 {'、'.join(table['claims'])}　[実行 {table['verified']} 件]({table['item']})",
                "",
            ]
        )
        for label, point in table["witnesses"].items():
            row = next(r for r in table["decisions"] if r["input"] == point)
            lines.append(f"- {label}（{row['status']}）　`{json.dumps(point, ensure_ascii=False)}`")
        lines.append("")
    save(out / "decision-space.md", lines)
