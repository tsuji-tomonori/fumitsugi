"""物理表と業務レコードの読み書きの登録を実装ソースと照合する。"""

import ast
import re
import sqlite3
from collections import defaultdict
from contextlib import closing
from pathlib import Path

from packages.database.src.store import SCHEMA

# 各論理レコードの守るべき条件。DBの制約と業務条件の証明範囲は区別する。
INVARIANTS = {
    "office-draft": "共同下書きの保存世代と申請済みのOffice版を分離する",
    "office-operation": "同一操作の再送で新しい保存世代を作らない",
    "office-presence": "現在の世代の作業位置を編集者にだけ共有する",
    "access": "申請の世代と現在の閲覧承認経路を照合する",
    "access-history": "同じ申請の再申請前の履歴を残す",
    "audit": "文書・版・操作主体の対応を失わない",
    "audit-export": "監査を許された取得の記録を残す",
    "audit-trace": "同一トランザクションに監査本体への要求ID索引を保存し、本体削除時に索引を除去する。認可は本体を再照合する",
    "bulletin": "対象組織に向けた通知の内容と世代を管理する",
    "decision": "承認判断の対象と理由を対応させる",
    "doc": "公開済み版または申請版への参照と更新番号を維持する",
    "favorite": "利用者本人と文書の組で保存する",
    "field": "項目の可視性と変更世代を維持する",
    "governance": "失効した利用者の操作と最後の管理者の削除を拒否する",
    "group": "所属・公開範囲と承認経路の変更を競合から保護する",
    "hidden-view": "本人の履歴を非表示にして他人の履歴は変えない",
    "index": "確定した版の本文と索引の版が一致する",
    "inquiry": "追跡対象と本人、回答の世代を対応させる",
    "inquiry-audit": "問い合わせの遷移を対象に結び付ける",
    "inquiry-notice": "回答通知を問い合わせの利用者に届ける",
    "notice": "確定公開した版にだけ通知を作る",
    "org-audit": "組織変更の実行結果を対応する操作に結び付ける",
    "outbox": "未確定版を索引処理へ渡さず確定版の再配送を可能にする",
    "personal-draft": "文書・執筆者ごとに個人の世代を管理し公開版を変えない",
    "personal-draft-file": "個人下書きの添付枠を同じ執筆者と文書に結び付ける",
    "policy": "変更した承認経路の世代を照合する",
    "profile": "本人情報と利用者の識別を対応させる",
    "read-receipt": "通知の既読状態を利用者本人に限定する",
    "rev": "文書・版・承認状態・本文オブジェクトの対応を保つ",
    "review": "規程評価を対象の文書版と規程に結び付ける",
    "rule": "規程と所有プロジェクト、承認状態を対応させる",
}

