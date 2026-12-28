"""同版のDB実行を再解釈し、限定したSQLを比較元のLean仕様へ接続する。"""

import argparse
import json
import re
import tempfile
from pathlib import Path

from packages.database.src import store
from packages.tools.ci import lean_proofs as lean
from packages.tools.ci.native_distribution import attempt
from packages.tools.ci.obligation_scope import digest, statements, unique
from packages.tools.ci.provenance import identity
from packages.tools.design_docs import save
from packages.tools.testing import sql_meaning as model
from packages.tools.testing import sql_replay as db

REPORT = "sql-meaning.json"
SOURCES = [
    "packages/database/src/store.py",
    "packages/tools/testing/sql_meaning.py",
    "packages/tools/testing/sql_replay.py",
    "packages/tools/ci/sql_proofs.py",
]
NEGATIVE = "Tactic `rfl` failed"
DIALECTS = ("sqlite", "postgres")
TEST = "tests/architecture/test_sql_meaning.py::test_sql_projection"


def scope():
    covered, other = {}, {}
    for key, point in statements().items():
        *_, function, syntax = point["syntax"]
        op = None
        if function == "get":
            op = "point"
        elif function == "window" and syntax.startswith("CATALOG_SQLITE "):
            op = "candidates"
        elif function == "put":
            op = {"INSERT": "createEntry", "UPDATE": "replaceEntry"}[syntax.split()[0]]
        elif function == "remove":
            op = "eraseEntry"
        if op is not None:
            if op in covered:
                raise ValueError("SQLの対象に重複があります。")
            covered[op] = point | {"id": key}
        else:
            reason = (
                "DDLの主キーと列は実測のみ。権限操作と接続制御を証明しない。"
                if len(point["syntax"]) == 3
                else "集計、投影、監査範囲、一括照会は限定した式の構文外。"
            )
            other[key] = point | {"reason": reason}
    if set(covered) != set(model.SLOTS):
        raise ValueError("対象SQLの発行位置が不足しています。")
    return {"covered": covered, "unproved": other}


def build(engines):
    inputs = scope()
    definitions = []
    for dialect in DIALECTS:
        report = engines[dialect]
        shapes = db.compare(report["rows"], dialect)
        if shapes != report["statements"] or report["index"] != model.schema(store.SCHEMA):
            raise ValueError("SQL・命題・実表の対応が異なります。")
        for name, shape in shapes.items():
            syntax = inputs["covered"][name]["syntax"][-1]
            if name == "candidates":
                sql = store.CATALOG_SQLITE if dialect == "sqlite" else store.CATALOG_DSQL
            else:
                sql = syntax
            raw = sql if dialect == "sqlite" else sql.replace("?", "%s")
            if shape["sql"] != raw:
                raise ValueError("実発行SQLと構文の原本が異なります。")
            definitions.append(model.theorem(shape["model"], dialect))
    if set(engines) != set(DIALECTS):
        raise ValueError("未対応のSQL方言です。")
    base = (lean.ROOT / "SqlSpec.lean").read_text()
    if lean.sha(base) != lean.FLOOR["SqlSpec.lean"]:
        raise ValueError("信頼済みのSQL独立仕様が異なります。")
    start = base + "\nnamespace Fumitsugi\n"
    end = "end Fumitsugi\n"
    target = engines["sqlite"]["statements"]["replaceEntry"]["model"]
    changed = target | dict(conditions=[k for k in target["conditions"] if k != "version"])
    return start + "".join(definitions) + end, start + model.theorem(changed, "sqlite") + end, inputs


def compile_sql(positive, negative):
    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)
        (folder / "Translated.lean").write_text(positive)
        (folder / "Missing.lean").write_text(negative)
        return [
            lean.invoke(folder, [], "lean", "-DwarningAsError=true", "-o", "Translated.olean", "Translated.lean"),
            lean.invoke(folder, [], "leanchecker", "-v", "Translated"),
            lean.invoke(folder, [], "lean", "Missing.lean"),
        ]


def audit(logs):
    expected = [
        ["lean", "-DwarningAsError=true", "-o", "Translated.olean", "Translated.lean"],
        ["leanchecker", "-v", "Translated"],
        ["lean", "Missing.lean"],
    ]
    if [s["args"] for s in logs] != expected or [s["exit"] for s in logs] != [0, 0, 1]:
        raise ValueError("SQL命題と変換器の負例の検査に失敗しました。")
    compiler, kernel, negative = [s["log"] for s in logs]
    if kernel.strip() != "replaying Translated" or NEGATIVE not in negative or "replaceEntry" not in negative:
        raise ValueError("SQL再検査または版条件の反例がありません。")
    keys = ["Fumitsugi.equal_" + d + "_" + op for d in DIALECTS for op in model.SLOTS]
    for key, line in zip(keys, compiler.splitlines(), strict=True):
        if not re.fullmatch(
            "'" + re.escape(key) + r"' (does not depend on any axioms|depends on axioms: \[propext\])", line
        ):
            raise ValueError(f"SQL命題の公理または判定順が異なります。{key}")
    return keys


