"""画面上のAPI呼出しをOpenAPI正本に結び、未登録経路を区別する。"""

import ast
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from packages.frontend.src.web_app.routing.navigation import PATHS
from packages.tools.testing import manual_actions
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
    "actions.attachment_download.fetch_attachment": ("文書・編集・承認", "手動取得・提出時再取得"),
    "pages.governance_ui.apply_access": ("文書", "手動送信・別画面"),
    "pages.governance_ui.withdraw_access": ("閲覧申請", "手動送信"),
    "pages.governance_ui.vote_access": ("閲覧申請", "手動送信"),
    "pages.governance_ui.revoke": ("閲覧申請", "手動送信"),
    "pages.governance_ui.save_field": ("メタデータ・承認設定", "手動送信"),
    "pages.governance_ui.save_policy": ("メタデータ・承認設定", "手動送信"),
    "pages.reader.fill_cover": ("文書", "表紙の自動読込"),
    "actions.reader_ai.ask_reader": ("文書", "手動送信"),
    "actions.reader_ai.recheck_reader_citations": ("文書", "質問後に表示する会話の引用版を再認可して読込"),
    "native_export_ui.fresh": ("文書", "公開表の出力・印刷前に固定版を再認可して読込"),
    "pages.review_ui.propose": ("レビュー", "手動送信"),
    "pages.review_ui.approve": ("レビュー", "手動送信"),
    "pages.review_ui.load_candidates": ("レビュー", "参照する版の候補再検索"),
    "pages.review_ui.evaluate": ("レビュー", "手動送信"),
    "pages.review_ui.replay": ("レビュー", "手動読込"),
    "components.ui.document_hits": ("文書・全画面の検索欄", "検索・画面遷移中読込"),
    "components.ui.public_document": ("文書", "詳細・引用への遷移時読込"),
    "pages.workspace.created_document": ("編集・承認", "文書作成・Markdown取込の手動送信、確定後は再送しない"),
    "pages.workspace.settings": ("編集・承認", "手動確認・送信"),
    "pages.office_ui.call": ("編集・承認・文書", "Officeの取込、共同編集、公開範囲の確認と版別の出力"),
    "pages.workspace.save": ("編集・承認", "手動送信"),
    "pages.workspace.personal_request": ("編集・承認", "下書きの手動保存と同一要求の再送"),
    "pages.workspace.show_versions": ("編集・承認", "手動読込"),
    "pages.workspace.show_archived_version": ("編集・承認", "公開済み履歴の固定版を明示選択・再読込"),
    "pages.workspace.change_publication": ("編集・承認", "手動送信"),
    "pages.workspace.withdraw_submission": ("編集・承認", "手動送信"),
    "pages.workspace.vote": ("編集・承認", "手動送信"),
    "pages.workspace.try_approval_route": ("編集・承認", "手動確認"),
    "pages.workspace.save_group": ("組織", "手動送信"),
    "pages.workspace.show_roster": ("組織", "手動読込"),
    "pages.workspace.invite_person": ("組織", "手動送信"),
    "pages.workspace.preview_admin_change": ("組織", "手動確認"),
    "pages.workspace.commit_admin_change": ("組織", "手動送信"),
    "pages.workspace.load_profile": ("組織", "手動読込"),
    "pages.workspace.load_profile_contact": ("組織", "本人の確認済み連絡先を手動読込"),
    "pages.workspace.save_profile": ("組織", "手動送信"),
}
# 変数経由のパスや、メソッドとパスが同じ条件を共有する分岐は組合せを明示する。
DYNAMIC = {
    ("app.stats", "'GET'", "path + ('/audit' if detail else '/metrics') + '?' + urlencode(query)"): (
        ("GET", "/api/documents/{key}/audit"),
        ("GET", "/api/documents/{key}/metrics"),
    ),
    ("actions.attachment_download.fetch_attachment", "'GET'", "path"): (
        ("GET", "/api/documents/{key}/attachments/{name}"),
    ),
    ("components.ui.public_document", "'GET'", "'documents/' + key + suffix"): (("GET", "/api/documents/{key}"),),
    ("pages.workspace.save_group", "'PUT' if key else 'POST'", "'groups' + ('/' + key if key else '')"): (
        ("PUT", "/api/groups/{key}"),
        ("POST", "/api/groups"),
    ),
}
DYNAMIC_ASSIGNMENTS = {
    "app.stats": {"path = 'documents/' + row['id']"},
    "actions.attachment_download.fetch_attachment": {
        """path = f"documents/{key}/attachments/{quote(name, safe='')}?workspace={str(work).lower()}" """.strip(),
        """path += '&revision=' + quote(revision, safe='')""",
    },
    "components.ui.public_document": {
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


# request の既知のシグネチャ。省略既定値・位置引数とキーワードの表記差を正規化する。
REQUEST_DEFAULTS = {"method": "'GET'", "data": "None", "binary": "False", "answer_proof": "None", "fresh": "False"}
FORWARDED_REQUEST = {
    ("components.document_editor", "attachment_bytes", "fetch_attachment"),
    ("pages.workspace", "fetch_file", "fetch_attachment"),
    ("pages.workspace", "download", "transfer_attachment"),
    ("actions.attachment_download", "transfer_attachment", "fetch_attachment"),
}


def request_binding(node):
    fields = ("path", *REQUEST_DEFAULTS)
    if len(node.args) > 3 or any(isinstance(arg, ast.Starred) for arg in node.args):
        raise ValueError("request の可変引数は未登録です。")
    supplied = dict(zip(fields, node.args, strict=False))
    for word in node.keywords:
        if word.arg not in fields or word.arg in supplied:
            raise ValueError("request の引数が未登録または重複しています。")
        supplied[word.arg] = word.value
    if "path" not in supplied:
        raise ValueError("request のパスがありません。")
    return [ast.unparse(supplied[k]) if k in supplied else REQUEST_DEFAULTS[k] for k in fields]


def control_context(parents, node):
    """行番号や空白ではなく、呼出しを囲む明示分岐と例外経路を保持する。"""
    result = []
    for parent, child in zip(parents, [*parents[1:], node], strict=True):
        if isinstance(parent, (ast.If, ast.While)):
            branch = "body" if child in parent.body else "else" if child in parent.orelse else "test"
            result.append([type(parent).__name__, branch, ast.unparse(parent.test)])
        elif isinstance(parent, ast.IfExp):
            branch = "body" if child is parent.body else "else" if child is parent.orelse else "test"
            result.append(["IfExp", branch, ast.unparse(parent.test)])
        elif isinstance(parent, (ast.For, ast.AsyncFor)):
            branch = "body" if child in parent.body else "else" if child in parent.orelse else "iter"
            result.append([type(parent).__name__, branch, ast.unparse(parent.target), ast.unparse(parent.iter)])
        elif isinstance(parent, (ast.Try, ast.TryStar)):
            branch = next(
                name for name in ("body", "handlers", "orelse", "finalbody") if child in getattr(parent, name)
            )
            result.append([type(parent).__name__, branch])
        elif isinstance(parent, ast.ExceptHandler):
            result.append(["except", ast.unparse(parent.type) if parent.type else "bare", parent.name or ""])
    return result


def check_request_signature(tree):
    candidates = [n for n in tree.body if isinstance(n, ast.AsyncFunctionDef) and n.name == "request"]
    if len(candidates) != 1:
        raise ValueError("request の実シグネチャが不一致です。")
    args = candidates[0].args
    ordinary = [arg.arg for arg in args.args]
    keywords = [arg.arg for arg in args.kwonlyargs]
    defaults = [ast.unparse(value) for value in args.defaults]
    extras = [ast.unparse(value) if value is not None else None for value in args.kw_defaults]
    if (
        args.posonlyargs
        or args.vararg
        or args.kwarg
        or ordinary != ["path", "method", "data"]
        or keywords != ["binary", "answer_proof", "fresh"]
        or defaults + extras != list(REQUEST_DEFAULTS.values())
    ):
        raise ValueError("request の実シグネチャが不一致です。")


def local_request_bindings(parents, call):
    """呼出し前の直接ローカル代入候補だけを保存する。データフロー証明ではない。"""
    function = next(n for n in reversed(parents) if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)))
    referenced = {
        n.id
        for arg in [*call.args, *(word.value for word in call.keywords)]
        for n in ast.walk(arg)
        if isinstance(n, ast.Name)
    }
    children = list(function.body)
    assignments = []
    while children:
        node = children.pop()
        if (getattr(node, "lineno", 0), getattr(node, "col_offset", 0)) >= (call.lineno, call.col_offset):
            continue
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)):
            continue
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            assignments.append((node, targets))
        children.extend(ast.iter_child_nodes(node))
    locals_ = {
        target.id for _, targets in assignments for target in targets if isinstance(target, ast.Name)
    } & referenced

    def base_name(target):
        while isinstance(target, (ast.Subscript, ast.Attribute)):
            target = target.value
        return target.id if isinstance(target, ast.Name) else None

    return [
        ast.unparse(node)
        for node, targets in sorted(assignments, key=lambda entry: (entry[0].lineno, entry[0].col_offset))
        if any(base_name(t) in locals_ for t in targets)
    ]