METHODS = {
    "get": "R",
    "rows": "R",
    "row": "R",
    "window": "R",
    "catalog_counts": "R",
    "catalog_keys": "R",
    "catalog_reference_keys": "R",
    "catalog_metadata": "R",
    "prefetch": "R",
    "put": "C/U",
    "remove": "D",
    "document_audit": "R",
    "indexed_audit": "R",
    "record_audit": "C/U",
}
DYNAMIC = {
    ("wiki.py", "row", "get"): tuple(sorted(INVARIANTS)),
    ("wiki.py", "evidence_sections", "prefetch"): ("rev", "index"),
    ("verification_cleanup.py", "cleanup", "remove"): ("outbox", "notice", "index", "rev"),
    ("governance.py", "configure", "get"): ("field", "policy"),
    ("governance.py", "configure", "put"): ("field", "policy"),
    ("activity.py", "bookmark", "get"): ("hidden-view", "favorite"),
    ("activity.py", "bookmark", "put"): ("hidden-view", "favorite"),
    ("activity.py", "bookmark", "remove"): ("hidden-view", "favorite"),
}
# SQL実行の入口を固定する。新しい直SQL・SQL文の変更は登録を見直す。
DIRECT = {
    ("store.py", "connect", "SCHEMA"),
    ("store.py", "sql", "query if self.sqlite else query.replace('?', '%s')"),
    ("store.py", "renew_read", "'BEGIN IMMEDIATE' if write else 'BEGIN'"),
    ("store.py", "transaction", "'BEGIN IMMEDIATE' if write else 'BEGIN'"),
    ("worker.py", "migrate", "SCHEMA"),
    ("worker.py", "migrate", "\"SELECT 1 FROM pg_roles WHERE rolname='fumitsugi_app'\""),
    ("worker.py", "migrate", "'CREATE ROLE fumitsugi_app WITH LOGIN'"),
    ("worker.py", "migrate", "f\"AWS IAM GRANT fumitsugi_app TO '{role}'\""),
    ("worker.py", "migrate", "'GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE public.entries TO fumitsugi_app'"),
}
SQL_CONSTANTS = {
    "CATALOG_SQLITE": (
        "SELECT id,version,payload FROM entries WHERE kind=? AND id>? AND "
        "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
        "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
        "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
        "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
        "ELSE 1 END ORDER BY id LIMIT ?"
    ),
    "CATALOG_DSQL": (
        "SELECT id,version,payload FROM entries WHERE kind=? AND id>? AND "
        "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
        "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
        "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
        "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
        "ELSE TRUE END ORDER BY id LIMIT ?"
    ),
    "CATALOG_SUMMARY_SQLITE": (
        "SELECT id,version,json_object('id',json_extract(payload,'$.id'),"
        "'project',json_extract(payload,'$.project'),'owner',json_extract(payload,'$.owner'),"
        "'published',json_extract(payload,'$.published'),'draft',json_extract(payload,'$.draft'),"
        "'paused',json_extract(payload,'$.paused'),'viewers',json_extract(payload,'$.viewers')) "
        "FROM entries WHERE kind=? AND id>? AND "
        "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
        "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
        "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
        "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
        "ELSE 1 END ORDER BY id LIMIT ?"
    ),
    "CATALOG_SUMMARY_DSQL": (
        "SELECT id,version,jsonb_build_object('id',payload::jsonb->'id',"
        "'project',payload::jsonb->'project','owner',payload::jsonb->'owner',"
        "'published',payload::jsonb->'published','draft',payload::jsonb->'draft',"
        "'paused',payload::jsonb->'paused','viewers',payload::jsonb->'viewers')::text "
        "FROM entries WHERE kind=? AND id>? AND "
        "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
        "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
        "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
        "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
        "ELSE TRUE END ORDER BY id LIMIT ?"
    ),
    "CATALOG_COUNTS_SQLITE": (
        "SELECT json_extract(payload,'$.project'),"
        "COUNT(CASE WHEN COALESCE(json_extract(payload,'$.paused'),0)=0 "
        "AND json_extract(payload,'$.published')<>'' THEN 1 END),"
        "COUNT(CASE WHEN COALESCE(json_extract(payload,'$.paused'),0)=0 "
        "AND json_extract(payload,'$.published')<>'' AND json_extract(payload,'$.owner')=? THEN 1 END),"
        "COUNT(CASE WHEN json_extract(payload,'$.draft')<>'' THEN 1 END),"
        "SUM(CASE WHEN json_extract(payload,'$.id')=id "
        "AND json_type(payload,'$.project')='text' AND json_type(payload,'$.owner')='text' "
        "AND COALESCE(json_type(payload,'$.published'),'null') IN ('text','null') "
        "AND COALESCE(json_type(payload,'$.draft'),'null') IN ('text','null') "
        "AND COALESCE(json_type(payload,'$.paused'),'null') IN ('true','false','null') "
        "AND json_type(payload,'$.viewers')='array' "
        "AND NOT EXISTS (SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
        "WHERE viewer.type<>'text' OR viewer.value NOT IN (SELECT value FROM json_each(?))) "
        "THEN 0 ELSE 1 END) FROM entries WHERE kind='doc' AND "
        "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
        "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
        "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
        "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
        "ELSE 1 END GROUP BY 1 ORDER BY 1"
    ),
    "CATALOG_COUNTS_DSQL": (
        "SELECT payload::jsonb->>'project',"
        "COUNT(CASE WHEN COALESCE(payload::jsonb->>'paused','false')='false' "
        "AND payload::jsonb->>'published'<>'' THEN 1 END),"
        "COUNT(CASE WHEN COALESCE(payload::jsonb->>'paused','false')='false' "
        "AND payload::jsonb->>'published'<>'' AND payload::jsonb->>'owner'=? THEN 1 END),"
        "COUNT(CASE WHEN payload::jsonb->>'draft'<>'' THEN 1 END),"
        "SUM(CASE WHEN payload::jsonb->>'id'=id "
        "AND jsonb_typeof(payload::jsonb->'project')='string' AND jsonb_typeof(payload::jsonb->'owner')='string' "
        "AND COALESCE(jsonb_typeof(payload::jsonb->'published'),'null') IN ('string','null') "
        "AND COALESCE(jsonb_typeof(payload::jsonb->'draft'),'null') IN ('string','null') "
        "AND COALESCE(jsonb_typeof(payload::jsonb->'paused'),'null') IN ('boolean','null') "
        "AND CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN NOT EXISTS ("
        "SELECT 1 FROM jsonb_array_elements(payload::jsonb->'viewers') AS viewer(value) "
        "WHERE jsonb_typeof(viewer.value)<>'string' OR viewer.value #>> '{}' NOT IN (SELECT jsonb_array_elements_text(?::jsonb))) "
        "ELSE FALSE END THEN 0 ELSE 1 END) FROM entries WHERE kind='doc' AND "
        "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
        "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
        "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
        "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
        "ELSE TRUE END GROUP BY 1 ORDER BY 1"
    ),
    "CATALOG_KEYS_SQLITE": (
        "SELECT id,version FROM entries WHERE kind='doc' AND "
        "json_extract(payload,'$.project') IN (SELECT value FROM json_each(?)) AND "
        "(json_extract(payload,'$.owner')=? OR json_extract(payload,'$.project') IN (SELECT value FROM json_each(?))) AND "
        "COALESCE(json_extract(payload,'$.paused'),0)=0 AND json_extract(payload,'$.published')<>'' AND "
        "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
        "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
        "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
        "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
        "ELSE 1 END ORDER BY id LIMIT ? OFFSET ?"
    ),
    "CATALOG_KEYS_DSQL": (
        "SELECT id,version FROM entries WHERE kind='doc' AND "
        "payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb)) AND "
        "(payload::jsonb->>'owner'=? OR payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb))) AND "
        "COALESCE(payload::jsonb->>'paused','false')='false' AND payload::jsonb->>'published'<>'' AND "
        "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
        "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
        "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
        "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
        "ELSE TRUE END ORDER BY id LIMIT ? OFFSET ?"
    ),
    "CATALOG_REFERENCE_KEYS_SQLITE": (
        "SELECT id,version FROM entries WHERE kind='doc' AND id IN (SELECT value FROM json_each(?)) AND "
        "json_extract(payload,'$.project') IN (SELECT value FROM json_each(?)) AND "
        "COALESCE(json_extract(payload,'$.paused'),0)=0 AND json_extract(payload,'$.published')<>'' AND "
        "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
        "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
        "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
        "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
        "ELSE 1 END ORDER BY id LIMIT 200"
    ),
    "CATALOG_REFERENCE_KEYS_DSQL": (
        "SELECT id,version FROM entries WHERE kind='doc' AND id IN (SELECT jsonb_array_elements_text(?::jsonb)) AND "
        "payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb)) AND "
        "COALESCE(payload::jsonb->>'paused','false')='false' AND payload::jsonb->>'published'<>'' AND "
        "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
        "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
        "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
        "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
        "ELSE TRUE END ORDER BY id LIMIT 200"
    ),
    "CATALOG_REVERSE_KEYS_SQLITE": (
        "SELECT id,version FROM entries WHERE kind='doc' AND "
        "json_extract(payload,'$.project') IN (SELECT value FROM json_each(?)) AND "
        "(json_extract(payload,'$.owner')=? OR json_extract(payload,'$.project') IN (SELECT value FROM json_each(?))) AND "
        "COALESCE(json_extract(payload,'$.paused'),0)=0 AND json_extract(payload,'$.published')<>'' AND "
        "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
        "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
        "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
        "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
        "ELSE 1 END ORDER BY id DESC LIMIT ? OFFSET ?"
    ),
    "CATALOG_REVERSE_KEYS_DSQL": (
        "SELECT id,version FROM entries WHERE kind='doc' AND "
        "payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb)) AND "
        "(payload::jsonb->>'owner'=? OR payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb))) AND "
        "COALESCE(payload::jsonb->>'paused','false')='false' AND payload::jsonb->>'published'<>'' AND "
        "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
        "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
        "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
        "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
        "ELSE TRUE END ORDER BY id DESC LIMIT ? OFFSET ?"
    ),
    "CATALOG_METADATA_SQLITE": (
        "SELECT id,version,CASE WHEN json_valid(payload)=0 THEN NULL "
        "WHEN EXISTS (SELECT 1 FROM json_each(payload) "
        "WHERE key IN ('id','document','status','metadata') GROUP BY key HAVING COUNT(*)>1) THEN NULL "
        "WHEN json_type(payload,'$.id') IS NOT 'text' OR json_extract(payload,'$.id') IS NOT id THEN NULL "
        "WHEN json_type(payload,'$.document') IS NOT 'text' THEN NULL "
        "WHEN json_type(payload,'$.status') IS NOT NULL AND json_extract(payload,'$.status') IS NOT '公開済み' THEN NULL "
        "WHEN json_type(payload,'$.metadata') IS NULL THEN json_extract(payload,'$.document') "
        "WHEN json_type(payload,'$.metadata')='array' THEN CASE WHEN EXISTS ("
        "SELECT 1 FROM json_each(payload,'$.metadata') AS tag WHERE tag.type<>'text' OR tag.value=?) "
        "THEN NULL ELSE json_extract(payload,'$.document') END ELSE NULL END "
        "FROM entries WHERE kind='rev' AND id IN (SELECT value FROM json_each(?)) ORDER BY id"
    ),
    "CATALOG_METADATA_DSQL": (
        "SELECT id,version,CASE "
        "WHEN COALESCE(jsonb_typeof(payload::jsonb->'id'),'')<>'string' OR payload::jsonb->>'id'<>id THEN NULL "
        "WHEN COALESCE(jsonb_typeof(payload::jsonb->'document'),'')<>'string' THEN NULL "
        "WHEN jsonb_typeof(payload::jsonb->'status') IS NOT NULL "
        "AND COALESCE(payload::jsonb->>'status','')<>'公開済み' THEN NULL "
        "WHEN jsonb_typeof(payload::jsonb->'metadata') IS NULL THEN payload::jsonb->>'document' "
        "WHEN jsonb_typeof(payload::jsonb->'metadata')='array' THEN CASE WHEN EXISTS ("
        "SELECT 1 FROM jsonb_array_elements(payload::jsonb->'metadata') AS tag(value) "
        "WHERE jsonb_typeof(tag.value)<>'string' OR tag.value #>> '{}' = ?) "
        "THEN NULL ELSE payload::jsonb->>'document' END ELSE NULL END "
        "FROM entries WHERE kind='rev' AND id IN (SELECT jsonb_array_elements_text(?::jsonb)) ORDER BY id"
    ),
    "AUDIT_RANGE": "SELECT payload FROM entries WHERE kind='audit' AND id>=? AND id<?",
    "LEGACY_AUDIT": "SELECT payload FROM entries WHERE kind='audit' AND id<?",
    "AUDIT_AFTER": "SELECT payload FROM entries WHERE kind='audit' AND id>=?",
    "TRACE_RANGE": "SELECT id,payload FROM entries WHERE kind='audit-trace' AND id>=? AND id<?",
    "AUDIT_BETWEEN": "SELECT payload FROM entries WHERE kind='audit' AND id>=? AND id<?",
}

