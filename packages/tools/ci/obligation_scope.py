"""受入登録とは別に実際の入口、永続化、収集した検査と検査式を列挙する。"""

import ast
import hashlib
import json
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

from packages.tools.ci.formal_scope import BINDINGS
from packages.tools.ci.registry import catalog
from packages.tools.ci.suite_layout import SUITES
from packages.tools.testing import storage_inventory as storage
from packages.tools.testing.condition_results import direct_checks, pytest_error_aliases
from packages.tools.testing.mutation import CASES

LOCK = Path("tests/obligations.json")
REQUIRED = {
    "PUB-001": {"INSERT rev", "UPDATE doc", "INSERT outbox"},
    "ACCESS-028": {"UPDATE governance", "INSERT org-audit"},
    "ACCESS-014": {"UPDATE access", "UPDATE doc"},
    "QA-198": {"UPDATE governance"},
}
HANDLERS = {
    "packages.backend.src.api.handler": "OPS-002",
    "packages.backend.src.operations.notify": "OPS-055",
    "packages.backend.src.worker.consume": "OPS-007",
    "packages.backend.src.worker.migrate": "OPS-006",
    "packages.backend.src.directory.provision": "ACCESS-026",
    "packages.backend.src.browser_session.handler": "ACCESS-001",
    "packages.backend.src.verification_cleanup.handler": "QA-416",
    "handler.handler": "KNOW-001",
    "index.handler": "ACCESS-020",
}
WORK = {
    "packages.backend.src.outbox.dispatch": "PUB-035",
    "packages.backend.src.outbox.recover": "PUB-035",
    "packages.backend.src.worker.process": "OPS-007",
}
ASSUMPTIONS = {
    "ACCESS-028": "管理対象の権限を要求ごとに再取得する。確認結果だけでは権限を更新しない。",
    "QA-198": "外部トークンから管理人数を推定せず、別接続で管理対象の確定行を読む。",
    "PUB-001": "申請版と承認を同一トランザクションで検査し、配信は確定した公開版から行う。",
    "ACCESS-014": "取消後の本文と添付の再取得、検索、再申請を同じ利用者と文書で検査する。",
    "OPS-006": "移行のSQL発行順と再入を検査する。実環境の割当や復元時間は測らない。",
}
SCOPE = {
    "PUB": "合成文書と版、承認、公開範囲を使い、実利用者の本文を含めない。",
    "ACCESS": "合成した主体、所属、現在の権限で検査する。外部の本人確認は範囲外。",
    "KNOW": "固定の入力と引用元を使用し、他の質問への一般化は仮定しない。",
    "OPS": "試験用のイベントと構成を使う。本番の配信や運用実績は別の実測を要する。",
    "UI": "登録された画面と入力を対象にする。実端末全機種の保証は含めない。",
    "QA": "登録された検査器と合成標本に限る。未実行の外部処理を成功に数えない。",
}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def unique(pairs):
    result = dict(pairs)
    if len(pairs) != len(result):
        raise ValueError("検証義務の同じキーを二重に登録しています。")
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def collect():
    with tempfile.TemporaryDirectory() as directory:
        plan = Path(directory) / "plan.json"
        subprocess.run(
            [sys.executable, "-m", "pytest", "--collect-only", "-q", f"--write-test-plan={plan}"],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        return load(plan)


def checks(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    aliases = pytest_error_aliases(tree)
    for node in tree.body:
        if not isinstance(node, ast.FunctionDef) or not node.name.startswith("test_"):
            continue
        key = f"{path}::{node.name}"
        expressions = {(kind, line) for kind, line in direct_checks(node, aliases)}
        points = []
        for stmt in ast.walk(node):
            kind = "assertions" if isinstance(stmt, ast.Assert) else "expected_errors"
            if (kind, getattr(stmt, "lineno", 0)) in expressions and (
                isinstance(stmt, ast.Assert)
                or isinstance(stmt, ast.Call)
                and isinstance(stmt.func, ast.Name)
                and stmt.func.id == "expected_error"
            ):
                points.append([stmt.lineno, kind, digest(ast.dump(stmt))])
        if not points or len(points) != len(expressions) or not ast.get_docstring(node):
            raise ValueError(f"主張の観測点が空または一意でありません。{key}")
        yield key, (ast.get_docstring(node), sorted(points))


def claims(records, tests, plan):
    cases = defaultdict(list)
    for node in plan:
        cases[node.partition("[")[0]].append(node)
    registered = [
        (cid, goal, test) for goal, row in records.items() for cid, test in row["conditions"].items() if test
    ]
    nodes = {key.split("::")[-1]: key for key in tests}
    if (
        not plan
        or len(set(plan)) != len(plan)
        or cases.keys() != tests.keys()
        or len(nodes) != len(tests)
        or Counter(test for _, _, test in registered) != Counter(nodes.keys())
    ):
        raise ValueError("収集・テスト定義・受入登録の欠落または重複です。")
    result = {}
    for cid, goal, name in sorted(registered):
        if cid in result or not cid.startswith(goal + "-"):
            raise ValueError("主張IDが重複または目的と不一致です。")
        key = nodes[name]
        record = records[goal]
        text, points = tests[key]
        title, units = SUITES[key.split("::")[0]]
        result[cid] = {
            "id": "claim/" + cid,
            "objective": goal,
            "test": key,
            "statement": text,
            "actor": record["actor"],
            "precondition": record["prerequisite"],
            "scope": title,
            "packages": list(units),
            "assumption": ASSUMPTIONS.get(cid, SCOPE[goal]),
            "required_sql": sorted(REQUIRED.get(cid, ())),
            "cases": sorted(cases[key]),
            "checks": points,
            "models": sorted(BINDINGS.get(cid, ())),
            "mutations": sorted(
                [filename, reason, digest([before, after])]
                for code, filename, before, after, _, reason in CASES
                if code == cid
            ),
        }
    return result


def entrypoint(name):
    module, _, symbol = name.rpartition(".")
    file = {"handler": "packages/model/encoder/handler.py", "index": "packages/tools/ci/cognito/index.py"}.get(
        module, module.replace(".", "/") + ".py"
    )
    [point] = [
        node
        for node in ast.parse(Path(file).read_text()).body
        if isinstance(node, ast.FunctionDef) and node.name == symbol
    ]
    return [file, point.lineno]


def handlers():
    tree = ast.parse(Path("packages/infra/app.py").read_text())
    names = []
    for call in ast.walk(tree):
        if isinstance(call, ast.Call):
            names.extend(
                kw.value.value
                for kw in call.keywords
                if kw.arg == "handler" and isinstance(kw.value, ast.Constant)
            )
            if isinstance(call.func, ast.Name) and call.func.id == "function":
                names.append(ast.literal_eval(call.args[1]))
    return names


def workers():
    for module in ("outbox", "worker"):
        path = Path(f"packages/backend/src/{module}.py")
        for node in ast.parse(path.read_text()).body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and not node.name.startswith("_"):
                yield f"packages.backend.src.{module}.{node.name}"


class Statements(storage.Calls):
    def __init__(self, path):
        super().__init__(path)
        self.locations = {}

    def register_sql(self, target, entry, node):
        super().register_sql(target, entry, node)
        self.locations[entry] = [self.path.as_posix(), node.lineno, node.col_offset]


def statements():
    indexes = {}
    for name in ("packages/database/src/store.py", "packages/backend/src/worker.py"):
        reader = Statements(Path(name))
        reader.visit(ast.parse(reader.path.read_text()))
        indexes.update(reader.locations)
    if indexes.keys() != storage.STORE_SQL | storage.DIRECT:
        raise ValueError("SQL定義と発行箇所の不一致です。")
    return {digest(key): {"syntax": list(key), "entry": indexes[key]} for key in sorted(indexes)}


def scope(records, collected, endpoints, function_names):
    routes = unique(
        [
            (
                method + " " + route.path_format,
                [
                    Path(route.endpoint.__code__.co_filename).resolve().relative_to(Path.cwd()).as_posix(),
                    route.endpoint.__code__.co_firstlineno,
                ],
            )
            for route in endpoints
            for method in sorted(route.methods)
        ]
    )
    owners = unique([(op, goal) for goal, row in records.items() for op in row["operations"]])
    background = [name for name in workers() if name not in function_names]
    if (
        owners.keys() != routes.keys()
        or Counter(function_names) != Counter(HANDLERS.keys())
        or Counter(background) != Counter(WORK.keys())
    ):
        raise ValueError("実登録のHTTP操作または配備関数の検証義務が不一致です。")
    tests = unique([item for path in sorted(Path("tests").rglob("test_*.py")) for item in checks(path)])
    obligations = claims(records, tests, collected)
    bindings = HANDLERS | WORK
    if (
        set(bindings.values()) | set(ASSUMPTIONS) | set(BINDINGS) | set(REQUIRED) | {row[0] for row in CASES}
    ) - obligations.keys():
        raise ValueError("入口・仮定・証明・変異の孤立した主張があります。")
    return {
        "claims": obligations,
        "routes": {key: {"entry": entry, "objective": owners[key]} for key, entry in sorted(routes.items())},
        "handlers": {
            name: {"entry": entrypoint(name), "condition": cid} for name, cid in sorted(bindings.items())
        },
        "tables": {"entries": [list(row) for row in storage.physical_schema()]},
        "ddl": digest(storage.SCHEMA),
        "kinds": storage.INVARIANTS,
        "sql": statements(),
        "sites": [list(row) for row in storage.sources()],
        "models": {kind: list(row) for kind, row in storage.formal_references().items()},
        "retired": {cid: why for record in records.values() for cid, why in record.get("retired", {}).items()},
    }


def deployed_entries(infrastructure, names):
    from packages.tools.ci.capacity import ownership

    resources = infrastructure["Resources"]
    publishers = {
        identifier: row for identifier, row in resources.items() if row["Type"] == "Custom::CDKBucketDeployment"
    }
    if len(publishers) != 1:
        raise ValueError("CDK合成の画面配備元が一意ではありません。")
    [(publisher, config)] = publishers.items()
    if ownership(config, strict=True)[0] != "Fumitsugi/PublishSite/CustomResource/Default":
        raise ValueError("画面配備の構築位置が不正です。")
    token = config["Properties"].get("ServiceToken")
    application = {}
    generated = {}
    for identifier, resource in resources.items():
        if resource["Type"] != "AWS::Lambda::Function":
            continue
        path, purpose, kind = ownership(resource, strict=True)
        handler = resource["Properties"]["Handler"]
        service = token == {"Fn::GetAtt": [identifier, "Arn"]}
        if kind == "CDK補助" or service:
            if not (
                service and path.startswith("Fumitsugi/Custom::CDKBucketDeployment") and handler == "index.handler"
            ):
                raise ValueError("CDKの配備補助関数と参照が一致しません。")
            generated[identifier] = dict(path=path, handler=handler, reason=purpose, publisher=publisher)
        else:
            application[identifier] = dict(path=path, handler=handler)
    if len(generated) != 1 or Counter(row["handler"] for row in application.values()) != Counter(names):
        raise ValueError("CDK合成と入口の集合が異なります。")
    return {"application": application, "generated": generated}


def discover(plan, infrastructure=None):
    from packages.backend.src.api import app

    names = handlers()
    deployment = deployed_entries(infrastructure, names) if infrastructure is not None else None
    data = scope(catalog(), plan, app.routes, names)
    if deployment is not None:
        data["deployment"] = deployment
    return data


def contract(data):
    """行の移動は許す。対応先、意味、検査式、収集ケースの変更をレビュー対象にする。"""
    return {
        "conditions": {
            cid: [
                row["test"],
                len(row["cases"]),
                sum(point[1] == "assertions" for point in row["checks"]),
                sum(point[1] == "expected_errors" for point in row["checks"]),
                digest(row | {"checks": [p[1:] for p in row["checks"]]}),
            ]
            for cid, row in data["claims"].items()
        },
        "http": {op: row["objective"] for op, row in data["routes"].items()},
        "handlers": {name: row["condition"] for name, row in data["handlers"].items()},
        "database": digest(
            [data[k] for k in ("ddl", "tables", "kinds", "models")]
            + [sorted(data["sql"])]
            + [[r[:4] + r[5:] for r in data["sites"]]]
        ),
        "retired": data["retired"],
    }


def validate(data, expected):
    current = contract(data)
    if expected != current:
        before, after = expected["conditions"], current["conditions"]
        diff = sorted(cid for cid in before.keys() | after.keys() if before.get(cid) != after.get(cid))
        raise ValueError(f"検証義務の分母・主張・仮定・対応先に未確認の変更があります。{diff}")
    return data


def compare(before, after, links):
    for key in ("http", "handlers", "conditions"):
        if removed := before[key].keys() - after[key].keys():
            raise ValueError(f"検証義務を削除または対象外にしています。{sorted(removed)}")
    for cid, old in before["conditions"].items():
        new = after["conditions"][cid]
        if old[0] != new[0] or any(left > right for left, right in zip(old[1:4], new[1:4], strict=True)):
            raise ValueError(f"既存主張の付替えまたはケース・検査式の削減です。{cid}")
        if links is not None and old != new and links.get(cid) != new[0]:
            raise ValueError(f"主張の変更にPR本文の要件対応が必要です。{cid}")
    for key in ("http", "handlers", "retired"):
        if before[key].items() - after[key].items():
            raise ValueError(f"要件対応または除外理由の付替えです。{key}")


def render(record):
    def encode(value):
        return json.dumps(value, sort_keys=True, ensure_ascii=False)

    def section(value):
        if isinstance(value, dict) and value:
            rows = [f"    {encode(key)}: {encode(row)}" for key, row in sorted(value.items())]
            return "{\n" + ",\n".join(rows) + "\n  }"
        return encode(value)

    return "{\n" + ",\n".join(f"  {encode(k)}: {section(v)}" for k, v in sorted(record.items())) + "\n}"


if __name__ == "__main__":
    print(render(contract(discover(collect()))))
