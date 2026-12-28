"""FastAPI・永続化コード・CloudFormationから設計資料を生成する。"""

import ast
import json
import re
from collections import defaultdict
from importlib.util import resolve_name
from pathlib import Path

from packages.database.src.store import SCHEMA


def save(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def formal_docs(out, source):
    rows = ["# 形式仕様の検証条件"]
    for path in sorted(source.iterdir()):
        if path.suffix not in {".lean", ".qnt"}:
            continue
        lean = path.suffix == ".lean"
        marker = "-- " if lean else "// "
        title, _, body = path.read_text(encoding="utf-8").partition("\n")
        if not title.startswith(marker) or not title.removeprefix(marker).strip():
            raise ValueError(f"形式仕様の先頭に対象業務を記入してください。{path}")
        method = "Leanによる証明" if lean else "Quintによる状態遷移の検査"
        rows.extend(["", f"## {title.removeprefix(marker)}", "", f"{method} · `{path.name}`", ""])
        rows.extend(["```lean" if lean else "```quint", body.rstrip("\n"), "```"])
    save(out / "formal.md", rows)


def api_docs(out, spec):
    rows = ["# API一覧", "", "| 操作 | 入出力仕様 |", "| --- | --- |"]
    for path, operations in sorted(spec["paths"].items()):
        for method, operation in sorted(operations.items()):
            if method not in {"get", "post", "put", "delete", "patch", "head", "options", "trace"}:
                continue
            name = operation["operationId"]
            dest = f"apis/{name}.md"
            rows.append(f"| `{method.upper()} {path}` | [{operation['summary']}]({dest}) |")
            details = {
                k: operation[k] for k in ("parameters", "requestBody", "responses", "security") if k in operation
            }
            save(
                out / dest,
                [
                    f"# {method.upper()} {path}",
                    "",
                    operation["summary"],
                    "",
                    "[入出力スキーマ](../schemas.md)",
                    "",
                    "```json",
                    json.dumps(details, ensure_ascii=False, indent=2),
                    "```",
                ],
            )
    save(out / "api.md", rows)
    rows = ["# 入出力スキーマ"]
    for name, schema in sorted(spec.get("components", {}).get("schemas", {}).items()):
        rows.extend(["", f"## {name}", "", "```json", json.dumps(schema, ensure_ascii=False, indent=2), "```"])
    save(out / "schemas.md", rows)


def database_docs(out):
    writes = {"put": "登録・更新", "remove": "削除", "get": "取得", "rows": "一覧", "row": "取得"}
    usage = defaultdict(set)
    for path in sorted(Path("packages/backend/src").rglob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for func in ast.walk(tree):
            if not isinstance(func, ast.FunctionDef):
                continue
            for call in ast.walk(func):
                if not isinstance(call, ast.Call) or not isinstance(call.func, ast.Attribute) or not call.args:
                    continue
                name = call.func.attr
                owner = ast.unparse(call.func.value)
                if owner.split(".")[-1] == "db" and name in {"document_audit", "indexed_audit", "record_audit"}:
                    for kind, operation in {
                        "document_audit": (("audit", "文書別の索引照会"),),
                        "indexed_audit": (("audit-trace", "要求IDの索引照会"), ("audit", "要求IDの監査照会")),
                        "record_audit": (("audit", "登録"), ("audit-trace", "登録")),
                    }[name]:
                        usage[kind, operation].add(f"`{path.stem}.{func.name}`")
                    continue
                if name == "row" and owner not in {"self", "self.wiki"}:
                    continue
                if name != "row" and owner.split(".")[-1] != "db":
                    continue
                key = call.args[0]
                if name in writes and isinstance(key, ast.Constant) and isinstance(key.value, str):
                    usage[key.value, writes[name]].add(f"`{path.stem}.{func.name}`")
    save(
        out / "database.md",
        ["# データベース定義", "", "```sql", SCHEMA.strip(), "```", "", "[レコード種別ごとの読み書き](crud.md)"],
    )
    rows = [
        "# レコード種別ごとの読み書き",
        "",
        "バックエンドがレコード種別を指定する呼び出し箇所を示す。",
        "",
        "| 種別 | 操作 | 呼び出し元 |",
        "| --- | --- | --- |",
    ]
    for (kind, action), callers in sorted(usage.items()):
        rows.append(f"| `{kind}` | {action} | {', '.join(sorted(callers))} |")
    from packages.tools.testing.storage_inventory import report_rows

    save(out / "crud.md", [*rows, *report_rows()])


def infra_docs(out, template, capacity=None):
    rows = ["# AWS構成", "", "| 論理ID | リソース種別 |", "| --- | --- |"]
    details = []
    fields = {
        "Runtime",
        "Handler",
        "MemorySize",
        "Timeout",
        "Architectures",
        "ProtocolType",
        "RouteKey",
        "AuthorizationType",
        "VisibilityTimeout",
        "MessageRetentionPeriod",
        "BatchSize",
        "PriceClass",
        "BillingMode",
        "DeletionProtectionEnabled",
        "LoggingConfig",
        "FunctionVersion",
        "RetentionInDays",
        "ReservedConcurrentExecutions",
    }
    for key, resource in sorted(template["Resources"].items()):
        rows.append(f"| `{key}` | `{resource['Type']}` |")
        settings = {k: v for k, v in sorted(resource.get("Properties", {}).items()) if k in fields}
        if settings:
            details.extend(
                ["", f"### {key}", "", "```json", json.dumps(settings, ensure_ascii=False, indent=2), "```"]
            )
    storage = [
        "# S3の用途と保護条件",
        "",
        "添付はAPIで要求ごとに認可します。取消が確定した後の新規取得は拒否します。",
        "",
    ]
    for key, resource in sorted(template["Resources"].items()):
        if resource["Type"] not in {"AWS::S3::Bucket", "AWS::S3::BucketPolicy"}:
            continue
        props = resource.get("Properties", {})
        selected = {
            k: v
            for k, v in props.items()
            if k in {"Bucket", "BucketEncryption", "PublicAccessBlockConfiguration", "PolicyDocument"}
        }
        storage.extend(
            [
                f"## {key}",
                "",
                "```json",
                json.dumps(selected, ensure_ascii=False, indent=2, sort_keys=True),
                "```",
                "",
            ]
        )
    save(out / "storage-protection.md", storage)
    from packages.tools.ci.account_capacity import RESERVE, RESOURCE, SHARED, projection
    from packages.tools.ci.capacity import LAMBDA_LAYER_LIMIT, LAMBDA_LIMIT, OFFICIAL_LIMITS, events, inventory

    measured = []
    if capacity:
        measured = [
            "",
            "## 配布した関数・レイヤーの展開後サイズ",
            "",
            "| 論理ID | 関数（バイト） | レイヤー（バイト） | 合計（バイト） | サイズ余裕 | 付属レイヤー数 | レイヤー数余裕 |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
        ]
        for name, item in sorted(capacity["measurements"]["functions"].items()):
            measured.append(
                f"| `{name}` | {item['code']} | {item['total'] - item['code']} | {item['total']} | {LAMBDA_LIMIT - item['total']} | {len(item['layers'])} | {LAMBDA_LAYER_LIMIT - len(item['layers'])} |"
            )
        sample = projection(1000, 300, capacity["reserved_concurrency"])
        measured.extend(
            (
                "",
                f"予約同時実行の設定合計：{capacity['reserved_concurrency']}。需要やアカウント固有の実測ではありません。",
                capacity["account"]["reason"],
                "",
                "## 予約同時実行の確認方法",
                "",
                f"[アカウントの設定]({RESOURCE})から未予約枠を読み、[共用する{SHARED}枠]({RESERVE})を引いてから"
                "今回の予約設定を追加する。既存の予約の解放は見込まない。",
                f"合成例では割当{sample['quota']}、予約済み{sample['already_reserved']}、追加可能数{sample['available_for_new_reservations']}、"
                f"設定追加後の残量{sample['remaining']}。この例の数値はアカウントの実測欄には使用しない。",
                "手動照会の入力と保存先は開発者向け手順に掲載する。",
                "",
                "[同じ合成元の容量証跡](capacity.json)",
            )
        )
    save(
        out / "infrastructure.md",
        [
            *rows,
            *inventory(template, OFFICIAL_LIMITS, capacity["observations"] if capacity else None),
            *measured,
            *events(template),
            "",
            "## 主要な設定値",
            "設定値は合成したCloudFormationの選択した項目です。メモリ・タイムアウト・保持期間などは配備設定で、運用実績やアカウント割当を意味しません。管理タグは構成要素の一覧で確認します。",
            *details,
        ],
    )


def package_dependencies():
    packages = Path(__file__).resolve().parents[1]
    dependencies = set()
    for package in packages.iterdir():
        for module in (package / "src").rglob("*.py"):
            for node in ast.walk(ast.parse(module.read_text(encoding="utf-8"))):
                names = (
                    [a.name for a in node.names]
                    if isinstance(node, ast.Import)
                    else [node.module or ""]
                    if isinstance(node, ast.ImportFrom)
                    else []
                )
                for name in names:
                    bits = name.split(".")
                    if len(bits) > 1 and bits[0] == "packages" and bits[1] != package.name:
                        dependencies.add((package.name, bits[1]))
    return dependencies


LAYOUT_ROLES = {
    "agent": ("検索・根拠選択", "認可済みの根拠を受け取る。永続化から分離するため。"),
    "backend": ("HTTP・業務・認可", "受付を薄くし、業務・入出力・認可を独立した変更範囲にする。"),
    "database": ("永続化・移行", "物理SQLと業務判断を混ぜず、変更の副作用を追えるようにする。"),
    "frontend": ("画面・操作・通信", "画面・操作・通信・起動を分離し、DBへ直接依存させない。"),
    "infra": ("CDK・配備構成", "実行入口と資源の論理IDを保ち、業務コードから構成を分離する。"),
    "model": ("共通規則・独立推論", "業務規則を共有し、独立した推論Lambdaのlockを維持する。"),
    "tools": ("設計・品質・配布", "正本から生成し、業務実行物と検証実行物を混同しない。"),
}
LAYOUT_EXCLUDED = {"__pycache__", "vendor", "dist", ".venv", "build", "cdk.out", ".pytest_cache"}


def layout_python(root, directory):
    paths = []
    for path in sorted((root / directory).rglob("*.py")):
        relative = path.relative_to(root)
        if LAYOUT_EXCLUDED.intersection(relative.parts):
            continue
        if path.is_symlink() or any(parent.is_symlink() for parent in path.parents if parent != root.parent):
            raise ValueError(f"配置正本にリンクがあります: {relative}")
        paths.append(relative)
    return paths


def lambda_layout(root):
    """配布ビルドで実際に走査するパッケージ集合を読み取り、別台帳を作らない。"""
    source = ast.parse((root / "packages/tools/build_lambda.py").read_text(encoding="utf-8"))
    loops = [
        node.iter
        for node in ast.walk(source)
        if isinstance(node, ast.For) and isinstance(node.target, ast.Name) and node.target.id == "part"
    ]
    if len(loops) != 1 or not isinstance(loops[0], ast.Tuple):
        raise ValueError("Lambda配布の正本集合を解決できません。")
    names = ast.literal_eval(loops[0])
    if (
        not names
        or len(names) != len(set(names))
        or any(name not in LAYOUT_ROLES or not (root / "packages" / name / "src").is_dir() for name in names)
    ):
        raise ValueError("Lambda配布の正本集合が不足または重複しています。")
    return tuple(Path("packages") / name / "src" for name in names)


def layout_imports(root, path, modules, browser):
    """静的に同定できる直接依存だけを記録する。動的／間接実行を推定しない。"""
    name = ".".join(path.with_suffix("").parts)
    package = name.rpartition(".")[0]
    if path.name == "__init__.py":
        package = name.removesuffix(".__init__")
    result = set()
    for node in ast.walk(ast.parse((root / path).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            candidates = [item.name for item in node.names]
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            if node.level:
                base = resolve_name("." * node.level + base, package)
            candidates = [base, *(base + "." + item.name for item in node.names)]
        else:
            continue
        for candidate in candidates:
            if candidate in modules:
                result.add(modules[candidate])
            elif path.is_relative_to(Path("packages/frontend/src/web_app")) and candidate in browser:
                result.add(browser[candidate])
    return result


def layout_inventory(root):
    """実ファイル・実配布宣言・直接参照を一つの現状表へ集約する。"""
    from packages.tools.build_frontend import python_sources

    actual = {p.name for p in (root / "packages").iterdir() if p.is_dir() and not p.name.startswith((".", "_"))}
    if actual != LAYOUT_ROLES.keys():
        raise ValueError(f"責務の未登録または欠落: {sorted(actual ^ LAYOUT_ROLES.keys())}")
    paths = layout_python(root, "packages")
    if {path.parts[1] for path in paths} != actual:
        raise ValueError("実体のないパッケージまたはソース欠落")
    modules = {".".join(path.with_suffix("").parts).removesuffix(".__init__"): path for path in paths}
    source = Path("packages/frontend/src/web_app")
    browser = {
        ".".join(path.relative_to(source).with_suffix("").parts).removesuffix(".__init__"): path
        for path in paths
        if path.is_relative_to(source)
    }
    web = {path.relative_to(root): name for name, path in python_sources(root).items()}
    runtime = lambda_layout(root)
    direct_tests = defaultdict(set)
    from packages.tools.ci.suite_layout import in_tests

    for path in [*layout_python(root, "tests"), *(item for item in paths if in_tests(item.as_posix()))]:
        if path.name.startswith("test_"):
            for target in layout_imports(root, path, modules, browser):
                direct_tests[target].add(path)
    rows = []
    for path in paths:
        delivery = []
        if in_tests(path.as_posix()):
            delivery.append("パッケージ単体試験（配布対象外）")
        if any(path.is_relative_to(parent) for parent in runtime):
            delivery.append("業務Lambda:" + path.as_posix())
        if path in web:
            delivery.append("Web:" + web[path])
        if path == Path("packages/model/encoder/handler.py"):
            delivery.append("独立推論Lambda:handler.py")
        if path.is_relative_to(Path("packages/tools/ci/cognito")):
            delivery.append("認証補助Lambda:" + path.relative_to("packages/tools/ci/cognito").as_posix())
        rows.append(
            (
                path.as_posix(),
                path.parts[1],
                tuple(delivery) or ("開発・構成（業務配布対象外）",),
                tuple(sorted(item.as_posix() for item in layout_imports(root, path, modules, browser))),
                tuple(sorted(item.as_posix() for item in direct_tests[path])),
            )
        )
    return rows


def layer_inventory(rows, root):
    from packages.infra.approval_graph_floor import reader_sources

    roles = {
        "packages/backend/src": {
            "apis": "業務別のHTTP受付。認証済みの利用者と入力を業務処理に渡す。",
            "responses": "公開応答の形を定義する。保存形式と分ける。",
            "core": "引用の参照権限と版を業務上の根拠に照らして検査する。",
        },
        "packages/frontend/src/web_app": {
            "pages": "表示する業務画面を構成する。",
            "components": "複数の画面が使う部品と操作をまとめる。",
            "actions": "添付や引用、取込の操作を画面から分ける。",
            "apis": "認証状態と通信の境界を管理する。",
            "routing": "URLと画面の遷移先を解決する。",
            "runtime": "画面状態や入力の規則、操作案内を保持する。",
        },
    }
    files = {path for path, *_ in rows}
    readers = set(reader_sources(root))
    if not readers <= files:
        raise ValueError("読取り互換性を守る配布正本が配置表にありません。")
    lines = [
        "## 入口と責務ごとの配置",
        "",
        "業務APIの入口は `api.py`、認証は `authentication.py`、入力契約は `schemas.py` に置く。既存の業務判断と認可は文書・組織などの業務モジュールに置く。",
        "データベースの接続・SQLと排他は `store.py`、版ごとの本文・添付は `objects.py` が扱う。",
        "CDKの入口は `PortalStack`。障害通知・索引キューは `notifications`、配備確認・後片付けは `verification` に分け、同じスタック内で構成する。",
        "画面は `app.py` から起動する。エディターと表計算は配布時の読込先を保ち、ブラウザーと純処理の検査を照合する。",
        "パッケージ内の単体試験は `packages/<名前>/tests`、領域をまたぐ受入・E2Eは `tests` に置く。試験は製品の配布物から除く。",
        "",
        "| 配置 | 担当 | Python正本数 |",
        "| --- | --- | ---: |",
    ]
    for base, areas in roles.items():
        members = defaultdict(list)
        for name in sorted(files):
            if name.startswith(base + "/") and "/" in (key := name.removeprefix(base + "/")):
                members[key.split("/")[0]].append(name)
        if members.keys() != areas.keys():
            raise ValueError(f"責務別の配置が未登録または欠落しています。{sorted(members.keys() ^ areas.keys())}")
        for area, role in areas.items():
            lines.append(f"| `{base}/{area}/` | {role} | {len(members[area])} |")
    lines.extend(
        [
            "",
            "## 並列承認と表計算の読取り互換性",
            "",
            "保存形式と内部依存の次の正本は、配備済みの公開版を切戻し先として保つため、パスと内容を合わせて照合する。",
            "",
            *(f"- `{path}`" for path in sorted(readers)),
        ]
    )
    return lines


def layout_docs(out, root):
    rows = layout_inventory(root)
    lines = [
        "# リポジトリの責務と実配置",
        "",
        "実ファイル、ビルドの配布選択、Pythonの静的直接importから生成した現状棚卸し。",
        "直接参照なしは未テストを意味しない。E2E・形式仕様・間接参照は個々の証跡で確認する。",
        "",
        "| パッケージ | 現在のPython正本数 | 責務 | 分ける理由 |",
        "| --- | ---: | --- | --- |",
    ]
    for owner, (role, reason) in sorted(LAYOUT_ROLES.items()):
        lines.append(f"| {owner} | {sum(row[1] == owner for row in rows)} | {role} | {reason} |")
    lines.extend(
        (
            "",
            *layer_inventory(rows, root),
            "",
            "## 実ソース・配布位置・直接参照",
            "",
            "| 現在の正本 | 配布位置または実行範囲 | 静的直接依存 | 直接参照するPython試験 |",
            "| --- | --- | --- | --- |",
        )
    )

    def formatted(values):
        return "、".join(f"`{value}`" for value in values) or "直接参照なし"

    for path, _, delivery, dependencies, tests in rows:
        lines.append(f"| `{path}` | {formatted(delivery)} | {formatted(dependencies)} | {formatted(tests)} |")
    save(out / "repository-layout.md", lines)


def architecture_docs(out):
    dependencies = package_dependencies()
    rows = [
        "# 業務パッケージ間の依存",
        "",
        "Pythonのインポートから生成した参照関係。",
        "",
        "```mermaid",
        "flowchart TD",
    ]
    rows.extend(f"    {owner} --> {target}" for owner, target in sorted(dependencies))
    save(out / "architecture.md", [*rows, "```"])
    layout_docs(out, Path(__file__).resolve().parents[2])


PUBLIC_MODULES = (
    "agent/src/retrieval.py",
    "backend/src/api.py",
    "backend/src/browser_session.py",
    "backend/src/worker.py",
    "database/src/store.py",
    "frontend/src/web_app/app.py",
    "infra/app.py",
    "model/encoder/handler.py",
    "model/src/decision.py",
    "tools/verify.py",
)


def boundary_docs(out, packages, modules=PUBLIC_MODULES):
    rows = [
        "# 公開モジュールの責務",
        "",
        "配布・業務の入口と設計生成の出典を掲載する。内部補助・生成物・第三者コードは対象外。",
    ]
    for relative in modules:
        module = ast.parse((packages / relative).read_text(encoding="utf-8"))
        description = ast.get_docstring(module) or ""
        match = re.fullmatch(r"([^\n]+)。\n\n入出力：([^\n]+)\n副作用：([^\n]+)", description)
        if not match or not all(re.search(r"[ぁ-んァ-ヶ一-龯]", part) for part in match.groups()):
            raise ValueError(f"公開モジュールの和名・入出力・副作用を記入してください。{relative}")
        title, interface, effect = match.groups()
        rows.extend(["", f"## {title}", "", f"`packages/{relative}`", "", interface, "", f"副作用：{effect}"])
    save(out / "boundaries.md", rows)


def log_dictionary(out):
    from packages.backend.src.event_log import Event, Failure, Operation

    rows = ["# 業務ログ", "", "| 項目 | 和名 | 内容 |", "| --- | --- | --- |"]
    enums = {"operation": Operation, "failure": Failure}
    for key, field in Event.model_fields.items():
        description = field.description + ("（" + "・".join(enums[key]) + "）" if key in enums else "")
        rows.append(f"| `{key}` | {field.title} | {description} |")
    save(out / "log-dictionary.md", rows)