def check_request_bindings(module, tree):
    parents = {id(child): parent for parent in ast.walk(tree) for child in ast.iter_child_nodes(parent)}
    if module == "apis.session":
        check_request_signature(tree)

    def scope(node):
        while parent := parents.get(id(node)):
            if isinstance(parent, (ast.FunctionDef, ast.AsyncFunctionDef)):
                return parent.name
            node = parent
        return ""

    def known_import(node):
        # 配布時の通信入口の明示的な参照だけを受け入れる。
        return (
            isinstance(node, ast.ImportFrom)
            and node in tree.body
            and node.module == "apis.session"
            and node.level == 0
        )

    imports = [
        n
        for node in tree.body
        if known_import(node)
        for n in node.names
        if n.name == "request" and n.asname in (None, "request")
    ]
    if len(imports) > 1:
        raise ValueError("request のimportが重複しています。")
    for node in ast.walk(tree):
        if (
            isinstance(node, (ast.Global, ast.Nonlocal))
            and "request" in node.names
            or isinstance(node, (ast.ExceptHandler, ast.MatchAs, ast.MatchStar))
            and node.name == "request"
            or isinstance(node, ast.MatchMapping)
            and node.rest == "request"
        ):
            raise ValueError("request の再束縛は未登録です。")
        if isinstance(node, ast.Import) and any(
            n.name.split(".")[-1] == "session" or n.asname == "request" or n.name.split(".")[0] == "request"
            for n in node.names
        ):
            raise ValueError("session モジュール経由の動的requestは未登録です。")
        if isinstance(node, ast.ImportFrom) and any(
            n.name == "*"
            or (n.name == "request" or n.asname == "request")
            and (not known_import(node) or n.name != "request" or n.asname not in (None, "request"))
            for n in node.names
        ):
            raise ValueError("request の別名・不明なimportは未登録です。")
        if (
            isinstance(node, ast.arg)
            and node.arg == "request"
            and (module, scope(node))
            not in {
                ("actions.attachment_download", "fetch_attachment"),
                ("actions.attachment_download", "transfer_attachment"),
            }
        ):
            raise ValueError("request の引数による再束縛は未登録です。")
        if (
            isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
            and node.name == "request"
            and module != "apis.session"
        ):
            raise ValueError("request の再定義は未登録です。")
        if isinstance(node, ast.Name) and node.id == "request":
            parent = parents.get(id(node))
            direct = isinstance(parent, ast.Call) and parent.func is node
            forward = (
                isinstance(parent, ast.Call)
                and parent.args
                and parent.args[0] is node
                and (module, scope(node), ast.unparse(parent.func)) in FORWARDED_REQUEST
            )
            known_parameter = (module, scope(node)) in {
                ("actions.attachment_download", "fetch_attachment"),
                ("actions.attachment_download", "transfer_attachment"),
            }
            if (
                not isinstance(node.ctx, ast.Load)
                or not (direct or forward)
                or not (known_parameter or len(imports) == 1)
            ):
                raise ValueError(f"request の別名・非呼出し参照が未登録です。{module}:{node.lineno}")


class SourceContracts(Calls):
    """既存画面在庫と同じAST走査順で、完全な呼出式と直接UI起点を収集する。"""

    def __init__(self, path, module, tree):
        super().__init__(path)
        self.module = module
        self.imports = {
            n.asname or n.name: f"{item.module}.{n.name}"
            for item in tree.body
            if isinstance(item, ast.ImportFrom) and item.module
            for n in item.names
        }
        self.contracts = []
        self.triggers = defaultdict(list)

    def visit_Call(self, node):
        name = ast.unparse(node.func)
        context = control_context(self.parents, node)
        if name == "request":
            self.contracts.append([request_binding(node), context, local_request_bindings(self.parents, node)])
        if name in {"button", "perform"} and len(node.args) >= (2 if name == "button" else 1):
            index = 1 if name == "button" else 0
            fn = node.args[index]
            if isinstance(fn, ast.Name):
                owner = self.imports.get(fn.id, f"{self.module}.{fn.id}")
                if owner in OWNERS:
                    # 表示装飾（style等）は対象外。直接の操作名・引数・操作可否条件を保存する。
                    params = [ast.unparse(arg) for i, arg in enumerate(node.args) if i != index]
                    rules = sorted(
                        [word.arg, ast.unparse(word.value)]
                        for word in node.keywords
                        if word.arg in {"validate", "validate_inline", "cancel", "preserve_on_error", "keep_view"}
                    )
                    self.triggers[owner].append([self.module, ".".join(self.stack), name, params, rules, context])
        super().visit_Call(node)