STORE_SQL = {
    ("get", "SELECT id,version,payload FROM entries WHERE kind=? AND id=?"),
    ("prefetch", "SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})"),
    ("same_read_stamp", "SELECT id,version FROM entries WHERE kind=? AND id IN ({params})"),
    ("same_read_stamp", "SELECT id,version FROM entries WHERE kind='group' ORDER BY id"),
    ("catalog_counts", "CATALOG_COUNTS_SQLITE if self.sqlite else CATALOG_COUNTS_DSQL"),
    ("catalog_keys", "CATALOG_KEYS_SQLITE if self.sqlite else CATALOG_KEYS_DSQL"),
    ("catalog_keys", "CATALOG_REVERSE_KEYS_SQLITE if self.sqlite else CATALOG_REVERSE_KEYS_DSQL"),
    ("catalog_reference_keys", "CATALOG_REFERENCE_KEYS_SQLITE if self.sqlite else CATALOG_REFERENCE_KEYS_DSQL"),
    ("catalog_metadata", "CATALOG_METADATA_SQLITE if self.sqlite else CATALOG_METADATA_DSQL"),
    ("rows", "SELECT id,version,payload FROM entries WHERE kind=? ORDER BY id"),
    ("window", "SELECT id,version,payload FROM entries WHERE kind=? AND id>? ORDER BY id LIMIT ?"),
    ("window", "CATALOG_SQLITE if self.sqlite else CATALOG_DSQL"),
    ("window", "CATALOG_SUMMARY_SQLITE if self.sqlite else CATALOG_SUMMARY_DSQL"),
    ("document_audit", "AUDIT_RANGE"),
    ("document_audit", "LEGACY_AUDIT"),
    ("document_audit", "AUDIT_BETWEEN"),
    ("indexed_audit", "TRACE_RANGE"),
    ("indexed_audit", "SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})"),
    ("indexed_audit", "LEGACY_AUDIT"),
    ("indexed_audit", "AUDIT_AFTER"),
    ("put", "INSERT INTO entries(kind,id,version,payload) VALUES(?,?,1,?)"),
    ("put", "UPDATE entries SET version=version+1,payload=? WHERE kind=? AND id=? AND version=?"),
    ("remove", "DELETE FROM entries WHERE kind=? AND id=?"),
}


