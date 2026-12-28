"""収集済みの検査から実行位置・SQL・モデル・検証原本へ双方向に結ぶ。"""

import json
import os
from collections import Counter, defaultdict
from pathlib import Path
from xml.etree import ElementTree

from packages.tools.ci import obligation_scope as scope
from packages.tools.ci.provenance import identity
from packages.tools.ci.registry import catalog
from packages.tools.design_docs import save
from packages.tools.testing import condition_results, sql_mutations
from packages.tools.testing.evidence import item_name

OMIT = {
    "sql": "テスト本体からStoreの業務SQLを直接観測していない。別プロセスや合成接続を実SQLに含めない。",
    "model": "この主張の独立命題を登録していないため、形式証明の対象外。",
    "mutation": "この主張の指定検査式を狙う欠陥注入がないため、変異検出の対象外。",
    "http": "合成クライアントのHTTP操作を直接検査する条件ではない。",
    "calls": "検査本体のPython呼出しを観測していない。成果物や別プロセスの検査結果と区別する。",
}


def evidence(junit, source, attempt):
    result = {}
    for test in ElementTree.parse(junit).iter("testcase"):
        props = defaultdict(list)
        for prop in test.findall("./properties/property"):
            props[prop.get("name")].append(prop.get("value"))
        [node] = props["nodeid"]
        [raw] = props["obligation"]
        data = json.loads(raw, object_pairs_hook=scope.unique)
        if (
            set(data) != {"source", "attempt", "node", "calls", "sites", "sql", "entry_sql"}
            or data["source"] != source
            or data["node"] != node
            or type(data["attempt"]) is not int
            or data["attempt"] != attempt
            or node in result
            or any(test.find(tag) is not None for tag in ("error", "failure", "skipped"))
        ):
            raise ValueError(f"検証義務の実行元・試行・ケースが不一致です。{node}")
        result[node] = {
            "item": "items/" + item_name(node),
            "decision_cases": props["decision_cases"],
            "operation_contract": props["operation_contract"],
            "sql_execution": props["sql_execution"],
            "spec_paths": props["spec_paths"],
            "regression_run": props["regression_run"],
            "conflict_case": props["conflict_case"],
            "external_boundary": props["external_boundary"],
            "ddl_stops": props["ddl_stops"],
            "format_stops": props["format_stops"],
            "double_migration": props["double_migration"],
            "migration_matrix": props["migration_matrix"],
            "finite_replay": props["finite_replay"],
            "sql_projection": props["sql_projection"],
            **{key: data[key] for key in ("calls", "sites", "sql", "entry_sql")},
            "http": [json.loads(value) for value in props["http_response"]],
            "checked": {
                kind: sorted({int(line) for line in props[name]})
                for kind, name in condition_results.CHECKS.items()
            },
        }
    return result


def mutation_links(data, records):
    expected = Counter((cid, reason) for cid, row in data["claims"].items() for _, reason, _ in row["mutations"])
    if Counter((row["condition"], row["observation"]) for row in records) != expected:
        raise ValueError("指定変異の対象条件・観測が重複または欠落しています。")
    for row in records:
        comparison = row["comparison"]
        if (
            row["node"] not in data["claims"][row["condition"]]["cases"]
            or row["baseline"] != "成功"
            or row["mutation"] != "検出"
            or comparison["case"] != row["node"]
            or comparison["observation"] != row["observation"]
        ):
            raise ValueError("変異と検査式・実行結果が一致しません。")


def source_point(cache, path, line):
    file = Path(path)
    if path not in cache:
        if (
            file.is_absolute()
            or ".." in file.parts
            or file.parts[:1] != ("packages",)
            or file.suffix != ".py"
            or not file.resolve().is_relative_to(Path.cwd())
        ):
            raise ValueError("実行位置のソースが配布領域外です。")
        cache[path] = len(file.read_bytes().splitlines())
    if type(line) is not int or not 1 <= line <= cache[path]:
        raise ValueError("実行位置の行が存在しません。")
    return f"{path}#L{line}"


def sql_position(cache, file, line, column):
    if type(column) is not int or column < 0:
        raise ValueError("SQLの列番号がありません。")
    return f"{source_point(cache, file, line)}C{column + 1}"