def inventory(spec, root=ROOT, *, source_contract=False):
    links, visited, dynamic_seen, owners_seen, detail_seen = [], set(), set(), set(), set()
    triggers = defaultdict(list)
    for source in sorted(root.rglob("*.py")):
        relative = source.relative_to(root)
        module = ".".join(relative.with_suffix("").parts)
        tree = ast.parse(source.read_text())
        calls = (
            SourceContracts(relative.as_posix(), module, tree) if source_contract else Calls(relative.as_posix())
        )
        if source_contract:
            check_request_bindings(module, tree)
        # 既存APIを増やさない別名・間接呼出しでも画面起点の在庫から漏らさない。
        if any(
            isinstance(node, ast.ImportFrom)
            and node.module == "apis.session"
            and any(name.name == "request" and name.asname not in (None, "request") for name in node.names)
            or isinstance(node, ast.Attribute)
            and ast.unparse(node) in {"session.request", "apis.session.request"}
            for node in ast.walk(tree)
        ):
            raise ValueError(f"画面APIの別名・間接呼出しが未登録です。{source}")
        calls.visit(tree)
        if source_contract:
            for owner, controls in calls.triggers.items():
                triggers[owner].extend(controls)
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
        for index, (location, fn, method, route, data, result, guard) in enumerate(calls.raw_requests):
            owner = module + "." + fn
            if (owner, method, route) in DYNAMIC:
                dynamic_seen.add((owner, method, route))
            for verb, path in routes_for(owner, method, route, spec):
                if owner == "components.ui.visit":
                    if verb != "GET" or path not in VISIT:
                        raise ValueError(f"画面遷移の読込経路が未登録です。{verb} {path}")
                    page, trigger = VISIT[path], "画面遷移時の自動読込"
                elif owner == "components.ui.visit.load_detail":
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
                    + ((calls.contracts[index],) if source_contract else ())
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
    if source_contract:
        return sorted(
            (
                *row,
                sorted(
                    triggers.get(".".join(Path(row[2].rsplit(":", 1)[0]).with_suffix("").parts) + "." + row[3], [])
                ),
            )
            for row in links
        )
    return sorted(links)


# 画面ソースの通信起点を独立分母とする。画面部品の数を機能数として扱わない。
MANUAL_MAP = Path("packages/tools/testing/manual_operation_map.json")
AUTO_OWNERS = {
    "app.start": "初期認証・画面全体の読込。個別の手動API操作ではない。",
    "pages.reader.fill_cover": "文書表示に伴う表紙の自動読込。",
    "components.ui.visit": "画面遷移に伴う読込。通信を個別の手動操作として数えない。",
    "components.ui.visit.load_detail": "詳細への遷移時・作成確定後の自動読込。",
}
SUPPORT_OPERATIONS = {
    "actions.reader_ai.recheck_reader_citations GET /api/catalog": "回答表示前の引用再認可。質問操作の内部読込であり、独立操作ではない。",
    "actions.reader_ai.recheck_reader_citations GET /api/documents": "回答表示前の引用再認可。旧版互換の内部読込であり、独立操作ではない。",
    "pages.workspace.commit_admin_change POST /api/organization-changes/preview": "組織変更失敗時の影響再確認。確定操作の補助通信であり、独立操作ではない。",
}
# 既存実ソースと案内を人が照合した狭い範囲。成功・全役割・全分岐の証明とはしない。
# tuple: 条件、role、guide、観測marker、既存の正規ブラウザーソース、操作の証拠となる式、共有先。
MANUAL_GUIDE_LINKS = {
    "pages.office_ui.call POST /api/documents/{key}/office": (
        "PUB-456",
        "writer",
        "454-office-import",
        "[office-inspection]",
        "office454.cjs",
        'page.waitForResponse(r=>new URL(r.url()).pathname==="/api/documents/"+excel.id+"/office"&&'
        'r.request().method()==="POST"&&r.request().postDataJSON().action==="inspect")',
        None,
    ),
    "app.ask POST /api/answers": (
        "KNOW-037",
        "reader",
        "100-fallback-grounding",
        "[manual-question-fallback-shown]",
        "knowledge_gap100.cjs",
        'page.waitForResponse(r=>new URL(r.url()).pathname==="/api/answers"&&r.request().method()==="POST")',
        None,
    ),
    "components.ui.document_hits POST /api/search": (
        "KNOW-002",
        "reader",
        "100-semantic-search",
        "[manual-semantic-search-shown]",
        "knowledge_gap100.cjs",
        'search.waitForResponse(r=>new URL(r.url()).pathname==="/api/search"&&r.request().method()==="POST")',
        None,
    ),
    "components.ui.public_document GET /api/documents/{key}": (
        "UI-054",
        "reader",
        "157-quote-list-pc",
        "[manual-citation-version-read]",
        "reader_structured_quote157.cjs",
        'page.waitForResponse(r=>new URL(r.url()).pathname==="/api/documents/"+doc.id&&'
        'new URL(r.url()).searchParams.get("revision")===doc.revision&&r.request().method()==="GET")',
        None,
    ),
    "actions.reader_ai.ask_reader POST /api/answers": (
        "UI-054",
        "reader",
        "157-quote-list-pc",
        "[manual-reader-question-doc-scope]",
        "reader_structured_quote157.cjs",
        'page.waitForResponse(r=>new URL(r.url()).pathname==="/api/answers"&&r.request().method()==="POST")',
        "components.ui.public_document GET /api/documents/{key}",
    ),
    "actions.attachment_download.fetch_attachment GET /api/documents/{key}/attachments/{name}": (
        "UI-055",
        "reader",
        "157-quote-attachment-pc",
        "[structured-quote-attachment]",
        "reader_structured_quote157.cjs",
        'page.waitForResponse(r=>new URL(r.url()).pathname==="/api/documents/"+doc.id+"/attachments/"'
        '+encodeURIComponent(attachment)&&r.request().method()==="GET")',
        None,
    ),
    "app.audit_download POST /api/audit-export": (
        "OPS-051",
        "auditor",
        "100-audit-export",
        "[usage-audit-export-file]",
        "usage126.cjs",
        'page.waitForResponse(r=>new URL(r.url()).pathname==="/api/audit-export"&&r.request().method()==="POST")',
        None,
    ),
    "app.audit_search GET /api/audit-records": (
        "OPS-051",
        "auditor",
        "100-audit-export",
        "[usage-audit-export-snapshot]",
        "usage126.cjs",
        'page.waitForResponse(r=>new URL(r.url()).pathname==="/api/audit-records"&&r.request().method()==="GET")',
        "app.audit_download POST /api/audit-export",
    ),
    "pages.workspace.load_profile_contact GET /api/profile": (
        "ACCESS-053",
        "reader",
        "100-profile-contact-open",
        "[profile-contact-read-only]",
        "profile_conflict111.cjs",
        'new URL(r.url()).pathname==="/api/profile" &&\n      new URL(r.url()).searchParams.get("contact")==="true" && r.request().method()==="GET"',
        None,
    ),
    "app.read_notice PUT /api/messages/{key}/read": (
        "OPS-045",
        "reader",
        "100-inquiry-reader-notice",
        "[inquiry-notice-read-still-pending]",
        "inquiry_trace99.cjs",
        'wait(reporter,"PUT","messages/"+notice.id+"/read",200)',
        None,
    ),
    "app.update_ticket POST /api/inquiry-threads/{key}": (
        "OPS-045",
        "reader",
        "100-inquiry-reader-complete",
        "[inquiry-notice-complete-removes-task]",
        "inquiry_trace99.cjs",
        'transition(reporter,"inquiry-confirm332","回答を確認して完了",{action:"確認",expected:3},"完了","reader")',
        None,
    ),
    "app.update_ticket GET /api/inquiry-threads": (
        "OPS-045",
        "reader",
        "100-inquiry-reader-complete",
        "[inquiry-notice-complete-removes-task]",
        "inquiry_trace99.cjs",
        'transition(reporter,"inquiry-confirm332","回答を確認して完了",{action:"確認",expected:3},"完了","reader")',
        "app.update_ticket POST /api/inquiry-threads/{key}",
    ),
}