def office_case(run, test):
    return "publication.qnt", "safe", run, "tests/test_office_versions.py", test


FORMAL = {
    "office-draft": office_case("officeSnapshotTest", "test_office_457_3_publication"),
    "office-operation": office_case("officeRetryTest", "test_office_460_2_resend"),
    "office-presence": office_case("officePresenceTest", "test_office_460_3_revoked"),
    "doc": (
        "publication.qnt",
        "safe",
        "interruptionTest",
        "tests/test_storage.py",
        "test_publication_interruptions",
    ),
    "rev": (
        "publication.qnt",
        "safe",
        "twoStagesTest",
        "tests/test_publication.py",
        "test_model_publication_replay",
    ),
    "outbox": ("publication.qnt", "safe", "interruptionTest", "tests/test_storage.py", "test_committed_outbox"),
    "index": (
        "publication.qnt",
        "safe",
        "interruptionTest",
        "tests/test_storage.py",
        "test_publication_interruptions",
    ),
    "access": ("access.qnt", "safe", "staleRevokeTest", "tests/test_governance.py", "test_revoke_document_access"),
    "governance": ("admin.qnt", "safe", "staleTest", "tests/test_governance.py", "test_admin_role_change"),
    "audit": (
        "storage_records.qnt",
        "safe",
        "linkedDecisionTest",
        "tests/test_storage.py",
        "test_storage_record_model_replay",
    ),
    "audit-trace": (
        "storage_records.qnt",
        "safe",
        "auditAtomicTest",
        "tests/test_storage.py",
        "test_audit_trace_lookup",
    ),
    "access-history": (
        "storage_records.qnt",
        "safe",
        "historyReapplyTest",
        "tests/test_storage.py",
        "test_storage_record_model_replay",
    ),
    "decision": (
        "storage_records.qnt",
        "safe",
        "linkedDecisionTest",
        "tests/test_storage.py",
        "test_storage_record_model_replay",
    ),
    "personal-draft": (
        "storage_records.qnt",
        "safe",
        "draftIsolationTest",
        "tests/test_storage.py",
        "test_storage_record_model_replay",
    ),
    "personal-draft-file": (
        "storage_records.qnt",
        "safe",
        "draftIsolationTest",
        "tests/test_storage.py",
        "test_storage_record_model_replay",
    ),
    "favorite": (
        "storage_records.qnt",
        "safe",
        "favoriteIsolationTest",
        "tests/test_storage.py",
        "test_storage_record_model_replay",
    ),
    "hidden-view": (
        "storage_records.qnt",
        "safe",
        "hiddenIsolationTest",
        "tests/test_storage.py",
        "test_storage_record_model_replay",
    ),
    "read-receipt": (
        "storage_records.qnt",
        "safe",
        "receiptIsolationTest",
        "tests/test_storage.py",
        "test_storage_record_model_replay",
    ),
    "audit-export": (
        "storage_governance.qnt",
        "safe",
        "auditExportTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "bulletin": (
        "storage_governance.qnt",
        "safe",
        "bulletinTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "field": (
        "storage_governance.qnt",
        "safe",
        "settingsTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "group": (
        "storage_governance.qnt",
        "safe",
        "groupOrgTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "inquiry": (
        "storage_governance.qnt",
        "safe",
        "inquiryTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "inquiry-audit": (
        "storage_governance.qnt",
        "safe",
        "inquiryTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "inquiry-notice": (
        "storage_governance.qnt",
        "safe",
        "inquiryTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "notice": ("storage_governance.qnt", "safe", "noticeTest", "tests/test_storage.py", "test_committed_outbox"),
    "org-audit": (
        "storage_governance.qnt",
        "safe",
        "groupOrgTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "policy": (
        "storage_governance.qnt",
        "safe",
        "settingsTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "profile": (
        "storage_governance.qnt",
        "safe",
        "profileTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "review": (
        "storage_governance.qnt",
        "safe",
        "reviewTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
    "rule": (
        "storage_governance.qnt",
        "safe",
        "reviewTest",
        "tests/test_storage.py",
        "test_storage_governance_model_replay",
    ),
}
FORMAL_SCOPE = {
    "office-draft": "一文書の保存世代と申請時点の固定、差し戻し後の旧版表示",
    "office-operation": "同じ基準世代・同じ位置の再送と申請後編集の独立",
    "office-presence": "共同編集者一人の世代変更・失効後の位置共有と再送停止",
    "doc": "有限の公開・中断と公開済み版の保持",
    "rev": "有限の二段承認と版公開",
    "outbox": "公開確定と再配送",
    "index": "公開中断と索引追従",
    "access": "単一申請の失効・古い世代",
    "governance": "管理者変更時の最後の管理者保護",
    "audit": "一申請の理由付き判断の主体・対象・イベント対応",
    "audit-trace": "有限イベント二件、本体と索引の原子的登録・削除・衝突",
    "access-history": "一申請の再申請前の取下げ・差戻し世代の保持",
    "decision": "一申請の拒否又は理由付き承認の判断・監査対応",
    "personal-draft": "二人・一文書・世代競合と公開原本の独立",
    "personal-draft-file": "二人・一文書・添付枠の独立と消去",
    "favorite": "二人・一文書・本人のお気に入り解除",
    "hidden-view": "二人・一文書・本人だけの履歴非表示",
    "read-receipt": "二人・一通知・既読状態の独立",
    "audit-export": "二要求の取得認可・空の出力と成功時の取得記録",
    "bulletin": "一組織・一受取人群の確認、送信再試行と所属失効",
    "field": "一項目の管理者設定・業務世代競合",
    "group": "一組織の親固定・権限と世代競合、削除票",
    "inquiry": "一受付の本人、二担当者の交代・回答・確認",
    "inquiry-audit": "一受付の世代と各担当者の監査遷移の対応",
    "inquiry-notice": "一受付の回答だけが本人通知を生成し、確認で非表示",
    "notice": "一文書の確定公開に対するworker通知・再配送",
    "org-audit": "一組織の古い削除票の拒否・確定票再送",
    "policy": "一全体方針の管理者設定・業務世代競合",
    "profile": "二人の本人設定・世代競合と別人の保全",
    "review": "一規程・一文書二版の公開版引用・評価・旧版の保持",
    "rule": "一規程・一組織の提案者と承認者の分離、評価条件",
}
FORMAL_UNREGISTERED = {}


def physical_schema(schema=None):
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute(SCHEMA if schema is None else schema)
        tables = db.execute("SELECT name FROM sqlite_schema WHERE type='table'").fetchall()
        columns = db.execute("PRAGMA table_info(entries)").fetchall()
        ddl = db.execute("SELECT sql FROM sqlite_schema WHERE type='table' AND name='entries'").fetchone()
    result = [(row[1], row[2], row[3], row[5]) for row in columns]
    expected_ddl = (
        "CREATE TABLE entries ( kind varchar(32) NOT NULL, id varchar(100) NOT NULL, "
        "version bigint NOT NULL, payload text NOT NULL, PRIMARY KEY (kind, id) )"
    )
    if (
        tables != [("entries",)]
        or not ddl
        or re.sub(r"\s+", " ", ddl[0].strip()) != expected_ddl
        or result
        != [
            ("kind", "varchar(32)", 1, 1),
            ("id", "varchar(100)", 1, 2),
            ("version", "bigint", 1, 0),
            ("payload", "TEXT", 1, 0),
        ]
    ):
        raise ValueError("物理表の定義か主キーが登録と異なります。")
    return result


class Calls(ast.NodeVisitor):
    def __init__(self, path):
        self.path = path
        self.functions = []
        self.rows = []
        self.dynamic = set()
        self.direct = set()
        self.store_sql = set()

    def visit_FunctionDef(self, node):
        self.functions.append(node.name)
        self.generic_visit(node)
        self.functions.pop()

    visit_AsyncFunctionDef = visit_FunctionDef

    def register_sql(self, target, entry, node):
        if entry in target:
            raise ValueError(f"SQL呼出しの登録が重複しています。{self.path.name}:{node.lineno}: {entry}")
        target.add(entry)

    def visit_Call(self, node):
        if not isinstance(node.func, ast.Attribute) or not node.args:
            self.generic_visit(node)
            return
        owner = ast.unparse(node.func.value)
        method = node.func.attr
        arg = node.args[0]
        function = ".".join(self.functions)
        site = (self.path.name, function, method)
        if method in {"execute", "executemany", "executescript"}:
            if method != "execute":
                raise ValueError(f"未登録の直接SQL呼出しです。{self.path.name}:{node.lineno}")
            self.register_sql(self.direct, (self.path.name, function, ast.unparse(arg)), node)
        elif method == "sql":
            if self.path.name != "store.py" or owner != "self":
                raise ValueError("共通Store外のSQL呼出しが未登録です。")
            if isinstance(arg, ast.Constant):
                sql = arg.value
            elif isinstance(arg, ast.JoinedStr):
                sql = "".join(
                    v.value if isinstance(v, ast.Constant) else "{" + ast.unparse(v.value) + "}"
                    for v in arg.values
                )
            else:
                sql = ast.unparse(arg)
            self.register_sql(self.store_sql, (function, sql), node)
        elif method in METHODS and (
            owner == "db"
            or owner.endswith(".db")
            or (self.path.name == "store.py" and owner == "self")
            or (method == "row" and owner in {"self", "self.wiki", "wiki", "w"})
        ):
            if method == "document_audit":
                kinds = ("audit",)
            elif method in ("record_audit", "indexed_audit"):
                kinds = ("audit", "audit-trace")
            elif isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                kinds = (arg.value,)
            elif isinstance(arg, ast.Name) and arg.id == "kind" and site in DYNAMIC:
                self.dynamic.add(site)
                kinds = DYNAMIC[site]
            else:
                raise ValueError(f"動的レコード種別が未登録です。{site}")
            for kind in kinds:
                if kind not in INVARIANTS:
                    raise ValueError(f"レコード種別が未登録です。{kind}")
                self.rows.append((kind, METHODS[method], self.path.name, function, node.lineno, method))
        self.generic_visit(node)


def dynamic_sources(root):
    base = root / "packages/backend/src"
    for filename, name, expected in (
        ("wiki.py", "evidence_sections", {"rev", "index"}),
        ("verification_cleanup.py", "cleanup", {"outbox", "notice", "index", "rev"}),
    ):
        tree = ast.parse((base / filename).read_text())
        func = next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == name)
        loops = [
            set(ast.literal_eval(n.iter))
            for n in ast.walk(func)
            if isinstance(n, ast.For) and isinstance(n.target, ast.Name) and n.target.id == "kind"
        ]
        if loops != [expected]:
            raise ValueError(f"動的レコードのループが登録と異なります。{name}")
    tree = ast.parse((base / "activity.py").read_text())
    bookmark = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "bookmark")
    assignments = [
        n.value
        for n in ast.walk(bookmark)
        if isinstance(n, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "kind" for target in n.targets)
    ]
    if (
        len(assignments) != 1
        or not isinstance(assignments[0], ast.IfExp)
        or {ast.literal_eval(assignments[0].body), ast.literal_eval(assignments[0].orelse)}
        != {"hidden-view", "favorite"}
    ):
        raise ValueError("個人別の動的レコード種別が登録と異なります。")
    configured = set()
    for path in base.rglob("*.py"):
        for n in ast.walk(ast.parse(path.read_text())):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr == "configure":
                configured.add(ast.literal_eval(n.args[0]))
    if configured != {"policy", "field"}:
        raise ValueError("設定の動的レコード種別が登録と異なります。")