def collect(binary):
    lite = db.sqlite()
    with db.postgres(binary) as sql:
        postgres = db.replay(sql, "postgres")
    return {"sqlite": lite, "postgres": postgres}


def record(engines, steps, source, producer):
    positive, negative, inputs = build(engines)
    return dict(
        source=source,
        attempt=producer,
        positions=inputs,
        engines=engines,
        steps=steps,
        proved=audit(steps),
        schema=lean.sha(store.SCHEMA),
        sources={f: lean.sha(Path(f).read_text()) for f in SOURCES},
        positive=lean.sha(positive),
        negative=lean.sha(negative),
        spec=lean.FLOOR["SqlSpec.lean"],
    )


def validate(raw, source, producer):
    if (
        type(producer) is not int
        or producer < 1
        or digest(raw) != digest(record(raw["engines"], raw["steps"], source, producer))
    ):
        raise ValueError("SQL・変換器・証明の版または試行が異なります。")


def write(out, graph):
    def read(file):
        return json.loads((out / file).read_text(), object_pairs_hook=unique)

    raw = read(REPORT)
    source = graph["source"]
    validate(raw, source, read("tools-cli-coverage.json")["attempt"])
    [actual] = graph["observations"][TEST]["sql_projection"]
    if digest(json.loads(actual, object_pairs_hook=unique)) != digest(raw["engines"]["sqlite"]):
        raise ValueError("SQLiteの受入原本が同版の実行と一致しません。")
    positive, _, inventory = build(raw["engines"])
    lines = [
        "# 発行SQLと独立仕様の照合",
        "",
        f"対象版 `{source['sha']}`　実行 {source['run']}　再生試行 {raw['attempt']}　受入試行 {graph['attempt']}。",
        "",
        f"QA-552、QA-553、QA-554。SQLite・PostgreSQL 各{len(db.CASES)}例。実DBの主キー順と必須列、実発行文、引数、返却行と更新件数、拒否後の全行を比較。[原本と検査ログ]({REPORT})。",
        "",
        "|操作|発行元|Lean 命題|",
        "|---|---|---|",
    ]
    for key, row in inventory["covered"].items():
        path, line, column = row["entry"]
        lines.append(
            f"|`{key}`|`{path}#L{line}C{column}`|" + "、".join(f"`equal_{d}_{key}`" for d in DIALECTS) + "|"
        )
    lines += [
        "",
        "キー・種別は文字列の一致と順序を保つ番号として扱う。一覧は昇順を前提とし、重複は失わない。集合所属は文字列の配列に限定する。欠落・JSON null・配列以外は候補に残る。本文認可は別の検査である。",
        "SQL NULL は追加文の実バインドを差し替えて拒否を検査した。重複・版不一致は件数0と拒否後の行不変を確認する。更新結果の比較はキー順に正規化する。実DSQL、構文変換器自体の完全性、DBエンジンと照合順序全般は証明の対象外。",
        "",
        f"## 未証明の発行位置 {len(inventory['unproved'])} 件",
        "",
    ]
    lines.extend(
        f"- `{row['entry'][0]}#L{row['entry'][1]}C{row['entry'][2]}` {row['syntax'][-2]}　{row['reason']}"
        for row in inventory["unproved"].values()
    )
    save(out / "sql-meaning.md", [*lines, "", "## 実発行文からの命題", "", "```lean", positive, "```"])


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--postgres", type=Path)
    group.add_argument("--check-attempt", type=int)
    args = parser.parse_args(argv)
    if args.postgres:
        source = identity()
        engines = collect(args.postgres)
        positive, negative, _ = build(engines)
        steps = compile_sql(positive, negative)
        raw = record(engines, steps, source, attempt())
        validate(raw, identity(), attempt())
        args.file.write_text(json.dumps(raw, ensure_ascii=False, sort_keys=True) + "\n")
    else:
        if args.check_attempt > attempt():
            raise ValueError("未来のSQL証跡です。")
        validate(json.loads(args.file.read_text(), object_pairs_hook=unique), identity(), args.check_attempt)


if __name__ == "__main__":
    main()