# 初回の手動・手動起点の補助通信を保持する独立基準。新規起点の追加と既存起点の
# 削除を同時に行っても、台帳の件数一致では成功にしない。意図した削除・契約変更時は
# 受入正本と影響を検討して、この基準も明示的に変更する。自動生成で上書きしない。
MANUAL_BASELINE = {
    "pages.office_ui.call POST /api/documents/{key}/office": (
        "2f7b9a451999a006a2d5737022630d76b509cad7dc3cc3100ec237ab2eb7b7b3",
    ),
    "app.ask POST /api/answers": ("538eb80cfa073ca7697fa069871fe75bd0061d3ca7b94405a8ecd2c75b7bad8e",),
    "app.audit_download POST /api/audit-export": (
        "409a2bb543c6f1c2635648c6b3e46c71211f8c20cccc9166025830641e8cfda4",
    ),
    "app.audit_search GET /api/audit-records": (
        "af896ae8b7f191c51171f121d79773670cf0679a6cb37dc01d6dfd81cc192b29",
    ),
    "app.contact_operations POST /api/activity/{trace}/inquiries": (
        "826d4e335e071f2f8c1429b5294f75e05125376e2a5341c625ac88d4e3afb724",
    ),
    "app.open_messages GET /api/messages": ("a368a4d7ed14326b023a35fbda2bdfcd8af42d4bb92e348c796c573c61506723",),
    "app.preview_message POST /api/bulletins": (
        "2cfeb07fb69f85ea6073acf53b43d0f68bed750401618ab022b45986304b0120",
    ),
    "app.publish_message POST /api/bulletins": (
        "3737207960385ff54079558fcd23ebf4cbdb93a7e2f50488613eeb112269ae4f",
    ),
    "app.read_notice PUT /api/messages/{key}/read": (
        "a83edee9af74491cbccb580e13c791acfb5eae1c2c518e027cb811ff6a1f6ea0",
    ),
    "app.shelf_change PUT /api/shelf/{key}": ("20ab26fc5c87c401e8ecddaf1109547ef03507eb9db6e262339557980b97d015",),
    "app.show_event GET /api/activity/{trace}": (
        "9bbeb90d4efd6f95d9d13bad7daeaaf6a50530bac8fbbec02ca6141e82e15f0e",
    ),
    "app.stats GET /api/documents/{key}/audit": (
        "ad924bb0d6962d06a96a2f651c1bbf0b88295277abe750e73314f0d47677577c",
    ),
    "app.stats GET /api/documents/{key}/metrics": (
        "6e7b96bacefdcb522a7f88a6b27df80079723f307ab2719335832f57f0e340e4",
    ),
    "app.summarize GET /api/usage": ("13d081c5fd4c4fac4f655719c9a85d0370ab01d38353288d36407b2a6d2971b7",),
    "app.update_ticket GET /api/inquiry-threads": (
        "4887f5649319eb972ff0c5dd17f2da9b6488cee75cf5f50f8860daa76f91ab38",
        "4887f5649319eb972ff0c5dd17f2da9b6488cee75cf5f50f8860daa76f91ab38",
    ),
    "app.update_ticket POST /api/inquiry-threads/{key}": (
        "b5513284c2e2538ab7d5f3ce761e9f800c0aebda03c1c38e2e848b61ee12a505",
    ),
    "actions.attachment_download.fetch_attachment GET /api/documents/{key}/attachments/{name}": (
        "434904ead8f591b4331b9bf7774f52a7c6ada5984e9bf40ac5a2021787e7e8a3",
    ),
    "pages.governance_ui.apply_access POST /api/documents/{key}/access-requests": (
        "a9375225d8301b061a5f1450e4de63bdf71c7b8e7f0c25bf1a3c40910532ce32",
    ),
    "pages.governance_ui.revoke POST /api/access-requests/{key}/revocation": (
        "49091f58556ede86ae5886047228a43f89dc8e54c5da36ad0927b7919232d95e",
    ),
    "pages.governance_ui.save_field PUT /api/metadata/{key}": (
        "f0811191fa2fc8370898d35ad64bbf6c4a51c51c069ecb099ea3f198ed123be5",
    ),
    "pages.governance_ui.save_policy PUT /api/approval-policy": (
        "1e26438fb2a461dd63709efb4ec93a8a61e47c207bc23e252fc017b94febc3a3",
    ),
    "pages.governance_ui.vote_access POST /api/access-requests/{key}/votes": (
        "31e0f5b15210c16d400a05d14729e669047c34317da4d8e49df1d933b0d84ea6",
    ),
    "pages.governance_ui.withdraw_access POST /api/access-requests/{key}/withdrawal": (
        "4a383e165174af7e41828987e0cc9a36afb947e8efb32978f4a35ffc4e2aefad",
    ),
    "native_export_ui.fresh GET /api/documents/{key}": (
        "d6ad2305b3b05e0f79b049cf3a66b665436493a387486e4c7d7f26f0c0c16691",
    ),
    "actions.reader_ai.ask_reader POST /api/answers": (
        "288e06504506e4c989db74c39f4bee9b826208969aec53d45c30c8aa8f102c88",
    ),
    "actions.reader_ai.recheck_reader_citations GET /api/catalog": (
        "0992b8ac10cd1ef40d0e6feedcaaae5c3261a6630f23b5c49fea6c680f1321ff",
    ),
    "actions.reader_ai.recheck_reader_citations GET /api/documents": (
        "5487bc899bbc696fe0724f384b2f3bd62f849fb06c381f9a799ced2154a74178",
    ),
    "pages.review_ui.approve POST /api/rules/{key}/approve": (
        "8fc1129a2962262dff862f8201ac20393ef7b3a84d38dd20771b7335246cec24",
    ),
    "pages.review_ui.evaluate POST /api/rules/{key}/reviews": (
        "285cbd155521fd19f30f572af2d1c68fea847fd674f96c34add2a3b5e19e3eab",
    ),
    "pages.review_ui.load_candidates POST /api/search": (
        "231e3722cc27c532689df204cfa8cde7412aaccc7a6bca8bb79ba13823f8cec8",
    ),
    "pages.review_ui.propose POST /api/rules": (
        "3bbab75ef0ccd8f4481aafbf4d6999c1a30fa4f65e693cbf31fe099aa72e5f5b",
    ),
    "pages.review_ui.replay GET /api/reviews/{key}": (
        "050db22be930707e713f4e476ff336aa0886cf6e1a531ec0bb48ee457af279e7",
    ),
    "components.ui.document_hits POST /api/search": (
        "9d9688aa17792329edad4ab46f83030858679d550bd65a670fffbca77069595d",
    ),
    "components.ui.public_document GET /api/documents/{key}": (
        "fc78a2207d1dc834869ebb3a2ba6b7bb5187bb4755942489fca8fd2bc3b40165",
    ),
    "pages.workspace.change_publication POST /api/documents/{key}/publication": (
        "5fd5f566da0bef07f93be6b2b1a3d726288b81fb4386afeeea82f16c26009869",
    ),
    "pages.workspace.commit_admin_change POST /api/organization-changes": (
        "2806da09ad61dbaa485c3bbd51a070aac7a02ddddfee13deacb3adc3e8496b01",
    ),
    "pages.workspace.commit_admin_change POST /api/organization-changes/preview": (
        "7784f0d6527c23b57eacd3e08918ead90f70d4f938ea9a0dea071aaedb32bfd1",
    ),
    "pages.workspace.created_document POST /api/documents": (
        "3b5c0fd2978ea0b14c15952c6cf66a3cff98f0d8c5c2486bcb133bd3ff33927b",
    ),
    "pages.workspace.invite_person POST /api/invitations": (
        "3b76cf965db6835c1a6b31f7cc46e91f15f4a494e55877b0425b00db7ef3ba44",
    ),
    "pages.workspace.load_profile GET /api/profile": (
        "bbe3ca4df21ff70dd66d4bef31bf3ab976b18a200f6d88d6f705e351105add01",
    ),
    "pages.workspace.load_profile_contact GET /api/profile": (
        "bc40a69a85984c44043829c44516ad116be0473a94f52e3daa7fc49c781bd5e6",
    ),
    "pages.workspace.personal_request PUT /api/documents/{key}/personal-draft": (
        "ba9ad636c3dff63457780fa9ff9ca50e5587daa8d7978ffca75003480fc49e36",
    ),
    "pages.workspace.preview_admin_change POST /api/organization-changes/preview": (
        "11f376ab3e5d1bc1c8613fd05cba022d8b17a4911a46299ea674153be26b9ddc",
    ),
    "pages.workspace.save POST /api/documents/{key}/revisions": (
        "2a2a49bcd53d5d5917fe4f90f1f87a4d0f1299cbcdb91be99c06031324e06ecc",
    ),
    "pages.workspace.save_group POST /api/groups": (
        "01ad31f5750036cd9381957952e414880aadc0b14c7336eecc8e8b930098cd12",
    ),
    "pages.workspace.save_group PUT /api/groups/{key}": (
        "49c9afd386b1a5ba8f6e26842d3e95c93cb882eff813052f75bfaf0ef8ab46ff",
    ),
    "pages.workspace.save_profile PUT /api/profile": (
        "2f3018e12ce44e25dee8b0ca7fce5c22278028ffa2722af3c02a7fdd1444c458",
    ),
    "pages.workspace.settings POST /api/documents/{key}/approval-preview": (
        "32132425d18640f8aa222eab408d09fe76c6403eefd1dc1904bc969e0affcc34",
    ),
    "pages.workspace.settings PUT /api/documents/{key}/settings": (
        "93d0ed8072c0de437052bd6fd4a1fee9989f03c9c042d60873d3daee43a2a00f",
    ),
    "pages.workspace.show_archived_version GET /api/documents/{key}/versions/{revision}": (
        "c3259d794ae5fb443be3d12026c97df0a335629fc461dbb38e3ad66464e99537",
    ),
    "pages.workspace.show_roster GET /api/groups/{key}/members": (
        "40814f5a5217aa9e5d2a95ed96532596a0754af4deaf123b2586c36e50f28cc0",
    ),
    "pages.workspace.show_versions GET /api/documents/{key}/versions": (
        "4b18edb7b220b34d5c3902b939ce70ac3848ec736245e2119f04ca349e325321",
    ),
    "pages.workspace.try_approval_route POST /api/documents/{key}/approval-preview": (
        "a8843b323e54125144c27e0735994e8cd1411c7a2ee4c507131aeec511a104a5",
    ),
    "pages.workspace.vote POST /api/documents/{key}/votes": (
        "a5f97e216c1e74e4c6506b250cf7dfbc55f94402ebd9ea5818304a0142c4fd43",
    ),
    "pages.workspace.withdraw_submission POST /api/documents/{key}/withdrawal": (
        "7d8b6f737be27a597a1c0400842ba7e31d2e552f5175d6773b9b5f10f16e998e",
    ),
}