def observations(row, data, cache):
    for key in ("calls", "sql", "sites", "entry_sql"):
        if row[key] != list(map(list, sorted(set(map(tuple, row[key]))))):
            raise ValueError("実行位置の重複または順序違いです。")
    links = defaultdict(set)
    for name, verb, kind in row["entry_sql"]:
        if not any(op == verb and target == kind for _, _, _, op, target in row["sql"]):
            raise ValueError("非HTTP経路のSQLと発行位置の対応が欠落しています。")
        links["entry_sql"].add(f"{name} {verb} {kind}")
    for file, line in row["calls"]:
        links["calls"].add(source_point(cache, file, line))
    for file, line, column, verb, kind in row["sql"]:
        if kind not in data["kinds"] or verb not in {"INSERT", "SELECT", "UPDATE", "DELETE"}:
            raise ValueError("未登録の発行SQLです。")
        links["sql"].add(f"{verb} {kind} {sql_position(cache, file, line, column)}")
        links["kind"].add(kind)
        links["table"].add("entries")
        links["migration"].add("packages.backend.src.worker.migrate")
    for file, line, method, kind in row["sites"]:
        if kind not in data["kinds"]:
            raise ValueError("未登録の論理レコードです。")
        links["sites"].add(f"{method} {kind} {source_point(cache, file, line)}")
    for method, path, status in row["http"]:
        op = f"{method} {path}"
        if op not in data["routes"] or type(status) is not int or not 100 <= status < 600:
            raise ValueError("未登録の実通信です。")
        links["http"].add(op)
    return links


def reverse(edges):
    result = defaultdict(lambda: defaultdict(list))
    for cid, groups in edges.items():
        for label, targets in groups.items():
            if not targets or len(set(targets)) != len(targets):
                raise ValueError("検証義務に空または重複した関係があります。")
            for target in targets:
                result[label][target].append(cid)
    return {label: {target: sorted(ids) for target, ids in targets.items()} for label, targets in result.items()}


def connect(data, events, mutations, source, attempt):
    mutation_links(data, mutations)
    planned = [case for row in data["claims"].values() for case in row["cases"]]
    if Counter(planned) != Counter(events.keys()):
        raise ValueError("収集済み検査と実行観測に過不足があります。")
    cache = {}
    definitions = {sql_position(cache, *sql["entry"]): key for key, sql in data["sql"].items()}
    if len(definitions) != len(data["sql"]):
        raise ValueError("発行元の重複したSQL定義があります。")
    links = {}
    exclusions = {}
    for cid, row in data["claims"].items():
        groups = defaultdict(set)
        groups["case"].update(row["cases"])
        groups["objective"].add(cid.split("-")[0])
        groups["test"].add(row["test"])
        if cid == "QA-006":
            groups["definition"].update(data["sql"])
            groups["registered_site"].update(
                f"{file}#L{line} {method} {kind}" for kind, _, file, _, line, method in data["sites"]
            )
        for kind, (model, invariant, run, path, test) in data["models"].items():
            if f"{path}::{test}" == row["test"]:
                groups["proof_obligation"].add(f"tests/formal/{model} {invariant} {run} {kind}")
        groups["model"].update(row["models"])
        groups["mutation"].update(reason for _, reason, _ in row["mutations"])
        points = set()
        for case in row["cases"]:
            event = events[case]
            for label, targets in observations(event, data, cache).items():
                groups[label].update(targets)
            groups["item"].add(event["item"])
            points.update((line, key) for key, lines in event["checked"].items() for line in lines)
        if not points or points != {(line, kind) for line, kind, _ in row["checks"]}:
            raise ValueError(f"主張の検査式に未観測・差替えがあります。{cid}")
        groups["check"].update(f"{row['test'].split('::')[0]}#L{line}" for line, _ in points)
        if not set(row["required_sql"]) <= {" ".join(target.split()[:2]) for target in groups["sql"]}:
            raise ValueError(f"主張の必須SQL観測がありません。{cid}")
        for sql in groups["sql"]:
            site = sql.split(" ", 2)[2]
            if site in definitions:
                groups["issued_statement"].add(definitions[site])
            elif site.startswith("packages/database/src/store.py#"):
                raise ValueError(f"発行箇所とSQL定義が一致しません。{site}")
        if groups["table"] or cid in ("OPS-006", "QA-006"):
            groups["ddl"].add(data["ddl"])
            groups["migration"].add("packages.backend.src.worker.migrate")
        for target in groups["http"]:
            groups["route"].add(source_point(cache, *data["routes"][target]["entry"]))
        for name, entry in data["handlers"].items():
            if cid == entry["condition"]:
                groups["handler"].add(name)
            if source_point(cache, *entry["entry"]) in groups["calls"]:
                groups["executed_handler"].add(name)
        links[cid] = {key: sorted(values) for key, values in groups.items() if values}
        exclusions[cid] = {key: reason for key, reason in OMIT.items() if not groups[key]}
    back = reverse(links)
    missing = data["routes"].keys() - back.get("http", {}).keys()
    if (
        missing
        or data["handlers"].keys() != back.get("handler", {}).keys()
        or data["tables"].keys() != back.get("table", {}).keys()
        or data["kinds"].keys() != back.get("kind", {}).keys()
        or data["sql"].keys() != back.get("definition", {}).keys() | back.get("issued_statement", {}).keys()
        or set(data["models"]) != {target.rsplit(" ", 1)[-1] for target in back.get("proof_obligation", {})}
    ):
        raise ValueError(f"未接続の入口・物理表があります。{sorted(missing)}")
    return {
        "source": source,
        "attempt": attempt,
        "inventory": data,
        "observations": events,
        "forward": links,
        "reverse": back,
        "exclusions": exclusions,
        "mutations": mutations,
    }


