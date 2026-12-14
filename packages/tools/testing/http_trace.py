"""合成HTTP操作から公開してよい構造と数値だけを記録する。"""

import hashlib
import json
import re
import shlex
from datetime import date
from threading import Lock
from typing import NamedTuple
from urllib.parse import parse_qsl, urlencode

FIELDS = frozenset(
    "title sections text heading data name attachments status revision generation expected sequence accept number votes steps published draft detail id document author kind project query citations editable metadata request_id section total count limit offset page items results members leaders role active answer approved progress groups visible code trace evidence verdict".split()
)
STATES = frozenset(
    (
        "承認待ち",
        "承認済み",
        "取消済み",
        "公開済み",
        "差戻し",
        "引用",
        "根拠不足",
        "未申請",
        "OK",
        "NG",
        "不明",
        "非表示",
    )
)
WITHHELD_STATUS = frozenset({401, 403, 404})
WITHHELD_BODY = "本文非掲載"
VERDICTS = frozenset({"OK", "NG", "根拠不足"})
PERIOD_ROUTES = frozenset({("GET", "/api/usage"), ("POST", "/api/audit-export")})
PERIOD_KEYS = frozenset({"start", "end"})


STATUS_ASSERTION = "observed_status == operation.route[2]"


class Operation(NamedTuple):
    purpose: str
    route: tuple[str, str, int]
    predicate: str
    assertion: str | None = None
    status_assertion: str = STATUS_ASSERTION
    expected_state: tuple[str, int] | None = None
    expected_bytes: int | None = None
    empty_list: bool = False
    readout: tuple[str, int | bool] | None = None

    @property
    def assertions(self):
        return (self.status_assertion, self.assertion or self.predicate)


