"""合成HTTP操作から公開してよい構造と数値だけを記録する。"""

import hashlib
import json
import re
import shlex
from datetime import date
from itertools import product
from threading import Lock
from typing import NamedTuple
from urllib.parse import parse_qsl, urlencode

from packages.tools.testing.authorization_cases import CASES, CONDITIONS
from packages.tools.testing.body_contract import CASES as BODY_CASES
from packages.tools.testing.body_contract import (
    LAYOUT_BOUNDARIES,
    NATIVE_BOUNDARIES,
    RETRY_RECEIPTS,
    RULE_BOUNDARIES,
)
from packages.tools.testing.parameter_contract import PARAMETERS
from packages.tools.testing.request_contract import (
    ARCHIVE_RECEIPTS,
    ATTACHMENT_HEADER_RECEIPTS,
    CATALOG_VIEW_RECEIPTS,
    CITATION_RECEIPTS,
    DIRECTORY_BOUNDARIES,
    INCOMPLETE_REVISION_FAULTS,
    INCOMPLETE_REVISION_RECEIPTS,
    MISSING_TARGETS,
    PAGE_FRESHNESS_BOUNDARIES,
    POSITIVE_RECEIPTS,
    ROLE_BOUNDARIES,
    ROUTES,
    SCOPE_BOUNDARIES,
    STALE_PREVIEW,
    envelope_receipts,
    operation_key,
)

