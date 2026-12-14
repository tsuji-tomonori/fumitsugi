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

FIELDS = frozenset(
    "title sections text heading data name attachments status revision generation expected sequence accept number votes steps published draft detail id document author kind project query citations editable metadata request_id section total count limit offset page items results members leaders role active answer approved progress groups visible code trace evidence verdict".split()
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
    cleared_sequence: int | None = None
    audit_period: tuple[tuple[str, str], ...] | None = None
    readout: tuple[str, int | bool] | None = None
    post_fact: tuple[str, int | bool] | None = None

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
PUBLICATION_ASSERT = 'seen == (expected + 1, submission["revision"], paused, closed)'
CASE_OPERATIONS = {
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
        "published-documents": Operation(
            "公開した文書が一覧にある",
            ("GET", "/api/documents", 200),
            'response.json()[0]["id"] == d["id"]',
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
    },
    "tests/test_api.py::test_validation": {
        "distinct-rule-checks": Operation(
            "規程で同じ観点を重複指定したときは内容検査で拒否する",
            ("POST", "/api/rules", 422),
            'detail["loc"] == ["body"] and "観点は一度ずつ指定してください。" in detail["msg"]',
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
        "save-own-draft": Operation(
            "自分の下書きの表題と本文を保存し、初回の世代が 1 になる",
            ("PUT", "/api/documents/{key}/personal-draft", 200),
            '(saved["generation"], saved["title"], saved["text"]) == (1, content["title"], content["text"])',
            readout=("世代", 1),
        ),
        "own-draft": Operation(
            "本人だけが保存した下書きの表題を読み戻せる",
            ("GET", "/api/documents/{key}/personal-draft", 200),
            'response.json()["draft"]["title"] == content["title"]',
            readout=("下書き世代", 1),
        ),
        "pause-publication": Operation(
            "版を維持して掲載だけを停止し、更新番号を一つ進める",
            ("POST", DOCUMENT + "/publication", 200),
            PUBLICATION_ASSERT,
        ),
        "paused-versions": Operation(
            "掲載停止した文書に現行の公開版がない",
            ("GET", "/api/documents/{key}/versions", 200),
            'response.json()[0]["current"] is False',
            readout=("現行版か", False),
        ),
        "resume-publication": Operation(
            "同じ版の掲載を再開し、更新番号を一つ進める",
            ("POST", DOCUMENT + "/publication", 200),
            PUBLICATION_ASSERT,
        ),
        "close-intake": Operation(
            "掲載中の版を変えず申請の受付だけを止め、更新番号を一つ進める",
            ("POST", DOCUMENT + "/publication", 200),
            PUBLICATION_ASSERT,
        ),
        "open-intake": Operation(
            "掲載中の版を変えず申請の受付を再開し、更新番号を一つ進める",
            ("POST", DOCUMENT + "/publication", 200),
            PUBLICATION_ASSERT,
        ),
    },
    "tests/test_governance.py::test_directory_invitation": {
        "invite": Operation(
            "合成招待の利用者と氏名・表示名が指定どおりである",
            ("POST", "/api/invitations", 201),
            "response.json() == invited",
        ),
        "repeat-invite": Operation(
            "合成招待を再試行しても同じ利用者と氏名・表示名が返る",
            ("POST", "/api/invitations", 201),
            "response.json() == invited",
        ),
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
        "answer-inquiry": Operation(
            "回答すると回答済みに変わり、送信した内容と一致する",
            ("POST", "/api/inquiry-threads/{key}", 200),
            'seen == ("回答済み", 3, reply["answer"])',
            readout=("世代", 3),
        ),
        "close-inquiry": Operation(
            "申告者の確認で完了となる",
            ("POST", "/api/inquiry-threads/{key}", 200),
            '(row["status"], row["generation"]) == ("完了", 4)',
            readout=("世代", 4),
        ),
    },
    "tests/test_governance.py::test_personal_notices": {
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
    },
    "tests/test_governance.py::test_profile_suspension": {
        "first-profile": Operation(
            "一人目のプロフィールの初期世代を確認する",
            ("GET", "/api/profile", 200),
            'response.json()["generation"] == 0',
            readout=("世代", 0),
        ),
        "update-first-profile": Operation(
            "一人目の表示名を保存し、本人の世代だけが 1 になる",
            ("PUT", "/api/profile", 200),
            '(saved["generation"], saved["display_name"]) == (1, body["display_name"])',
            readout=("世代", 1),
        ),
        "second-profile": Operation(
            "二人目の初期世代は一人目の保存に影響されない",
            ("GET", "/api/profile", 200),
            'response.json()["generation"] == 0',
            readout=("世代", 0),
        ),
        "update-second-profile": Operation(
            "二人目が同じ表示名を保存しても初回の世代が 1 になる",
            ("PUT", "/api/profile", 200),
            '(saved["generation"], saved["display_name"]) == (1, body["display_name"])',
            readout=("世代", 1),
        ),
        "sole-project": Operation(
            "利用停止を確定する前に、単独担当のプロジェクト 1 件を識別する",
            ("POST", "/api/organization-changes/preview", 200),
            'preview["sole"] == [team["id"]]',
            post_fact=("単独担当件数", 1),
        ),
    },
    "tests/test_governance.py::test_personal_shelf": {
        "add-favorite": Operation(
            "現在の公開版をお気に入りに追加する",
            ("PUT", "/api/shelf/{key}", 200),
            'response.json()["favorite"] is True',
        ),
        "favorites": Operation(
            "追加したお気に入りが 1 件ある",
            ("GET", "/api/shelf", 200),
            "len(response.json()) == 1",
            readout=("件数", 1),
        ),
    },
    "tests/test_governance.py::test_access_withdrawal": {
        "withdraw-access": Operation(
            "申請者本人が閲覧申請を取り下げ、同じ申請の世代が一つ進む",
            ("POST", "/api/access-requests/{key}/withdrawal", 200),
            'seen == (key, applicant, "取下げ", generation + 1)',
            expected_state=("取下げ", 2),
        ),
    },
    "tests/test_governance.py::test_publication_withdrawal": {
        "withdraw-publication": Operation(
            "初回の公開申請を取り下げると、下書きも公開版もなく更新番号が一つ進む",
            ("POST", "/api/documents/{key}/withdrawal", 200),
            'seen == (None, None, version["expected"] + 1)',
            cleared_sequence=3,
        ),
    },
    "tests/test_governance.py::test_usage_and_audit_export": {
        "hidden-usage": Operation(
            "集計対象のない利用者には空の一覧を返す",
            ("GET", "/api/usage", 200),
            "response.json() == []",
            readout=("件数", 0),
        ),
        "future-audit": Operation(
            "所属する監査担当者が 2100-01-01 以降に限定すると記録は 0 件",
            ("POST", "/api/audit-export", 200),
            "response.json() == []",
            empty_list=True,
            audit_period=(("start", "2100-01-01"),),
        ),
        "outside-audit": Operation(
            "対象組織に所属しない監査担当者には期間指定なしでも記録を返さない",
            ("POST", "/api/audit-export", 200),
            "response.json() == []",
            empty_list=True,
            audit_period=(),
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
    "tests/test_http_contracts.py::test_openapi_conditional_inputs": {
        "move-project": Operation(
            "移管を確定すると、監査の移管先と対象が指定どおりで、操作主体と確認票が一致する",
            ("POST", "/api/organization-changes", 200),
            'seen == (move, "manager", receipt, receipt)',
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


def lifecycle_nodes():
    suite = "tests/test_model_authorization.py::test_"
    yield from MODEL_CASES
    for name in ("search_revocation_projection", "attachment_revocation_window", "answer_candidate_boundary"):
        yield suite + name
    for first, kind in product((True, False, None), ("公開承認", "閲覧承認")):
        label = kind.encode("unicode_escape").decode("ascii")
        yield suite + f"decision_replay[{first}-{label}]"
    for change, resource in product(
        ("revoke", "transfer", "replace", "unchanged"), ("document", "attachment", "search", "answers")
    ):
        yield suite + f"revocation_during_read[{change}-{resource}]"


LIFECYCLE_NODES = frozenset(lifecycle_nodes())
for lifecycle_node in sorted(LIFECYCLE_NODES):
    CASE_OPERATIONS[lifecycle_node] = SETUP | CASE_OPERATIONS.get(lifecycle_node, {})


GOVERNANCE_SETUP = "tests/test_governance.py::test_"
for name in (
    "access_withdrawal",
    "publication_withdrawal",
    "personal_shelf",
    "usage_and_audit_export",
    "publication_control",
    "personal_draft_attachments",
):
    node = GOVERNANCE_SETUP + name
    CASE_OPERATIONS[node] = SETUP | CASE_OPERATIONS.get(node, {})
# 通知試験では既読処理のあとに承認を依頼する文書を作成する。
CASE_OPERATIONS[GOVERNANCE_SETUP + "personal_notices"].update(SETUP)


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
    if node in LIFECYCLE_NODES and list(matched)[: len(SETUP)] != list(range(1, len(SETUP) + 1)):
        raise ValueError("準備操作の順序が一致しません。")
    if node in MODEL_CASES:
        main = {n: entry for n, entry in matched.items() if n > len(SETUP)}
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