APPROVE = "/api/rules/{key}/approve"
DOCUMENT = "/api/documents/{key}"
ATTACHMENT = DOCUMENT + "/attachments/{name}"
ACCESS_REQUEST = DOCUMENT + "/access-requests"
REVOKE = "/api/access-requests/{key}/revocation"
CONCURRENT_CASE = "tests/test_http_contracts.py::test_concurrent_update_contract"
STALE_SETTING = 'response.json() == {"detail": "設定が更新されています。"}'
CASE_OPERATIONS = {
    "tests/test_governance.py::test_governance_http": {
        "list-metadata": Operation(
            "属性を追加した後の一覧は既定の 2 件を含めて 3 件である",
            ("GET", "/api/metadata", 200),
            "len(response.json()) == 3",
            readout=("件数", 3),
        ),
        "initial-policy": Operation(
            "変更前の承認経路が初期世代である",
            ("GET", "/api/approval-policy", 200),
            'response.json()["generation"] == 0',
            readout=("世代", 0),
        ),
        "pending-access": Operation(
            "申請者が新たに送った申請は承認待ちである",
            ("GET", "/api/access-requests", 200),
            'response.json()[0]["status"] == "承認待ち"',
            readout=("件数", 1),
        ),
    },
    "tests/test_api.py::test_portal_journey": {
        "auditor": Operation(
            "ログインした監査担当者が自分の権限を確認する",
            ("GET", "/api/me", 200),
            'response.json()["auditor"] is True',
            readout=("監査権限", True),
        ),
        "my-groups": Operation(
            "新規プロジェクトが所属一覧にある",
            ("GET", "/api/groups", 200),
            'response.json()[0]["id"] == g["id"]',
            readout=("件数", 1),
        ),
        "published-documents": Operation(
            "公開した文書が一覧にある",
            ("GET", "/api/documents", 200),
            'response.json()[0]["id"] == d["id"]',
            readout=("件数", 1),
        ),
        "document-metrics": Operation(
            "閲覧、閲覧者、引用をそれぞれ 1 件と数える",
            ("GET", "/api/documents/{key}/metrics", 200),
            'response.json() == {"views": 1, "readers": 1, "citations": 1}',
            readout=("閲覧数", 1),
        ),
        "document-audit": Operation(
            "一連の操作で監査記録が 5 件残る。応答例は先頭 4 件まで",
            ("GET", "/api/documents/{key}/audit", 200),
            "len(response.json()) == 5",
            readout=("件数", 5),
        ),
        "published-notices": Operation(
            "通知が指す版と実際に公開した版が一致する",
            ("GET", "/api/notices", 200),
            'response.json()[0]["revision"] == rev["published"]',
            readout=("件数", 1),
        ),
    },
    "tests/test_governance.py::test_publication_control": {
        "own-draft": Operation(
            "本人だけが保存した下書きの表題を読み戻せる",
            ("GET", "/api/documents/{key}/personal-draft", 200),
            'response.json()["draft"]["title"] == content["title"]',
            readout=("下書き世代", 1),
        ),
        "paused-versions": Operation(
            "掲載停止した文書に現行の公開版がない",
            ("GET", "/api/documents/{key}/versions", 200),
            'response.json()[0]["current"] is False',
            readout=("現行版か", False),
        ),
    },
    "tests/test_governance.py::test_directory_invitation": {
        "invited-member": Operation(
            "招待した人が所属一覧に表示される",
            ("GET", "/api/groups/{key}/members", 200),
            'any(r["name"] == body["name"] for r in response.json())',
            readout=("件数", 2),
        ),
    },
    "tests/test_governance.py::test_inquiry_thread": {
        "unrelated-inquiries": Operation(
            "別の利用者の問い合わせ一覧は空である",
            ("GET", "/api/inquiry-threads", 200),
            "response.json() == []",
            readout=("件数", 0),
        ),
    },
    "tests/test_governance.py::test_personal_notices": {
        "before-send": Operation(
            "送信前の確認だけでは通知一覧に追加されない",
            ("GET", "/api/messages", 200),
            'response.json()["items"] == []',
            readout=("通知件数", 0),
        ),
    },
    "tests/test_governance.py::test_profile_suspension": {
        "first-profile": Operation(
            "一人目のプロフィールの初期世代を確認する",
            ("GET", "/api/profile", 200),
            'response.json()["generation"] == 0',
            readout=("世代", 0),
        ),
        "second-profile": Operation(
            "二人目の初期世代は一人目の保存に影響されない",
            ("GET", "/api/profile", 200),
            'response.json()["generation"] == 0',
            readout=("世代", 0),
        ),
    },
    "tests/test_governance.py::test_personal_shelf": {
        "favorites": Operation(
            "追加したお気に入りが 1 件ある",
            ("GET", "/api/shelf", 200),
            "len(response.json()) == 1",
            readout=("件数", 1),
        ),
    },
    "tests/test_governance.py::test_usage_and_audit_export": {
        "hidden-usage": Operation(
            "集計対象のない利用者には空の一覧を返す",
            ("GET", "/api/usage", 200),
            "response.json() == []",
            readout=("件数", 0),
        ),
    },
    "tests/test_governance.py::test_activity_inquiry_access": {
        "personal-activity": Operation(
            "文書を一度開いた読者の操作履歴が閲覧 1 件であることを確認する",
            ("GET", "/api/activity", 200),
            'len(body) == 1 and body[0]["kind"] == "閲覧"',
        ),
        "activity-detail": Operation(
            "本人の詳細と一覧の履歴が一致する",
            ("GET", "/api/activity/{trace}", 200),
            "response.json() == [event]",
            readout=("件数", 1),
        ),
        "received-inquiry": Operation(
            "運営が取得した受付と送信した受付が一致する",
            ("GET", "/api/inquiries", 200),
            "response.json() == [submitted.json()]",
            readout=("件数", 1),
        ),
    },
    "tests/test_http_contracts.py::test_approval_and_review_contract": {
        "publish-vote": Operation(
            "担当者が申請した版を公開する",
            ("POST", DOCUMENT + "/votes", 200),
            'response.json()["published"] == draft["draft"]',
        ),
        "approve-review-rule": Operation(
            "担当者が引用判定に使う規程を承認する",
            ("POST", APPROVE, 200),
            'response.json()["approved_by"] == "lead"',
        ),
        "create-grounded-review": Operation(
            "公開した版の節を根拠に、規程の確認結果を保存する",
            ("POST", "/api/rules/{key}/reviews", 201),
            '(body["verdict"], evidence["document"], evidence["revision"], evidence["section"]) == ("OK", doc["id"], draft["draft"], 1)',
            'seen == ("OK", doc["id"], draft["draft"], 1)',
        ),
        "read-grounded-review": Operation(
            "保存した判定と引用の出典を読み直し、作成した結果と一致することを確認する",
            ("GET", "/api/reviews/{key}", 200),
            "response.json() == reviewed",
        ),
    },
    CONCURRENT_CASE: {
        "empty-rules": Operation(
            "規程がない状態を照会する", ("GET", "/api/rules", 200), "body == []", "predicate", empty_list=True
        ),
        "metadata-conflict": Operation(
            "古い世代のメタデータ設定を拒む", ("PUT", "/api/metadata/{key}", 409), STALE_SETTING
        ),
        "policy-conflict": Operation(
            "古い世代の承認経路の設定を拒む", ("PUT", "/api/approval-policy", 409), STALE_SETTING
        ),
        "group-conflict": Operation("古い世代の組織変更を拒む", ("PUT", "/api/groups/{key}", 409), STALE_SETTING),
        "document-conflict": Operation(
            "古い世代の文書設定を拒む",
            ("PUT", DOCUMENT + "/settings", 409),
            'response.json() == {"detail": "文書の設定が更新されています。"}',
        ),
        "rule-approve": Operation(
            "現在の規程を承認する", ("POST", APPROVE, 200), 'body.get("approved_by") == fixture_actor', "predicate"
        ),
        "rule-conflict": Operation(
            "同じ規程の再承認が競合で拒否されることを確認する",
            ("POST", APPROVE, 409),
            'response.json() == {"detail": "この規程は承認済みです。"}',
        ),
        "vote-conflict": Operation(
            "古い承認状態に基づく投票を拒む",
            ("POST", DOCUMENT + "/votes", 409),
            'response.json() == {"detail": "承認状態が変わりました。"}',
        ),
    },
    "tests/test_http_contracts.py::test_openapi_boundaries": {
        "publish-valid-revision": Operation(
            "上限内の題名と合成添付を含む版を保存し、版番号が進むことを確認する",
            ("POST", DOCUMENT + "/revisions", 201),
            'body["sequence"] == doc["sequence"] + 1 and bool(body["published"])',
        ),
        "download-original-attachment": Operation(
            "保存した合成添付を受け取り、元の内容とキャッシュ・ダウンロード指定を照合する",
            ("GET", ATTACHMENT, 200),
            "seen == expected_attachment",
            expected_bytes=3,
        ),
    },
    "tests/test_governance.py::test_revoke_document_access": {
        "access-request": Operation(
            "読者が初めて閲覧を申請する",
            ("POST", ACCESS_REQUEST, 201),
            '(body.get("status"), body.get("generation")) == ("承認待ち", 1)',
            expected_state=("承認待ち", 1),
        ),
        "access-grant": Operation(
            "承認者が読者の閲覧を許可する",
            ("POST", "/api/access-requests/{key}/votes", 200),
            '(body.get("status"), body.get("generation")) == ("承認済み", row["generation"] + 1)',
            expected_state=("承認済み", 2),
        ),
        "access-read": Operation(
            "承認された読者が対象の文書を開く",
            ("GET", DOCUMENT, 200),
            'response.json().get("title") == fixture_title',
        ),
        "access-download": Operation(
            "承認された読者が対象の添付の元のバイト列を取得する",
            ("GET", ATTACHMENT, 200),
            "response.content == fixture_attachment",
            expected_bytes=35,
        ),
        "access-outsider": Operation(
            "権限外の利用者による取消を拒否する",
            ("POST", REVOKE, 403),
            'set(response.json()) == {"detail"}',
        ),
        "access-revoke": Operation(
            "部署リーダーが現在の世代の閲覧承認を取り消す",
            ("POST", REVOKE, 200),
            '(body.get("status"), body.get("generation")) == ("取消済み", granted["generation"] + 1)',
            expected_state=("取消済み", 3),
        ),
        "access-read-denied": Operation(
            "取消後は同じ読者が同じ文書を開けない",
            ("GET", DOCUMENT, 404),
            'set(response.json()) == {"detail"}',
        ),
        "access-download-denied": Operation(
            "取消後は同じ読者が同じ添付を取得できない",
            ("GET", ATTACHMENT, 404),
            'set(response.json()) == {"detail"}',
        ),
        "access-search-empty": Operation(
            "取消後は対象の文書が同じ読者の検索結果にない",
            ("POST", "/api/search", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "access-reapply": Operation(
            "読者が新しい世代で閲覧を再申請する",
            ("POST", ACCESS_REQUEST, 201),
            '(body.get("status"), body.get("generation")) == ("承認待ち", revoked["generation"] + 1)',
            expected_state=("承認待ち", 4),
        ),
    },
}
BOUNDARY_CASES = {
    "test_login_required": (
        401,
        "ログインしていない利用者に本人確認を求める",
        'response.json()["detail"] == "ログインが必要です。"',
    ),
    "test_invalid_body": (
        422,
        "定義外の合成入力を拒否し、本文のどの項目に問題があるかを示す",
        'any(error["loc"] == ["body", "unexpected"] for error in response.json()["detail"])',
    ),
}
BOUNDARY_NODE = re.compile(
    r"tests/test_http_contracts\.py::(?P<case>test_login_required|test_invalid_body)"
    r"\[(?P<method>GET|POST|PUT|DELETE|PATCH)-(?P<path>/api/[a-zA-Z0-9_/{}/.-]+)\]"
)
HTTP_ASSERTION = re.compile(r"L[0-9]+ (.+) → true \[HTTP ([1-9][0-9]*)\]")


def boundary_operations(node):
    if not (match := BOUNDARY_NODE.fullmatch(node or "")):
        return {}
    status, purpose, predicate = BOUNDARY_CASES[match["case"]]
    route = match["method"], match["path"], status
    return {"boundary": Operation(purpose, route, predicate, status_assertion=f"response.status_code == {status}")}


def case_operations(node):
    return CASE_OPERATIONS.get(node) or boundary_operations(node)


def digest(trace_text):
    return hashlib.sha256(trace_text.encode()).hexdigest()


def operation_assertions(values, traces, observations):
    receipts = [json.loads(value) for value in values.get("http_assertion", [])]
    executed = {}
    for line in observations:
        if match := HTTP_ASSERTION.fullmatch(line):
            expression, number = match.groups()
            executed.setdefault(int(number), []).append(expression)
    (node,) = values.get("nodeid", []) or (None,)
    operations = case_operations(node)
    if not operations:
        if receipts or executed:
            raise ValueError("操作別の検査を別ケースに掲載できません。")
        return {}
    if "boundary" in operations and len(traces) != 1:
        raise ValueError("操作別の境界検査には実測応答が一つ必要です。")
    if not all(
        isinstance(item, dict) and set(item) == {"key", "number", "digest", "status", "predicate", "assertions"}
        for item in receipts
    ) or [item["key"] for item in receipts] != list(operations):
        raise ValueError("操作別に実行した検査式が不足または重複しています。")
    matched = {}
    previous = 0
    for item in receipts:
        operation = operations[item["key"]]
        number = item["number"]
        if (
            type(number) is not int
            or not previous < number <= len(traces)
            or digest(traces[number - 1]) != item["digest"]
            or json.loads(traces[number - 1])["route"] != list(operation.route)
            or type(item["status"]) is not int
            or item["status"] != operation.route[2]
            or item["predicate"] is not True
            or item["assertions"] != list(operation.assertions)
            or executed.get(number) != item["assertions"]
        ):
            raise ValueError("操作別の検査式と実測応答が一致しません。")
        previous = number
        matched[number] = (operation, item)
    if executed.keys() != matched.keys():
        raise ValueError("操作別に実行した検査式と応答の数が一致しません。")
    return matched


def safe(value, key=""):
    if isinstance(value, dict):
        return {name: safe(v, name) for name, v in value.items() if name in FIELDS}
    if isinstance(value, list):
        return [safe(v, key) for v in value[:4]]
    if value is None or isinstance(value, bool):
        return value
    if (
        key
        in {"sequence", "expected", "generation", "number", "section", "total", "count", "limit", "offset", "page"}
        and type(value) is int
        and 0 <= value < 10**8
    ):
        return value
    if key == "status" and isinstance(value, str) and value in STATES:
        return value
    if key == "verdict" and isinstance(value, str) and value in VERDICTS:
        return value
    return "非表示"


def payload(raw):
    if not raw:
        return "空"
    try:
        return safe(json.loads(raw))
    except ValueError, UnicodeError:
        return "非JSON"


def is_day(value):
    if not isinstance(value, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        return False
    try:
        date.fromisoformat(value)
    except ValueError:
        return False
    return True


def period_query(route, raw):
    """合成試験の期間指定だけを残し、検索語・識別子・任意の入力は記録しない。"""
    if tuple(route[:2]) not in PERIOD_ROUTES or route[2] in WITHHELD_STATUS or not raw:
        return {}
    try:
        fields = dict(parse_qsl(raw.decode("ascii"), keep_blank_values=True, max_num_fields=64))
    except ValueError:
        return {}
    return {key: value for key, value in fields.items() if key in PERIOD_KEYS and is_day(value)}


def read_measurement(path, body):
    """掲載用に切り詰める前の配列長、または指定した真偽値・数値だけを取り出す。"""
    if path == DOCUMENT + "/audit":
        return len(body)
    if path == DOCUMENT + "/versions":
        return body[0]["current"] if body else None
    if path == DOCUMENT + "/metrics":
        return body["views"]
    return body["auditor"]


def check_readout(operation, data):
    label, expected = operation.readout
    body = data["output"]
    if label == "件数":
        if not isinstance(body, list):
            raise ValueError("一覧の形式が違います。")
        actual = data.get("measurement") if operation.route[1] == DOCUMENT + "/audit" else len(body)
        if type(actual) is not int or min(actual, 4) != len(body):
            raise ValueError("一覧の件数と掲載した項目が一致しません。")
    elif label == "通知件数":
        actual = len(body["items"])
    elif label == "世代":
        actual = body["generation"]
    elif label == "下書き世代":
        actual = body["draft"]["generation"]
    else:
        actual = data.get("measurement")
    if type(actual) is not type(expected) or actual != expected:
        raise ValueError("照会結果の要約が期待値と一致しません。")
    return f"- {label}：期待 {expected} ／ 実測 {actual}"


MEASURED_READS = frozenset(("/api/me", DOCUMENT + "/audit", DOCUMENT + "/versions", DOCUMENT + "/metrics"))


def trace(number, route, request, response, binary, *, query=b""):
    if route[2] in WITHHELD_STATUS:
        body = WITHHELD_BODY
    else:
        body = f"添付 {len(response)} bytes" if binary else payload(response)
    record = dict(number=number, route=route, input=payload(request), output=body)
    method, path, status = route
    if method == "GET" and status == 200 and path in MEASURED_READS:
        value = read_measurement(path, json.loads(response))
        if type(value) is bool or (type(value) is int and 0 <= value < 10**8):
            record["measurement"] = value
    if (method, path, status) == ("GET", "/api/shelf", 200) and parse_qsl(query.decode("ascii")) == [
        ("kind", "お気に入り")
    ]:
        record["favorites"] = True
    if period := period_query(route, query):
        record["period"] = period
    return json.dumps(record, ensure_ascii=False, sort_keys=True)


def observe(app, properties):
    completed = 0
    lock = Lock()

    async def observed(scope, receive, send):
        nonlocal completed
        raw = bytearray()
        response = bytearray()
        info = None

        async def incoming():
            message = await receive()
            raw.extend(message.get("body", b""))
            return message

        async def record(message):
            nonlocal info
            if message["type"] == "http.response.start" and (route := scope.get("route")):
                info = [scope["method"], route.path_format, message["status"]]
            if message["type"] == "http.response.body" and info and info[2] not in WITHHELD_STATUS:
                response.extend(message.get("body", b""))
            await send(message)

        await app(scope, incoming, record)
        if info:
            method, path, status = info
            binary = "/attachments/" in path and status == 200
            with lock:
                completed += 1
                properties.extend(
                    [
                        ("http_response", json.dumps(info)),
                        ("observation", f"{method} {path} → HTTP {status}"),
                        (
                            "http_trace",
                            trace(completed, info, raw, response, binary, query=scope.get("query_string", b"")),
                        ),
                    ]
                )

    return observed


def render(values, observations):
    requests = values.get("http_response", [])
    traces = values.get("http_trace", [])
    matched = operation_assertions(values, traces, observations)
    if not requests and not traces:
        return []
    if len(requests) != len(traces) or not any(re.match(r"L\d+ .+ → ", line) for line in observations):
        raise ValueError("実行した検査式かHTTP実測がありません。")
    result = [
        "#### 通信記録",
        "合成試験の応答完了順に記載。認証は試験環境で設定し、波括弧のIDと非表示の値は合成データに置き換える。",
        "クエリは利用集計・監査明細の日付と検査したお気に入りの種別だけを掲載する。他の条件が必要な操作には合成値を補う。",
    ]
    for n, (request, item) in enumerate(zip(requests, traces, strict=True), 1):
        method, path, status = json.loads(request)
        data = json.loads(item)
        if (
            data["number"] != n
            or data["route"] != [method, path, status]
            or not re.fullmatch(r"/api/[a-zA-Z0-9_/{}/.-]+", path)
            or method not in {"GET", "POST", "PUT", "DELETE", "PATCH"}
        ):
            raise ValueError("応答と操作の不一致です。")
        attachment = (method, path, status) == ("GET", ATTACHMENT, 200)
        if attachment != bool(re.fullmatch("添付 [0-9]+ bytes", str(data["output"]))):
            raise ValueError("添付の要約と操作が一致しません。")
        if status == 204 and data["output"] != "空":
            raise ValueError("本文なしの応答に値があります。")
        for field in ("input", "output"):
            value = data[field]
            if field == "output" and status in WITHHELD_STATUS:
                if value != WITHHELD_BODY:
                    raise ValueError("拒否応答の本文は掲載できません。")
                continue
            if safe(value) != value and value not in ("空", "非JSON") and not (field == "output" and attachment):
                raise ValueError("許可していない内容です。")
        if "measurement" in data and (
            method != "GET"
            or status != 200
            or path not in MEASURED_READS
            or not (
                type(data["measurement"]) is bool
                or type(data["measurement"]) is int
                and 0 <= data["measurement"] < 10**8
            )
        ):
            raise ValueError("許可していない照会結果です。")
        if "favorites" in data and (
            (method, path, status) != ("GET", "/api/shelf", 200) or data["favorites"] is not True
        ):
            raise ValueError("許可していないお気に入りの照会条件です。")
        period = data.get("period", {})
        if "period" in data and (
            (method, path) not in PERIOD_ROUTES
            or status in WITHHELD_STATUS
            or not isinstance(period, dict)
            or not period
            or not period.keys() <= PERIOD_KEYS
            or not all(is_day(value) for value in period.values())
        ):
            raise ValueError("HTTP証跡には許可した操作の期間だけを掲載できます。")
        query = "?" + urlencode(sorted(period.items())) if period else ""
        if n in matched and matched[n][1]["key"] == "favorites":
            if data.get("favorites") is not True:
                raise ValueError("お気に入りの照会条件が記録されていません。")
            query = "?" + urlencode({"kind": "お気に入り"})
        command = f'curl -i -X {method} "$BASE_URL{path}{query}"'
        if data["input"] not in ("空", "非JSON"):
            command += " --json " + shlex.quote(json.dumps(data["input"], ensure_ascii=False))
        output = (
            "応答本文：非掲載（未認証・権限外・対象を開示しない応答）"
            if status in WITHHELD_STATUS
            else "\x60\x60\x60json\n" + json.dumps(data["output"], ensure_ascii=False, indent=2) + "\n\x60\x60\x60"
        )
        result.append(f"操作 {n}　{method} {path}　実測 HTTP {status}")
        if n in matched:
            operation, item = matched[n]
            result.append(f"目的：{operation.purpose}")
            if operation.readout is not None:
                result.append(check_readout(operation, data))
            if item["key"] == "personal-activity":
                if data["output"] != [{"kind": "非表示", "trace": "非表示"}]:
                    raise ValueError("本人の操作履歴の件数またはマスク済みの参照情報が一致しません。")
                result.append(f"- 本人の履歴：期待 1 件 ／ 実測 {len(data['output'])} 件（識別子は非掲載）")
            if item["key"] == "boundary" and status == 422:
                result.append("コマンドの本文は掲載用にマスク済み。元の合成入力は検査ソースを参照。")
        elif matched:
            result.append("操作別検査は未設定（準備または従来の検査）。")
        result.extend(
            [
                "\x60\x60\x60sh\n" + command + "\n\x60\x60\x60",
                output,
            ]
        )
        if n in matched:
            result.extend(
                [
                    f"- 検査式 `assert {operation.assertions[0]}`"
                    + (
                        f"（`response.status_code == {operation.route[2]}`）"
                        if operation.status_assertion == STATUS_ASSERTION
                        else ""
                    )
                    + f"：期待 {operation.route[2]} ／ 実測 {item['status']}",
                    f"- 検査式 `assert {operation.assertions[1]}`"
                    + (f"（`{operation.predicate}`）" if operation.assertion else "")
                    + f"：期待 true ／ 実測 {str(item['predicate']).lower()}",
                ]
            )
            if operation.empty_list:
                if data["output"] != []:
                    raise ValueError(f"操作 {n} の実測が空の一覧ではありません。")
                result.append(f"- 一覧：期待 0 件 ／ 実測 {len(data['output'])} 件")
            if operation.expected_bytes is not None:
                expected = f"添付 {operation.expected_bytes} bytes"
                if data["output"] != expected:
                    raise ValueError(f"操作 {n} の添付サイズが検査式の期待値と一致しません。")
                result.append(f"- 添付サイズ：期待 {expected} ／ 実測 {data['output']}")
            if operation.expected_state is not None:
                state, generation = operation.expected_state
                body = data["output"]
                if (
                    not isinstance(body, dict)
                    or type(body.get("generation")) is not int
                    or (body.get("status"), body["generation"]) != operation.expected_state
                ):
                    raise ValueError(f"操作 {n} の状態と世代が検査式の期待値と一致しません。")
                result.append(
                    f"- 状態と世代：期待 {state}（世代 {generation}） ／ 実測 {body['status']}（世代 {body['generation']}）"
                )
    return result
