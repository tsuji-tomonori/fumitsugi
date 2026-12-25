"""画面上のAPI呼出しをOpenAPI正本に結び、未登録経路を区別する。"""

import ast
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from packages.frontend.src.web_app.navigation import PATHS
from packages.tools.testing.screen_source import Calls

ROOT = Path("packages/frontend/src/web_app")
ALL = "全画面共通"
# 画面・起点の明示は、現在のURLだけで自動読込を手動操作と誤認しないための契約。
OWNERS = {
    "app.ask": ("質問", "手動送信"),
    "app.show_event": ("操作履歴", "手動読込"),
    "app.contact_operations": ("質問・文書・操作履歴", "手動送信・別画面"),
    "app.update_ticket": ("操作履歴", "手動送信後の再読込"),
    "app.stats": ("閲覧状況", "手動読込"),
    "app.summarize": ("閲覧状況", "手動読込"),
    "app.audit_search": ("閲覧状況・操作履歴", "手動検索・同検索のページ読込"),
    "app.audit_download": ("閲覧状況・操作履歴", "同じ検索票による手動出力"),
    "app.shelf_change": ("文書", "手動送信"),
    "app.open_messages": ("公開通知", "手動読込・復帰時自動読込"),
    "app.read_notice": ("公開通知", "手動送信"),
    "app.preview_message": ("公開通知", "手動確認"),
    "app.publish_message": ("公開通知", "手動送信"),
    "app.start": (ALL, "初期認証・自動読込"),
    "attachment_download.fetch_attachment": ("文書・編集・承認", "手動取得・提出時再取得"),
    "governance_ui.apply_access": ("文書", "手動送信・別画面"),
    "governance_ui.withdraw_access": ("閲覧申請", "手動送信"),
    "governance_ui.vote_access": ("閲覧申請", "手動送信"),
    "governance_ui.revoke": ("閲覧申請", "手動送信"),
    "governance_ui.save_field": ("メタデータ・承認設定", "手動送信"),
    "governance_ui.save_policy": ("メタデータ・承認設定", "手動送信"),
    "reader.fill_cover": ("文書", "表紙の自動読込"),
    "reader_ai.ask_reader": ("文書", "手動送信"),
    "reader_ai.recheck_reader_citations": ("文書", "質問後に表示する会話の引用版を再認可して読込"),
    "native_export_ui.fresh": ("文書", "公開表の出力・印刷前に固定版を再認可して読込"),
    "review_ui.propose": ("レビュー", "手動送信"),
    "review_ui.approve": ("レビュー", "手動送信"),
    "review_ui.load_candidates": ("レビュー", "参照する版の候補再検索"),
    "review_ui.evaluate": ("レビュー", "手動送信"),
    "review_ui.replay": ("レビュー", "手動読込"),
    "ui.document_hits": ("文書・全画面の検索欄", "検索・画面遷移中読込"),
    "ui.public_document": ("文書", "詳細・引用への遷移時読込"),
    "workspace.created_document": ("編集・承認", "文書作成・Markdown取込の手動送信、確定後は再送しない"),
    "workspace.settings": ("編集・承認", "手動確認・送信"),
    "workspace.save": ("編集・承認", "手動送信"),
    "workspace.personal_request": ("編集・承認", "下書きの手動保存と同一要求の再送"),
    "workspace.show_versions": ("編集・承認", "手動読込"),
    "workspace.show_archived_version": ("編集・承認", "公開済み履歴の固定版を明示選択・再読込"),
    "workspace.change_publication": ("編集・承認", "手動送信"),
    "workspace.withdraw_submission": ("編集・承認", "手動送信"),
    "workspace.vote": ("編集・承認", "手動送信"),
    "workspace.try_approval_route": ("編集・承認", "手動確認"),
    "workspace.save_group": ("組織", "手動送信"),
    "workspace.show_roster": ("組織", "手動読込"),
    "workspace.invite_person": ("組織", "手動送信"),
    "workspace.preview_admin_change": ("組織", "手動確認"),
    "workspace.commit_admin_change": ("組織", "手動送信"),
    "workspace.load_profile": ("組織", "手動読込"),
    "workspace.load_profile_contact": ("組織", "本人の確認済み連絡先を手動読込"),
    "workspace.save_profile": ("組織", "手動送信"),
}
# 変数経由のパスや、メソッドとパスが同じ条件を共有する分岐は組合せを明示する。
DYNAMIC = {
    ("app.stats", "'GET'", "path + ('/audit' if detail else '/metrics') + '?' + urlencode(query)"): (
        ("GET", "/api/documents/{key}/audit"),
        ("GET", "/api/documents/{key}/metrics"),
    ),
    ("attachment_download.fetch_attachment", "'GET'", "path"): (
        ("GET", "/api/documents/{key}/attachments/{name}"),
    ),
    ("ui.public_document", "'GET'", "'documents/' + key + suffix"): (("GET", "/api/documents/{key}"),),
    ("workspace.save_group", "'PUT' if key else 'POST'", "'groups' + ('/' + key if key else '')"): (
        ("PUT", "/api/groups/{key}"),
        ("POST", "/api/groups"),
    ),
}
DYNAMIC_ASSIGNMENTS = {
    "app.stats": {"path = 'documents/' + row['id']"},
    "attachment_download.fetch_attachment": {
        """path = f"documents/{key}/attachments/{quote(name, safe='')}?workspace={str(work).lower()}" """.strip(),
        """path += '&revision=' + quote(revision, safe='')""",
    },
    "ui.public_document": {
        """suffix = '?revision=' + params['revision'] if 'revision' in params else ''""",
        """suffix += ('&' if suffix else '?') + 'source=検索'""",
    },
}
NON_SCREEN = {
    (
        "GET",
        "/api/inquiries",
    ): "従来の運営問い合わせ受信API。画面は状態・回答を含む inquiry-threads を利用する。API直接の受入試験を維持。",
}
VISIT = {
    "/api/me": ALL,
    "/api/groups": ALL,
    "/api/documents": "編集・承認・閲覧状況／旧APIの全画面互換",
    "/api/catalog": ALL,
    "/api/shelf": "文書",
    "/api/notices": "公開通知",
    "/api/messages": "公開通知",
    "/api/rules": "レビュー",
    "/api/activity": "操作履歴",
    "/api/inquiry-threads": "操作履歴",
    "/api/access-requests": "閲覧申請・操作履歴",
    "/api/metadata": "組織・メタデータ・承認設定",
    "/api/approval-policy": "メタデータ・承認設定",
}
DETAIL = {
    "/api/documents/{key}",
    "/api/documents/{key}/personal-draft",
}
DETAIL_TRIGGER = "画面遷移時の自動読込・作成確定後に同じ文書を開く復帰"