FIELDS = frozenset(
    "title sections text heading data name attachments status revision generation expected sequence accept number votes steps published draft detail id document author kind project query citations editable metadata request_id section total count limit offset page items results members leaders role active answer approved progress groups visible code trace evidence verdict rows pages decision reason_recorded result".split()
)
STATES = frozenset(
    (
        "承認待ち",
        "承認済み",
        "取消済み",
        "取下げ",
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
PERIOD_ROUTES = frozenset({("GET", "/api/usage"), ("GET", "/api/audit-records"), ("POST", "/api/audit-export")})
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
    cleared_sequence: int | None = None
    audit_period: tuple[tuple[str, str], ...] | None = None
    readout: tuple[str, int | bool] | None = None
    post_fact: tuple[str, int | bool] | None = None
    postcondition: str | None = None

    @property
    def assertions(self):
        return (
            self.status_assertion,
            self.assertion or self.predicate,
            *((self.postcondition,) if self.postcondition else ()),
        )


APPROVE = "/api/rules/{key}/approve"
DOCUMENT = "/api/documents/{key}"
ATTACHMENT = DOCUMENT + "/attachments/{name}"
ACCESS_REQUEST = DOCUMENT + "/access-requests"
REVOKE = "/api/access-requests/{key}/revocation"
CONCURRENT_CASE = "tests/test_http_contracts.py::test_concurrent_update_contract"
STALE_SETTING = 'response.json() == {"detail": "設定が更新されています。"}'
PUBLICATION_ASSERT = 'seen == (expected + 1, submission["revision"], paused, closed)'
PARAMETER_CONTRACT = "tests/test_http_contracts.py::test_openapi_parameters"
ATTACHMENT_HEADER_CONTRACT = "tests/test_http_contracts.py::test_openapi_attachment_header_contract"
BODY_CONSTRAINTS = "tests/test_http_contracts.py::test_openapi_body_business_constraints"
INTERNAL_FAILURE = "tests/test_http_contracts.py::test_openapi_internal_failure"
PRIVATE_ERRORS = "tests/test_http_contracts.py::test_openapi_private_errors"
CITATION_CONTRACT = "tests/test_http_contracts.py::test_native_citation_response_contract"
ARCHIVE_CONTRACT = "tests/test_http_contracts.py::test_archive_http_boundaries"
INCOMPLETE_REVISION_CONTRACT = "tests/test_native_spreadsheets.py::test_native_incomplete_revision_read_boundary"
ALL_STOPPED = "tests/test_http_contracts.py::test_openapi_all_stopped"
ALL_FAILURE = "tests/test_http_contracts.py::test_openapi_all_failure"
CATALOG_VIEW_CONTRACT = "tests/test_storage.py::test_workspace_metrics_pages"
SCOPE_BOUNDARY_CONTRACT = "tests/test_http_contracts.py::test_scope_and_visibility_contract"
DIRECTORY_BOUNDARY_CONTRACT = "tests/test_http_contracts.py::test_directory_dependency_boundary"
PAGE_FRESHNESS_CONTRACT = "tests/test_storage.py::test_catalog_concurrent_snapshot_probe"
ROLE_BOUNDARY_CONTRACT = "tests/test_http_contracts.py::test_sensitive_role_boundaries"
ENVELOPE_CONTRACT = "tests/test_http_contracts.py::test_http_envelope_contract"
ALL_BROWSER_PROOF = "tests/test_http_contracts.py::test_openapi_browser_proof_boundaries"
BODY_FIELD_BOUNDARIES = "tests/test_http_contracts.py::test_openapi_all_body_fields"
POSITIVE_CONTRACT = "tests/test_http_contracts.py::test_openapi_positive_and_contact"
TARGET_CONTRACT = "tests/test_http_contracts.py::test_openapi_missing_target_and_preview"
RETRY_CONTRACT = "tests/test_http_contracts.py::test_personal_draft_retry_http"
LAYOUT_BODY_CONTRACT = "tests/test_http_contracts.py::test_native_layout_http_boundaries"
RULE_BODY_CONTRACT = "tests/test_http_contracts.py::test_native_rule_http_boundaries"
NATIVE_BODY_CONTRACT = "tests/test_http_contracts.py::test_native_workbook_http_boundaries"
REVISION_CONTRACT = "tests/test_http_contracts.py::test_openapi_boundaries"
SHAPE_CONTRACT = "tests/test_http_contracts.py::test_openapi_error_shapes"
INPUT_CONTRACT = "tests/test_http_contracts.py::test_openapi_conditional_inputs"
CHANGE_PATH = "/api/organization-changes"
THREAD_PATH = "/api/inquiry-threads/{key}"
REVISION_ERRORS = {
    "title-empty": "空の題名",
    "title-long": "題名の上限超過",
    "sections-empty": "節の不足",
    "duplicate-name": "添付名の重複",
    "encoding": "添付の形式違い",
    "text-limit": "本文のバイト数超過",
}


def contract_group(label):
    return Operation(label, ("POST", "/api/groups", 201), "saved == (kind, name, [owner], 1)")


def conditional_error(label, path):
    return Operation(label, ("POST", path, 422), 'issues == [(loc, "value_error", True)]')


def check_contract_receipts(operations, traces):
    if len(operations) != len(traces):
        raise ValueError("契約の操作数と実測数が違います。")
    for (key, operation), row in zip(operations.items(), traces, strict=True):
        data = json.loads(row)
        body = data["output"]
        _, path, status = operation.route
        if status in WITHHELD_STATUS:
            correct = body == WITHHELD_BODY
        elif status == 422:
            correct = body == {"detail": [{}]}
        elif path == ATTACHMENT:
            # 既存のダウンロード検査は掲載用のサイズと受領済みの実バイト列を照合する。
            continue
        elif not isinstance(body, dict):
            correct = False
        elif path == "/api/groups":
            correct = (
                body.get("leaders") == ["非表示"]
                and body.get("members") == []
                and type(body.get("generation")) is int
                and body["generation"] == 1
            )
        elif path in ("/api/documents", DOCUMENT + "/revisions"):
            published = key == "publish-valid-revision"
            correct = (
                type(body.get("sequence")) is int
                and body["sequence"] == (2 if published else 1)
                and "draft" in body
                and body["draft"] is None
                and "published" in body
                and body["published"] == ("非表示" if published else None)
            )
        elif path == CHANGE_PATH + "/preview":
            correct = type(body.get("generation")) is int and body["generation"] == 1 and body.get("groups") == []
        elif path == CHANGE_PATH:
            correct = body == {"id": "非表示"}
        elif path == "/api/answers":
            correct = body == {"answer": "非表示", "citations": [], "request_id": "非表示", "status": "根拠不足"}
        else:
            expected = {"id": "非表示", "status": "非表示", "trace": "非表示"}
            if path == THREAD_PATH:
                generation = {"contract-take": 1, "contract-answer": 2, "contract-confirm": 3}[key]
                expected.update(generation=generation, answer=None if generation == 1 else "非表示")
                if (
                    type(body.get("generation")) is not int
                    or not isinstance(data.get("input"), dict)
                    or type(data["input"].get("expected")) is not int
                    or data["input"]["expected"] != generation - 1
                ):
                    raise ValueError("問い合わせの世代が一致しません。")
            correct = body == expected
        if not correct:
            raise ValueError("契約の応答要約が操作と一致しません。")


PERSONAL_DRAFT = DOCUMENT + "/personal-draft"
PUBLISHED_WORKSPACE = Operation(
    "作者の作業画面は承認した版を示し、審査中の版はない",
    ("GET", DOCUMENT, 200),
    '(sequence, settings["published"], settings["draft"]) == (3, submission["revision"], None)',
)
STALE_PERSONAL_DRAFT = Operation(
    "古い世代では個人の下書きを上書きできない",
    ("PUT", PERSONAL_DRAFT, 409),
    'response.json() == {"detail": "作業内容または公開版が変わりました。"}',
)
APPROVER_DRAFT = Operation(
    "承認者の下書きに作者の作業は現れない",
    ("GET", PERSONAL_DRAFT, 200),
    'response.json()["draft"] is None',
)
EDITOR_ONLY = 'response.json() == {"detail": "この操作を行う権限がありません。"}'
READER_DRAFT = Operation("閲覧者には作業中の下書きを返さない", ("GET", PERSONAL_DRAFT, 403), EDITOR_ONLY)
HIDDEN_DOCUMENT = 'response.json() == {"detail": "文書が見つかりません。"}'
FILE_VALIDATION = '(issue["loc"], issue["type"], reason in issue["msg"]) == (["body"], "value_error", True)'


ROLE_CASE = "tests/test_governance.py::test_admin_role_change"
CASE_OPERATIONS = {
    "tests/test_office_versions.py::test_office_download_permissions": {
        "new": Operation(
            "文書に紐付いたWord下書きを新規作成して原本と世代を確認する",
            ("POST", DOCUMENT + "/office", 200),
            'seen == (1, "docx", "private, no-store")',
            readout=("世代", 1),
        ),
        "conflict": Operation(
            "取り込み後に別の画面で用意した古い基準版による差替えを拒否する",
            ("POST", DOCUMENT + "/office", 409),
            '"最新の内容と未送信の内容" in response.json()["detail"]',
        ),
        "denied": Operation(
            "原本取得の権限がない共同編集者に原本を返さない",
            ("POST", DOCUMENT + "/office", 403),
            'response.json() == {"detail": "原本の取得には文書の管理権限が必要です。"}',
        ),
    },
    ATTACHMENT_HEADER_CONTRACT: {
        key: Operation(
            "Unicode添付の同一版バイナリ・必須ヘッダー・秘匿と原本の照合: " + key,
            route,
            "seen == expected",
            expected_bytes=3 if route[2] == 200 else None,
            postcondition="adds_one_download(before, snapshot(), revision_id)"
            if route[2] == 200
            else "snapshot() == before",
        )
        for key, route in ATTACHMENT_HEADER_RECEIPTS.items()
    },
    DIRECTORY_BOUNDARY_CONTRACT: {
        key: Operation(
            "依存先の障害・不正応答と連絡先の確認状態を区別し保存原本を照合する: " + key,
            route,
            "seen == expected",
            postcondition="(snapshot(), object_snapshot()) == initial"
            if key != "invite-normal"
            else "unchanged == initial",
        )
        for key, route in DIRECTORY_BOUNDARIES.items()
    },
    PAGE_FRESHNESS_CONTRACT: {
        key: Operation(
            "一覧の最新読取境界で再度競合した要求を拒否する: " + key,
            route,
            'response.json() == {"detail": "一覧の内容が変わりました。再取得してください。"}',
        )
        for key, route in PAGE_FRESHNESS_BOUNDARIES.items()
    },
    SCOPE_BOUNDARY_CONTRACT: {
        key: Operation(
            "組織・本人スコープ、作業版添付、承認担当不成立の応答と確定原本を照合する: " + key,
            route,
            "seen == expected",
            postcondition="snapshot() == before"
            if route[2] >= 400
            or key in {"self-history-normal", "member-auditor-history", "member-auditor-inquiry-repeat"}
            else None,
        )
        for key, route in SCOPE_BOUNDARIES.items()
    },
    ROLE_BOUNDARY_CONTRACT: {
        key: Operation(
            "主体別の権限制御と秘匿・応答ヘッダー・確定原本を実HTTPで照合する: " + key,
            route,
            "seen == expected",
            postcondition="snapshot() == before",
        )
        for key, route in ROLE_BOUNDARIES.items()
    },
    ENVELOPE_CONTRACT: {
        key: Operation(
            "本文外形・媒体・認証・応答ヘッダーと確定差分を照合する: " + key,
            route,
            "seen == expected",
            postcondition="snapshot() == before" if route[2] >= 400 else None,
        )
        for key, route in envelope_receipts().items()
    },
    RETRY_CONTRACT: {
        key: Operation(
            "個人下書きの同一再送・世代・権限・競合と確定差分を実HTTPで照合する: " + key,
            route,
            "seen == expected",
            postcondition="snapshot() == before"
            if route[2] >= 400
            or key
            in {
                "lost-response-replay",
                "private-draft-read",
                "second-id-replay",
                "other-actor-id-replay",
                "concurrent-winner-replay",
                "duplicate-id-converges",
            }
            else None,
        )
        for key, route in RETRY_RECEIPTS.items()
    },
    LAYOUT_BODY_CONTRACT: {
        key: Operation(
            "表計算の配置・旧版保全・可視性を実HTTPで照合する: " + key,
            route,
            "seen == expected",
            postcondition="snapshot() == before"
            if route[2] >= 400 or key in {"hidden-search", "pivot-hide-source-search"}
            else None,
        )
        for key, route in LAYOUT_BOUNDARIES.items()
    },
    RULE_BODY_CONTRACT: {
        key: Operation(
            "表計算規則の入力と保存境界、拒否時の不変性を照合する: " + key,
            route,
            "seen == expected",
            postcondition="snapshot() == before" if route[2] == 422 else None,
        )
        for key, route in RULE_BOUNDARIES.items()
    },
    NATIVE_BODY_CONTRACT: {
        key: Operation(
            "表計算の型・範囲・容量のHTTP境界を検証する: " + key,
            route,
            "seen == expected",
            postcondition="db_snapshot() == before" if route[2] == 422 else None,
        )
        for key, route in NATIVE_BOUNDARIES.items()
    },
    TARGET_CONTRACT: {
        **{
            operation_key(method, path, 404): Operation(
                "存在しない参照先・対象を拒否する",
                (method, path, 404),
                "seen == expected",
                postcondition="db_snapshot() == before",
            )
            for method, path in MISSING_TARGETS
        },
        "stale-preview": Operation(
            "古い設定世代では承認経路の試行を拒否する",
            STALE_PREVIEW,
            "seen == expected",
            postcondition="db_snapshot() == before",
        ),
        "current-preview": Operation(
            "最新世代では承認経路を試行し保存内容を変更しない",
            ("POST", DOCUMENT + "/approval-preview", 200),
            "seen == expected",
            postcondition="db_snapshot() == before",
        ),
    },
    POSITIVE_CONTRACT: {
        key: Operation(
            "連絡先の照合先が別人なら依存先障害で拒否し情報を書き換えない"
            if key == "contact-unavailable"
            else "正常値・最大値と旧入力の互換性を確認する: " + key,
            route,
            "seen == expected",
            postcondition="db_snapshot() == before" if key == "contact-unavailable" else None,
        )
        for key, route in POSITIVE_RECEIPTS.items()
    },
    BODY_FIELD_BOUNDARIES: {
        item.key: Operation(
            "本文の必須・型・境界に反する入力を拒否する: " + item.field + "/" + item.invalid.label,
            (item.method, item.path, 422),
            "seen == expected",
            postcondition="db_snapshot() == before",
        )
        for item in BODY_CASES
    },
    CATALOG_VIEW_CONTRACT: {
        key: Operation(
            "新旧一覧を同じ権限・入力条件で確認し、業務値を変更しない: " + key,
            route,
            "seen == expected_result",
            postcondition="db_snapshot() == before",
        )
        for key, route in CATALOG_VIEW_RECEIPTS.items()
    },
    ALL_BROWSER_PROOF: {
        "valid-browser-proof": Operation(
            "同じ合成本人のアクセストークンとブラウザー証明が一致すれば本人情報を取得できる",
            ("GET", "/api/profile", 200),
            "seen == expected",
        ),
        **{
            operation_key(method, path, 401) + ":" + case: Operation(
                "認証済みクレームでもブラウザー証明の欠落・別トークンの証明を拒否する: " + case,
                (method, path, 401),
                "seen == expected",
                postcondition="db_snapshot() == before",
            )
            for method, path, _ in ROUTES
            for case in ("missing-cookie", "mismatched-cookie")
        },
    },
    CITATION_CONTRACT: {
        key: Operation(
            "本文・表計算の固定公開版の引用と権限境界を照合する: " + key,
            route,
            "seen == expected",
            postcondition="citation_snapshot() == before",
        )
        for key, route in CITATION_RECEIPTS.items()
    },
    ARCHIVE_CONTRACT: {
        key: Operation(
            "固定公開版の成功・拒否と業務行の境界を照合する: " + key,
            route,
            "seen == expected",
            postcondition="archive_snapshot() == before",
        )
        for key, route in ARCHIVE_RECEIPTS.items()
    },
    **{
        f"{INCOMPLETE_REVISION_CONTRACT}[{fault}]": {
            key: Operation(
                "不完全な同一版の部分返却を拒否する: " + key,
                route,
                "response.json() == expected",
                postcondition="snapshot() == before",
            )
            for key, route in INCOMPLETE_REVISION_RECEIPTS.items()
        }
        for fault in INCOMPLETE_REVISION_FAULTS
    },
    ALL_STOPPED: {
        operation_key(method, path, 403): Operation(
            "利用停止の確定後は全操作の受付を拒否する",
            (method, path, 403),
            "seen == expected",
            postcondition="db_snapshot() == before",
        )
        for method, path, _ in ROUTES
    },
    ALL_FAILURE: {
        operation_key(method, path, 500): Operation(
            "共通DB開始障害のHTTP契約と書換えのないことを確認する",
            (method, path, 500),
            "seen == expected",
            postcondition="db_snapshot() == before",
        )
        for method, path, _ in ROUTES
    },
    "tests/test_approval_preview.py::test_approval_preview": {
        "reader-route-preview": Operation(
            "未保存の条件で次回閲覧経路を試行し、申請中の経路を区別する",
            ("POST", DOCUMENT + "/approval-preview", 200),
            "response.json() == expected",
        )
    },
    PARAMETER_CONTRACT: {
        **{
            key: Operation(
                f"制約範囲内のURL入力を受理する: {key}",
                route,
                "seen == expected",
                expected_bytes=3 if key == "valid-attachment" else None,
            )
            for key, route in {
                "list-min": ("GET", "/api/documents", 200),
                "list-max": ("GET", "/api/documents", 200),
                "roster-min": ("GET", "/api/groups/{key}/members", 200),
                "roster-max": ("GET", "/api/groups/{key}/members", 200),
                "valid-metadata-key": ("PUT", "/api/metadata/{key}", 200),
                "valid-revision": ("GET", DOCUMENT, 200),
                "valid-archive": ("GET", DOCUMENT + "/versions/{revision}", 200),
                "valid-attachment": ("GET", ATTACHMENT, 200),
            }.items()
        },
        **{
            key: Operation(
                f"{parameter.location}の{parameter.name}に対する境界{index + 1}を拒否する",
                (parameter.method, parameter.path, 422),
                'seen == ("application/json", {"detail"}, [(location, error_type)])',
                postcondition="db_snapshot() == before",
            )
            for parameter in PARAMETERS
            for index, key in enumerate(parameter.keys)
        },
    },
    BODY_CONSTRAINTS: {
        **{
            key: Operation(
                f"業務入力の境界違反を拒否する: {key}",
                route,
                "seen == expected",
                postcondition="db_snapshot() == before",
            )
            for key, route in {
                "draft-byte-over": ("PUT", PERSONAL_DRAFT, 422),
                "draft-duplicate-name": ("PUT", PERSONAL_DRAFT, 422),
                "draft-attachment-total": ("PUT", PERSONAL_DRAFT, 422),
                "rule-duplicate": ("POST", "/api/rules", 422),
                "rule-count": ("POST", "/api/rules", 422),
            }.items()
        },
        "draft-byte-max": Operation(
            "旧入力と同じ項目で最大50KBの下書きを保存する", ("PUT", PERSONAL_DRAFT, 200), "seen == expected"
        ),
        "rule-count-max": Operation(
            "上限24の異なる観点を順序を保って受理する", ("POST", "/api/rules", 201), "seen == expected"
        ),
    },
    INTERNAL_FAILURE: {
        "failed-write": Operation(
            "DB更新後の予期しない障害では500と汚染のない本文を返し、変更をロールバックする",
            ("PUT", "/api/metadata/{key}", 500),
            "seen == expected",
            postcondition="db_snapshot() == before",
        ),
        "retry-write": Operation(
            "復旧後は同じ初回の変更を一回だけ確定できる",
            ("PUT", "/api/metadata/{key}", 200),
            "seen == expected",
        ),
    },
    PRIVATE_ERRORS: {
        key: Operation(
            f"権限拒否と対象秘匿の公開契約を照合する: {key}",
            route,
            "seen == expected",
            postcondition="db_snapshot() == before",
        )
        for key, route in {
            "forbidden": ("PUT", "/api/metadata/{key}", 403),
            "private-document": ("GET", DOCUMENT, 404),
            "absent-document": ("GET", DOCUMENT, 404),
            "private-attachment": ("GET", ATTACHMENT, 404),
            "absent-attachment": ("GET", ATTACHMENT, 404),
        }.items()
    },
    "tests/test_storage.py::test_catalog_pages": {
        "capability": Operation(
            "新APIの一覧能力を本人情報と同時に明示する",
            ("GET", "/api/me", 200),
            "response.json() == expected_capability",
        ),
        "legacy": Operation(
            "旧APIは閲覧範囲の文書と公開版の全量を順序通り返す",
            ("GET", "/api/documents", 200),
            '[(row["id"], row["revision"]) for row in response.json()] == visible',
        ),
        **{
            name: Operation(
                "権限適用後の総件数とページの文書を照合する：" + name,
                ("GET", "/api/catalog", 200),
                "seen == (actual, len(visible), visible[(actual - 1) * 10 : actual * 10])",
            )
            for name in ("first", "middle", "last", "clamp")
        },
        "filtered": Operation(
            "メタデータとスペースの積集合を返す",
            ("GET", "/api/catalog", 200),
            "seen == (len(tags), tags[20:30])",
        ),
        "empty": Operation(
            "範囲外の件数は0と空配列",
            ("GET", "/api/catalog", 200),
            '(body["number"], body["total"], body["rows"]) == (1, 0, [])',
        ),
        "reference": Operation(
            "許可された版の引用可否だけを返す",
            ("GET", "/api/catalog", 200),
            "seen == ([scoped[0]], [], True, True)",
        ),
        "revoked": Operation(
            "掲載停止・所属解除後の残存範囲と引用拒否を返す",
            ("GET", "/api/catalog", 200),
            'seen == (len(remaining), [], remaining[(body["number"] - 1) * 10 :])',
        ),
        "locked": Operation(
            "閲覧申請対象の題名だけを返し版・メタデータ・引用資格は返さない",
            ("GET", "/api/catalog", 200),
            'seen == (1, [(locked["id"], None, {}, True)], [], False)',
        ),
        "locked-notice": Operation(
            "閲覧承認のない文書は公開通知に混ぜない",
            ("GET", "/api/notices", 200),
            'all(row["id"] != locked["id"] for row in response.json())',
        ),
        "outside-reviewer": Operation(
            "所属外の承認担当者にも現時点の作業入口を示す",
            ("GET", "/api/catalog", 200),
            'body["work"] is True and body["rows"] == []',
        ),
    },
    "tests/test_storage.py::test_document_windows": {
        **{
            f"{name}-{key}": operation
            for name, label in (("documents", "公開文書"), ("notices", "公開通知"))
            for key, operation in {
                "all": Operation(
                    f"{label}：部署限定の 15 件を除いた 28 件の文書と公開版を ID 順に照合する",
                    ("GET", "/api/" + name, 200),
                    "rows == expected",
                ),
                **{
                    f"page-{page}": Operation(
                        f"{label}：limit=10 の {page} 回目は{span}。2 回目以降は前の末尾を after に指定",
                        ("GET", "/api/" + name, 200),
                        "rows == expected[page * 10 : (page + 1) * 10]",
                        empty_list=page == 4,
                    )
                    for page, span in enumerate(("先頭 10 件", "11〜20 件目", "21〜28 件目", "空"), 1)
                },
                "limit": Operation(
                    f"{label}：limit=101 では上限 100 を超えた欄を指摘する",
                    ("GET", "/api/" + name, 422),
                    'seen == (["query", "limit"], "less_than_equal", 100)',
                ),
            }.items()
        },
        "members-second": Operation(
            "所属名簿：offset=1、limit=1 で 2 人目の直接所属リーダーだけを返す",
            ("GET", "/api/groups/{key}/members", 200),
            "response.json() == [roster[1]]",
            readout=("件数", 1),
        ),
        "members-all": Operation(
            "所属名簿：リーダー 2 人とメンバー 1 人の所属・役割・順序を確認する",
            ("GET", "/api/groups/{key}/members", 200),
            "response.json() == roster",
            readout=("件数", 3),
        ),
    },
    "tests/test_governance.py::test_governance_http": {
        "set-category": Operation(
            "新しい分類属性の表示範囲と名前を保存し、世代が 1 になる",
            ("PUT", "/api/metadata/{key}", 200),
            'response.json() == {**field, "id": "category", "generation": 1}',
            readout=("世代", 1),
        ),
        "list-metadata": Operation(
            "属性を追加した後の一覧は既定の 2 件を含めて 3 件である",
            ("GET", "/api/metadata", 200),
            "len(response.json()) == 3",
            readout=("件数", 3),
        ),
        "metadata-tag": Operation(
            "分類の値を作成し種類、名前、リーダーと初期世代を確認する",
            ("POST", "/api/groups", 201),
            'seen == (kind, kind, ["owner"], 1)',
        ),
        "metadata-project": Operation(
            "同じ管理者が別に文書の所属プロジェクトを作る",
            ("POST", "/api/groups", 201),
            'seen == (kind, kind, ["owner"], 1)',
        ),
        "initial-policy": Operation(
            "変更前の承認経路が初期世代である",
            ("GET", "/api/approval-policy", 200),
            'response.json()["generation"] == 0',
            readout=("世代", 0),
        ),
        "save-access-route": Operation(
            "利用申請だけを管理者の承認に設定し、公開審査の経路は空のままとする",
            ("PUT", "/api/approval-policy", 200),
            'response.json() == {"id": "workflow", "steps": [], "access_steps": ["admin"], "auto_values": [], "generation": 1}',
            assertion="response.json() == expected_route",
            readout=("世代", 1),
        ),
        "metadata-document": Operation(
            "指定したプロジェクトに要申請で未公開の文書を作成する",
            ("POST", "/api/documents", 201),
            "state == (project, True, 1, None, None)",
        ),
        "invalid-tag": Operation(
            "プロジェクトを分類の値として指定した場合は修正を求める",
            ("POST", DOCUMENT + "/revisions", 422),
            'response.json() == {"detail": "表示できるメタデータの値を選択してください。"}',
        ),
        "publish-tag": Operation(
            "分類を付けた初版が同じ文書に公開されて更新番号が進む",
            ("POST", DOCUMENT + "/revisions", 201),
            'seen == (d["id"], d["sequence"] + 1, None, True)',
        ),
        "policy-private": Operation(
            "一般の読者には承認経路の管理画面用設定を返さない",
            ("GET", "/api/approval-policy", 403),
            'response.json() == {"detail": "管理者権限が必要です。"}',
        ),
        "before-permit": Operation(
            "閲覧承認前は分類で絞り込んでも対象文書は表示されない",
            ("GET", "/api/documents", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "apply-tag": Operation(
            "該当文書に管理者承認待ちの未投票の申請を作る",
            ("POST", ACCESS_REQUEST, 201),
            'seen == (d["id"], "承認待ち", ["admin"], 1, [])',
            expected_state=("承認待ち", 1),
        ),
        "pending-access": Operation(
            "申請者が新たに送った申請は承認待ちである",
            ("GET", "/api/access-requests", 200),
            'response.json()[0]["status"] == "承認待ち"',
            readout=("件数", 1),
        ),
        "grant-tag": Operation(
            "管理者が同じ申請を承認すると投票者と次の世代が記録される",
            ("POST", "/api/access-requests/{key}/votes", 200),
            'seen == (row["id"], "承認済み", row["generation"] + 1, ["owner"])',
            expected_state=("承認済み", 2),
        ),
        "visible-tag": Operation(
            "承認後の分類検索で文書とその分類名が一致する",
            ("GET", "/api/documents", 200),
            '(result["id"], result["metadata"]) == (d["id"], {tag: "category"})',
            readout=("件数", 1),
        ),
        "hide-tag": Operation(
            "分類名を維持して表示対象を所属者だけに変更し世代を進める",
            ("PUT", "/api/metadata/{key}", 200),
            'response.json() == dict(id="category", label=field["label"], visibility="所属者", generation=2)',
            readout=("世代", 2),
        ),
        "hidden-filter": Operation(
            "所属者以外は同じ分類で検索しても結果を得られない",
            ("GET", "/api/documents", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "hidden-detail": Operation(
            "本文は同じ版を読めるが非公開の分類は含まれない",
            ("GET", DOCUMENT, 200),
            '(result["id"], result["metadata"]) == (published["published"], {})',
        ),
    },
    "tests/test_api.py::test_portal_journey": {
        "anonymous": Operation(
            "ログイン前は本人情報を返さず、ログインを求める",
            ("GET", "/api/me", 401),
            "response.json() == LOGIN_REQUIRED",
        ),
        "auditor": Operation(
            "ログインした監査担当者が自分の権限を確認する",
            ("GET", "/api/me", 200),
            'response.json()["auditor"] is True',
            readout=("監査権限", True),
        ),
        "create-project": Operation(
            "プロジェクト作成時のリーダー、空の構成員一覧、初期世代を確認する",
            ("POST", "/api/groups", 201),
            'seen == (project["kind"], project["leaders"], [], 1)',
            readout=("世代", 1),
        ),
        "my-groups": Operation(
            "新規プロジェクトが所属一覧にある",
            ("GET", "/api/groups", 200),
            'response.json()[0]["id"] == g["id"]',
            readout=("件数", 1),
        ),
        "create-blank": Operation(
            "作成した文書が指定のプロジェクトに属し、初期状態に下書きも公開版もない",
            ("POST", "/api/documents", 201),
            'seen == (g["id"], 1, None, None)',
        ),
        "not-published": Operation(
            "公開前の空文書は閲覧用の版がない",
            ("GET", DOCUMENT, 404),
            "response.json() == UNPUBLISHED",
        ),
        "publish": Operation(
            "指定文書の最初の公開で世代が 1 つ進み、下書きを残さない",
            ("POST", DOCUMENT + "/revisions", 201),
            'seen == (d["id"], data["expected"] + 1, None, True)',
        ),
        "stale-save": Operation(
            "公開前の世代を再送すると再読込を求められる",
            ("POST", DOCUMENT + "/revisions", 409),
            'response.json() == {"detail": "別の変更を読み込み直してください。"}',
        ),
        "published-documents": Operation(
            "公開した文書が一覧にある",
            ("GET", "/api/documents", 200),
            'response.json()[0]["id"] == d["id"]',
            readout=("件数", 1),
        ),
        "read-publication": Operation(
            "公開版の識別子と保存した表題・節が一致する",
            ("GET", DOCUMENT, 200),
            'seen == (rev["published"], data["title"], data["sections"])',
        ),
        "download": Operation(
            "添付資料の全バイトが登録時と同じ",
            ("GET", ATTACHMENT, 200),
            "response.content == fixture_file",
            expected_bytes=6,
        ),
        "missing-file": Operation(
            "登録されていない添付は取得できない",
            ("GET", ATTACHMENT, 404),
            "response.json() == MISSING_ATTACHMENT",
        ),
        "search": Operation(
            "検索結果は公開した文書の同じ版の第 1 節だけ",
            ("POST", "/api/search", 200),
            '(hit["document"], hit["revision"], hit["section"]) == (d["id"], rev["published"], 1)',
            readout=("件数", 1),
        ),
        "cited-answer": Operation(
            "回答が公開した文書の第 1 節と一致し、その版の 1 箇所だけを引用する",
            ("POST", "/api/answers", 200),
            'seen == (data["sections"][0]["text"], "引用", d["id"], rev["published"], 1)',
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
        "group-metrics": Operation(
            "by_group=true の集計は開発プロジェクトの閲覧者 1 名、閲覧 1 回",
            ("GET", DOCUMENT + "/metrics", 200),
            'groups == [{"name": "開発", "kind": "プロジェクト", "readers": 1, "views": 1}]',
            readout=("閲覧数", 1),
        ),
        "future-audit": Operation(
            "2100-01-01 以降の監査一覧は空",
            ("GET", DOCUMENT + "/audit", 200),
            "response.json() == []",
            readout=("件数", 0),
            empty_list=True,
        ),
        "past-metrics": Operation(
            "2000-01-01 までの閲覧・閲覧者・引用はすべて 0",
            ("GET", DOCUMENT + "/metrics", 200),
            'response.json() == {"views": 0, "readers": 0, "citations": 0}',
            readout=("閲覧数", 0),
        ),
        "reverse-period": Operation(
            "開始日 2024-02-01 が終了日 2024-01-01 より後なら期間の訂正を促す",
            ("GET", DOCUMENT + "/metrics", 422),
            'response.json() == {"detail": "開始日は終了日以前にしてください。"}',
        ),
        "published-notices": Operation(
            "通知が指す版と実際に公開した版が一致する",
            ("GET", "/api/notices", 200),
            'response.json()[0]["revision"] == rev["published"]',
            readout=("件数", 1),
        ),
        "no-portal-rules": Operation(
            "規程をまだ作成していないので一覧は空",
            ("GET", "/api/rules", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "search-after-retry": Operation(
            "通知の再処理後も同じ文書・版・節と本文が重複なく検索できる",
            ("POST", "/api/search", 200),
            'seen == (d["id"], rev["published"], 1, data["sections"][0]["text"])',
            readout=("件数", 1),
        ),
    },
    "tests/test_api.py::test_validation": {
        "invalid-attachment": Operation(
            "添付を復号できない場合は入力本文の不備と判定する",
            ("POST", DOCUMENT + "/revisions", 422),
            '(problem["loc"], problem["type"]) == (["body"], "value_error")',
        ),
        "distinct-rule-checks": Operation(
            "規程で同じ観点を重複指定したときは内容検査で拒否する",
            ("POST", "/api/rules", 422),
            'detail["loc"] == ["body"] and "観点は一度ずつ指定してください。" in detail["msg"]',
        ),
    },
    "tests/test_api.py::test_reader_citation_scope_and_revision": {
        "writer-project": Operation(
            "作成したプロジェクトの名称・責任者・初期世代と空の構成員一覧を照合する",
            ("POST", "/api/groups", 201),
            'seen == (name, "プロジェクト", ["writer"], [], 1)',
            readout=("世代", 1),
        ),
        "guide-document": Operation(
            "ガイドの公開先を所属プロジェクトに限定し、初期状態は未公開・下書きなし",
            ("POST", "/api/documents", 201),
            'seen == (group["id"], [group["id"]], 1, None, None)',
        ),
        "guide-first": Operation(
            "ガイドの初版が公開され、文書の世代が進む",
            ("POST", DOCUMENT + "/revisions", 201),
            'seen == (doc["id"], doc["sequence"] + 1, None, True)',
        ),
        "other-document": Operation(
            "ガイドと同じ範囲に別冊を作成し、初期世代と未公開を確認する",
            ("POST", "/api/documents", 201),
            'seen == (group["id"], [group["id"]], 1, None, None)',
        ),
        "other-first": Operation(
            "期限の異なる別冊も同じ検索対象として公開する",
            ("POST", DOCUMENT + "/revisions", 201),
            'seen == (doc["id"], doc["sequence"] + 1, None, True)',
        ),
        "guide-answer": Operation(
            "別冊の 15 営業日ではなく、指定ガイドの初版・第 1 節だけを引用し 3 営業日と答える",
            ("POST", "/api/answers", 200),
            "seen == expected",
        ),
        "unknown-document": Operation(
            "対象文書がなければ根拠不足となり、別文書を引用しない",
            ("POST", "/api/answers", 200),
            '(body["status"], body["citations"]) == ("根拠不足", [])',
        ),
        "invalid-document": Operation(
            "文書識別子の形式が違うときは入力欄とエラー種別を返す",
            ("POST", "/api/answers", 422),
            '(problem["loc"], problem["type"]) == (["body", "document"], "string_pattern_mismatch")',
        ),
        "first-details": Operation(
            "初版の添付の名前・形式・サイズが精算書 1 件の定義と一致する",
            ("GET", DOCUMENT, 200),
            '(body["id"], body["attachment_details"]) == (guide["published"], [details])',
        ),
        "first-download": Operation(
            "指定したガイド初版の精算書の内容を照合する",
            ("GET", ATTACHMENT, 200),
            "response.content == old_file",
            expected_bytes=11,
        ),
        "guide-next": Operation(
            "同じガイドを改訂すると世代が進み、別の版が公開される",
            ("POST", DOCUMENT + "/revisions", 201),
            'seen == (doc["id"], doc["sequence"] + 1, None, True)',
        ),
        "obsolete-download": Operation(
            "初版の添付へのリンクは改訂後のファイルを返さない",
            ("GET", ATTACHMENT, 404),
            "response.json() == WRONG_EDITION",
        ),
        "obsolete-document": Operation(
            "初版の引用先は改訂版へ置き換わらない",
            ("GET", DOCUMENT, 404),
            "response.json() == WRONG_EDITION",
        ),
        "current-download": Operation(
            "改訂版で取得した同名・同サイズの精算書を新しいバイト列と照合する",
            ("GET", ATTACHMENT, 200),
            "response.content == new_file",
            expected_bytes=11,
        ),
        "current-answer": Operation(
            "改訂後は新しい版の第 1 節だけを引用し 5 営業日と答える",
            ("POST", "/api/answers", 200),
            "seen == expected",
        ),
        "outside-answer": Operation(
            "未所属者には根拠不足となり、引用はない",
            ("POST", "/api/answers", 200),
            '(body["status"], body["citations"]) == ("根拠不足", [])',
        ),
        "outside-download": Operation(
            "未所属者には改訂版の添付を返さない",
            ("GET", ATTACHMENT, 404),
            "response.json() == MISSING_DOCUMENT",
        ),
    },
    "tests/test_api.py::test_revision_cover_roundtrip": {
        "writer-project": Operation(
            "作成したプロジェクトの名称・責任者・初期世代と空の構成員一覧を照合する",
            ("POST", "/api/groups", 201),
            'seen == (name, "プロジェクト", ["writer"], [], 1)',
            readout=("世代", 1),
        ),
        "cover-document": Operation(
            "表紙用の文書は公開先をプロジェクトに限定し、初期状態は版なし",
            ("POST", "/api/documents", 201),
            'seen == (group["id"], [group["id"]], 1, None, None)',
        ),
        **{
            key: operation
            for case, label in (
                ("filename", "添付名の形式違い"),
                ("absent", "添付一覧にない表紙"),
                ("extension", "PNG 以外の拡張子"),
                ("format", "PNG 以外の内容"),
                ("trailing", "終端後のデータ"),
                ("truncated", "末尾の欠落"),
                ("oversize", "250 KB の上限超過"),
                ("width", "幅 2048 ピクセルの上限超過"),
                ("scan", "走査線の形式違い"),
                ("checksum", "検査値の不一致"),
            )
            for key, operation in (
                (
                    "reject-" + case,
                    Operation(
                        f"{label}：指定項目の入力不備か選択・画像条件の案内が正しい",
                        ("POST", DOCUMENT + "/revisions", 422),
                        "result == expected",
                    ),
                ),
                (
                    "unpublished-" + case,
                    Operation(
                        f"{label}：保存が拒否された後も公開版はない",
                        ("GET", DOCUMENT, 404),
                        "response.json() == UNPUBLISHED",
                    ),
                ),
            )
        },
        "save-cover": Operation(
            "正しい表紙なら初回の世代から 1 つ進み、同じ文書が公開される",
            ("POST", DOCUMENT + "/revisions", 201),
            'seen == (doc["id"], edit["expected"] + 1, None, True)',
        ),
        "cover-details": Operation(
            "初版の表紙が指定した PNG の名前・形式・容量・幅 3・高さ 2 に一致する",
            ("GET", DOCUMENT, 200),
            '(body["id"], body["cover"]) == (revision, cover)',
        ),
        "cover-bytes": Operation(
            "初版の表紙画像が元のバイト列と等しく、キャッシュに残らない",
            ("GET", ATTACHMENT, 200),
            'response.content == raster and response.headers["cache-control"] == "private, no-store"',
        ),
        "cover-audit": Operation(
            "初版の表紙表示を 1 回だけ監査記録に残す",
            ("GET", DOCUMENT + "/audit", 200),
            "views == [revision]",
        ),
        "unversioned-cover": Operation(
            "版を指定しない表紙表示は受け付けない",
            ("GET", ATTACHMENT, 404),
            "response.json() == MISSING_COVER",
        ),
        "not-cover": Operation(
            "表紙ではない追加資料を表紙としては取得できない",
            ("GET", ATTACHMENT, 404),
            "response.json() == MISSING_COVER",
        ),
        "ordinary-bytes": Operation(
            "初版に添付した追加資料は通常のダウンロードで元のバイト列が届く",
            ("GET", ATTACHMENT, 200),
            "response.content == raster",
        ),
        "outside-cover": Operation(
            "未所属者には表紙画像を返さない",
            ("GET", ATTACHMENT, 404),
            "response.json() == MISSING_DOCUMENT",
        ),
        "outside-document": Operation(
            "未所属者には表紙のある文書の本文も返さない",
            ("GET", DOCUMENT, 404),
            "response.json() == MISSING_DOCUMENT",
        ),
        "clear-cover": Operation(
            "表紙を解除すると同じ文書の世代が 1 つ進み、新版が公開される",
            ("POST", DOCUMENT + "/revisions", 201),
            'seen == (doc["id"], first["sequence"] + 1, None, True)',
        ),
        "cleared-details": Operation(
            "新版の本文を開くと表紙はない",
            ("GET", DOCUMENT, 200),
            '(body["id"], body["cover"]) == (next_version["published"], None)',
        ),
        "obsolete-cover": Operation(
            "表紙解除後は初版の表紙リンクで新版を取得できない",
            ("GET", ATTACHMENT, 404),
            "response.json() == WRONG_EDITION",
        ),
        "cleared-cover": Operation(
            "新版では同じ添付名を指定しても表紙は表示されない",
            ("GET", ATTACHMENT, 404),
            "response.json() == MISSING_COVER",
        ),
    },
    "tests/test_governance.py::test_reader_current_publication": {
        "before-publication": Operation(
            "初回の承認前は読者に本文を返さない", ("GET", DOCUMENT, 404), 'set(response.json()) == {"detail"}'
        ),
        "review-reason": Operation(
            "審査担当者は作業版の改訂理由を確認できる",
            ("GET", DOCUMENT, 200),
            'response.json()["reason"] == reason',
        ),
        "reader-current": Operation(
            "読者には現行の第 2 版と日本時間の公開日を示し、作業理由や旧版への参照を返さない",
            ("GET", DOCUMENT, 200),
            'seen == (waiting["draft"], 2, "2026-01-03", set())',
        ),
        "reader-versions": Operation(
            "読者には編集用の履歴を開示しない",
            ("GET", DOCUMENT + "/versions", 403),
            'set(response.json()) == {"detail"}',
        ),
        "owner-versions": Operation(
            "作者は履歴で改訂理由を確認できる",
            ("GET", DOCUMENT + "/versions", 200),
            'response.json()[0]["reason"] == reason',
        ),
        "reader-pending": Operation(
            "次の版が審査中でも読者に返す現行版は変わらない", ("GET", DOCUMENT, 200), "response.json() == current"
        ),
        "reader-old": Operation(
            "版の切替後は旧版指定での取得を拒否する", ("GET", DOCUMENT, 404), 'set(response.json()) == {"detail"}'
        ),
        "reader-new": Operation(
            "新版の承認後は作業情報を除く新版を返す",
            ("GET", DOCUMENT, 200),
            'latest["id"] == pending["draft"] and not restricted.intersection(latest)',
        ),
        "reader-resumed": Operation(
            "掲載を再開した日を日本時間で示す",
            ("GET", DOCUMENT, 200),
            'response.json()["published_on"] == "2026-01-09"',
        ),
    },
    "tests/test_governance.py::test_publication_control": {
        "published-workspace": PUBLISHED_WORKSPACE,
        "save-own-draft": Operation(
            "自分の下書きの表題と本文を保存し、初回の世代が 1 になる",
            ("PUT", "/api/documents/{key}/personal-draft", 200),
            '(saved["generation"], saved["title"], saved["text"]) == (1, content["title"], content["text"])',
            readout=("世代", 1),
        ),
        "stale-own-draft": STALE_PERSONAL_DRAFT,
        "own-draft": Operation(
            "本人だけが保存した下書きの表題を読み戻せる",
            ("GET", "/api/documents/{key}/personal-draft", 200),
            'response.json()["draft"]["title"] == content["title"]',
            readout=("下書き世代", 1),
        ),
        "public-history": Operation(
            "履歴に公開した版だけが残り、作成中の題名は含まれない",
            ("GET", DOCUMENT + "/versions", 200),
            'versions == [submission["revision"]] and content["title"] not in response.text',
            readout=("現行版か", True),
        ),
        "approver-draft": APPROVER_DRAFT,
        "reader-draft": READER_DRAFT,
        "reader-history": Operation(
            "閲覧者には編集用の公開履歴を返さない", ("GET", DOCUMENT + "/versions", 403), EDITOR_ONLY
        ),
        "visible-notice": Operation(
            "停止前の通知は承認した版の一件だけである",
            ("GET", "/api/notices", 200),
            '[row["revision"] for row in response.json()] == [submission["revision"]]',
            readout=("件数", 1),
        ),
        "visible-document": Operation(
            "閲覧者に下書きではなく公開版の題名を返す",
            ("GET", DOCUMENT, 200),
            '(article["id"], article["title"]) == (submission["revision"], "運用手順")',
        ),
        "pause-publication": Operation(
            "版を維持して掲載だけを停止し、更新番号を一つ進める",
            ("POST", DOCUMENT + "/publication", 200),
            PUBLICATION_ASSERT,
        ),
        "stale-pause": Operation(
            "古い更新番号で掲載を止め直すと公開版の確認を求める",
            ("POST", DOCUMENT + "/publication", 409),
            'response.json() == {"detail": "公開版を確認してください。"}',
        ),
        "paused-versions": Operation(
            "掲載停止した文書に現行の公開版がない",
            ("GET", "/api/documents/{key}/versions", 200),
            'response.json()[0]["current"] is False',
            readout=("現行版か", False),
        ),
        "paused-document": Operation("掲載停止中は本文を返さない", ("GET", DOCUMENT, 404), HIDDEN_DOCUMENT),
        "paused-attachment": Operation("掲載停止中は添付を返さない", ("GET", ATTACHMENT, 404), HIDDEN_DOCUMENT),
        "paused-list": Operation(
            "掲載停止中の文書は一覧に現れない",
            ("GET", "/api/documents", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "paused-notices": Operation(
            "掲載停止中の公開通知は現れない",
            ("GET", "/api/notices", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "paused-answer": Operation(
            "掲載停止中の文書を根拠に回答せず、引用も返さない",
            ("POST", "/api/answers", 200),
            '(answer["status"], answer["citations"]) == ("根拠不足", [])',
        ),
        "resume-publication": Operation(
            "同じ版の掲載を再開し、更新番号を一つ進める",
            ("POST", DOCUMENT + "/publication", 200),
            PUBLICATION_ASSERT,
        ),
        "resumed-history": Operation(
            "再公開後は停止前と同じ版が再び現行版になる",
            ("GET", DOCUMENT + "/versions", 200),
            'current["id"] == submission["revision"] and current["current"] is True',
            readout=("現行版か", True),
        ),
        "close-intake": Operation(
            "掲載中の版を変えず申請の受付だけを止め、更新番号を一つ進める",
            ("POST", DOCUMENT + "/publication", 200),
            PUBLICATION_ASSERT,
        ),
        "expired-grant": Operation("再公開しても旧承認で本文は読めない", ("GET", DOCUMENT, 404), HIDDEN_DOCUMENT),
        "closed-request": Operation(
            "受付停止中の閲覧申請には受付停止の理由を返す",
            ("POST", ACCESS_REQUEST, 409),
            'response.json() == {"detail": "現在は新規の閲覧申請を受け付けていません。"}',
        ),
        "open-intake": Operation(
            "掲載中の版を変えず申請の受付を再開し、更新番号を一つ進める",
            ("POST", DOCUMENT + "/publication", 200),
            PUBLICATION_ASSERT,
        ),
        "reopened-request": Operation(
            "受付再開後の再申請は次の世代になり、旧承認を引き継がず未投票である",
            ("POST", ACCESS_REQUEST, 201),
            'request == (grant, "承認待ち", generation + 1, [])',
            expected_state=("承認待ち", 3),
        ),
    },
    "tests/test_governance.py::test_personal_draft_attachments": {
        "published-workspace": PUBLISHED_WORKSPACE,
        "duplicate-file": Operation(
            "同名の添付が重複した下書きを拒む", ("PUT", PERSONAL_DRAFT, 422), FILE_VALIDATION
        ),
        "invalid-file": Operation(
            "添付データの形式が異なる下書きを拒む", ("PUT", PERSONAL_DRAFT, 422), FILE_VALIDATION
        ),
        "save-files": Operation(
            "下書きの初回保存で指定どおりの添付名と内容を返す",
            ("PUT", PERSONAL_DRAFT, 200),
            '(saved["generation"], saved["attachments"]) == (1, [attach])',
            readout=("世代", 1),
        ),
        "read-files": Operation(
            "作者は同じ世代の下書きから元の添付を読み戻せる",
            ("GET", PERSONAL_DRAFT, 200),
            '(saved["generation"], saved["attachments"]) == (1, [attach])',
            readout=("下書き世代", 1),
        ),
        "stale-route": Operation(
            "承認経路が変わっていたら新版を作成せず再確認を求める",
            ("POST", DOCUMENT + "/revisions", 409),
            'response.json() == {"detail": "承認経路が変わりました。最新の経路を確認してください。"}',
        ),
        "stale-own-draft": STALE_PERSONAL_DRAFT,
        "keep-files": Operation(
            "添付欄を省略すると元の添付を維持して世代だけ進む",
            ("PUT", PERSONAL_DRAFT, 200),
            '(saved["generation"], saved["attachments"]) == (2, [attach])',
            readout=("世代", 2),
        ),
        "approver-draft": APPROVER_DRAFT,
        "reader-draft": READER_DRAFT,
        "public-files": Operation(
            "公開版には元の添付だけが見え、下書きの添付名は含まれない",
            ("GET", DOCUMENT, 200),
            'files == (submission["revision"], ["manual.txt"]) and private_name not in response.text',
        ),
        "clear-files": Operation(
            "空の一覧を指定すると添付を解除して世代が進む",
            ("PUT", PERSONAL_DRAFT, 200),
            '(saved["generation"], saved["attachments"]) == (3, [])',
            readout=("世代", 3),
        ),
        "read-cleared-files": Operation(
            "添付解除後に下書きを読み戻しても添付一覧は空である",
            ("GET", PERSONAL_DRAFT, 200),
            '(saved["generation"], saved["attachments"]) == (3, [])',
            readout=("下書き世代", 3),
        ),
    },
    ROLE_CASE: {
        "role-grant-preview": Operation(
            "管理権限付与の確認票は初期世代で組織や文書への影響がない",
            ("POST", CHANGE_PATH + "/preview", 200),
            '(preview["generation"], scope, bool(preview["receipt"])) == (generation, ([], [], 0), True)',
        ),
        "role-grant": Operation(
            "権限付与が対象者と操作担当者、確認票に一致する",
            ("POST", CHANGE_PATH, 200),
            'seen == (command | {"parent": None}, "operator", payload["receipt"], payload["receipt"])',
        ),
        "role-repeat": Operation(
            "同じ権限付与を再送しても最初の監査記録を返す",
            ("POST", CHANGE_PATH, 200),
            "response.json() == grant",
        ),
        "role-after-grant": Operation(
            "対象者は次の照会で管理権限を取得し、監査担当には変わらない",
            ("GET", "/api/me", 200),
            'response.json() == {"subject": "other", "auditor": False, "admin": True}',
        ),
        "role-previous-preview": Operation(
            "付与された管理者が確認すると権限世代が一つ進んでいる",
            ("POST", CHANGE_PATH + "/preview", 200),
            '(preview["generation"], scope, bool(preview["receipt"])) == (generation, ([], [], 0), True)',
        ),
        "role-self": Operation(
            "自分自身から管理権限を外す確認票は作成しない",
            ("POST", CHANGE_PATH + "/preview", 422),
            'response.json() == {"detail": "自分の管理権限は変更できません。"}',
        ),
        "role-revoke-preview": Operation(
            "担当者の確認した剥奪対象は付与直後と同じ権限世代である",
            ("POST", CHANGE_PATH + "/preview", 200),
            '(preview["generation"], scope, bool(preview["receipt"])) == (generation, ([], [], 0), True)',
        ),
        "role-revoke": Operation(
            "権限剥奪を同じ世代・確認票・対象者で確定する",
            ("POST", CHANGE_PATH, 200),
            'seen == (revoke | {"parent": None}, "operator", revoked["receipt"], 1)',
        ),
        "role-mismatch": Operation(
            "影響範囲と一致しない確認票の場合は再確認を求める",
            ("POST", CHANGE_PATH, 409),
            'response.json() == {"detail": CHANGE_REFRESH}',
        ),
        "role-after-revoke": Operation(
            "剥奪後の照会で同じ利用者が管理者でなくなる",
            ("GET", "/api/me", 200),
            'response.json() == {"subject": "other", "auditor": False, "admin": False}',
        ),
        "role-previous-submit": Operation(
            "権限失効後は以前の確認内容を確定できない",
            ("POST", CHANGE_PATH, 403),
            'response.json() == {"detail": DIRECTORY_RESTRICTED}',
        ),
        "role-policy": Operation(
            "権限失効後は管理者用の承認方針を取得できない",
            ("GET", "/api/approval-policy", 403),
            'response.json() == {"detail": expected}',
        ),
        "role-first": Operation(
            "第一の移管先部署を担当者と初期世代で登録する",
            ("POST", "/api/groups", 201),
            'seen == (kind, name, ["operator"], 1)',
            readout=("世代", 1),
        ),
        "role-second": Operation(
            "第二の移管先部署を担当者と初期世代で登録する",
            ("POST", "/api/groups", 201),
            'seen == (kind, name, ["operator"], 1)',
            readout=("世代", 1),
        ),
        "role-source": Operation(
            "移管元は部署ではなく担当者が管理する初期世代のプロジェクトである",
            ("POST", "/api/groups", 201),
            'seen == (kind, name, ["operator"], 1)',
            readout=("世代", 1),
        ),
        "role-preview-first": Operation(
            "第一の移管先について初期世代と影響がないことを確認する",
            ("POST", CHANGE_PATH + "/preview", 200),
            '(preview["generation"], scope, bool(preview["receipt"])) == (generation, ([], [], 0), True)',
        ),
        "role-preview-second": Operation(
            "第二の移管先でも同じ初期世代で独立した確認票を受け取る",
            ("POST", CHANGE_PATH + "/preview", 200),
            '(preview["generation"], scope, bool(preview["receipt"])) == (generation, ([], [], 0), True)',
        ),
        "role-moved": Operation(
            "並行移管の一方だけがその移管先・担当者・確認票で確定する",
            ("POST", CHANGE_PATH, 200),
            'seen == (submitted["change"], submitted["receipt"], "operator", 1)',
        ),
        "role-conflict": Operation(
            "もう一方の移管は競合し、影響範囲の再確認を求める",
            ("POST", CHANGE_PATH, 409),
            'response.json() == {"detail": CHANGE_REFRESH}',
        ),
    },
    "tests/test_governance.py::test_directory_invitation": {
        "invite-without-email": Operation(
            "招待先メールアドレスの不足を該当項目に示す",
            ("POST", "/api/invitations", 422),
            'issues == [(["body", missing], "missing")]',
        ),
        "invite-without-name": Operation(
            "招待する人の氏名の不足を該当項目に示す",
            ("POST", "/api/invitations", 422),
            'issues == [(["body", missing], "missing")]',
        ),
        "invite-without-display_name": Operation(
            "招待する人の表示名の不足を該当項目に示す",
            ("POST", "/api/invitations", 422),
            'issues == [(["body", missing], "missing")]',
        ),
        "invite-not-admin": Operation(
            "管理者以外の招待を受け付けない",
            ("POST", "/api/invitations", 403),
            'response.json() == {"detail": DIRECTORY_RESTRICTED}',
            postcondition="snapshot() == before",
        ),
        "invite": Operation(
            "合成招待の利用者と氏名・表示名が指定どおりである",
            ("POST", "/api/invitations", 201),
            "response.json() == invited",
            postcondition='json.loads(function.invoke.call_args.kwargs["Payload"]) == body',
        ),
        "repeat-invite": Operation(
            "合成招待を再試行しても同じ利用者と氏名・表示名が返る",
            ("POST", "/api/invitations", 201),
            "response.json() == invited",
            postcondition='json.loads(function.invoke.call_args.kwargs["Payload"]) == body',
        ),
        "invite-conflict": Operation(
            "登録済みの利用者情報と異なる招待は確定しない",
            ("POST", "/api/invitations", 409),
            'response.json() == {"detail": "登録済みの利用者情報と一致しません。"}',
            postcondition="snapshot() == before",
        ),
        "invite-unavailable": Operation(
            "招待の結果を確認できないときは同じ内容での再試行を案内する",
            ("POST", "/api/invitations", 503),
            'response.json() == {"detail": expected}',
            postcondition="snapshot() == before",
        ),
        "invite-department": Operation(
            "招待した本人を部署の初期メンバーに登録する",
            ("POST", "/api/groups", 201),
            'saved == ("部署", ["admin"], [invited["id"]], 1)',
        ),
        "invited-member": Operation(
            "招待した人が所属一覧に表示される",
            ("GET", "/api/groups/{key}/members", 200),
            'any(r["name"] == body["name"] for r in response.json())',
            readout=("件数", 2),
        ),
        "invite-unrelated": Operation(
            "無関係な利用者には部署の所属一覧を表示しない",
            ("GET", "/api/groups/{key}/members", 404),
            'response.json() == {"detail": expected}',
        ),
    },
    "tests/test_governance.py::test_answer_handoff_requires_owner": {
        "handoff-question": Operation(
            "根拠不足で引用がなく、本人用の受付情報がそろう",
            ("POST", "/api/answers", 200),
            'seen == ("根拠不足", [], True, True)',
        ),
        "handoff-other": Operation(
            "別の利用者には質問者の要求番号に対応する履歴を示さない",
            ("POST", "/api/activity/{trace}/inquiries", 404),
            'response.json() == {"detail": INQUIRY_NO_EVENT}',
            postcondition="snapshot() == unchanged",
        ),
        **{
            key: Operation(
                "回答問い合わせの無効な証明条件を履歴不存在として拒否する",
                ("POST", "/api/activity/{trace}/inquiries", 404),
                'response.json() == {"detail": INQUIRY_NO_EVENT}',
                postcondition="snapshot() == unchanged",
            )
            for key in ("handoff-no-proof", "handoff-empty-proof", "handoff-wrong-proof", "handoff-other-scope")
        },
        "handoff-body": Operation(
            "質問本文を添えた引き継ぎは受け付けない",
            ("POST", "/api/activity/{trace}/inquiries", 422),
            'response.json() == {"detail": INQUIRY_NO_BODY}',
            postcondition="snapshot() == unchanged",
        ),
        "handoff-owner": Operation(
            "本人が明示した時だけ同じ要求番号の問い合わせを受け付ける",
            ("POST", "/api/activity/{trace}/inquiries", 200),
            'seen == ("reader", trace, "受付")',
        ),
        "handoff-repeat": Operation(
            "本人の再送には初回の受付と同じ内容を返す",
            ("POST", "/api/activity/{trace}/inquiries", 200),
            "response.json() == inquiry",
        ),
    },
    "tests/test_governance.py::test_inquiry_thread": {
        "thread-question": Operation(
            "引用できない回答に、申告者が問い合わせに使う受付情報を返す",
            ("POST", "/api/answers", 200),
            'seen == ("根拠不足", [], True, True)',
        ),
        "thread-submit": Operation(
            "回答の要求番号と申告者が一致した問い合わせを受け付ける",
            ("POST", "/api/activity/{trace}/inquiries", 200),
            'seen == ("reporter", answer["request_id"], "受付")',
        ),
        "unrelated-inquiries": Operation(
            "別の利用者の問い合わせ一覧は空である",
            ("GET", "/api/inquiry-threads", 200),
            "response.json() == []",
            readout=("件数", 0),
        ),
        "thread-unrelated": Operation(
            "関係のない利用者には引き受ける受付がない",
            ("POST", THREAD_PATH, 404),
            'response.json() == {"detail": INQUIRY_NO_RECEIPT}',
        ),
        "take-inquiry": Operation(
            "一人目が引き受けると、担当が一人目となり対応中に変わる",
            ("POST", "/api/inquiry-threads/{key}", 200),
            'seen == ("one", "対応中", 1)',
            readout=("世代", 1),
        ),
        "handover-inquiry": Operation(
            "二人目へ担当を引き継いでも対応中のままである",
            ("POST", "/api/inquiry-threads/{key}", 200),
            'seen == ("two", "対応中", 2)',
            readout=("世代", 2),
        ),
        "thread-stale-answer": Operation(
            "引継前の世代で回答すると一覧更新を求める",
            ("POST", THREAD_PATH, 409),
            'response.json() == {"detail": INQUIRY_CONFLICT}',
        ),
        "thread-former-answer": Operation(
            "担当交代後は現在の世代でも前任者は回答できない",
            ("POST", THREAD_PATH, 403),
            'response.json() == {"detail": INQUIRY_NO_PERMISSION}',
        ),
        "answer-inquiry": Operation(
            "回答すると回答済みに変わり、送信した内容と一致する",
            ("POST", "/api/inquiry-threads/{key}", 200),
            'seen == ("回答済み", 3, reply["answer"])',
            readout=("世代", 3),
        ),
        "thread-repeat-answer": Operation(
            "同じ回答の再送は世代が進んでいるため確定しない",
            ("POST", THREAD_PATH, 409),
            'response.json() == {"detail": INQUIRY_CONFLICT}',
        ),
        "thread-former-reads": Operation(
            "前任者の一覧には回答本文や経緯を表示しない",
            ("GET", "/api/inquiry-threads", 200),
            'seen == (receipt["id"], None, [], 3)',
            readout=("件数", 1),
        ),
        "thread-inbox": Operation(
            "運営の受付一覧では状態だけが回答済みに変わり、回答本文を含まない",
            ("GET", "/api/inquiries", 200),
            'seen == (receipt | {"status": "回答済み"}, False)',
            readout=("件数", 1),
        ),
        "thread-answer-outsider": Operation(
            "対象外の利用者には回答の通知や件数を表示しない",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
        ),
        "thread-answer-feed": Operation(
            "本人には未読かつ要対応の問い合わせ回答だけを表示する",
            ("GET", "/api/messages", 200),
            'seen == ("問い合わせ回答", "回答を確認してください", True, False, 1, 1)',
        ),
        "thread-reporter": Operation(
            "申告者の一覧に担当者の回答が届き、確認できる",
            ("GET", "/api/inquiry-threads", 200),
            'seen == (receipt["id"], reply["answer"], 3, ["確認"])',
            readout=("件数", 1),
        ),
        "close-inquiry": Operation(
            "申告者の確認で完了となる",
            ("POST", "/api/inquiry-threads/{key}", 200),
            '(row["status"], row["generation"]) == ("完了", 4)',
            readout=("世代", 4),
        ),
        "thread-answer-after-close": Operation(
            "回答を確認して完了すると通知と要対応件数を外す",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
        ),
        "thread-repeat-close": Operation(
            "完了確認の再送は再度確定せず一覧更新を求める",
            ("POST", THREAD_PATH, 409),
            'response.json() == {"detail": INQUIRY_CONFLICT}',
        ),
    },
    "tests/test_governance.py::test_notification_organizations": {
        "notice-unit": Operation(
            "公開通知の準備で部署の名前、責任者と初期世代を照合する",
            ("POST", "/api/groups", 201),
            'seen == ("部署", "公開部署", ["operator"], 1)',
            readout=("世代", 1),
        ),
        "notice-team": Operation(
            "公開通知の準備でプロジェクトと管轄部署の対応を照合する",
            ("POST", "/api/groups", 201),
            'seen == ("プロジェクト", "所属者だけの名称", root["id"], ["operator"], 1)',
            readout=("世代", 1),
        ),
        "notice-document": Operation(
            "指定したプロジェクトにまだ版がない文書を作る",
            ("POST", "/api/documents", 201),
            'seen == (project["id"], 1, None, None)',
        ),
        "notice-publication": Operation(
            "同じ文書に番号 2 の公開版を作り、下書きを残さない",
            ("POST", "/api/documents/{key}/revisions", 201),
            'seen == (document["id"], 2, None, True)',
        ),
        "notice-for-member": Operation(
            "所属者の公開通知 1 件には両方の組織名を表示する",
            ("GET", "/api/notices", 200),
            'seen == expected_notice and notice["organizations"] == ["公開部署", "所属者だけの名称"]',
            readout=("件数", 1),
        ),
        "notice-for-outsider": Operation(
            "非所属者にも同じ通知と公開部署名を表示し、非公開の名称は返さない",
            ("GET", "/api/notices", 200),
            '(seen, visible) == (expected_notice, (["公開部署"], False))',
            readout=("件数", 1),
        ),
    },
    "tests/test_governance.py::test_personal_notices": {
        "bulletin-group": Operation(
            "通知先の部署と責任者、構成員二人、初期世代を確認する",
            ("POST", "/api/groups", 201),
            'seen == ("編集部", "部署", ["owner"], ["one", "two"], 1)',
            readout=("世代", 1),
        ),
        "preview-bulletin": Operation(
            "通知先 3 人の確認だけでは未送信である",
            ("POST", "/api/bulletins", 200),
            'preview["count"] == 3 and preview["sent"] is False',
            post_fact=("送信済み", False),
        ),
        "before-send": Operation(
            "送信前の確認だけでは通知一覧に追加されない",
            ("GET", "/api/messages", 200),
            'response.json()["items"] == []',
            readout=("通知件数", 0),
        ),
        "stale-bulletin": Operation(
            "古い確認番号での送信は再確認を案内する",
            ("POST", "/api/bulletins", 409),
            'response.json() == {"detail": "周知の対象が変わりました。もう一度確認してください。"}',
        ),
        "send-bulletin": Operation(
            "確認した 3 人への送信が完了する",
            ("POST", "/api/bulletins", 200),
            'result["sent"] is True and result["count"] == 3 and result["receipt"] == preview["receipt"]',
            post_fact=("送信済み", True),
        ),
        "repeat-bulletin": Operation(
            "同じ通知を再送しても 3 人への送信済みの結果が返る",
            ("POST", "/api/bulletins", 200),
            'result["sent"] is True and result["count"] == 3 and result["receipt"] == preview["receipt"]',
            post_fact=("送信済み", True),
        ),
        "member-no-send": Operation(
            "普通の部署構成員は部署宛ての通知を送れない",
            ("POST", "/api/bulletins", 403),
            'set(response.json()) == {"detail"}',
        ),
        "first-recipient": Operation(
            "第一の受信者には同じ一件が未読で届く",
            ("GET", "/api/messages", 200),
            'seen == ("周知", "部署宛の連絡", False, 1, 0)',
            readout=("通知件数", 1),
        ),
        "mark-read": Operation(
            "選んだ通知を既読にし、未読が 0 件になる",
            ("PUT", "/api/messages/{key}/read", 200),
            '(row["id"], row["read"], result["unread"]) == (first["id"], True, 0)',
            readout=("通知件数", 1),
        ),
        "mark-read-again": Operation(
            "同じ通知を再度既読にしても未読が 0 件のままになる",
            ("PUT", "/api/messages/{key}/read", 200),
            '(row["id"], row["read"], result["unread"]) == (first["id"], True, 0)',
            readout=("通知件数", 1),
        ),
        "second-recipient": Operation(
            "第二の受信者は別の通知番号を持ち、第一の既読が影響しない",
            ("GET", "/api/messages", 200),
            'seen == (True, "部署宛の連絡", False, 1, 0)',
            readout=("通知件数", 1),
        ),
        "first-read-is-personal": Operation(
            "別の受信者の受付番号で既読にはできない",
            ("PUT", "/api/messages/{key}/read", 404),
            'set(response.json()) == {"detail"}',
        ),
        "bulletin-membership": Operation(
            "同じ部署から受信者一人を外し、責任者と更新世代を照合する",
            ("PUT", "/api/groups/{key}", 200),
            'seen == (key, ["owner"], ["one"], 2)',
            readout=("世代", 2),
        ),
        "bulletin-membership-changed": Operation(
            "所属が変わったら前の確認で再送できない",
            ("POST", "/api/bulletins", 409),
            'response.json() == {"detail": "周知の対象が変わりました。もう一度確認してください。"}',
        ),
        "removed-recipient": Operation(
            "所属から外れた人の通知・未読・要対応はすべて 0 件",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
            readout=("通知件数", 0),
        ),
    },
    "tests/test_governance.py::test_suspension_approval_impact": {
        "impact-readable-before": Operation(
            "停止前に閲覧許可された版を読む",
            ("GET", "/api/documents/{key}", 200),
            'response.json()["id"] == granted_doc["published"]',
        ),
        "impact-unknown-admin": Operation(
            "停止前の不明な管理者属性を可能性と確定審査に分ける",
            ("POST", "/api/organization-changes/preview", 200),
            'admin_doc["id"] in uncertain["admin_possible"] and admin_doc["id"] not in uncertain["reviews"]',
            post_fact=("単独担当件数", 1),
        ),
        "impact-grant-preview": Operation(
            "管理権限付与の確認票を得る",
            ("POST", "/api/organization-changes/preview", 200),
            'grant_ticket["generation"] == 0',
        ),
        "impact-grant": Operation(
            "対象者への管理権限付与を確定する",
            ("POST", "/api/organization-changes", 200),
            'response.json()["actor"] == "owner" and response.json()["command"]["target"] == user',
        ),
        "impact-stop-preview": Operation(
            "停止の公開審査・未処理閲覧・既承認・単独担当・残る管理者を照合する",
            ("POST", "/api/organization-changes/preview", 200),
            "seen == wanted",
            post_fact=("単独担当件数", 1),
        ),
        "impact-intervening-vote": Operation(
            "確認後に対象者が第一段階を承認する",
            ("POST", "/api/documents/{key}/votes", 200),
            'advanced["draft"] == review["draft"] and advanced["published"] is None',
        ),
        "impact-old-ticket": Operation(
            "判断が変化した古い停止確認票を拒否する",
            ("POST", "/api/organization-changes", 409),
            'response.json() == {"detail": CHANGE_REFRESH}',
        ),
        "impact-stop-refresh": Operation(
            "対象件数が同じでも判断の変更を最新基礎へ反映する",
            ("POST", "/api/organization-changes/preview", 200),
            'latest["reviews"] == before["reviews"] and latest["basis"] != before["basis"]',
            post_fact=("単独担当件数", 1),
        ),
        "impact-stop": Operation(
            "最新確認票だけで利用停止を確定する",
            ("POST", "/api/organization-changes", 200),
            'seen == (latest["receipt"], "owner", user)',
        ),
        "impact-stop-repeat": Operation(
            "同じ停止再送は同じ監査記録を返す",
            ("POST", "/api/organization-changes", 200),
            "response.json() == applied",
        ),
        "impact-retained-admin": Operation(
            "操作者の管理権限を維持する",
            ("GET", "/api/me", 200),
            'response.json() == {"subject": "owner", "auditor": False, "admin": True}',
        ),
        "impact-roster": Operation(
            "同名別人と停止対象を識別する",
            ("GET", "/api/groups/{key}/members", 200),
            'seen == ("利用停止", "有効", True)',
        ),
        "impact-stopped-me": Operation(
            "停止後の古いセッションを拒否する",
            ("GET", "/api/me", 403),
            'response.json() == {"detail": PROFILE_SUSPENDED}',
        ),
        "impact-stopped-profile": Operation(
            "停止後は本人情報の保存を拒否する",
            ("PUT", "/api/profile", 403),
            'response.json() == {"detail": PROFILE_SUSPENDED}',
        ),
        "impact-stopped-admin": Operation(
            "停止後は管理権限付きの古い認証情報でも操作できない",
            ("POST", "/api/organization-changes/preview", 403),
            'response.json() == {"detail": PROFILE_SUSPENDED}',
        ),
        "impact-access-state": Operation(
            "停止で影響する委任と既承認の閲覧権だけを再申請へする",
            ("GET", "/api/access-requests", 200),
            'seen == ("再申請が必要", "再申請が必要", "承認待ち")',
        ),
        "impact-readable-after": Operation(
            "以前の閲覧権で停止後の文書を読み出せない",
            ("GET", "/api/documents/{key}", 404),
            'response.json() == {"detail": "文書が見つかりません。"}',
        ),
        "impact-attachment-after": Operation(
            "同じ停止済み閲覧権で添付を取得できない",
            ("GET", "/api/documents/{key}/attachments/{name}", 404),
            'response.json() == {"detail": "文書が見つかりません。"}',
        ),
        "impact-reapply-blocked": Operation(
            "停止済みの担当だけで再申請できない",
            ("POST", "/api/documents/{key}/access-requests", 409),
            'response.json() == {"detail": "利用停止した担当者の承認経路を確認してください。"}',
        ),
        "impact-peer-continues": Operation(
            "有効な別担当者の共有閲覧承認を維持する",
            ("POST", "/api/access-requests/{key}/votes", 200),
            'response.json()["status"] == "承認済み"',
        ),
        "impact-stale-review": Operation(
            "停止者の古い承認を引き継ぐ公開投票を拒否する",
            ("POST", "/api/documents/{key}/votes", 409),
            'response.json() == {"detail": "承認者が変更されました。再提出してください。"}',
        ),
    },
    "tests/test_governance.py::test_profile_suspension": {
        "first-profile": Operation(
            "一人目のプロフィールの初期世代を確認する",
            ("GET", "/api/profile", 200),
            'response.json()["generation"] == 0',
            readout=("世代", 0),
        ),
        "extra-first-profile": Operation(
            "一人目の本人更新には権限項目を含められない",
            ("PUT", "/api/profile", 422),
            'issues == [(["body", "admin"], "extra_forbidden")]',
        ),
        "update-first-profile": Operation(
            "一人目の表示名を保存し、本人の世代だけが 1 になる",
            ("PUT", "/api/profile", 200),
            '(saved["generation"], saved["display_name"]) == (1, body["display_name"])',
            readout=("世代", 1),
        ),
        "stale-first-profile": Operation(
            "一人目の更新を古い世代で再送すると再確認を求める",
            ("PUT", "/api/profile", 409),
            'response.json() == {"detail": PROFILE_CONFLICT}',
        ),
        "restricted-first-profile": Operation(
            "一般利用者の一人目には停止の確認票を渡さない",
            ("POST", CHANGE_PATH + "/preview", 403),
            'response.json() == {"detail": DIRECTORY_RESTRICTED}',
        ),
        "second-profile": Operation(
            "二人目の初期世代は一人目の保存に影響されない",
            ("GET", "/api/profile", 200),
            'response.json()["generation"] == 0',
            readout=("世代", 0),
        ),
        "extra-second-profile": Operation(
            "二人目の本人更新には権限項目を含められない",
            ("PUT", "/api/profile", 422),
            'issues == [(["body", "admin"], "extra_forbidden")]',
        ),
        "update-second-profile": Operation(
            "二人目が同じ表示名を保存しても初回の世代が 1 になる",
            ("PUT", "/api/profile", 200),
            '(saved["generation"], saved["display_name"]) == (1, body["display_name"])',
            readout=("世代", 1),
        ),
        "stale-second-profile": Operation(
            "二人目の更新を古い世代で再送すると再確認を求める",
            ("PUT", "/api/profile", 409),
            'response.json() == {"detail": PROFILE_CONFLICT}',
        ),
        "restricted-second-profile": Operation(
            "一般利用者の二人目には停止の確認票を渡さない",
            ("POST", CHANGE_PATH + "/preview", 403),
            'response.json() == {"detail": DIRECTORY_RESTRICTED}',
        ),
        "profile-admin-before": Operation(
            "停止対象は停止前に自身の管理権限を持つ",
            ("GET", "/api/me", 200),
            'response.json() == {"subject": "person", "auditor": False, "admin": True}',
        ),
        "profile-self": Operation(
            "操作している管理者本人の利用停止は事前確認で拒む",
            ("POST", CHANGE_PATH + "/preview", 422),
            'response.json() == {"detail": "操作中の管理者を停止できません。"}',
        ),
        "profile-project": Operation(
            "引継ぎ対象のプロジェクトは本人だけが初代責任者になる",
            ("POST", "/api/groups", 201),
            'seen == (project["kind"], ["person"], 1)',
            readout=("世代", 1),
        ),
        "sole-project": Operation(
            "利用停止を確定する前に、単独担当のプロジェクト 1 件を識別する",
            ("POST", "/api/organization-changes/preview", 200),
            'preview["sole"] == [team["id"]]',
            post_fact=("単独担当件数", 1),
        ),
        "profile-change": Operation(
            "表示名の変更で本人だけの世代が二つ目に進む",
            ("PUT", "/api/profile", 200),
            'seen == ("person", 2, "変更")',
            readout=("世代", 2),
        ),
        "profile-expired": Operation(
            "本人情報を変更した後は元の利用停止確認票を確定できない",
            ("POST", CHANGE_PATH, 409),
            'response.json() == {"detail": CHANGE_REFRESH}',
        ),
        "profile-refresh": Operation(
            "最新世代で単独担当の対象を確認し、旧確認票とは区別する",
            ("POST", CHANGE_PATH + "/preview", 200),
            'seen == (2, [team["id"]], True)',
            post_fact=("単独担当件数", 1),
        ),
        "profile-stale-impact": Operation(
            "担当中の処理が変わったときは古い利用停止確認票で確定できない",
            ("POST", CHANGE_PATH, 409),
            'response.json() == {"detail": CHANGE_REFRESH}',
        ),
        "profile-work-impact": Operation(
            "利用停止前に管理する文書と担当中の審査・問い合わせを区別して確認する",
            ("POST", CHANGE_PATH + "/preview", 200),
            'seen == (["owned", "review"], ["applicant", "reviewer"], ["assigned"], 3)',
        ),
        "profile-stop": Operation(
            "確認時の影響範囲と対象者を一致させ利用停止を記録する",
            ("POST", CHANGE_PATH, 200),
            'seen == (ticket["receipt"], "admin", change | {"parent": None}, ticket)',
        ),
        "profile-repeat": Operation(
            "同じ停止を再送したときは初回と同じ監査記録を返す",
            ("POST", CHANGE_PATH, 200),
            "response.json() == stopped",
        ),
        "profile-admin-remains": Operation(
            "別管理者の利用停止後も操作した管理者の権限を保つ",
            ("GET", "/api/me", 200),
            'response.json() == {"subject": "admin", "auditor": False, "admin": True}',
        ),
        "profile-stopped-account": Operation(
            "停止済みの本人は既存のセッションで利用者情報を取得できない",
            ("GET", "/api/me", 403),
            'response.json() == {"detail": PROFILE_SUSPENDED}',
        ),
        "profile-stopped-view": Operation(
            "利用停止後は本人のプロフィールも読み出せない",
            ("GET", "/api/profile", 403),
            'response.json() == {"detail": PROFILE_SUSPENDED}',
        ),
        "profile-namesake": Operation(
            "同名の別人の利用者番号・氏名・表示名・世代は変わらない",
            ("GET", "/api/profile", 200),
            'seen == ("second", body["name"], body["display_name"], 1)',
            readout=("世代", 1),
        ),
        "profile-namesake-role": Operation(
            "同名の別人に管理権限や監査権限は付かない",
            ("GET", "/api/me", 200),
            'response.json() == {"subject": "second", "auditor": False, "admin": False}',
        ),
    },
    "tests/test_governance.py::test_personal_shelf": {
        "shelf-publish": Operation(
            "準備: 承認した下書きを公開版にし、更新番号を一つ進める",
            ("POST", "/api/documents/{key}/votes", 200),
            'seen == (document, vote["revision"], None, vote["expected"] + 1)',
        ),
        "shelf-request": Operation(
            "準備: 読者本人が最初の閲覧申請を作る",
            ("POST", "/api/documents/{key}/access-requests", 201),
            'seen == (document, "reader", "承認待ち", 1, [])',
            expected_state=("承認待ち", 1),
        ),
        "shelf-grant": Operation(
            "準備: 承認者が同じ閲覧申請を承認し世代を進める",
            ("POST", "/api/access-requests/{key}/votes", 200),
            'seen == (request["id"], "承認済み", 2, ["approver"])',
            expected_state=("承認済み", 2),
        ),
        "shelf-read": Operation(
            "閲覧承認された読者は目的の文書の公開版を開く",
            ("GET", "/api/documents/{key}", 200),
            'seen == (document, vote["revision"], "運用手順", "公開済み")',
        ),
        "stale-favorite": Operation(
            "公開版と異なる版のお気に入り登録を拒む",
            ("PUT", "/api/shelf/{key}", 409),
            'response.json() == {"detail": "公開版が変わりました。"}',
        ),
        "add-favorite": Operation(
            "現在の公開版をお気に入りに追加する",
            ("PUT", "/api/shelf/{key}", 200),
            'response.json()["favorite"] is True',
        ),
        "recent-start": Operation(
            "最近開いた文書は 1 件で、対象の公開版と題名が一致する",
            ("GET", "/api/shelf", 200),
            '(row["id"], row["revision"], row["title"]) == (document, vote["revision"], "運用手順")',
            readout=("件数", 1),
        ),
        "favorites": Operation(
            "追加したお気に入りが 1 件ある",
            ("GET", "/api/shelf", 200),
            "len(response.json()) == 1",
            readout=("件数", 1),
        ),
        "hide-recent": Operation(
            "最近の履歴から取り除いてもお気に入りは残る",
            ("PUT", "/api/shelf/{key}", 200),
            'response.json() == {"favorite": True}',
        ),
        "hidden-recent": Operation(
            "履歴から取り除くと最近の文書には表示しない",
            ("GET", "/api/shelf", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "favorite-after-hide": Operation(
            "履歴を隠しても同じ公開版がお気に入りの 1 件に残る",
            ("GET", "/api/shelf", 200),
            '(row["id"], row["revision"], row["title"]) == (document, vote["revision"], "運用手順")',
            readout=("件数", 1),
        ),
        "shelf-reopen": Operation(
            "開き直した文書の内容は最初に開いた公開版と同じ",
            ("GET", "/api/documents/{key}", 200),
            "response.json() == version",
        ),
        "remove-favorite": Operation(
            "解除するとお気に入りではなくなる",
            ("PUT", "/api/shelf/{key}", 200),
            'response.json() == {"favorite": False}',
        ),
        "recent-after-reopen": Operation(
            "開き直した公開版が最近の文書に戻り、お気に入り解除の影響を受けない",
            ("GET", "/api/shelf", 200),
            '(row["id"], row["revision"], row["title"]) == (document, vote["revision"], "運用手順")',
            readout=("件数", 1),
        ),
        "restore-favorite": Operation(
            "同じ公開版をお気に入りに再登録できる",
            ("PUT", "/api/shelf/{key}", 200),
            'response.json() == {"favorite": True}',
        ),
        "another-favorites": Operation(
            "読者のお気に入りは別の利用者の一覧に現れない",
            ("GET", "/api/shelf", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "shelf-revoke": Operation(
            "同じ文書への閲覧権を取り消すと状態と世代だけ進む",
            ("POST", "/api/access-requests/{key}/revocation", 200),
            'seen == (request["id"], document, "取消済み", 3)',
            expected_state=("取消済み", 3),
        ),
        "recent-after-revoke": Operation(
            "閲覧権の取消後は最近の文書に題名を返さない",
            ("GET", "/api/shelf", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "favorites-after-revoke": Operation(
            "閲覧権の取消後はお気に入りにも題名を返さない",
            ("GET", "/api/shelf", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "refuse-favorite": Operation(
            "閲覧できない文書のお気に入り登録を拒み、本文は掲載しない",
            ("PUT", "/api/shelf/{key}", 404),
            'set(response.json()) == {"detail"}',
        ),
    },
    "tests/test_governance.py::test_access_withdrawal": {
        "access-feed-applicant-no-review": Operation(
            "申請者には自身の閲覧承認依頼を表示しない",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
        ),
        "repeat-pending": Operation(
            "承認待ちの申請を再送しても同じ申請の同じ世代を返す",
            ("POST", ACCESS_REQUEST, 201),
            '(pending["id"], pending["generation"], pending["status"]) == (key, generation, "承認待ち")',
            expected_state=("承認待ち", 1),
        ),
        "access-feed-approval": Operation(
            "閲覧承認依頼を対象者に未読・要対応として表示する",
            ("GET", "/api/messages", 200),
            'seen == ("閲覧承認依頼", key, "運用手順", False, 1, 1)',
        ),
        "access-feed-approval-read": Operation(
            "閲覧承認依頼は既読後も要対応に残る",
            ("PUT", "/api/messages/{key}/read", 200),
            'seen == ("閲覧承認依頼", key, "運用手順", True, 0, 1)',
        ),
        "approver-withdraw": Operation(
            "承認担当者は申請者の代わりに閲覧申請を取り下げられない",
            ("POST", "/api/access-requests/{key}/withdrawal", 403),
            'response.json() == {"detail": "この操作を行う権限がありません。"}',
        ),
        "withdraw-access": Operation(
            "申請者本人が閲覧申請を取り下げ、同じ申請の世代が一つ進む",
            ("POST", "/api/access-requests/{key}/withdrawal", 200),
            'seen == (key, applicant, "取下げ", generation + 1)',
            expected_state=("取下げ", 2),
        ),
        "repeat-withdraw": Operation(
            "取下げ前の世代では閲覧申請を重ねて取り下げられない",
            ("POST", "/api/access-requests/{key}/withdrawal", 409),
            'response.json() == {"detail": "申請状態が変わりました。"}',
        ),
        "resubmit-access": Operation(
            "取下げ後に同じ文書へ再申請すると新しい世代で未投票になる",
            ("POST", ACCESS_REQUEST, 201),
            'seen == (key, generation + 2, "承認待ち", [])',
            expected_state=("承認待ち", 3),
        ),
        "prior-access-vote": Operation(
            "取下げた申請への承認を再申請には適用しない",
            ("POST", "/api/access-requests/{key}/votes", 409),
            'response.json() == {"detail": "申請状態または承認経路が変わりました。"}',
        ),
        "return-access": Operation(
            "再申請を差し戻すと承認票を増やさず世代が一つ進む",
            ("POST", "/api/access-requests/{key}/votes", 200),
            'seen == (key, "差戻し", generation + 3, [])',
            expected_state=("差戻し", 4),
        ),
        "access-feed-reviewer-no-return": Operation(
            "審査担当には申請者宛て差戻し通知を表示しない",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
        ),
        "reviewer-list": Operation(
            "承認者の一覧では対象の申請に差戻し理由を表示しない",
            ("GET", "/api/access-requests", 200),
            'task["id"] == key and reject["reason"] not in response.text',
            readout=("件数", 1),
        ),
        "access-feed-return": Operation(
            "閲覧差戻しを対象者に未読・要対応として表示する",
            ("GET", "/api/messages", 200),
            'seen == ("閲覧差戻し", key, "運用手順", False, 1, 1)',
        ),
        "access-feed-return-read": Operation(
            "閲覧差戻しは既読後も要対応に残る",
            ("PUT", "/api/messages/{key}/read", 200),
            'seen == ("閲覧差戻し", key, "運用手順", True, 0, 1)',
        ),
        "applicant-list": Operation(
            "申請者本人は同じ申請の差戻し理由を読める",
            ("GET", "/api/access-requests", 200),
            '(task["id"], task["decision"]["reason"]) == (key, reject["reason"])',
            readout=("件数", 1),
        ),
        "after-rejection": Operation(
            "差戻し後の申請は新しい世代で投票を引き継がない",
            ("POST", ACCESS_REQUEST, 201),
            'seen == (key, "承認待ち", generation + 4, [])',
            expected_state=("承認待ち", 5),
        ),
        "reassigned-feed-before": Operation(
            "同じ閲覧申請が現在の担当者に出る",
            ("GET", "/api/messages", 200),
            '(current_notice["kind"], current_notice["target"]) == ("閲覧承認依頼", key)',
        ),
        "reassigned-read-before": Operation(
            "現在の担当者が既読にしても未処理の申請を残す",
            ("PUT", "/api/messages/{key}/read", 200),
            '(feed["items"][0]["read"], feed["unread"], feed["pending"]) == (True, 0, 1)',
        ),
        "reassigned-team-before": Operation(
            "編集担当の変更前の責任者と世代を読む",
            ("GET", "/api/groups", 200),
            '(team["leaders"], team["generation"]) == (["owner", "approver"], 1)',
        ),
        "reassigned-team-change": Operation(
            "申請を変更せず組織の責任者だけを更新する",
            ("PUT", "/api/groups/{key}", 200),
            '(roster["leaders"], roster["generation"]) == (["owner"], 2)',
        ),
        "reassigned-former-feed": Operation(
            "担当資格を外した同じ利用者に通知も件数も出さない",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
        ),
        "reassigned-active-request": Operation(
            "有効な担当者には同じ世代の承認待ち申請が残る",
            ("GET", "/api/access-requests", 200),
            'seen == (key, "承認待ち", fresh["generation"], True)',
        ),
        "reassigned-active-feed": Operation(
            "有効な担当者に同じ申請の件名と要対応を表示する",
            ("GET", "/api/messages", 200),
            'seen == ("閲覧承認依頼", key, "運用手順", 1)',
        ),
    },
    "tests/test_governance.py::test_publication_withdrawal": {
        "reviewer-withdraw": Operation(
            "承認者は作成者に代わって公開申請を取り下げられない",
            ("POST", DOCUMENT + "/withdrawal", 403),
            'response.json() == {"detail": "この操作を行う権限がありません。"}',
        ),
        "withdraw-publication": Operation(
            "初回の公開申請を取り下げると、下書きも公開版もなく更新番号が一つ進む",
            ("POST", "/api/documents/{key}/withdrawal", 200),
            'seen == (None, None, version["expected"] + 1)',
            cleared_sequence=3,
        ),
        "repeat-publication-withdraw": Operation(
            "同じ更新番号で二度目の公開取下げはできない",
            ("POST", DOCUMENT + "/withdrawal", 409),
            'response.json() == {"detail": "承認状態が変わりました。"}',
        ),
        "resubmit-publication": Operation(
            "再提出した版は取下げた版と異なり、まだ公開されない",
            ("POST", DOCUMENT + "/revisions", 201),
            'seen == (record["sequence"] + 1, None, True, True)',
        ),
        "prior-publication-vote": Operation(
            "取下げた旧版への承認を再提出版には適用しない",
            ("POST", DOCUMENT + "/votes", 409),
            'response.json() == {"detail": "承認状態が変わりました。"}',
        ),
        "return-publication": Operation(
            "再提出版を差し戻すと未公開のまま審査中の版がなくなり更新番号が進む",
            ("POST", DOCUMENT + "/votes", 200),
            'state == (new["sequence"] + 1, None, None)',
        ),
        "reviewer-workspace": Operation(
            "承認者が再提出版を開いても差戻し理由を表示しない",
            ("GET", DOCUMENT, 200),
            'viewed["id"] == new["draft"] and reject["reason"] not in response.text',
        ),
        "owner-workspace": Operation(
            "作成者の作業画面では該当する再提出版の差戻し理由を表示する",
            ("GET", DOCUMENT, 200),
            '(viewed["id"], viewed["decision"]["reason"]) == (new["draft"], reject["reason"])',
        ),
        "returned-publication-feed": Operation(
            "再提出版の差戻しを本人の要対応通知に表示する",
            ("GET", "/api/messages", 200),
            'seen == ("公開差戻し", document, proposal["title"], False, 1, 1)',
        ),
        "returned-publication-non-owner": Operation(
            "申請本人でなければ差戻しの件名・件数を表示しない",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
        ),
        "notice-resubmit-publication": Operation(
            "差戻した版とは別の未公開版を再提出する",
            ("POST", "/api/documents/{key}/revisions", 201),
            'ready["published"] is None and ready["draft"] != new["draft"]',
        ),
        "notice-accept-publication": Operation(
            "再提出した版を公開する",
            ("POST", "/api/documents/{key}/votes", 200),
            'response.json()["published"] == ready["draft"]',
        ),
        "published-document-feed": Operation(
            "公開先に公開版名と未読1件だけを表示する",
            ("GET", "/api/messages", 200),
            'seen == ("公開", document, resubmit["title"], False, 1, 0)',
        ),
        "published-document-outsider": Operation(
            "公開対象外には公開版名も件数も表示しない",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
        ),
    },
    "tests/test_governance.py::test_audit_scope_snapshot": {
        "first-page": Operation(
            "検索時点に属する同一要求の許可範囲を最初の頁で返す",
            ("GET", "/api/audit-records", 200),
            '(first["total"], first["page"], first["pages"]) == (5, 1, 3)',
        ),
        "second-page": Operation(
            "検索時点より新しい追加を混ぜず次頁を返す",
            ("GET", "/api/audit-records", 200),
            '(second["total"], second["page"], second["snapshot"]) == (5, 2, first["snapshot"])',
        ),
        "third-page": Operation(
            "同じ検索の最終頁を返す",
            ("GET", "/api/audit-records", 200),
            '(third["total"], third["page"], len(third["rows"])) == (5, 3, 1)',
        ),
        "snapshot-export": Operation(
            "全ページと同一の許可範囲を出力する", ("POST", "/api/audit-export", 200), "response.json() == seen"
        ),
        "combined-filter": Operation(
            "要求ID・文書・操作・期間を合わせて判断記録を照合する",
            ("GET", "/api/audit-records", 200),
            'response.json()["rows"] == [judgment]',
            audit_period=(("start", "2026-12-02"), ("end", "2026-12-02")),
        ),
        "jst-boundary": Operation(
            "日本時間の開始日を含め終了日の翌日を含めない",
            ("GET", "/api/audit-records", 200),
            '{row["id"] for row in response.json()["rows"]} == {row["id"] for row in selected[:-1]}',
            audit_period=(("start", "2026-12-02"), ("end", "2026-12-02")),
        ),
        "late-commit": Operation(
            "検索時点内に遅れて確定した行の追加を検知する",
            ("GET", "/api/audit-records", 409),
            "response.json() == conflict",
        ),
        "lost-page": Operation(
            "対象所属から外れた旧検索の次頁を拒否する",
            ("GET", "/api/audit-records", 409),
            "response.json() == conflict",
        ),
        "lost-export": Operation(
            "対象所属から外れた旧検索の出力を拒否する",
            ("POST", "/api/audit-export", 409),
            "response.json() == conflict",
        ),
        "current-scope": Operation(
            "検索をやり直すと現在許可された文書だけを返す",
            ("GET", "/api/audit-records", 200),
            '{row["document"] for row in current["rows"]} == {"a"}',
        ),
        "current-export": Operation(
            "最新の検索範囲に限って出力する",
            ("POST", "/api/audit-export", 200),
            'response.json() == current["rows"]',
        ),
        "ordinary-list": Operation(
            "監査権限のない利用者の検索を拒否する",
            ("GET", "/api/audit-records", 403),
            'response.json() == {"detail": INQUIRY_NO_PERMISSION}',
        ),
        "ordinary-export": Operation(
            "監査権限のない利用者の出力を拒否する",
            ("POST", "/api/audit-export", 403),
            'response.json() == {"detail": INQUIRY_NO_PERMISSION}',
        ),
        "actual-group": Operation(
            "判断用の合成組織を作る",
            ("POST", "/api/groups", 201),
            'real_group["name"] == group_input["name"]',
        ),
        "actual-document": Operation(
            "二段階の公開・閲覧承認を設定する",
            ("POST", "/api/documents", 201),
            'created["project"] == real_group["id"]',
        ),
        "actual-draft": Operation(
            "審査中はまだ公開されない",
            ("POST", "/api/documents/{key}/revisions", 201),
            'pending["draft"] and pending["published"] is None',
        ),
        "actual-first-publication": Operation(
            "理由付きの第一公開承認では未公開を維持する",
            ("POST", "/api/documents/{key}/votes", 200),
            'first_approval["published"] is None',
        ),
        "actual-final-publication": Operation(
            "理由を省略した最終承認で指定版を公開する",
            ("POST", "/api/documents/{key}/votes", 200),
            'final_approval["published"] == pending["draft"]',
        ),
        "actual-access-request": Operation(
            "読者が閲覧を申請する",
            ("POST", "/api/documents/{key}/access-requests", 201),
            'access["status"] == "承認待ち"',
        ),
        "actual-first-access": Operation(
            "理由付き閲覧承認は段階の途中である",
            ("POST", "/api/access-requests/{key}/votes", 200),
            'first_access["status"] == "承認待ち"',
        ),
        "actual-final-access": Operation(
            "閲覧の最終段階を承認する",
            ("POST", "/api/access-requests/{key}/votes", 200),
            'final_access["status"] == "承認済み"',
        ),
        "actual-new-draft": Operation(
            "公開版と異なる改訂を申請する",
            ("POST", "/api/documents/{key}/revisions", 201),
            'later_draft["draft"] != final_approval["published"]',
        ),
        "actual-return": Operation(
            "差戻しで旧公開版を残す",
            ("POST", "/api/documents/{key}/votes", 200),
            'returned["published"] == final_approval["published"] and returned["draft"] is None',
        ),
        "actual-decision-audit": Operation(
            "実際の要求IDから理由記録の有無と判断を照合する",
            ("GET", "/api/audit-records", 200),
            'len(actual["rows"]) == 1 and actual["rows"][0]["decision"]["reason_recorded"] is True',
        ),
        "actual-decision-export": Operation(
            "同じ検索時点の実際の判断だけを出力する",
            ("POST", "/api/audit-export", 200),
            'response.json() == actual["rows"]',
        ),
        "actual-mismatched-decision": Operation(
            "別版の判断を同じ記録として表示しない",
            ("GET", "/api/audit-records", 200),
            'mismatch["decision"] is None and mismatch["reason_recorded"] is None',
        ),
        "actual-other-organization": Operation(
            "別組織の監査担当には判断を表示しない",
            ("GET", "/api/audit-records", 200),
            'response.json()["rows"] == []',
        ),
    },
    "tests/test_governance.py::test_usage_and_audit_export": {
        "search-arrival": Operation(
            "検索結果から対象文書の公開版に到達する",
            ("GET", DOCUMENT, 200),
            '(row["document"], row["id"]) == (document, revision)',
        ),
        "direct-view": Operation(
            "直接開いても同じ文書の同じ公開版を表示する",
            ("GET", DOCUMENT, 200),
            '(row["document"], row["id"]) == (document, revision)',
        ),
        "usage-answer": Operation(
            "回答は対象文書の公開版の第 1 節だけを引用する",
            ("POST", "/api/answers", 200),
            '(citation["document"], citation["revision"], citation["section"]) == (document, revision, 1)',
        ),
        "reader-export": Operation(
            "読者には監査記録の出力を許可しない",
            ("POST", "/api/audit-export", 403),
            'response.json() == {"detail": "この操作を行う権限がありません。"}',
        ),
        "hidden-usage": Operation(
            "集計対象のない利用者には空の一覧を返す",
            ("GET", "/api/usage", 200),
            "response.json() == []",
            readout=("件数", 0),
        ),
        "owner-usage": Operation(
            "対象 3 人のうち読者 1 人、閲覧 2 回、検索到達と回答参照が各 1 回である",
            ("GET", "/api/usage", 200),
            "summary == expected",
            readout=("件数", 1),
            audit_period=(),
        ),
        "repeat-usage": Operation(
            "再集計しても同じ値であり、集計操作で閲覧は増えない",
            ("GET", "/api/usage", 200),
            "response.json() == [summary]",
            readout=("件数", 1),
            audit_period=(),
        ),
        "future-usage": Operation(
            "将来の期間は文書を残して利用件数を 0 にする",
            ("GET", "/api/usage", 200),
            "response.json() == [expected | dict(readers=0, views=0, arrivals=0, citations=0)]",
            readout=("件数", 1),
            audit_period=(("start", "2100-01-01"),),
        ),
        "view-export": Operation(
            "指定した文書の閲覧 2 回だけを重複なく出力し、本文は含めない",
            ("POST", "/api/audit-export", 200),
            "events == [view, view] and distinct == (2, 2) and text not in str(output)",
            readout=("件数", 2),
            audit_period=(),
        ),
        "trace-export": Operation(
            "要求を一つ指定するとその閲覧記録だけが一致する",
            ("POST", "/api/audit-export", 200),
            "response.json() == [chosen]",
            readout=("件数", 1),
            audit_period=(),
        ),
        "future-audit": Operation(
            "所属する監査担当者が 2100-01-01 以降に限定すると記録は 0 件",
            ("POST", "/api/audit-export", 200),
            "response.json() == []",
            empty_list=True,
            audit_period=(("start", "2100-01-01"),),
        ),
        "invalid-period": Operation(
            "終了日が開始日より前なら監査出力の期間の修正を求める",
            ("POST", "/api/audit-export", 422),
            'response.json() == {"detail": "期間を確認してください。"}',
            audit_period=(("start", "2026-02-02"), ("end", "2026-01-01")),
        ),
        "outside-audit": Operation(
            "対象組織に所属しない監査担当者には期間指定なしでも記録を返さない",
            ("POST", "/api/audit-export", 200),
            "response.json() == []",
            empty_list=True,
            audit_period=(),
        ),
        "revoke-reader": Operation(
            "閲覧承認を取り消し、該当申請の世代を一つ進める",
            ("POST", REVOKE, 200),
            '(grant["id"], grant["status"], grant["generation"]) == (key, "取消済み", generation + 1)',
            expected_state=("取消済み", 3),
        ),
        "revoked-usage": Operation(
            "取消後は対象人数が 2 人になり旧読者の閲覧や引用を除外する",
            ("GET", "/api/usage", 200),
            "response.json() == [revoked]",
            readout=("件数", 1),
            audit_period=(),
        ),
        "usage-workspace": Operation(
            "作業画面で対象文書の公開版と更新番号を確認する",
            ("GET", DOCUMENT, 200),
            '(settings["id"], settings["published"], settings["sequence"]) == (document, revision, 3)',
        ),
        "usage-unpublished": Operation(
            "同じ所属に別の未公開文書を作成しリーダー承認を要求する",
            ("POST", "/api/documents", 201),
            'state == (scope["project"], scope["steps"], 1, None, None) and draft["id"] != document',
        ),
        "usage-submit": Operation(
            "別文書の初版は承認待ちであり公開版を持たない",
            ("POST", DOCUMENT + "/revisions", 201),
            'state == (draft["id"], True, None, draft["sequence"] + 1)',
        ),
        "exclude-unpublished": Operation(
            "承認前の文書を除き元の公開文書だけを集計する",
            ("GET", "/api/usage", 200),
            "response.json() == [revoked]",
            readout=("件数", 1),
            audit_period=(),
        ),
        "usage-documents": Operation(
            "作業一覧に公開版と承認前の 2 文書があり、それぞれの版と更新番号が正しい",
            ("GET", "/api/documents", 200),
            "len(rows) == 2 and revisions == versions",
            readout=("件数", 2),
        ),
        "usage-pause": Operation(
            "対象文書の公開版を変えずに掲載を止める",
            ("POST", DOCUMENT + "/publication", 200),
            'state == (stop["expected"] + 1, revision, True)',
        ),
        "exclude-paused": Operation(
            "掲載停止中は集計候補に残さない",
            ("GET", "/api/usage", 200),
            "response.json() == []",
            readout=("件数", 0),
            audit_period=(),
        ),
        "retained-export": Operation(
            "掲載停止後も元の閲覧 2 回の監査記録をそのまま保持する",
            ("POST", "/api/audit-export", 200),
            'sorted(response.json(), key=lambda r: r["id"]) == sorted(output, key=lambda r: r["id"])',
            readout=("件数", 2),
            audit_period=(),
        ),
        "usage-resume": Operation(
            "同じ版を再公開して更新番号が一つ進む",
            ("POST", DOCUMENT + "/publication", 200),
            'state == (resume["expected"] + 1, revision, False)',
        ),
        "reopened-usage": Operation(
            "再公開しても失効した読者のアクセスや集計値を復活させない",
            ("GET", "/api/usage", 200),
            "response.json() == [revoked]",
            readout=("件数", 1),
            audit_period=(),
        ),
    },
    "tests/test_governance.py::test_usage_after_membership_move": {
        "managed-team": Operation(
            "管理プロジェクトに監査担当を登録する",
            ("POST", "/api/groups", 201),
            'group == (name, kind, body["leaders"], members, 1)',
        ),
        "first-team": Operation(
            "一つ目の所属先に監査担当と読者を登録する",
            ("POST", "/api/groups", 201),
            'group == (name, kind, body["leaders"], members, 1)',
        ),
        "second-team": Operation(
            "兼務先にも同じ読者を登録する",
            ("POST", "/api/groups", 201),
            'group == (name, kind, body["leaders"], members, 1)',
        ),
        "transfer-team": Operation(
            "異動先の所属員はまだ空である",
            ("POST", "/api/groups", 201),
            'group == (name, kind, body["leaders"], members, 1)',
        ),
        "shared-document": Operation(
            "管理プロジェクトに二つの部署を閲覧対象とする文書を作成する",
            ("POST", "/api/documents", 201),
            "state == (team[0], [first[0], second[0]], 1, None)",
        ),
        "publish-shared": Operation(
            "兼務者向け文書の初版を公開する",
            ("POST", DOCUMENT + "/revisions", 201),
            'state == (document, True, None, doc["sequence"] + 1)',
        ),
        "search-arrival": Operation(
            "検索結果から対象文書の公開版に到達する",
            ("GET", DOCUMENT, 200),
            '(row["document"], row["id"]) == (document, revision)',
        ),
        "direct-view": Operation(
            "直接開いても同じ文書の同じ公開版を表示する",
            ("GET", DOCUMENT, 200),
            '(row["document"], row["id"]) == (document, revision)',
        ),
        "usage-answer": Operation(
            "回答は対象文書の公開版の第 1 節だけを引用する",
            ("POST", "/api/answers", 200),
            '(citation["document"], citation["revision"], citation["section"]) == (document, revision, 1)',
        ),
        "reader-usage": Operation(
            "読者個人には利用実績を表示しない",
            ("GET", "/api/usage", 200),
            "response.json() == []",
            readout=("件数", 0),
            audit_period=(),
        ),
        "shared-usage": Operation(
            "兼務者を二重計上せず読者 1 人、閲覧 2 回、検索到達と回答参照が各 1 回となる",
            ("GET", "/api/usage", 200),
            "before == [expected]",
            readout=("件数", 1),
            audit_period=(("start", "2000-01-01"), ("end", "2099-12-31")),
        ),
        "shared-audit": Operation(
            "所属監査の記録に読者の閲覧 2 回と回答参照 1 回が含まれる",
            ("GET", DOCUMENT + "/audit", 200),
            '(actions.count("閲覧"), actions.count("回答参照")) == (2, 1)',
            readout=("件数", 5),
        ),
        "leave-first": Operation(
            "最初の部署から読者だけを外して所属の世代を進める",
            ("PUT", "/api/groups/{key}", 200),
            'state == (identity, body["leaders"], subjects, change["expected"] + 1)',
        ),
        "single-role": Operation(
            "もう一つの部署に残っている間は集計が変わらない",
            ("GET", "/api/usage", 200),
            "response.json() == before",
            readout=("件数", 1),
            audit_period=(("start", "2000-01-01"), ("end", "2099-12-31")),
        ),
        "leave-second": Operation(
            "兼務先から同じ読者を外して所属の世代を進める",
            ("PUT", "/api/groups/{key}", 200),
            'state == (identity, body["leaders"], subjects, change["expected"] + 1)',
        ),
        "join-other": Operation(
            "公開先と異なる異動先に読者を追加する",
            ("PUT", "/api/groups/{key}", 200),
            'state == (identity, body["leaders"], subjects, change["expected"] + 1)',
        ),
        "outside-document": Operation(
            "異動した読者は対象文書を開けない",
            ("GET", DOCUMENT, 404),
            'response.json() == {"detail": "文書が見つかりません。"}',
        ),
        "outside-document-audit": Operation(
            "異動した読者は元の組織の監査記録を参照できない",
            ("GET", DOCUMENT + "/audit", 403),
            'response.json() == {"detail": "この操作を行う権限がありません。"}',
        ),
        "outside-usage": Operation(
            "異動した読者には元の組織の実績を返さない",
            ("GET", "/api/usage", 200),
            "response.json() == []",
            readout=("件数", 0),
            audit_period=(("start", "2000-01-01"), ("end", "2099-12-31")),
        ),
        "moved-usage": Operation(
            "所属から外れた読者の閲覧と検索、引用を集計対象に残さない",
            ("GET", "/api/usage", 200),
            "response.json() == [remaining]",
            readout=("件数", 1),
            audit_period=(("start", "2000-01-01"), ("end", "2099-12-31")),
        ),
        "retained-audit": Operation(
            "異動後も所属監査担当の閲覧履歴を欠損なく保持する",
            ("GET", DOCUMENT + "/audit", 200),
            "response.json() == audit",
            readout=("件数", 5),
        ),
    },
    "tests/test_governance.py::test_activity_inquiry_access": {
        "activity-project": Operation(
            "読者と監査担当が所属するプロジェクトを第一世代で登録する",
            ("POST", "/api/groups", 201),
            'seen == (["owner"], ["auditor", "reader"], 1)',
            readout=("世代", 1),
        ),
        "activity-document": Operation(
            "登録先のプロジェクトで、公開版も下書きもない初版を作る",
            ("POST", "/api/documents", 201),
            'seen == (team["id"], 1, None, None)',
        ),
        "activity-publish": Operation(
            "同じ文書の更新番号が2となり、下書きではなく公開版ができる",
            ("POST", DOCUMENT + "/revisions", 201),
            'seen == (doc["id"], 2, True, None)',
        ),
        "activity-read": Operation(
            "読者が開いた公開版が登録先の文書・版・題名に一致する",
            ("GET", DOCUMENT, 200),
            'seen == (doc["id"], published["published"], "公開済み", revision["title"])',
        ),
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
        "activity-org-restricted": Operation(
            "一般読者は組織の履歴を取得できない",
            ("GET", "/api/activity", 403),
            'response.json() == {"detail": INQUIRY_NO_PERMISSION}',
        ),
        "activity-body": Operation(
            "履歴からの問い合わせに本文を添えると受け付けない",
            ("POST", "/api/activity/{trace}/inquiries", 422),
            'response.json() == {"detail": INQUIRY_NO_BODY}',
        ),
        "submit-inquiry": Operation(
            "閲覧履歴から本人の問い合わせを受け付ける",
            ("POST", "/api/activity/{trace}/inquiries", 200),
            'seen == (trace, "reader", "受付")',
        ),
        "repeat-inquiry": Operation(
            "同じ閲覧履歴への再送には初回と同じ受付結果が返る",
            ("POST", "/api/activity/{trace}/inquiries", 200),
            "response.json() == submitted.json()",
        ),
        "activity-inbox-restricted": Operation(
            "申告者は運営の受付一覧を開けない",
            ("GET", "/api/inquiries", 403),
            'response.json() == {"detail": INQUIRY_NO_PERMISSION}',
        ),
        "activity-other": Operation(
            "別人の個人履歴は本人の詳細として見つからない",
            ("GET", "/api/activity/{trace}", 404),
            'response.json() == {"detail": INQUIRY_NO_EVENT}',
        ),
        "activity-outside": Operation(
            "所属外の監査担当には組織の閲覧履歴を開示しない",
            ("GET", "/api/activity/{trace}", 404),
            'response.json() == {"detail": INQUIRY_NO_EVENT}',
        ),
        "activity-outside-submit": Operation(
            "所属外の担当者は組織の履歴から問い合わせできない",
            ("POST", "/api/activity/{trace}/inquiries", 404),
            'response.json() == {"detail": INQUIRY_NO_EVENT}',
        ),
        "activity-outside-audit": Operation(
            "所属外の監査担当には文書の監査一覧を返さない",
            ("GET", DOCUMENT + "/audit", 403),
            'response.json() == {"detail": INQUIRY_NO_PERMISSION}',
        ),
        "activity-member": Operation(
            "所属する監査担当は読者の閲覧記録と同じ一件を確認できる",
            ("GET", "/api/activity/{trace}", 200),
            "response.json() == [event]",
            readout=("件数", 1),
        ),
        "activity-roster": Operation(
            "責任者が監査担当を外すと読者が残り、名簿の世代が一つ進む",
            ("PUT", "/api/groups/{key}", 200),
            'seen == (team["id"], ["reader"], team["generation"] + 1)',
            readout=("世代", 2),
        ),
        "activity-former": Operation(
            "所属終了後は同じ組織の詳細を開示しない",
            ("GET", "/api/activity/{trace}", 404),
            'response.json() == {"detail": INQUIRY_NO_EVENT}',
        ),
        "activity-former-submit": Operation(
            "所属終了後は同じ組織の履歴から新たに受け付けない",
            ("POST", "/api/activity/{trace}/inquiries", 404),
            'response.json() == {"detail": INQUIRY_NO_EVENT}',
        ),
        "activity-unknown": Operation(
            "記録にない要求番号では詳細を返さない",
            ("GET", "/api/activity/{trace}", 404),
            'response.json() == {"detail": INQUIRY_NO_EVENT}',
        ),
        "received-inquiry": Operation(
            "運営が取得した受付と送信した受付が一致する",
            ("GET", "/api/inquiries", 200),
            "response.json() == [submitted.json()]",
            readout=("件数", 1),
        ),
    },
    "tests/test_http_contracts.py::test_approval_and_review_contract": {
        "review-team": Operation(
            "規程の対象プロジェクトは作成者一人が責任者、初期世代 1",
            ("POST", "/api/groups", 201),
            'actual == (group["leaders"], group["kind"], 1)',
        ),
        "update-leaders": Operation(
            "既存の責任者を残して承認担当者を追加し、世代が一つ進む",
            ("PUT", "/api/groups/{key}", 200),
            'saved["leaders"] == ["owner", "lead"] and saved["generation"] == project["generation"] + 1',
            readout=("世代", 2),
        ),
        "review-document": Operation(
            "初回登録時の文書は未公開で承認経路をまだ持たない",
            ("POST", "/api/documents", 201),
            "actual == (key, 1, [], None, None)",
        ),
        "set-approval-steps": Operation(
            "対象文書の承認経路に所属プロジェクトを設定し、更新番号が一つ進む",
            ("PUT", "/api/documents/{key}/settings", 200),
            'actual == (doc["id"], key, [key], doc["sequence"] + 1)',
        ),
        "review-submission": Operation(
            "承認経路を追加した文書に申請中の版だけが新設される",
            ("POST", "/api/documents/{key}/revisions", 201),
            'seen == (doc["id"], updated["sequence"] + 1, None, True)',
        ),
        "create-rule": Operation(
            "作成した規程が指定の所属・表題・確認項目・作成者を持ち、まだ承認されていない",
            ("POST", "/api/rules", 201),
            'seen == (key, request["title"], request["checks"], "owner", None)',
        ),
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
    SHAPE_CONTRACT: {
        "login-error": Operation(
            "未ログインなら本人確認を促す",
            ("GET", "/api/me", 401),
            'response.json() == {"detail": "ログインが必要です。"}',
        ),
        "inbox-error": Operation(
            "問い合わせ一覧の拒否を理由文字列だけで返す",
            ("GET", "/api/inquiries", 403),
            'set(error) == {"detail"} and isinstance(error["detail"], str) and bool(error["detail"])',
        ),
        "document-error": Operation(
            "未掲載文書の応答も理由文字列だけで返す",
            ("GET", DOCUMENT, 404),
            'set(error) == {"detail"} and isinstance(error["detail"], str) and bool(error["detail"])',
        ),
    },
    INPUT_CONTRACT: {
        "destination-group": contract_group("移管先の部署を初期世代で登録する"),
        "transfer-group": contract_group("移管元のプロジェクトを初期世代で登録する"),
        "preview-transfer": Operation(
            "新しい移管先を指定して確認票と影響範囲を取得する",
            ("POST", CHANGE_PATH + "/preview", 200),
            'impact == (1, [], [], 0) and re.fullmatch(r"[0-9a-f]{64}", receipt) is not None',
        ),
        **{
            key + "-" + stage: conditional_error(label + "を" + purpose + "で拒否する", path)
            for key, label in [
                ("missing-parent", "移管先の省略"),
                ("null-parent", "空の移管先"),
                ("extra-parent", "削除時の移管先指定"),
            ]
            for stage, purpose, path in [
                ("preview", "事前確認", CHANGE_PATH + "/preview"),
                ("commit", "確定", CHANGE_PATH),
            ]
        },
        "preview-delete": Operation(
            "削除では移管先なしの影響と確認票を照合する",
            ("POST", CHANGE_PATH + "/preview", 200),
            'impact == (1, [], [], 0) and removal["receipt"] != receipt',
        ),
        "preview-null": Operation(
            "削除の移管先が省略と明示的な空値で同じ結果になる",
            ("POST", CHANGE_PATH + "/preview", 200),
            "response.json() == removal",
        ),
        "move-project": Operation(
            "移管を確定すると、監査の移管先と対象が指定どおりで、操作主体と確認票が一致する",
            ("POST", "/api/organization-changes", 200),
            'seen == (move, "manager", receipt, receipt)',
        ),
        "question": Operation(
            "根拠のない質問は引用なしで問い合わせに進める",
            ("POST", "/api/answers", 200),
            'result == ("根拠不足", [], True, True)',
        ),
        "open-thread": Operation(
            "質問の履歴と同じ要求番号で受付になる",
            ("POST", "/api/activity/{trace}/inquiries", 200),
            'opened == (answer["request_id"], "受付", "reader")',
        ),
        "premature-answer": conditional_error("引受時の回答入力を拒否する", THREAD_PATH),
        "contract-take": Operation(
            "引受後に担当者を確定して世代を進める",
            ("POST", THREAD_PATH, 200),
            'state == (receipt["id"], "manager", "対応中", 1, None)',
        ),
        "missing-answer": conditional_error("回答本文の省略を拒否する", THREAD_PATH),
        "null-answer": conditional_error("空の回答本文を拒否する", THREAD_PATH),
        "contract-answer": Operation(
            "本文を保存して回答済みになる",
            ("POST", THREAD_PATH, 200),
            'state == (receipt["id"], "回答済み", 2, "対応しました")',
        ),
        "contract-confirm": Operation(
            "相談者の確認後も元の回答を維持して完了する",
            ("POST", THREAD_PATH, 200),
            'state == (receipt["id"], "完了", 3, "対応しました")',
        ),
    },
    CONCURRENT_CASE: {
        "empty-rules": Operation(
            "規程がない状態を照会する", ("GET", "/api/rules", 200), "body == []", "predicate", empty_list=True
        ),
        "revision-team": Operation(
            "競合確認のプロジェクトは二人が責任者、初期世代 1",
            ("POST", "/api/groups", 201),
            'actual == (group["leaders"], group["kind"], 1)',
        ),
        "revision-document": Operation(
            "承認経路を指定した文書の初期世代に公開版と下書きがない",
            ("POST", "/api/documents", 201),
            "actual == (project, 1, [project], None, None)",
        ),
        "new-unapproved-rule": Operation(
            "再承認試験に用いる規程は指定の内容・所属・作成者で未承認",
            ("POST", "/api/rules", 201),
            'seen == (project, request["title"], request["checks"], "owner", None)',
        ),
        "revision-submission": Operation(
            "初回申請後の世代が一つ進み未承認の版だけがある",
            ("POST", "/api/documents/{key}/revisions", 201),
            'seen == (doc["id"], doc["sequence"] + 1, None, True)',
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
    REVISION_CONTRACT: {
        "revision-group": contract_group("文書の登録先を初期世代で作る"),
        "revision-document": Operation(
            "公開前の文書に下書きも公開版もない",
            ("POST", "/api/documents", 201),
            'initial == (group["id"], 1, None, None)',
        ),
        **{
            key: Operation(
                label + "を正しい項目の検査で拒否する",
                ("POST", DOCUMENT + "/revisions", 422),
                "observed == [(location, issue_type, True)]",
            )
            for key, label in REVISION_ERRORS.items()
        },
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
        "access-unit": Operation(
            "申請を管理する部署に作成者と取消担当の両者をリーダーとして設定する",
            ("POST", "/api/groups", 201),
            '(department["kind"], department["leaders"]) == (unit["kind"], unit["leaders"])',
        ),
        "access-project": Operation(
            "文書を管理するプロジェクトが指定した部署の配下になる",
            ("POST", "/api/groups", 201),
            'state == (team["kind"], team["leaders"], department["id"])',
        ),
        "access-document": Operation(
            "指定したプロジェクトのリーダーが閲覧を承認する文書を作成する",
            ("POST", "/api/documents", 201),
            'state == (project["id"], ["project_leader"], 1, None)',
        ),
        "access-publish": Operation(
            "添付付きの初版を対象文書に公開し、審査中の版は残らない",
            ("POST", DOCUMENT + "/revisions", 201),
            'state == (doc["id"], doc["sequence"] + 1, None, True)',
        ),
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
        "access-duplicate-vote": Operation(
            "承認済みの申請に対する旧世代の再投票は成立しない",
            ("POST", "/api/access-requests/{key}/votes", 409),
            'response.json() == {"detail": "申請状態または承認経路が変わりました。"}',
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
        "access-unrelated": Operation(
            "関係のない利用者の申請一覧に対象の申請は表示されない",
            ("GET", "/api/access-requests", 200),
            "response.json() == []",
            empty_list=True,
        ),
        "access-outsider": Operation(
            "権限外の利用者による取消を拒否する",
            ("POST", REVOKE, 403),
            'set(response.json()) == {"detail"}',
        ),
        "access-manager": Operation(
            "部署リーダーの申請一覧に承認後の世代の対象が取消可能として並ぶ",
            ("GET", "/api/access-requests", 200),
            'state == (row["id"], granted["generation"], True)',
            readout=("件数", 1),
        ),
        "access-stale-revoke": Operation(
            "承認前の世代を指定した取消は成立しない",
            ("POST", REVOKE, 409),
            'response.json() == {"detail": "申請状態が変わりました。"}',
        ),
        "access-revoke": Operation(
            "部署リーダーが現在の世代の閲覧承認を取り消す",
            ("POST", REVOKE, 200),
            '(body.get("status"), body.get("generation")) == ("取消済み", granted["generation"] + 1)',
            expected_state=("取消済み", 3),
        ),
        "access-repeat-revoke": Operation(
            "取消を同じ世代で再送しても二度目は受け付けない",
            ("POST", REVOKE, 409),
            'response.json() == {"detail": "申請状態が変わりました。"}',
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
MODEL_PREFIX = "tests/test_model_authorization.py::test_authorization_http_replay"
MODEL_SETUP = {"draft": 4, "pending": 6, "granted": 7, "revoked": 8, "removed": 8}

MODEL_ENDPOINTS = {
    "read": ("GET", DOCUMENT, "文書"),
    "sections": ("GET", DOCUMENT, "節"),
    "attachment": ("GET", DOCUMENT + "/attachments/{name}", "添付"),
    "workspace": ("GET", DOCUMENT, "編集対象"),
    "search": ("POST", "/api/search", "検索結果"),
    "citation": ("POST", "/api/answers", "引用"),
    "access_vote": ("POST", "/api/access-requests/{key}/votes", "閲覧判断"),
    "publish_vote": ("POST", DOCUMENT + "/votes", "公開判断"),
}


class NegativeObservation(Operation):
    @property
    def assertions(self):
        expressions = (self.status_assertion, self.assertion)
        return (*expressions, "after == before")


def model_status(case, key):
    if key in ("search", "citation") or case["permit"][key]:
        return 200
    if key in ("read", "sections", "attachment"):
        return 404
    stage = case["stage"]
    if key == "access_vote" and stage == "draft":
        return 404
    if key == "workspace" or case["actor"] == "outside" or (case["actor"] == "reader" and stage == "removed"):
        return 403
    if key == "publish_vote":
        return 403 if stage == "draft" else 409
    if key == "access_vote":
        return 403 if stage == "pending" else 409
    raise ValueError("未定義の操作")


def model_operations(case):
    actor, stage = case["actor"], case["stage"]
    if MODEL_ENDPOINTS.keys() != CONDITIONS.keys() or case["permit"].keys() != CONDITIONS.keys():
        raise ValueError("未登録の操作")
    return {
        f"{actor}:{stage}:{name}": (Operation if case["permit"][name] else NegativeObservation)(
            f"{CONDITIONS[name]} {actor} / {stage}：{label}のモデル期待値を照合",
            (method, path, model_status(case, name)),
            f'observations["{name}"] == {case["permit"][name]}',
            "observations[op] == allowed",
        )
        for name, (method, path, label) in MODEL_ENDPOINTS.items()
    }


MODEL_CASES = {MODEL_PREFIX + f"[{case['actor']}-{case['stage']}]": case for case in CASES}
CASE_OPERATIONS.update({node: model_operations(case) for node, case in MODEL_CASES.items()})


SETUP = {
    "setup-audience": Operation(
        "公開先の責任者・読者・承認者と初期世代を確認する",
        ("POST", "/api/groups", 201),
        'roster == (["owner"], ["reader", "approver"], 1)',
    ),
    "setup-editors": Operation(
        "公開先とは別に作成した編集組織の責任者と公開先を確認する",
        ("POST", "/api/groups", 201),
        'scope == (["owner", "approver"], [audience["id"]], True)',
    ),
    "setup-document": Operation(
        "編集組織・公開と閲覧の両承認経路を確認し、初期状態は未公開・版なし",
        ("POST", "/api/documents", 201),
        'policy == (team["id"], ["project_leader"], ["project_leader"], 1, None, None)',
    ),
    "setup-draft": Operation(
        "申請で対象文書の世代が 1 つ進み、公開版なしで下書きができる",
        ("POST", DOCUMENT + "/revisions", 201),
        'submitted == (doc["id"], doc["sequence"] + 1, True, None)',
    ),
}


MODEL_PREPARATION = {
    "setup-publish": Operation(
        "申請した版だけが公開され、下書きがなくなり更新番号が一つ進む",
        ("POST", DOCUMENT + "/votes", 200),
        'state == (doc["id"], vote["expected"] + 1, vote["revision"], None)',
    ),
    "setup-request": Operation(
        "同じ文書の閲覧申請は未投票、承認待ち、初期世代になる",
        ("POST", ACCESS_REQUEST, 201),
        'request_state == (doc["id"], "reader", "承認待ち", 1, [])',
        expected_state=("承認待ち", 1),
    ),
    "setup-grant": Operation(
        "対象申請の承認担当と世代の増分を照合する",
        ("POST", "/api/access-requests/{key}/votes", 200),
        'granted == (key, "承認済み", decision["expected"] + 1, ["approver"])',
        expected_state=("承認済み", 2),
    ),
    "setup-revoke": Operation(
        "同じ申請の状態が取消済みとなり世代が一つ進む",
        ("POST", REVOKE, 200),
        'revoked == (key, "取消済み", generation + 1)',
        expected_state=("取消済み", 3),
    ),
    "setup-remove": Operation(
        "公開先の構成員を変更し同じ組織の世代が一つ進む",
        ("PUT", "/api/groups/{key}", 200),
        'group == (audience["id"], ["approver"], audience["generation"] + 1)',
    ),
}


def model_setup(stage):
    keys = []
    if stage != "draft":
        keys += ["setup-publish", "setup-request"]
    if stage not in {"draft", "pending"}:
        keys.append("setup-grant")
    if stage in {"revoked", "removed"}:
        keys.append("setup-revoke" if stage == "revoked" else "setup-remove")
    return SETUP | {key: MODEL_PREPARATION[key] for key in keys}


def decision_operations(access):
    route = "/api/access-requests/{key}/votes" if access else DOCUMENT + "/votes"
    expected = (
        'result == (grant, "承認済み" if accepted else "差戻し", generation + 1)'
        if access
        else 'result == (path.rsplit("/", 1)[-1], expected, None, publication["expected"] + 1)'
    )
    return {
        "decision-commit": Operation(
            "相反する判断の一方だけを反映し、対象と結果、世代を照合する", ("POST", route, 200), expected
        ),
        "decision-conflict": Operation(
            "同じ世代に対するもう一方の判断は更新競合となる", ("POST", route, 409), 'body == {"detail": conflict}'
        ),
        "decision-retry": Operation(
            "確定した判断の再送でも更新競合となる", ("POST", route, 409), 'body == {"detail": conflict}'
        ),
    }


MODEL_SUITE = "tests/test_model_authorization.py::test_"
DECISIONS = {
    MODEL_SUITE + f"decision_replay[{first}-{kind.encode('unicode_escape').decode('ascii')}]": (
        first,
        kind == "閲覧承認",
    )
    for first, kind in product((True, False, None), ("公開承認", "閲覧承認"))
}


WINDOW_REVOKE = Operation(
    "同じ閲覧申請を取り消して世代が一つ進む",
    ("POST", REVOKE, 200),
    'revoked == (grant, "取消済み", generation + 1)',
    expected_state=("取消済み", 3),
)
WINDOW_HIDE = 'b"abc" not in response.content and "location" not in response.headers'
WINDOW_HITS = "len(hits) == len(permitted) and found == permitted"
WINDOW_DOC = 'identity == (hit["document"], hit["revision"], "公開済み", 2)'
WINDOW_SEARCH = ("POST", "/api/search", 200)
WINDOW_ANSWER = ("POST", "/api/answers", 200)
WINDOW_DOWNLOAD = Operation(
    "閲覧中は添付本体を取得できる", ("GET", ATTACHMENT, 200), 'response.content == b"abc"', expected_bytes=3
)


def read_window(change, resource):
    current = change == "unchanged"
    if resource in ("document", "attachment"):
        if current:
            if resource == "attachment":
                return WINDOW_DOWNLOAD
            return Operation(
                "変更がなければ同じ公開版を取得する",
                ("GET", DOCUMENT, 200),
                'identity == (key, vote["revision"], "公開済み", 2)',
            )
        return Operation(
            "変更後は旧版や添付を返さない",
            ("GET", DOCUMENT if resource == "document" else ATTACHMENT, 404),
            WINDOW_HIDE,
        )
    if resource == "search":
        return Operation(
            "返却時点の状態で検索結果を絞る",
            WINDOW_SEARCH,
            "found == expected_hits",
            readout=("件数", int(current)),
        )
    return Operation(
        "返却時点の状態で旧版の引用を除く", WINDOW_ANSWER, "citation == (expected_status, expected_hits)"
    )


WINDOW_CASES = {
    MODEL_SUITE + "search_revocation_projection": {
        "public-group": Operation(
            "全体公開用の組織を作る", ("POST", "/api/groups", 201), 'roster == (["owner"], [], 1)'
        ),
        "public-doc": Operation(
            "承認不要の文書を作る", ("POST", "/api/documents", 201), 'initial == (group["id"], [], 1, None, None)'
        ),
        "public-publish": Operation(
            "提出後すぐに第2版を公開する",
            ("POST", DOCUMENT + "/revisions", 201),
            'state == (doc["id"], 2, None, True)',
        ),
        "before": Operation("付与済みの読者には両文書を返す", WINDOW_SEARCH, WINDOW_HITS, readout=("件数", 2)),
        "before-1": Operation("先頭の検索結果と公開版が一致する", ("GET", DOCUMENT, 200), WINDOW_DOC),
        "before-2": Operation("次の検索結果と公開版が一致する", ("GET", DOCUMENT, 200), WINDOW_DOC),
        "outside": Operation(
            "範囲外の利用者には一般文書だけを返す", WINDOW_SEARCH, WINDOW_HITS, readout=("件数", 1)
        ),
        "outside-1": Operation("一般文書の公開版を取得する", ("GET", DOCUMENT, 200), WINDOW_DOC),
        "window-revoke": WINDOW_REVOKE,
        "after": Operation("取消後は一般文書だけを返す", WINDOW_SEARCH, WINDOW_HITS, readout=("件数", 1)),
        "after-1": Operation("取消後も一般文書の公開版を取得する", ("GET", DOCUMENT, 200), WINDOW_DOC),
        "hide-document": Operation(
            "取消後は文書を非表示にする",
            ("GET", DOCUMENT, 404),
            'key not in response.text and "location" not in response.headers',
        ),
        "hide-attachment": Operation(
            "取消後は添付を非表示にする",
            ("GET", ATTACHMENT, 404),
            'key not in response.text and "location" not in response.headers',
        ),
        "hide-metrics": Operation(
            "取消後は集計を非表示にする",
            ("GET", DOCUMENT + "/metrics", 403),
            'key not in response.text and "location" not in response.headers',
        ),
        "remaining-answer": Operation(
            "取消後は一般文書の公開節だけを引用する",
            WINDOW_ANSWER,
            'citation == ("引用", after) and key not in response.text',
        ),
    },
    MODEL_SUITE + "attachment_revocation_window": {
        "before-download": WINDOW_DOWNLOAD,
        "window-revoke": WINDOW_REVOKE,
        "after-download": Operation("取消直後の添付・転送先は非表示", ("GET", ATTACHMENT, 404), WINDOW_HIDE),
    },
    MODEL_SUITE + "answer_candidate_boundary": {
        "baseline-answer": Operation(
            "閲覧対象の第2版の第1節を引用する",
            WINDOW_ANSWER,
            'citation == ("引用", [(key, vote["revision"], 2, 1)])',
        ),
        "filtered-answer": Operation(
            "閲覧できる同じ版の重複しない回答だけを返す", WINDOW_ANSWER, "actual == expected"
        ),
        "filtered-search": Operation(
            "検索と回答で引用元が一致する",
            WINDOW_SEARCH,
            'response.json() == expected["citations"]',
            readout=("件数", 1),
        ),
        "empty-search": Operation(
            "閲覧対象外なら検索結果を空にする", WINDOW_SEARCH, "response.json() == []", empty_list=True
        ),
        "empty-answer": Operation(
            "閲覧対象外なら引用も本文も返さない",
            WINDOW_ANSWER,
            'citation == ("根拠不足", []) and item["text"] not in response.text',
        ),
    },
    **{
        MODEL_SUITE + f"revocation_during_read[{change}-{resource}]": {
            "window-read": read_window(change, resource)
        }
        for change, resource in product(
            ("revoke", "transfer", "replace", "unchanged"), ("document", "attachment", "search", "answers")
        )
    },
}
CASE_OPERATIONS.update(WINDOW_CASES)


def check_window(node, traces, size):
    expected = WINDOW_CASES[node]
    if len(traces) != size + len(expected):
        raise ValueError("閲覧操作と応答の数が一致しません。")
    for (key, op), trace_text in zip(expected.items(), traces[size:], strict=True):
        data = json.loads(trace_text)
        body = data["output"]
        _, path, status = op.route
        if status in WITHHELD_STATUS:
            valid = body == WITHHELD_BODY
        elif path == ATTACHMENT:
            valid = body == "添付 3 bytes"
        elif path == "/api/groups":
            valid = (
                isinstance(body, dict)
                and body.get("leaders") == ["非表示"]
                and body.get("members") == []
                and type(body.get("generation")) is int
                and body["generation"] == 1
            )
        elif key in ("public-doc", "public-publish"):
            ready = key == "public-publish"
            valid = (
                isinstance(body, dict)
                and type(body.get("sequence")) is int
                and body["sequence"] == (2 if ready else 1)
                and "draft" in body
                and body["draft"] is None
                and "published" in body
                and body["published"] == ("非表示" if ready else None)
                and body.get("steps") == []
            )
        elif path == DOCUMENT:
            valid = (
                isinstance(body, dict)
                and body.get("number") == 2
                and body.get("status") == "公開済み"
                and body.get("document") == body.get("id") == "非表示"
            )
        elif path == REVOKE:
            valid = isinstance(body, dict) and (body.get("status"), body.get("generation")) == op.expected_state
        else:
            if path == "/api/answers":
                empty = key == "empty-answer" or (
                    key == "window-read" and not node.endswith("[unchanged-answers]")
                )
                if not isinstance(body, dict) or body.get("status") != ("根拠不足" if empty else "引用"):
                    raise ValueError("引用の状態が一致しません。")
                hits, count = body.get("citations"), int(not empty)
            else:
                hits, count = body, 0 if op.empty_list else op.readout[1]
            valid = (
                isinstance(hits, list)
                and len(hits) == count
                and all(
                    isinstance(hit, dict)
                    and hit.get("document") == hit.get("revision") == "非表示"
                    and hit.get("number") == 2
                    and type(hit.get("section")) is int
                    and hit["section"] == 1
                    for hit in hits
                )
            )
        if not valid:
            raise ValueError("閲覧操作と公開用の応答要約が一致しません。")


def lifecycle_stages():
    yield "tests/test_governance.py::test_publication_control", "granted"
    yield "tests/test_governance.py::test_personal_draft_attachments", "granted"
    for node, case in MODEL_CASES.items():
        yield node, case["stage"]
    for node in WINDOW_CASES:
        yield node, "granted"
    yield "tests/test_governance.py::test_usage_and_audit_export", "granted"
    for node, (_, access) in DECISIONS.items():
        yield node, ("pending" if access else "draft")
    yield "tests/test_governance.py::test_access_withdrawal", "pending"


LIFECYCLE_STAGES = dict(lifecycle_stages())
LIFECYCLE_NODES = frozenset(LIFECYCLE_STAGES)
for lifecycle_node, phase in LIFECYCLE_STAGES.items():
    checks = (
        decision_operations(DECISIONS[lifecycle_node][1])
        if lifecycle_node in DECISIONS
        else CASE_OPERATIONS.get(lifecycle_node, {})
    )
    CASE_OPERATIONS[lifecycle_node] = model_setup(phase) | checks


def decision_order(node, traces, operations):
    first, access = DECISIONS[node]
    if len(traces) != len(operations):
        raise ValueError("競合する判断と再送の応答数が一致しません。")
    rows = list(map(json.loads, traces[-3:]))
    if not all(
        isinstance(row, dict)
        and isinstance(row.get("input"), dict)
        and isinstance(row.get("output"), dict)
        and isinstance(row.get("route"), list)
        and len(row["route"]) == 3
        and type(row["route"][2]) is int
        for row in rows
    ):
        raise ValueError("判断の記録に入力、応答または状態がありません。")
    flags = [row["input"].get("accept") for row in rows]
    statuses = [row["route"][2] for row in rows]
    target = 1 if access else 2
    if (
        not all(type(v) is bool for v in flags)
        or flags[0] == flags[1]
        or sorted(statuses[:2]) != [200, 409]
        or statuses[2] != 409
        or (first is not None and (flags[0] is not first or statuses[0] != 200))
        or any(type(row["input"].get("expected")) is not int or row["input"]["expected"] != target for row in rows)
    ):
        raise ValueError("二つの判断の入力・順序・確定件数が一致しません。")
    index = statuses.index(200)
    result = rows[index]["output"]
    if flags[2] is not flags[index] or rows[2]["input"] != rows[index]["input"]:
        raise ValueError("再送が確定した判断と一致しません。")
    if access:
        valid = type(result.get("generation")) is int and (result.get("status"), result.get("generation")) == (
            "承認済み" if flags[index] else "差戻し",
            2,
        )
    else:
        valid = (
            {"published", "draft"} <= result.keys()
            and type(result.get("sequence")) is int
            and (result.get("sequence"), result.get("published"), result.get("draft"))
            == (
                3,
                "非表示" if flags[index] else None,
                None,
            )
        )
    if not valid or any(row["output"] != {"detail": "非表示"} for row in rows if row["route"][2] == 409):
        raise ValueError("判断の応答が確定した内容と一致しません。")
    ordered = list(operations)
    if index == 1:
        ordered[-3], ordered[-2] = ordered[-2], ordered[-3]
    return {key: operations[key] for key in ordered}


GOVERNANCE_SETUP = "tests/test_governance.py::test_"
for name in (
    "publication_withdrawal",
    "personal_shelf",
):
    node = GOVERNANCE_SETUP + name
    CASE_OPERATIONS[node] = SETUP | CASE_OPERATIONS.get(node, {})
# 通知試験では既読処理のあとに承認を依頼する文書を作成する。
CASE_OPERATIONS[GOVERNANCE_SETUP + "personal_notices"].update(SETUP)
CASE_OPERATIONS[GOVERNANCE_SETUP + "personal_notices"].update(
    {
        "approval-notice": Operation(
            "承認担当者に対象文書の未読・要対応の通知を 1 件表示する",
            ("GET", "/api/messages", 200),
            'seen == ("公開承認依頼", path.rsplit("/", 1)[-1], True, False, 1, 1)',
            readout=("通知件数", 1),
        ),
        "read-approval-notice": Operation(
            "通知を既読にしても承認の要対応件数は 1 件のまま",
            ("PUT", "/api/messages/{key}/read", 200),
            '(row["id"], row["read"], result["unread"], result["pending"]) == (task["id"], True, 0, 1)',
            readout=("通知件数", 1),
        ),
        "approval-stays-pending": Operation(
            "通知を読み直しても同じ通知が既読で残り、承認待ちのまま",
            ("GET", "/api/messages", 200),
            '(row["id"], row["read"], result["unread"], result["pending"]) == (task["id"], True, 0, 1)',
            readout=("通知件数", 1),
        ),
        "project-bulletin-group": Operation(
            "周知するプロジェクトを確認する",
            ("POST", "/api/groups", 201),
            '(created["name"], created["kind"]) == (project["name"], "プロジェクト")',
        ),
        "project-bulletin-preview": Operation(
            "プロジェクト名・種別・人数を送信前に確認する",
            ("POST", "/api/bulletins", 200),
            'seen == (project["name"], "プロジェクト", 2, False)',
        ),
        "project-bulletin-before-send": Operation(
            "確認だけでは配信されない",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
        ),
        "project-bulletin-send": Operation(
            "確認した同じ対象に周知する",
            ("POST", "/api/bulletins", 200),
            'response.json() == proposal | {"sent": True}',
        ),
        "project-bulletin-recipient": Operation(
            "対象本人には未読の周知が1件見える",
            ("GET", "/api/messages", 200),
            'seen == ("周知", notice["title"], False, 1, 0)',
        ),
        "project-bulletin-outsider": Operation(
            "対象外には件名も件数も表示しない",
            ("GET", "/api/messages", 200),
            'response.json() == {"items": [], "unread": 0, "pending": 0}',
        ),
    }
)


def check_lifecycle_setup(traces, matched, size):
    if list(matched)[:size] != list(range(1, size + 1)):
        raise ValueError("準備操作の順序が一致しません。")
    for n in range(len(SETUP) + 1, size + 1):
        operation, item = matched[n]
        row = json.loads(traces[n - 1])
        data = row.get("output")
        if not isinstance(data, dict):
            raise ValueError("準備の応答がありません。")
        if item["key"] == "setup-publish":
            valid = (
                type(data.get("sequence")) is int
                and data["sequence"] == 3
                and "draft" in data
                and data["draft"] is None
                and data.get("published") == "非表示"
            )
        elif item["key"] == "setup-remove":
            valid = (
                type(data.get("generation")) is int
                and data["generation"] == 2
                and data.get("members") == ["非表示"]
            )
        else:
            valid = (
                type(data.get("generation")) is int
                and (data.get("status"), data["generation"]) == operation.expected_state
            )
        if not valid:
            raise ValueError("準備操作の結果が一致しません。")


def check_model_operations(case, values, traces, matched):
    start = MODEL_SETUP[case["stage"]]
    if len(traces) != start + len(MODEL_ENDPOINTS) or list(matched) != list(range(start + 1, len(traces) + 1)):
        raise ValueError("モデル操作と応答の番号が一致しません。")
    vectors = values.get("observations", [])
    expected = case["permit"] | {"unknown": False}
    if len(vectors) != 1:
        raise ValueError("モデルの実行結果が不足または重複しています。")
    actor, stage, observed = json.loads(vectors[0])
    if (
        (actor, stage) != (case["actor"], case["stage"])
        or list(observed) != [*MODEL_ENDPOINTS, "unknown"]
        or any(observed[key] is not allowed for key, allowed in expected.items())
    ):
        raise ValueError("モデルの役割、段階、操作、判定が一致しません。")


BOUNDARY_CASES = {
    "test_login_required": (
        401,
        "ログインしていない利用者に本人確認を求める",
        'seen == ("application/json", {"detail": "ログインが必要です。"})',
    ),
    "test_invalid_body": (
        422,
        "定義外の合成入力を拒否し、本文のどの項目に問題があるかを示す",
        'seen == ("application/json", {"detail"}, True)',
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


def transfer_order(operations, traces):
    """移管の確定と競合だけはどちらの応答が先でもよい。"""
    if len(traces) != len(operations):
        raise ValueError("組織変更の操作数が一致しません。")
    moved, conflict = "role-moved", "role-conflict"
    rows = [json.loads(raw) for raw in traces[-2:]]
    if not all(isinstance(row, dict) for row in rows):
        raise ValueError("並行移管の記録がありません。")
    routes = [row.get("route") for row in rows]
    expected = [list(operations[key].route) for key in (moved, conflict)]
    if routes == expected:
        return operations
    if routes != expected[::-1]:
        raise ValueError("並行移管の確定と競合が一件ずつ必要です。")
    reordered = operations.copy()
    reordered[moved] = reordered.pop(moved)
    return reordered


def operation_assertions(values, traces, observations):
    receipts = [json.loads(value) for value in values.get("http_assertion", [])]
    executed = {}
    for line in observations:
        if match := HTTP_ASSERTION.fullmatch(line):
            expression, number = match.groups()
            executed.setdefault(int(number), []).append(expression)
    (node,) = values.get("nodeid", []) or (None,)
    operations = case_operations(node)
    if node in DECISIONS:
        operations = decision_order(node, traces, operations)
    elif node == ROLE_CASE:
        operations = transfer_order(operations, traces)
    if not operations:
        if receipts or executed:
            raise ValueError("操作別の検査を別ケースに掲載できません。")
        return {}
    if node in (REVISION_CONTRACT, SHAPE_CONTRACT, INPUT_CONTRACT):
        check_contract_receipts(operations, traces)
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
    if node in LIFECYCLE_NODES:
        size = MODEL_SETUP[LIFECYCLE_STAGES[node]]
        check_lifecycle_setup(traces, matched, size)
        if node in WINDOW_CASES:
            check_window(node, traces, size)
        if node in MODEL_CASES:
            main = {n: entry for n, entry in matched.items() if n > size}
            check_model_operations(MODEL_CASES[node], values, traces, main)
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
        in {
            "sequence",
            "expected",
            "generation",
            "number",
            "section",
            "total",
            "count",
            "limit",
            "offset",
            "page",
            "pages",
        }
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
    if (method, path, status) == ("POST", "/api/bulletins", 200):
        sent = json.loads(response).get("sent")
        if type(sent) is bool:
            record["post_fact"] = sent
    if (method, path, status) == ("POST", "/api/organization-changes/preview", 200):
        sole = json.loads(response).get("sole")
        if isinstance(sole, list):
            record["post_fact"] = len(sole)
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

        try:
            await app(scope, incoming, record)
        finally:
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
                                trace(
                                    completed, info, raw, response, binary, query=scope.get("query_string", b"")
                                ),
                            ),
                        ]
                    )

    return observed


def check_withdrawal(operation, data):
    submitted, body = data["input"], data["output"]
    if not isinstance(submitted, dict) or type(submitted.get("expected")) is not int:
        raise ValueError("取下げ対象の世代または更新番号がありません。")
    if operation.cleared_sequence is None:
        if submitted["expected"] + 1 != operation.expected_state[1]:
            raise ValueError("閲覧申請の取下げ対象の世代が異なります。")
        return []
    if (
        not isinstance(body, dict)
        or type(body.get("sequence")) is not int
        or submitted["expected"] + 1 != body["sequence"]
        or body["sequence"] != operation.cleared_sequence
        or "draft" not in body
        or body["draft"] is not None
        or "published" not in body
        or body["published"] is not None
    ):
        raise ValueError("公開取下げ後の版または更新番号が一致しません。")
    return [
        f"- 下書きと公開版：ともになし ／ 更新番号：期待 {operation.cleared_sequence} ／ 実測 {body['sequence']}"
    ]


def check_post_summary(key, operation, data):
    body = data["output"]
    if not isinstance(body, dict):
        raise ValueError("POST の実測応答が不正です。")
    if operation.post_fact is not None:
        label, expected = operation.post_fact
        actual = data.get("post_fact")
        if type(actual) is not type(expected) or actual != expected:
            raise ValueError("POST の実測結果が検査と一致しません。")
        if operation.route[1] == "/api/bulletins" and body.get("count") != 3:
            raise ValueError("POST の実測人数が違います。")
        return [f"- {label}：期待 {expected} ／ 実測 {actual}"]
    if operation.route[1] == DOCUMENT + "/publication":
        submitted = data["input"]
        if (
            not isinstance(submitted, dict)
            or type(submitted.get("expected")) is not int
            or type(body.get("sequence")) is not int
            or body["sequence"] != submitted["expected"] + 1
            or body.get("published") != "非表示"
        ):
            raise ValueError("POST の版と更新番号が違います。")
        return [f"- 更新番号：期待 {submitted['expected'] + 1} ／ 実測 {body['sequence']}"]
    if key == "create-rule" and body != dict.fromkeys(("id", "project", "title", "author"), "非表示"):
        raise ValueError("POST の規程作成結果が違います。")
    if key == "move-project" and body != {"id": "非表示"}:
        raise ValueError("POST の移管受付が違います。")
    if key == "create-blank":
        if (
            type(body.get("sequence")) is not int
            or body["sequence"] != 1
            or not {"draft": None, "published": None}.items() <= body.items()
        ):
            raise ValueError("POST の文書初期状態が違います。")
        return ["- 下書きと公開版：ともになし ／ 更新番号：期待 1 ／ 実測 1"]
    if key == "cited-answer":
        citations = body.get("citations")
        if (
            body.get("status") != "引用"
            or body.get("answer") != "非表示"
            or not isinstance(citations, list)
            or len(citations) != 1
            or not isinstance(citations[0], dict)
            or type(citations[0].get("section")) is not int
            or citations[0]["section"] != 1
        ):
            raise ValueError("POST の引用結果が違います。")
        return ["- 引用：期待 1 件 ／ 実測 1 件（第 1 節、内容は非掲載）"]
    if key in {"invite", "repeat-invite"} and body != {"id": "非表示", "name": "非表示"}:
        raise ValueError("POST の招待結果が違います。")
    if key in {"submit-inquiry", "repeat-inquiry"} and body != {
        "id": "非表示",
        "status": "非表示",
        "trace": "非表示",
    }:
        raise ValueError("POST の受付結果が違います。")
    return []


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
        if "post_fact" in data:
            fact = data["post_fact"]
            if not (
                (method, path, status) == ("POST", "/api/bulletins", 200)
                and type(fact) is bool
                or (method, path, status) == ("POST", "/api/organization-changes/preview", 200)
                and type(fact) is int
                and 0 <= fact < 10**8
            ):
                raise ValueError("許可していない POST の実測値です。")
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
            if (
                method == "POST"
                and status in (200, 201)
                and (
                    operation.post_fact is not None
                    or path == DOCUMENT + "/publication"
                    or item["key"]
                    in {
                        "invite",
                        "repeat-invite",
                        "submit-inquiry",
                        "repeat-inquiry",
                        "create-blank",
                        "cited-answer",
                        "create-rule",
                        "move-project",
                    }
                )
            ):
                result.extend(check_post_summary(item["key"], operation, data))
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
            for expression in operation.assertions[2:]:
                result.append(f"- 検査式 `assert {expression}`：操作前後の状態が一致")
            if item["key"] in {"withdraw-access", "withdraw-publication"}:
                result.extend(check_withdrawal(operation, data))
            if operation.audit_period is not None and period != dict(operation.audit_period):
                raise ValueError("監査出力の期間と検査した操作が一致しません。")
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