# 旧分母を保ち、完全引数/明示分岐/直接UI起点の固定基準を追加。PRベースの独立レビューが必要。
MANUAL_SOURCE_BASELINE = {
    "pages.office_ui.call POST /api/documents/{key}/office": (
        "7e7884fd4805f79f9743d1f82fac7cdf60a5f43d67075cd9693d2cccb66631b5",
    ),
    "app.ask POST /api/answers": ("0ab824aba5bdc62f780937f45190a62669f6c90fe84394bde74482b7a8e6612f",),
    "app.audit_download POST /api/audit-export": (
        "3d2aac18e61fa3b04bf0edc2fb4280c29c4bd999ae25de4cb5f517c8e7ea1875",
    ),
    "app.audit_search GET /api/audit-records": (
        "1bf8167db8e8d19f19a78cec724bf98f5122f3615169a8f132a7f3e4c29fbbbd",
    ),
    "app.contact_operations POST /api/activity/{trace}/inquiries": (
        "899faf4b5ffdf9e2154d240dbf5d1efb29c3a0d73c58f257db718763002f25f6",
    ),
    "app.open_messages GET /api/messages": ("f5294638721cb2160dc4bc87ac8d1d7c321d8267ffdb80d30d4515b93b027699",),
    "app.preview_message POST /api/bulletins": (
        "64170faa4eb69f51d3d04813fbf25379987546575e6610863732b643a3eaf556",
    ),
    "app.publish_message POST /api/bulletins": (
        "c6c6500334d570e0732646f9d2bf80cf805b41a479343357807c1e042579ae98",
    ),
    "app.read_notice PUT /api/messages/{key}/read": (
        "1dd9aa8fdda1d47c324a47908928d0634aa1c39ac87daa12b96878334664da80",
    ),
    "app.shelf_change PUT /api/shelf/{key}": ("cb787f065baf22efd5eb82c512afae7113e7299540cdc580334c2f4c6a65f04d",),
    "app.show_event GET /api/activity/{trace}": (
        "e98ceb27d27ee1e525f9a13bb4b79b9aec3957700d8426d06e0fe6bdd44bbba0",
    ),
    "app.stats GET /api/documents/{key}/audit": (
        "1499f2a601a794f995270b00fbed20eeb0febd62dcbe92b6b6c29b5d8dae24eb",
    ),
    "app.stats GET /api/documents/{key}/metrics": (
        "8bc23bb9507af090d1ec3887ada1163ff9eddd8772444096722e48df4d72bdb8",
    ),
    "app.summarize GET /api/usage": ("d3ca1d0f631fcf2d730064d89f6a1c2918fa78163c71f789a5728dc7e74b25d2",),
    "app.update_ticket GET /api/inquiry-threads": (
        "8408bb6de0d30b523764397ab1b8984c6492911b89948da662cc8c697239be45",
        "66814a9a5cdafbb705020f8866331e7ee952358f8c2372157a5b15acda82575d",
    ),
    "app.update_ticket POST /api/inquiry-threads/{key}": (
        "f7c5b109b0c1632e8227aa59e3987c6b441b8c8f788da9625ef3fa1a036bdd6b",
    ),
    "actions.attachment_download.fetch_attachment GET /api/documents/{key}/attachments/{name}": (
        "d9db79b09bc71ce343715880c3edefa49b9a4923dc675498145298abd87fc0c3",
    ),
    "pages.governance_ui.apply_access POST /api/documents/{key}/access-requests": (
        "cb7e8f4fc85073bc2dcea099cc6bcf59475ad22de8992c66f36d22d8c42ee121",
    ),
    "pages.governance_ui.revoke POST /api/access-requests/{key}/revocation": (
        "b2e4fdb1bf550021094faedc37e6c19b6d5980180982cc5419f231c963086241",
    ),
    "pages.governance_ui.save_field PUT /api/metadata/{key}": (
        "5a024d337918b5c644bfcf588f99c5ee93469cb0b056d6ea9d3f622cd977a62d",
    ),
    "pages.governance_ui.save_policy PUT /api/approval-policy": (
        "8e86e3c88e4d0b401e3018ec8b18dc5808e8f6d46e8303d00cf98d06906745bd",
    ),
    "pages.governance_ui.vote_access POST /api/access-requests/{key}/votes": (
        "f12bd017c6c8878231437623b8b86549a9eccf4f8c2e82483e4ea86cc18f34a0",
    ),
    "pages.governance_ui.withdraw_access POST /api/access-requests/{key}/withdrawal": (
        "d551ebee97ac5288e0e2034d3081341f97fb2fd9e932d76f70a68b6be70e1a13",
    ),
    "native_export_ui.fresh GET /api/documents/{key}": (
        "aaab04d6d0018471e18fdd996bd7ed98734e7d8d1495e38e09069b1b4c295d8a",
    ),
    "actions.reader_ai.ask_reader POST /api/answers": (
        "5812ebf9530a0c16a7957b52a10a644f112129604471d21e7a59a6644e818be4",
    ),
    "actions.reader_ai.recheck_reader_citations GET /api/catalog": (
        "e9d7a33fb64747f722daa4b0362f6f8c5d6156a8e21c2e0deeeb6f7af89bb51d",
    ),
    "actions.reader_ai.recheck_reader_citations GET /api/documents": (
        "73afe64da3dbcf34a62335b46baaac23d06ba29923cc6ba618bf250a1a4b48ba",
    ),
    "pages.review_ui.approve POST /api/rules/{key}/approve": (
        "1d20d7422967b2c2e2daff14146395690ebb5f992b4ef133c048689742129317",
    ),
    "pages.review_ui.evaluate POST /api/rules/{key}/reviews": (
        "96c4683dc51d128143985ab4127424b54f5581e4cd9e5968c13cdab0b65780c3",
    ),
    "pages.review_ui.load_candidates POST /api/search": (
        "1a0c02ff8c361cd3ccfe0304a547b7d0ef51bb72f99b9ea9d29806e2927572a1",
    ),
    "pages.review_ui.propose POST /api/rules": (
        "9a27ad264556b7a397a57c71af2f38d5866b7b7d197bf03a85623e6f093ffc35",
    ),
    "pages.review_ui.replay GET /api/reviews/{key}": (
        "3dfca5a22b5ae65b0ba7988fe7efad48cfb62200820af6826968167627166c34",
    ),
    "components.ui.document_hits POST /api/search": (
        "6573b4f06a1dfb2bec0bb927e99d9a46de51dc1f648607a070d259babbb05d6e",
    ),
    "components.ui.public_document GET /api/documents/{key}": (
        "f7c2befb571a4937e9695fdafdf8f87a54e19966eed4fba6ccfdcec80b7d0c5c",
    ),
    "pages.workspace.change_publication POST /api/documents/{key}/publication": (
        "18c86dd5c6ac613d9a3b2ca7d6083278fbb009f3dc9302ba8f22a4de63b6f401",
    ),
    "pages.workspace.commit_admin_change POST /api/organization-changes": (
        "ea418e2eff7f5a2cba2dfc7081d30f1feacd24eb39428ed867fe56e8f76e65a2",
    ),
    "pages.workspace.commit_admin_change POST /api/organization-changes/preview": (
        "82731419fe6da0f09c70306faaeb70e457ed01e30445220a405d1e1511550eed",
    ),
    "pages.workspace.created_document POST /api/documents": (
        "b6a2ef6d24b6a23f5a352dc0f88a11be49ce0732400e6bc97276d81530368dcc",
    ),
    "pages.workspace.invite_person POST /api/invitations": (
        "2f7416533b81366e07678407e507c53fc5dc7f5c2d59ef10ae8e2708a109a26b",
    ),
    "pages.workspace.load_profile GET /api/profile": (
        "b36f45db6ecc1d01f61f7d3b0ecab10cf3037bcc546961488c5334c3c20c9b06",
    ),
    "pages.workspace.load_profile_contact GET /api/profile": (
        "10278ef17df7d03b59c92f1abbccaf8bd07c424d0751d1e5dbe24eca9e39f991",
    ),
    "pages.workspace.personal_request PUT /api/documents/{key}/personal-draft": (
        "43ddc81b6ac9d1ac9117cd40c8aee205f30af886f7bc026f7ba4b5fe2950ed45",
    ),
    "pages.workspace.preview_admin_change POST /api/organization-changes/preview": (
        "a21ce3e99ad2e4b457f4f14f3494d6d8dfd637a8b913f8b2b17653f845585a7e",
    ),
    "pages.workspace.save POST /api/documents/{key}/revisions": (
        "866b253901740a458d7b6dd47e1a13fe7da1d1742217e06de3e689d70a67c08e",
    ),
    "pages.workspace.save_group POST /api/groups": (
        "594d0a1669789264bea651daceb8e2f586be90280f086796f33ef2e2df8e2a3f",
    ),
    "pages.workspace.save_group PUT /api/groups/{key}": (
        "46e531af2d1793a90d5e672e9c5e2a2c4a80ac6b6055640cfb95571eb89e33a7",
    ),
    "pages.workspace.save_profile PUT /api/profile": (
        "099eb419cbdeb20cf571b811c2455b8d0d05716dd1d97c48ca232aef7de02fe4",
    ),
    "pages.workspace.settings POST /api/documents/{key}/approval-preview": (
        "624def52edeb36fd195cb8850659fe78fcebfd70f79ab0cb1eda2c9dd6a6ce67",
    ),
    "pages.workspace.settings PUT /api/documents/{key}/settings": (
        "edd3e0ab4f71e5d9594e94ec13c3e1480578beeb4c6d0d15f646c327e295588e",
    ),
    "pages.workspace.show_archived_version GET /api/documents/{key}/versions/{revision}": (
        "939817dcc822e22155cc5038fa8e0971c811de86889227ad0b10e83ba6eebbf5",
    ),
    "pages.workspace.show_roster GET /api/groups/{key}/members": (
        "949e98a8fe0911d511908c161d28076c1c83a5e5208fd435039d9312cfadfbed",
    ),
    "pages.workspace.show_versions GET /api/documents/{key}/versions": (
        "d21ada70ec98b80192267a7d13386c5dbdf1eed4d47cc2473168357bcd312a81",
    ),
    "pages.workspace.try_approval_route POST /api/documents/{key}/approval-preview": (
        "8740d55d39ac266fb947824b00dd3235ad88a9a4bc911cd498149be8c05128f5",
    ),
    "pages.workspace.vote POST /api/documents/{key}/votes": (
        "b1704c4092623117ac93421c9f01d741f88fa67ec2781b71527a4b7e2203e9d2",
    ),
    "pages.workspace.withdraw_submission POST /api/documents/{key}/withdrawal": (
        "70bd24ee750df0f2caf93fe8ceae6674c9d24bf301ca127b72fbe8d69b885dab",
    ),
}