def guard_call_shapes(tree, path):
    """書込やSQLの別名呼出しを黙って対象外にせず、直接の登録可能な呼出しだけ許す。"""
    writes = {method for method, operation in METHODS.items() if operation != "R"}
    protected = writes | {"execute", "executemany", "executescript", "sql"}

    def store_owner(node):
        owner = ast.unparse(node)
        return owner == "db" or owner.endswith(".db") or (path.name == "store.py" and owner == "self")

    parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.NamedExpr)) and node.value is not None:
            if isinstance(node.value, (ast.Name, ast.Attribute)) and store_owner(node.value):
                targets = node.targets if isinstance(node, ast.Assign) else [node.target]
                if not all(store_owner(target) for target in targets):
                    raise ValueError(f"保存先の別名が未登録です。{path.name}:{node.lineno}")
        if isinstance(node, ast.Assign) and isinstance(node.value, (ast.Tuple, ast.List)):
            for target in node.targets:
                if isinstance(target, (ast.Tuple, ast.List)) and len(target.elts) == len(node.value.elts):
                    for assigned, value in zip(target.elts, node.value.elts, strict=True):
                        if (
                            isinstance(value, (ast.Name, ast.Attribute))
                            and store_owner(value)
                            and not store_owner(assigned)
                        ):
                            raise ValueError(f"保存先の別名が未登録です。{path.name}:{node.lineno}")
        if isinstance(node, ast.Attribute) and (
            node.attr in protected or (node.attr in METHODS and store_owner(node.value))
        ):
            parent = parents.get(node)
            if not isinstance(parent, ast.Call) or parent.func is not node:
                raise ValueError(f"保存先の別名・非直接呼出しが未登録です。{path.name}:{node.lineno}")
            if node.attr not in writes:
                if not parent.args and (
                    node.attr in {"execute", "executemany", "executescript", "sql"} or store_owner(node.value)
                ):
                    raise ValueError(f"保存先の読取り・SQL呼出しが未登録です。{path.name}:{node.lineno}")
                continue
            owner = ast.unparse(node.value)
            decorator = parents.get(parent)
            if (
                path.name == "api.py"
                and owner == "app"
                and node.attr == "put"
                and isinstance(decorator, (ast.FunctionDef, ast.AsyncFunctionDef))
                and parent in decorator.decorator_list
            ):
                continue
            if not (parent.args and store_owner(node.value)):
                raise ValueError(f"保存先の書込み呼出しが未登録です。{path.name}:{node.lineno}")
        elif isinstance(node, ast.Call) and (
            isinstance(node.func, ast.Name)
            and node.func.id == "getattr"
            or isinstance(node.func, ast.Attribute)
            and node.func.attr in {"__getattr__", "__getattribute__"}
        ):
            # 動的名称で保存先メソッドを取得すると、操作の登録を検証できない。
            target = node.args[1] if isinstance(node.func, ast.Name) and len(node.args) >= 2 else None
            if (
                not isinstance(target, ast.Constant)
                or not isinstance(target.value, str)
                or target.value in protected
                or (target.value in METHODS and store_owner(node.args[0]))
            ):
                raise ValueError(f"保存先の反射呼出しが未登録です。{path.name}:{node.lineno}")