def symbolic(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        return [a + b for a in symbolic(node.left) for b in symbolic(node.right)]
    if isinstance(node, ast.JoinedStr):
        parts = [""]
        for element in node.values:
            parts = [a + b for a in parts for b in symbolic(element)]
        return parts
    if isinstance(node, ast.IfExp):
        return [*symbolic(node.body), *symbolic(node.orelse)]
    return ["{}"]


def routes_for(owner, method, route, spec):
    if known := DYNAMIC.get((owner, method, route)):
        return known
    verb = ast.literal_eval(method)
    paths = set()
    for value in symbolic(ast.parse(route, mode="eval").body):
        segments = ("/api/" + value.split("?", 1)[0]).split("/")
        choices = [
            path
            for path, methods in spec["paths"].items()
            if verb.lower() in methods
            and len(path.split("/")) == len(segments)
            and all(
                a == b or a == "{}" and re.fullmatch(r"\{\w+\}", b)
                for a, b in zip(segments, path.split("/"), strict=True)
            )
        ]
        if len(choices) != 1:
            raise ValueError(f"画面APIを一意に特定できません。{owner} {method} {route}")
        paths.add((verb, choices[0]))
    return sorted(paths)


def inventory(spec, root=ROOT):
    links, visited, dynamic_seen, owners_seen, detail_seen = [], set(), set(), set(), set()
    for source in sorted(root.rglob("*.py")):
        relative = source.relative_to(root)
        module = ".".join(relative.with_suffix("").parts)
        calls = Calls(relative.as_posix())
        tree = ast.parse(source.read_text())
        # 既存APIを増やさない別名・間接呼出しでも画面起点の在庫から漏らさない。
        if any(
            isinstance(node, ast.ImportFrom)
            and node.module == "session"
            and any(name.name == "request" and name.asname not in (None, "request") for name in node.names)
            or isinstance(node, ast.Attribute)
            and ast.unparse(node) == "session.request"
            for node in ast.walk(tree)
        ):
            raise ValueError(f"画面APIの別名・間接呼出しが未登録です。{source}")
        calls.visit(tree)
        for function in tree.body:
            if not isinstance(function, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            dynamic = DYNAMIC_ASSIGNMENTS.get(module + "." + function.name)
            if dynamic is not None:
                # 動的なパス式の元となる代入も照合し、変数名だけの一致で済ませない。
                assignments = {
                    ast.unparse(item)
                    for item in ast.walk(function)
                    if isinstance(item, (ast.Assign, ast.AugAssign))
                    and (ast.unparse(item).startswith("path ") or ast.unparse(item).startswith("suffix "))
                }
                if assignments != dynamic:
                    raise ValueError(f"動的なAPIパスの構築が変化しました。{source}:{function.lineno}")
        for location, fn, method, route, data, result, guard in calls.raw_requests:
            owner = module + "." + fn
            if (owner, method, route) in DYNAMIC:
                dynamic_seen.add((owner, method, route))
            for verb, path in routes_for(owner, method, route, spec):
                if owner == "ui.visit":
                    if verb != "GET" or path not in VISIT:
                        raise ValueError(f"画面遷移の読込経路が未登録です。{verb} {path}")
                    page, trigger = VISIT[path], "画面遷移時の自動読込"
                elif owner == "ui.visit.load_detail":
                    if verb != "GET" or path not in DETAIL:
                        raise ValueError(f"文書詳細の読込経路が未登録です。{verb} {path}")
                    detail_seen.add(path)
                    page, trigger = "編集・承認", DETAIL_TRIGGER
                else:
                    if owner not in OWNERS:
                        raise ValueError(f"API呼出しの画面と起点が未登録です。{owner}")
                    owners_seen.add(owner)
                    page, trigger = OWNERS[owner]
                operation = spec["paths"][path][verb.lower()]
                if not operation.get("x-fumitsugi-permission"):
                    raise ValueError("権限条件が未登録です。")
                visited.add((verb, path))
                links.append(
                    (
                        page,
                        trigger,
                        location,
                        fn,
                        verb,
                        path,
                        operation["operationId"],
                        operation["x-fumitsugi-permission"],
                        result,
                        guard,
                    )
                )
    routes = {
        (method.upper(), path)
        for path, methods in spec["paths"].items()
        for method, op in methods.items()
        if "operationId" in op
    }
    if (
        routes - visited != set(NON_SCREEN)
        or dynamic_seen != set(DYNAMIC)
        or owners_seen != set(OWNERS)
        or detail_seen != DETAIL
    ):
        raise ValueError(f"画面経路・非画面用途の登録が不一致です。{routes - visited} / {visited - routes}")
    if any(not spec["paths"][path][verb.lower()].get("x-fumitsugi-permission") for verb, path in routes):
        raise ValueError("非画面を含む認可の正本が不足しています。")
    return sorted(links)


def report_rows(spec, events):
    rows = [
        "",
        "## 画面ソースからAPI・認可への逆引き",
        "",
        "画面入口・操作関数・分岐のソースから全OpenAPI経路を分類する。以下は静的な起点であり実行済みを意味しない。",
        "実通信の画面ラベルは遷移開始前の画面を含むため、遷移の到着先と同一とみなさない。",
        "作成確定後の復帰では、同じ文書の詳細・個人下書きを取得してからURLを確定する。通常遷移の自動読込と区別し、復帰で作成要求を再送しない。",
        "",
        "| 画面／入口 | 起点 | ソース | API | 権限 | 応答の使用先 | 分岐 |",
        "|---|---|---|---|---|---|---|",
    ]
    by_route, by_permission = defaultdict(set), defaultdict(set)
    for page, trigger, location, fn, verb, path, op, permission, result, guard in inventory(spec):
        rows.append(
            f"|{page}|{trigger}|{location} {fn}|[{verb} {path}](apis/{op}.md)|{permission}|{result}|{guard}|"
        )
        by_route[(verb, path)].add(page)
        by_permission[permission].add(page)
    rows.extend(
        ["", "### APIから画面起点を探す", "", "| API | コード上の画面起点 | 実通信の成功・失敗 |", "|---|---|---|"]
    )
    known_screens = set(PATHS.values())
    for key, pages in sorted(by_route.items()):
        actual = sorted(
            {
                f"{screen}:{status}"
                for screen, m, p, status, *_ in events
                if (m, p) == key and screen in known_screens
            }
        )
        rows.append(
            f"|{' '.join(key)}|{'、'.join(sorted(pages))}|{'、'.join(actual) if actual else '未実行・画面通信記録なし'}|"
        )
    observed = {(m, p) for screen, m, p, status, *_ in events if screen in known_screens and 200 <= status < 300}
    classified = observed & by_route.keys()
    rows.extend(
        [
            "",
            f"画面起点が明示された成功通信：{len(classified)}/{len(by_route)} API経路。準備要求と画面ラベルのない通信は成功数に含めない。",
            "",
            "### 権限条件から画面起点を探す",
            "",
        ]
    )
    for permission, pages in sorted(by_permission.items()):
        rows.append(f"- {permission}：{'、'.join(sorted(pages))}")
    rows.extend(["", "### 画面に直接結び付かない経路", ""])
    for key, purpose in NON_SCREEN.items():
        rows.append(f"- {' '.join(key)}：{purpose}")
    rows.extend(
        [
            "- 認証画面：session.login・callback・logout は Cognito への遷移と /login/session の登録・削除。OpenAPI業務経路とは区別する。",
            "- 非同期処理・DB移行： [CRUD](crud.md) と [デプロイ構成・AWS処理](infrastructure.md) を参照する。画面クリックを直接の呼出し元としない。",
            "- API直接の全経路と確定物理行・SQLの照合は [受入証跡一覧](evidence.md) の QA-114 を参照する。これは画面操作の実測とは別であり、画面未観測を補完済みとはしない。",
            "- 判定範囲：全通信呼出しの静的対応に対し、画面操作ごとの完全な通信区間照合は QA-046・QA-111・QA-112・QA-124・QA-125・QA-129・QA-131・QA-318・QA-332・QA-334 の個別契約に限る。実際の同版分母・未区間化の経路は次節で区別する。",
        ]
    )
    return rows


STORAGE_CASES = Path("packages/tools/testing/storage_route_cases.json")


def response_items(schema, components, prefix="", ancestors=()):
    """OpenAPIの成功応答の項目名をコード正本から取得する。UIでの利用有無は推定しない。"""
    fields = set()
    if ref := schema.get("$ref"):
        name = ref.removeprefix("#/components/schemas/")
        if name == ref or name not in components:
            raise ValueError("応答スキーマの参照が未登録です。")
        fields.add(prefix + "【" + name + "】")
        if name not in ancestors:
            fields |= response_items(components[name], components, prefix, (*ancestors, name))
    for key, value in schema.get("properties", {}).items():
        item = prefix + key
        fields.add(item)
        fields |= response_items(value, components, item + ".", ancestors)
    if "items" in schema:
        fields |= response_items(schema["items"], components, prefix + "[].", ancestors)
    for variant in (*schema.get("anyOf", ()), *schema.get("oneOf", ()), *schema.get("allOf", ())):
        fields |= response_items(variant, components, prefix, ancestors)
    return fields


PRODUCT_BOUNDARIES = (Path("packages/backend/src"), Path("packages/database/src"), Path("packages/agent/src"))


def aws_boundary_inventory(roots=PRODUCT_BOUNDARIES):
    """製品コードのSDK生成と同変数の呼出しだけを静的抽出し、実AWS到達とは扱わない。"""
    found = []
    for root in roots:
        for path in sorted(root.rglob("*.py")):
            tree = ast.parse(path.read_text())
            parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
            for call in ast.walk(tree):
                if not isinstance(call, ast.Call) or ast.unparse(call.func) != "boto3.client":
                    continue
                if (
                    not call.args
                    or not isinstance(call.args[0], ast.Constant)
                    or type(call.args[0].value) is not str
                ):
                    raise ValueError(f"AWSクライアント種別が動的で未分類です。{path}:{call.lineno}")
                service = call.args[0].value
                cursor = call
                owner = None
                enclosing_class = None
                while cursor in parents:
                    cursor = parents[cursor]
                    if owner is None and isinstance(cursor, (ast.FunctionDef, ast.AsyncFunctionDef)):
                        owner = cursor
                    if isinstance(cursor, ast.ClassDef):
                        enclosing_class = cursor
                        break
                parent = parents.get(call)
                operations = set()
                if isinstance(parent, ast.Attribute) and isinstance(parents.get(parent), ast.Call):
                    operations.add(parent.attr)
                elif isinstance(parent, ast.Assign) and len(parent.targets) == 1:
                    target = ast.unparse(parent.targets[0])
                    scope = enclosing_class if target.startswith("self.") else owner
                    if scope is not None:
                        for use in ast.walk(scope):
                            if isinstance(use, ast.Attribute) and ast.unparse(use.value) == target:
                                operations.add(use.attr)
                if not operations:
                    raise ValueError(f"AWS呼出し先が未分類です。{path}:{call.lineno}")
                found.append(
                    (str(path), call.lineno, owner.name if owner else "module", service, tuple(sorted(operations)))
                )
    return sorted(found)


def route_coverage_rows(spec, events, checks, families, storage_path=STORAGE_CASES, *, require_complete=True):
    """区間成功の全画面経路を必須とし、明示した診断時だけ未到達の索引を返す。"""
    screen_routes = {(row[4], row[5]) for row in inventory(spec)}
    all_routes = screen_routes | set(NON_SCREEN)
    contracts = {}
    rows = [
        "",
        "## 画面操作区間・API応答項目・保存先の全経路索引",
        "",
        "画面区間の正式判定後に生成する。同じ経路の成功でも別画面・別操作・非画面のHTTP単独検査は区間成功へ流用しない。",
        "",
    ]
    for label, actions in families:
        if contracts.keys() & actions.keys():
            raise ValueError("画面区間契約のIDが重複しています。")
        contracts.update(actions)
        rows.append(f"- {label}：{len(actions)}区間、契約要求{sum(sum(v.values()) for v in actions.values())}件。")
    if Counter(row["action"] for row in checks) != Counter(contracts.keys()):
        raise ValueError("画面区間索引の受入証跡が欠落または重複しています。")
    expected = Counter((a, *r) for a, values in contracts.items() for r, n in values.items() for _ in range(n))
    actual = Counter((r[5], *r[1:4], r[6]) for r in events if len(r) == 7)
    if expected != actual:
        raise ValueError("画面区間索引と全通信が不一致です。")
    storage = json.loads(storage_path.read_text())["audit-trace"]
    by_storage = defaultdict(list)
    for case, item in storage.items():
        verb, path, status = item["route"]
        if (verb, path) not in all_routes and (verb, path) not in {("WORKER", "consume"), ("WORKER", "cleanup")}:
            raise ValueError("保存先の契約がAPIまたは非同期用途に結び付きません。")
        by_storage[(verb, path)].append(f"{case}({status}・確定差分{item['changed']}行)")
    if all_routes != set(by_storage) - {("WORKER", "consume"), ("WORKER", "cleanup")}:
        raise ValueError("APIの保存先契約が欠落しています。")
    by_exact = defaultdict(set)
    by_sql = defaultdict(set)
    by_screen = defaultdict(set)
    successful = set()
    for screen, method, path, status, queries, *extra in events:
        route = method, path
        if route not in all_routes:
            raise ValueError("画面区間索引の未登録APIです。")
        if screen in PATHS.values():
            by_screen[route].add(f"{screen}:{status}")
            if extra:
                by_exact[route].add(f"{extra[0]}:{status}")
                by_sql[route].update(queries)
                if 200 <= status < 300:
                    successful.add(route)
    if not successful <= screen_routes:
        raise ValueError("非画面HTTPを画面区間の成功に流用できません。")
    missing = screen_routes - successful
    if require_complete and missing:
        raise ValueError("画面APIの成功区間未確認：" + "、".join(" ".join(route) for route in sorted(missing)))
    rows.extend(
        [
            "",
            f"区間の完全照合で成功した画面API：{len(successful)}/{len(screen_routes)}。残り{len(screen_routes - successful)}経路は成功区間未確認。",
            "正式集約では全画面APIの成功区間を必須とする。診断モードの未区間化の経路は下表で個別に表示する。非画面HTTP・単なる通信記録・保存先の独立契約は成功区間へ加算しない。",
            "成功応答の項目名は[入出力スキーマ](schemas.md)の全プロパティと参照型から取得する。画面が全項目を使用・表示した証拠とは異なる。",
            "確定行は物理表 entries の別契約 QA-114。audit-trace版の合成HTTP契約の期待差分行数を登録名とともに記載する。ordinary版・画面区間の実確定行とは混同しない。",
            "S3・Cognito・Lambda・SQS・DSQL等の実AWS呼出しは合成通信から推定しない。[AWS構成](infrastructure.md)と[受入証跡](evidence.md)の外部境界・非同期処理を参照。",
            "",
            "| API | 成功応答の項目 | 画面通信 | 厳密な区間 | 区間内実SQL | 別HTTP・保存先契約（期待値） |",
            "|---|---|---|---|---|---|",
        ]
    )
    components = spec.get("components", {}).get("schemas", {})
    for method, path in sorted(all_routes):
        route = method, path
        op = spec["paths"][path][method.lower()]
        response = []
        for code, reply in sorted(op["responses"].items()):
            if not code.isdecimal() or not 200 <= int(code) < 300:
                continue
            for media, item in reply.get("content", {}).items():
                fields = response_items(item.get("schema", {}), components)
                response.append(f"{code} {media}: " + ("、".join(sorted(fields)) or "項目なし／単一値"))
        exact = "、".join(sorted(by_exact[route])) or (
            "非画面" if route in NON_SCREEN else "未区間化・完全な成功区間なし"
        )
        if route in screen_routes and route not in successful and by_exact[route]:
            exact += "（成功区間なし）"
        rows.append(
            f"|[{method} {path}](apis/{op['operationId']}.md)|{'；'.join(response) or '本文なし'}|{'、'.join(sorted(by_screen[route])) or '未観測'}|{exact}|{'、'.join(sorted(by_sql[route])) or '区間内SQL未観測／SQLなし'}|{'、'.join(sorted(by_storage[route]))}|"
        )
    for route in [("WORKER", "consume"), ("WORKER", "cleanup")]:
        rows.append(f"- 画面非経由 {' '.join(route)}：{'、'.join(sorted(by_storage[route]))}")
    rows.extend(
        [
            "",
            "### 製品コード内のAWS呼出し箇所（静的抽出）",
            "",
            "|ソース|関数|AWSクライアント|明示された呼出し・メソッド参照|",
            "|---|---|---|---|",
        ]
    )
    for source, line, owner, service, operations in aws_boundary_inventory():
        rows.append(f"|{source}:{line}|{owner}|{service}|{'、'.join(operations)}|")
    rows.append(
        "同じ関数・クラスの変数を使用する呼出しを記録した静的在庫。全経路からサービスへ到達する条件・実AWS成功・クライアントを引き渡す動的経路は別検証であり、合成SQLiteの画面区間を代用しない。"
    )
    return rows