def manual_fingerprint(call):
    return hashlib.sha256(json.dumps(call, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def manual_operations(links):
    """行番号の移動は無視し、同じ既存API・同じ起点の新呼出しや分岐追加も検出する。"""
    result = defaultdict(list)
    for page, trigger, location, function, verb, route, op, permission, value, guard, contract, controls in links:
        module = ".".join(Path(location.rsplit(":", 1)[0]).with_suffix("").parts)
        key = f"{module}.{function} {verb} {route}"
        result[key].append([page, trigger, op, permission, value, guard, contract, controls])
    return {key: sorted(calls) for key, calls in sorted(result.items())}


def manual_status(key):
    if key in manual_actions.BINDINGS:
        return "segment"
    if key == manual_actions.PRECHECK:
        return "precheck"
    if key == manual_actions.ISOLATED:
        return "isolated"
    if key.split(" ", 1)[0] in AUTO_OWNERS:
        return "automatic"
    if key in SUPPORT_OPERATIONS:
        return "support"
    if key in MANUAL_GUIDE_LINKS:
        return "shared" if MANUAL_GUIDE_LINKS[key][-1] else "dedicated"
    return "pending"


def js_tokens(source):
    from packages.tools.ci.history_impact import JS_TOKEN

    return [
        (
            match.lastgroup,
            match.group()[1:-1]
            if match.lastgroup == "string" and match.group()[0] in {"'", '"'}
            else match.group(),
        )
        for match in JS_TOKEN.finditer(source)
        if match.lastgroup != "comment"
    ]


def js_anchor(source, anchor):
    actual, expected = js_tokens(source), js_tokens(anchor)
    return bool(expected) and any(actual[i : i + len(expected)] == expected for i in range(len(actual)))


def js_assertion_marker(source, marker):
    tokens = js_tokens(source)
    for i in range(len(tokens) - 4):
        if (
            tokens[i : i + 2] != [("word", "assert"), ("symbol", ".")]
            or tokens[i + 2][0] != "word"
            or tokens[i + 3] != ("symbol", "(")
        ):
            continue
        depth = 1
        for kind, value in tokens[i + 4 :]:
            if (kind, value) == ("symbol", "("):
                depth += 1
            elif (kind, value) == ("symbol", ")"):
                depth -= 1
                if depth == 0:
                    break
            if kind == "string" and marker in value:
                return True
    return False


def js_guide_capture(source, guide):
    tokens = js_tokens(source)
    return any(
        tokens[i : i + 2] == [("word", "guideCapture"), ("symbol", "(")]
        and tokens[i + 2][0] == "word"
        and tokens[i + 3 : i + 5] == [("symbol", ","), ("string", guide)]
        for i in range(len(tokens) - 4)
    )


def validate_manual_operations(links, declared=None):
    from packages.frontend.src.web_app.routing.navigation import address
    from packages.frontend.src.web_app.runtime.guide import GUIDES
    from packages.tools.ci.guide_traceability import (
        MAP,
        ROLES,
        browser_sources,
        capture_sources,
        load,
        role_screens,
    )
    from packages.tools.testing.inquiry_actions99 import ACTIONS, SCREENS

    operations = manual_operations(links)
    declared = load(MANUAL_MAP) if declared is None else declared
    for key, retained in MANUAL_BASELINE.items():
        if Counter(retained) - Counter(manual_fingerprint(call[:6]) for call in operations.get(key, ())):
            raise ValueError(f"既存の手動通信起点または分岐が失われました。{key}")
    for key, retained in MANUAL_SOURCE_BASELINE.items():
        if Counter(retained) - Counter(manual_fingerprint(call) for call in operations.get(key, ())):
            raise ValueError(f"既存の通信引数・操作起点・制御文脈が変化しました。{key}")
    if set(operations) != set(declared):
        raise ValueError(f"通信起点の案内台帳の欠落・余剰: {sorted(set(operations) ^ set(declared))}")
    if not set(MANUAL_GUIDE_LINKS) | set(SUPPORT_OPERATIONS) <= set(operations):
        raise ValueError("個別案内または補助通信の既存起点が失われました。")
    mapping = load(MAP)
    manifest = mapping["user"]
    real_guides = {
        shot: (role, page, instruction) for role, entries in GUIDES.items() for page, shot, instruction in entries
    }
    guide_steps = load(Path("tests/e2e/guide_followups.json"))
    source_files = browser_sources()["portal"]
    roles = role_screens()
    manual_actions.sources(
        operations, mapping, guide_steps, source_files, load(Path("tests/e2e/native_guide_map.json")), js_tokens
    )
    for key, calls in operations.items():
        expected = {"status": manual_status(key), "calls": calls}
        if declared[key] != expected:
            raise ValueError(f"通信起点・分岐・案内区分が一致しません。{key}")
        if key not in MANUAL_GUIDE_LINKS:
            continue
        cid, role, guide, marker, file, anchor, shared = MANUAL_GUIDE_LINKS[key]
        path = Path("tests/e2e/flows") / file
        source = source_files.get(path, "")
        row = manifest.get(cid, {})
        step = guide_steps.get(guide, ())
        if (
            len(step) != 4
            or step[0] != ROLES[role]
            or step[3] != cid
            or step[2] != address(step[1])
            or real_guides.get(guide) != (step[0], step[1], mapping["manual_steps"].get(guide))
            or guide not in row.get("guide", ())
            or guide not in row.get("screens", ())
            or step[1] not in roles[role].values()
            or not any("・" + step[1] + "・" in "・" + call[0] + "・" for call in calls)
            or not any(location[:2] == [role, PATHS[step[1]]] for location in row.get("locations", ()))
            or ["portal", path.as_posix(), marker] not in row.get("followups", ())
            or not js_anchor(source, anchor)
            or not js_assertion_marker(source, marker)
            or not js_guide_capture(source, guide)
            or path not in capture_sources(source_files, guide)
        ):
            raise ValueError(f"操作・役割・案内・実追試の関連が一致しません。{key}")
        if shared and (
            shared not in MANUAL_GUIDE_LINKS
            or MANUAL_GUIDE_LINKS[shared][:3] != (cid, role, guide)
            or MANUAL_GUIDE_LINKS[shared][-1] is not None
        ):
            raise ValueError(f"共通案内の元操作が一致しません。{key}")
        _, verb, route = key.split(" ", 2)
        if key.startswith("app.update_ticket "):
            # 実通信区間の正本で、同じ案内の確定POSTと後続GETを別起点として照合する。
            if (
                SCREENS["inquiry-confirm332"] != PATHS[step[1]]
                or (verb, route, 200, "") not in ACTIONS["inquiry-confirm332"]
            ):
                raise ValueError(f"共通案内の通信区間が一致しません。{key}")
        elif key == "app.read_notice PUT /api/messages/{key}/read":
            if 'wait(reporter,"PUT","messages/"+notice.id+"/read",200)' not in anchor:
                raise ValueError(f"案内の実API操作が不一致です。{key}")
        elif key == "pages.office_ui.call POST /api/documents/{key}/office":
            if not js_anchor(
                anchor,
                'new URL(r.url()).pathname==="/api/documents/"+excel.id+"/office"&&'
                'r.request().method()==="POST"&&r.request().postDataJSON().action==="inspect"',
            ):
                raise ValueError(f"案内の実API操作が不一致です。{key}")
        elif key == "components.ui.public_document GET /api/documents/{key}":
            # 同じ文書の任意版ではなく、引用で指定された固定版のGETを導く実式を保持する。
            if not js_anchor(
                anchor,
                'new URL(r.url()).pathname==="/api/documents/"+doc.id&&'
                'new URL(r.url()).searchParams.get("revision")===doc.revision&&r.request().method()==="GET"',
            ):
                raise ValueError(f"案内の実API操作が不一致です。{key}")
        elif key == "actions.attachment_download.fetch_attachment GET /api/documents/{key}/attachments/{name}":
            # 別文書、別添付、suffixだけの一致を受領したことにしない。
            if not js_anchor(
                anchor,
                'new URL(r.url()).pathname==="/api/documents/"+doc.id+"/attachments/"'
                '+encodeURIComponent(attachment)&&r.request().method()==="GET"',
            ):
                raise ValueError(f"案内の実API操作が不一致です。{key}")
        elif f'pathname==="{route}"' not in anchor or f'method()==="{verb}"' not in anchor:
            raise ValueError(f"案内の実API操作が不一致です。{key}")
    return declared


def manual_report_rows(links):
    declared = validate_manual_operations(links)
    counts = Counter(row["status"] for row in declared.values())
    manual = len(declared) - counts["automatic"]
    rows = [
        "",
        "### 通信を伴う操作の案内在庫（静的照合）",
        "",
        f"実ソースから導出した手動・手動操作に伴う通信起点：{manual}種類。専用案内 {counts['dedicated']}、共通案内 {counts['shared']}、区間別案内 {counts['segment']}、保存前の確認 {counts['precheck']}、隔離版 {counts['isolated']}、補助通信 {counts['support']}、未確認 {counts['pending']}。別に自動読込 {counts['automatic']}種類。",
        "この分母は同じAPIでも別の起点を別種類とし、同一起点の複数呼出箇所、完全なrequest引数式・直接ローカル代入候補、明示制御文脈、直接button/performの明示起点を保存する。案内との静的な関連であり、全役割・全分岐・実行合格を意味しない。補助通信・自動読込は独立した手動手順の対象外であって検査対象外ではない。変数の全データフロー、間接UI起点、全動的なquery・役割分岐・無通信操作は別途未確認である。固定基準を変更する場合はPRベースとの差分と受入の変更理由を独立レビューする。",
        "",
        "|実ソースの操作|呼出箇所数|区分|案内・未確認事項|",
        "|---|---:|---|---|",
    ]
    for key, entry in declared.items():
        status = entry["status"]
        if status in ("dedicated", "shared"):
            cid, role, guide, marker, _, _, shared = MANUAL_GUIDE_LINKS[key]
            reason = f"{cid} / {role} / {guide} / {marker}" + (f"（共通元：{shared}）" if shared else "")
            reason += "。リンクした代表操作以外の役割・分岐・実行は未確認。"
        elif status == "segment":
            case, guide, _, control = manual_actions.BINDINGS[key]
            reason = f"「{control}」 / {guide} / {case}。実測は下記の手動操作の案内と通信区間を参照。"
        elif status == "precheck":
            reason = "PUB-051 / 105-graph-edit-1280。条件を更新する直前の確認。試行とは別のPOSTと保存内容を照合。"
        elif status == "isolated":
            reason = "[UI-259 / 表の出力・印刷](native-guide-traceability.md)。隔離版で版固定・再認可と失効時の拒否を確認。"
        elif status == "support":
            reason = SUPPORT_OPERATIONS[key]
        elif status == "automatic":
            reason = AUTO_OWNERS[key.split(" ", 1)[0]]
        else:
            reason = "操作・役割・実際の案内と観測点の対応が未確認。"
        label = {
            "dedicated": "専用案内",
            "shared": "共通案内",
            "segment": "区間別案内",
            "precheck": "保存前の確認",
            "isolated": "隔離版の案内",
            "support": "独立手順対象外（補助通信）",
            "automatic": "独立手順対象外（自動読込）",
            "pending": "未確認",
        }[status]
        rows.append(f"|`{key}`|{len(entry['calls'])}|{label}|{reason}|")
    return rows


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
    links = inventory(spec, source_contract=True)
    for page, trigger, location, fn, verb, path, op, permission, result, guard, _, _ in links:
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
            "- 認証画面：apis.session.login・callback・logout は Cognito への遷移と /login/session の登録・削除。OpenAPI業務経路とは区別する。",
            "- 非同期処理・DB移行： [CRUD](crud.md) と [デプロイ構成・AWS処理](infrastructure.md) を参照する。画面クリックを直接の呼出し元としない。",
            "- API直接の全経路と確定物理行・SQLの照合は [受入証跡一覧](evidence.md) の QA-114 を参照する。これは画面操作の実測とは別であり、画面未観測を補完済みとはしない。",
            "- 判定範囲：全通信呼出しの静的対応に対し、画面操作ごとの完全な通信区間照合は QA-046・QA-111・QA-112・QA-124・QA-125・QA-129・QA-131・QA-318・QA-332・QA-334 の個別契約に限る。実際の同版分母・未区間化の経路は次節で区別する。",
        ]
    )
    rows.extend(manual_report_rows(links))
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