def check_sql_constants(root):
    tree = ast.parse((root / "packages/database/src/store.py").read_text())
    required = {"SCHEMA", *SQL_CONSTANTS}
    assigned = [
        node
        for node in ast.walk(tree)
        if isinstance(node, ast.Name) and node.id in required and isinstance(node.ctx, ast.Store)
    ]
    values = {}
    approved = set()
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            name = node.targets[0]
            if isinstance(name, ast.Name) and name.id in required:
                try:
                    value = ast.literal_eval(node.value)
                except (TypeError, ValueError) as exc:
                    raise ValueError("SQL定数の登録が不一致です。") from exc
                if not isinstance(value, str):
                    raise ValueError("SQL定数の登録が不一致です。")
                values[name.id] = value
                approved.add(name)
    if (
        set(assigned) != approved
        or len(assigned) != len(required)
        or set(values) != required
        or {k: v for k, v in values.items() if k != "SCHEMA"} != SQL_CONSTANTS
    ):
        raise ValueError("SQL定数の登録が不一致です。")
    physical_schema(values["SCHEMA"])


def sources(root=Path(".")):
    check_sql_constants(root)
    dynamic_sources(root)
    rows = []
    dynamic, direct, sql = set(), set(), set()
    for base in ("packages/backend/src", "packages/database/src"):
        for path in sorted((root / base).rglob("*.py")):
            tree = ast.parse(path.read_text())
            guard_call_shapes(tree, path)
            calls = Calls(path)
            calls.visit(tree)
            if direct & calls.direct or sql & calls.store_sql:
                raise ValueError(f"SQL呼出しの登録が重複しています。{path.name}")
            rows.extend(calls.rows)
            dynamic |= calls.dynamic
            direct |= calls.direct
            sql |= calls.store_sql
    if dynamic != DYNAMIC.keys() or direct != DIRECT or sql != STORE_SQL:
        raise ValueError(
            f"SQLまたは動的種別の登録が不一致です。{dynamic ^ DYNAMIC.keys()} {direct ^ DIRECT} {sql ^ STORE_SQL}"
        )
    if {r[0] for r in rows} != INVARIANTS.keys():
        raise ValueError("レコード台帳に実装のない参照または未登録の種別があります。")
    # 実行箇所はstackの行番号で照合するため、同一行の重複を1箇所に集約しない。
    if len(rows) != len(set(rows)):
        raise ValueError("保存先呼出しの登録が重複しています。")
    return sorted(rows)