def markdown(graph):
    data = graph["inventory"]
    source = graph["source"]
    reverse_index = graph["reverse"]
    yield "# 主張と検証義務"
    yield ""
    yield f"対象版 `{source['sha']}`　実行 {source['run']}　試行 {graph['attempt']}"
    yield ""
    yield f"対象 {len(data['claims'])} 条件、対象外 {len(data['retired'])}、未接続 0。実行 {len(graph['observations'])} ケース、検査位置 {len(reverse_index['check'])} 件。"
    yield ""
    yield "実装の呼出しとSQL発行はテスト本体から観測した位置の集合。確定行の照合結果、同じ操作内の順序、実環境での実行とは区別する。"
    yield ""
    yield "[全件と逆引き](obligations.json) ・ [形式対応](assurance.md) ・ [実行した変異](mutations.json)"
    yield ""
    yield "## SQL・移行の単独欠陥"
    yield ""
    yield "同じ入力の正常版、単独欠陥、検査式削除後を順番に実行。将来形式の補填はローカル実験で、実DSQLの復元や移行ではない。"
    for item in graph["mutations"]:
        if proof := item["comparison"].get("database"):
            yield f"- {item['condition']} {proof['scope']}　{item['observation']}　{proof['status']}　{item['node']} 行{proof['assertion']}"
    yield ""
    yield f"実登録HTTP {len(data['routes'])}、非HTTP・配備入口 {len(data['handlers'])}、物理表 {len(data['tables'])}、論理種別 {len(data['kinds'])}、保存呼出 {len(data['sites'])}、SQL定義 {len(data['sql'])}。"
    yield ""
    yield "非HTTP入口は責任条件と実呼出を分け、保存箇所の静的検査とSQL発行の観測を分けて集計する。"
    for identifier, row in sorted(data.get("deployment", {}).get("generated", {}).items()):
        yield f"- 業務入口の対象外　{identifier}　{row['handler']}　{row['reason']}（{row['publisher']}から参照）"
    for cid, why in sorted(data["retired"].items()):
        yield f"- {cid} 対象外　{why}"
    yield ""
    for title, key in (("HTTP操作", "http"), ("非HTTP・配備入口の責任条件", "handler"), ("業務レコード", "kind")):
        yield f"## {title}"
        yield ""
        for target, cids in sorted(reverse_index[key].items()):
            yield f"- `{target}`　" + "、".join(f"[{cid}](#{cid.lower()})" for cid in cids)
        yield ""
    for cid, claim in data["claims"].items():
        links = graph["forward"][cid]
        yield f"### {cid}"
        yield ""
        yield claim["statement"]
        yield ""
        yield f"- 前提　{claim['precondition']}　{claim['scope']}"
        yield f"- 仮定　{claim['assumption']}"
        if claim["required_sql"]:
            yield "- 必須SQL　" + "、".join(claim["required_sql"])
        for label, key in (
            ("入口", "handler"),
            ("通信", "http"),
            ("論理種別", "kind"),
            ("形式対応", "model"),
            ("検査対象の命題", "proof_obligation"),
            ("変異", "mutation"),
        ):
            if key in links:
                yield f"- {label}　" + "、".join(f"`{value}`" for value in links[key])
        yield f"- 実測　検査式 {len(links['check'])}、実装位置 {len(links.get('calls', []))}、SQL {len(links.get('sql', []))}"
        for case in claim["cases"]:
            yield f"- [`{case}`]({graph['observations'][case]['item']})"
        if graph["exclusions"][cid]:
            yield "- 範囲外　" + " ".join(graph["exclusions"][cid].values())
        yield ""


def write(out, infrastructure):
    source = identity()
    attempt = int(os.environ["GITHUB_RUN_ATTEMPT"])
    plan = scope.load(out / "test-plan.json")
    data = scope.validate(scope.discover(plan, infrastructure), scope.load(scope.LOCK))
    junit = out / "tests.xml"
    report = scope.load(out / "condition-results.json")
    conditions = condition_results.summarize(catalog(), plan, junit)
    if (
        type(report["attempt"]) is not int
        or report != {"source": source, "attempt": attempt, "conditions": conditions}
        or any(row["status"] not in {"合格", "対象外"} for row in conditions.values())
    ):
        raise ValueError("受入結果と検証義務の実行原本が一致しません。")
    events = evidence(junit, source, attempt)
    if any(not (out / row["item"]).is_file() for row in events.values()):
        raise ValueError("検証義務から参照するケースの証跡がありません。")
    graph = connect(data, events, scope.load(out / "mutations.json"), source, attempt)
    sql_mutations.validate(graph["mutations"], events, source, attempt)
    (out / "obligations.json").write_text(
        json.dumps(graph, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n"
    )
    save(out / "obligations.md", list(markdown(graph)))
    return graph