def formal_references(root=Path(".")):
    if set(FORMAL_SCOPE) != FORMAL.keys() or set(FORMAL_UNREGISTERED) != INVARIANTS.keys() - FORMAL.keys():
        raise ValueError("形式対応の範囲と未登録種別の理由が不一致です。")
    for kind, (filename, invariant, run, testpath, testname) in FORMAL.items():
        if kind not in INVARIANTS:
            raise ValueError("形式検査のレコード種別が未登録です。")
        model = (root / "tests/formal" / filename).read_text()
        test = ast.parse((root / testpath).read_text())
        if not re.search(r"\bval\s+" + invariant + r"\s*=", model) or not re.search(
            r"\brun\s+" + run + r"\s*=", model
        ):
            raise ValueError(f"形式検査の参照が存在しません。{filename}")
        functions = [n for n in test.body if isinstance(n, ast.FunctionDef) and n.name == testname]
        if len(functions) != 1 or not any(isinstance(n, ast.Assert) for n in ast.walk(functions[0])):
            raise ValueError(f"実装検査の関数か検査式がありません。{testname}")
    return FORMAL


def report_rows(root=Path(__file__).resolve().parents[3]):
    physical_schema()
    calls = sources(root)
    formal_references(root)
    from packages.tools.testing.storage_routes import check_writers

    check_writers(root)
    by_kind = defaultdict(list)
    for record in calls:
        by_kind[record[0]].append(record)
    rows = [
        "",
        "## 物理表・論理レコードの登録と検査範囲",
        "",
        "SQLiteのDDLから物理表・列・主キーを照合。version は物理的な排他制御、payload内の世代・文書更新番号は業務上の状態。",
        "kindごとの不変条件は業務の検査対象で、DDLだけで保証する条件や全操作の形式証明ではない。",
        "形式対応は記載した有限の状態・操作・観測に限る。任意のユーザー数、全SQL経路、組織階層、承認図、実DSQL並行性・移行・障害復元の一般証明ではない。",
        "",
        "| 論理種別 | 検査対象の不変条件 | 操作 | 形式仕様の関連範囲 |",
        "|---|---|---|---|",
    ]
    for kind, invariant in INVARIANTS.items():
        related = FORMAL.get(kind)
        reference = (
            f"{related[0]}:{related[1]}/{related[2]} · {related[-1]}（{FORMAL_SCOPE[kind]}）"
            if related
            else f"個別形式対応は未登録：{FORMAL_UNREGISTERED[kind]}"
        )
        operations = "・".join(sorted({r[1] for r in by_kind[kind]}))
        rows.append(f"|`{kind}`|{invariant}|{operations}|{reference}|")
    rows.extend(["", "### 共通Store経由の呼出し", "", "| 種別 | 操作 | 実装 | Store入口 |", "|---|---|---|---|"])
    for kind, operation, path, function, line, method in calls:
        rows.append(f"|`{kind}`|{operation}|`{path}:{line} {function}`|`{method}`|")
    rows.extend(["", "### 直接SQL", "", "| 実装 | SQL式 |", "|---|---|"])
    for filename, function, expression in sorted(DIRECT):
        rows.append(f"|`{filename}:{function}`|`{expression}`|")
    rows.extend(["", "### 共通Storeの実行SQL", "", "| 実装 | SQL式 |", "|---|---|"])
    rows.extend(f"|`Store.{function}`|`{sql}`|" for function, sql in sorted(STORE_SQL))
    rows.extend(
        [
            "",
            "移行は同一DDLの再適用と実行ロールの権限付与。既存SQLiteデータの保持とエラー時の再試行は OPS-006 を参照。",
            "Quintのモデル検査はCIのquintジョブで実施する。DDL・実HTTP・SQL照合は PUB-035、OPS-006、QA-006 の実行証跡を参照。",
            "実DSQLの移行実績と全レコードのCRUD実行網羅率はこの資料からは確定しない。",
        ]
    )
    return rows
