"""永続化。

入出力：レコードや添付への操作を受け取り、保存結果または取得内容を返す。
副作用：データベースやオブジェクトストレージを更新する。
"""

from __future__ import annotations

import json
import os
import sqlite3
from contextlib import contextmanager
from itertools import chain
from pathlib import Path
from uuid import uuid4

SCHEMA = """
CREATE TABLE IF NOT EXISTS entries (
    kind varchar(32) NOT NULL,
    id varchar(100) NOT NULL,
    version bigint NOT NULL,
    payload text NOT NULL,
    PRIMARY KEY (kind, id)
)
"""


# 公開一覧の候補を現在の所属で絞る。元のJSONを参照し、旧版の書込みも反映する。
CATALOG_SQLITE = (
    "SELECT id,version,payload FROM entries WHERE kind=? AND id>? AND "
    "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
    "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
    "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
    "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
    "ELSE 1 END ORDER BY id LIMIT ?"
)
CATALOG_DSQL = (
    "SELECT id,version,payload FROM entries WHERE kind=? AND id>? AND "
    "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
    "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
    "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
    "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
    "ELSE TRUE END ORDER BY id LIMIT ?"
)


CATALOG_SUMMARY_SQLITE = (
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
)
CATALOG_SUMMARY_DSQL = (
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
)


CATALOG_COUNTS_SQLITE = (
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
)
CATALOG_COUNTS_DSQL = (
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
)
CATALOG_KEYS_SQLITE = (
    "SELECT id,version FROM entries WHERE kind='doc' AND "
    "json_extract(payload,'$.project') IN (SELECT value FROM json_each(?)) AND "
    "(json_extract(payload,'$.owner')=? OR json_extract(payload,'$.project') IN (SELECT value FROM json_each(?))) AND "
    "COALESCE(json_extract(payload,'$.paused'),0)=0 AND json_extract(payload,'$.published')<>'' AND "
    "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
    "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
    "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
    "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
    "ELSE 1 END ORDER BY id LIMIT ? OFFSET ?"
)
CATALOG_KEYS_DSQL = (
    "SELECT id,version FROM entries WHERE kind='doc' AND "
    "payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb)) AND "
    "(payload::jsonb->>'owner'=? OR payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb))) AND "
    "COALESCE(payload::jsonb->>'paused','false')='false' AND payload::jsonb->>'published'<>'' AND "
    "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
    "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
    "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
    "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
    "ELSE TRUE END ORDER BY id LIMIT ? OFFSET ?"
)


CATALOG_REVERSE_KEYS_SQLITE = (
    "SELECT id,version FROM entries WHERE kind='doc' AND "
    "json_extract(payload,'$.project') IN (SELECT value FROM json_each(?)) AND "
    "(json_extract(payload,'$.owner')=? OR json_extract(payload,'$.project') IN (SELECT value FROM json_each(?))) AND "
    "COALESCE(json_extract(payload,'$.paused'),0)=0 AND json_extract(payload,'$.published')<>'' AND "
    "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
    "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
    "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
    "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
    "ELSE 1 END ORDER BY id DESC LIMIT ? OFFSET ?"
)

CATALOG_REVERSE_KEYS_DSQL = (
    "SELECT id,version FROM entries WHERE kind='doc' AND "
    "payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb)) AND "
    "(payload::jsonb->>'owner'=? OR payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb))) AND "
    "COALESCE(payload::jsonb->>'paused','false')='false' AND payload::jsonb->>'published'<>'' AND "
    "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
    "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
    "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
    "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
    "ELSE TRUE END ORDER BY id DESC LIMIT ? OFFSET ?"
)

CATALOG_REFERENCE_KEYS_SQLITE = (
    "SELECT id,version FROM entries WHERE kind='doc' AND id IN (SELECT value FROM json_each(?)) AND "
    "json_extract(payload,'$.project') IN (SELECT value FROM json_each(?)) AND "
    "COALESCE(json_extract(payload,'$.paused'),0)=0 AND json_extract(payload,'$.published')<>'' AND "
    "CASE WHEN json_type(payload,'$.viewers')='array' THEN "
    "json_array_length(payload,'$.viewers')=0 OR EXISTS ("
    "SELECT 1 FROM json_each(payload,'$.viewers') AS viewer "
    "WHERE viewer.value IN (SELECT value FROM json_each(?))) "
    "ELSE 1 END ORDER BY id LIMIT 200"
)
CATALOG_REFERENCE_KEYS_DSQL = (
    "SELECT id,version FROM entries WHERE kind='doc' AND id IN (SELECT jsonb_array_elements_text(?::jsonb)) AND "
    "payload::jsonb->>'project' IN (SELECT jsonb_array_elements_text(?::jsonb)) AND "
    "COALESCE(payload::jsonb->>'paused','false')='false' AND payload::jsonb->>'published'<>'' AND "
    "CASE WHEN jsonb_typeof(payload::jsonb->'viewers')='array' THEN "
    "jsonb_array_length(payload::jsonb->'viewers')=0 OR EXISTS ("
    "SELECT 1 FROM jsonb_array_elements_text(payload::jsonb->'viewers') AS viewer(value) "
    "WHERE viewer.value IN (SELECT jsonb_array_elements_text(?::jsonb))) "
    "ELSE TRUE END ORDER BY id LIMIT 200"
)

CATALOG_METADATA_SQLITE = (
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
)
CATALOG_METADATA_DSQL = (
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
)


AUDIT_RANGE = "SELECT payload FROM entries WHERE kind='audit' AND id>=? AND id<?"
LEGACY_AUDIT = "SELECT payload FROM entries WHERE kind='audit' AND id<?"
AUDIT_AFTER = "SELECT payload FROM entries WHERE kind='audit' AND id>=?"
TRACE_RANGE = "SELECT id,payload FROM entries WHERE kind='audit-trace' AND id>=? AND id<?"
AUDIT_BETWEEN = "SELECT payload FROM entries WHERE kind='audit' AND id>=? AND id<?"


class Conflict(Exception):
    pass


def uid():
    return uuid4().hex


def connect(admin=False):
    host = os.environ.get("DSQL_HOST")
    if host:
        import boto3
        import certifi
        import psycopg
        from botocore.config import Config

        client = boto3.client(
            "dsql", config=Config(connect_timeout=2, read_timeout=4, retries={"total_max_attempts": 1})
        )
        sign = client.generate_db_connect_admin_auth_token if admin else client.generate_db_connect_auth_token
        return psycopg.connect(
            host=host,
            port=5432,
            dbname="postgres",
            user="admin" if admin else "fumitsugi_app",
            password=sign(Hostname=host),
            sslmode="verify-full",
            sslrootcert=certifi.where(),
            connect_timeout=10,
        )
    conn = sqlite3.connect(os.environ.get("WIKI_DB", "fumitsugi.db"), timeout=5, check_same_thread=False)
    conn.execute(SCHEMA)
    return conn


class Store:
    def __init__(self, conn):
        self.conn = conn
        self.sqlite = isinstance(conn, sqlite3.Connection)
        self.versions = {}
        self.lookup = {}
        self.catalog_receipt = {}
        self.metadata_versions = {}

    def sql(self, query, args=()):
        return self.conn.execute(query if self.sqlite else query.replace("?", "%s"), args)

    def renew_read(self, *, write=True):
        self.conn.rollback()
        self.lookup.clear()
        self.versions.clear()
        self.catalog_receipt.clear()
        self.metadata_versions.clear()
        if self.sqlite:
            self.conn.execute("BEGIN IMMEDIATE" if write else "BEGIN")

    def read_stamp(self):
        observed = dict(self.versions)
        observed.update((key, None) for key, payload in self.lookup.items() if payload is None)
        observed.update(self.metadata_versions)
        if self.catalog_receipt:
            observed["catalog-read", "query"] = self.catalog_receipt.copy()
        return observed

    def same_read_stamp(self, observed):
        # 認可済み候補・参照・認可設定に限り、本文を再取得せず物理世代を主キーで照合する。
        kinds = {}
        receipt = observed.get(("catalog-read", "query"))
        for (kind, identifier), version in observed.items():
            if kind != "catalog-read":
                kinds.setdefault(kind, {})[identifier] = version
        for kind, versions in sorted(kinds.items()):
            keys = sorted(versions)
            for start in range(0, len(keys), 400):
                batch = keys[start : start + 400]
                params = ",".join("?" for _ in batch)
                rows = self.sql(
                    f"SELECT id,version FROM entries WHERE kind=? AND id IN ({params})", (kind, *batch)
                )
                current = dict(rows.fetchall())
                if any(current.get(key) != versions[key] for key in batch):
                    return False
        if receipt:
            groups = tuple(self.sql("SELECT id,version FROM entries WHERE kind='group' ORDER BY id"))
            if groups != receipt["groups"]:
                return False
            arguments, rows = receipt["counts"]
            if self.catalog_counts("doc", *arguments, record=False) != rows:
                return False
            if "keys" in receipt:
                arguments, rows = receipt["keys"]
                if self.catalog_keys("doc", *arguments, record=False) != rows:
                    return False
            if "references" in receipt:
                arguments, rows = receipt["references"]
                if self.catalog_reference_keys("doc", *arguments, record=False) != rows:
                    return False
        return True

    def catalog_discard(self):
        self.catalog_receipt.clear()

    def catalog_counts(self, kind, actor, known, memberships, *, record=True):
        if kind != "doc":
            raise ValueError("文書一覧以外の集約はできません。")
        arguments = (actor, tuple(known), tuple(memberships))
        rows = tuple(
            self.sql(
                CATALOG_COUNTS_SQLITE if self.sqlite else CATALOG_COUNTS_DSQL,
                (actor, json.dumps(known), json.dumps(memberships)),
            )
        )
        if record:
            self.catalog_receipt["groups"] = tuple(
                sorted(
                    (identifier, version)
                    for (row_kind, identifier), version in self.versions.items()
                    if row_kind == "group"
                )
            )
            self.catalog_receipt["counts"] = (arguments, rows)
        return rows

    def catalog_keys(
        self, kind, projects, actor, organizations, memberships, limit, offset, reverse=False, *, record=True
    ):
        if kind != "doc":
            raise ValueError("文書一覧以外のページ取得はできません。")
        arguments = (tuple(projects), actor, tuple(organizations), tuple(memberships), limit, offset, reverse)
        args = (json.dumps(projects), actor, json.dumps(organizations), json.dumps(memberships), limit, offset)
        if reverse:
            rows = tuple(
                reversed(
                    tuple(
                        self.sql(CATALOG_REVERSE_KEYS_SQLITE if self.sqlite else CATALOG_REVERSE_KEYS_DSQL, args)
                    )
                )
            )
        else:
            rows = tuple(self.sql(CATALOG_KEYS_SQLITE if self.sqlite else CATALOG_KEYS_DSQL, args))
        if record:
            if "counts" not in self.catalog_receipt:
                raise ValueError("文書件数の照合なしにページを取得できません。")
            self.catalog_receipt["keys"] = (arguments, rows)
        return rows

    def catalog_reference_keys(self, kind, references, projects, memberships, *, record=True):
        if kind != "doc":
            raise ValueError("文書一覧以外の直接参照はできません。")
        arguments = (tuple(references), tuple(projects), tuple(memberships))
        rows = tuple(
            self.sql(
                CATALOG_REFERENCE_KEYS_SQLITE if self.sqlite else CATALOG_REFERENCE_KEYS_DSQL,
                (json.dumps(references), json.dumps(projects), json.dumps(memberships)),
            )
        )
        if record:
            if "counts" not in self.catalog_receipt:
                raise ValueError("文書件数の照合なしに直接参照できません。")
            self.catalog_receipt["references"] = (arguments, rows)
        return rows

    def catalog_metadata(self, kind, revisions, tag):
        """公開版候補の世代・最低限の版形状だけを、最大1文書窓分取得する。認可は呼出側で行う。"""
        keys = tuple(dict.fromkeys(revisions))
        if kind != "rev" or len(keys) > 100:
            raise ValueError("公開版の分類候補は100件以内です。")
        if not keys:
            return {}
        rows = self.sql(
            CATALOG_METADATA_SQLITE if self.sqlite else CATALOG_METADATA_DSQL,
            (tag, json.dumps(keys)),
        )
        result = {}
        for key, version, value in rows:
            # NULLは欠落/不明/一致候補。原本を読んで旧判定を行う。
            row = (
                {"id": key, "document": value, "status": "公開済み", "candidate": False}
                if isinstance(value, str)
                else {"candidate": True}
            )
            result[key] = (version, row)
        for key in keys:
            entry = kind, key
            version = result[key][0] if key in result else None
            prior = (
                None if entry in self.lookup and self.lookup[entry] is None else self.versions.get(entry, version)
            )
            self.metadata_versions.setdefault(entry, prior)
            if key not in result:
                self.lookup.setdefault(entry, None)
        return {key: value for key, (_, value) in result.items()}

    def decode(self, kind, row):
        key, version, data = row
        self.versions[kind, key] = version
        if kind in {"group", "policy", "rev", "access", "profile", "index", "notice", "governance", "decision"}:
            self.lookup[kind, key] = data
        return json.loads(data)

    def get(self, kind, key):
        if (kind, key) in self.lookup:
            data = self.lookup[kind, key]
            return json.loads(data) if data is not None else None
        row = self.sql("SELECT id,version,payload FROM entries WHERE kind=? AND id=?", (kind, key)).fetchone()
        if row:
            return self.decode(kind, row)
        if kind in {"policy", "access", "governance", "profile"}:
            self.lookup[kind, key] = None
        return None

    def prefetch(self, kind, keys):
        missing = [key for key in dict.fromkeys(keys) if key and (kind, key) not in self.lookup]
        for start in range(0, len(missing), 400):
            batch = missing[start : start + 400]
            params = ",".join("?" for _ in batch)
            rows = self.sql(
                f"SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})", (kind, *batch)
            )
            for row in rows:
                self.decode(kind, row)
                # 明示した一括取得は通常のgetのキャッシュ対象外でも、この取引内で再利用する。
                self.lookup[kind, row[0]] = row[2]
            for key in batch:
                self.lookup.setdefault((kind, key), None)

    def rows(self, kind):
        rows = self.sql("SELECT id,version,payload FROM entries WHERE kind=? ORDER BY id", (kind,))
        return [self.decode(kind, row) for row in rows]

    def decode_summary(self, kind, row):
        key, version, data = row
        value = json.loads(data)
        if value["id"] != key or not isinstance(value["viewers"], list) or not value["project"]:
            raise ValueError("文書の一覧投影が不正です。")
        self.versions[kind, key] = version
        return value

    def window(self, kind, after, limit, *, memberships=None, summary=False):
        if summary:
            if kind != "doc" or memberships is None:
                raise ValueError("文書一覧以外の投影はできません。")
            rows = self.sql(
                CATALOG_SUMMARY_SQLITE if self.sqlite else CATALOG_SUMMARY_DSQL,
                (kind, after, json.dumps(memberships), limit),
            )
            return [self.decode_summary(kind, row) for row in rows]
        if memberships is None:
            rows = self.sql(
                "SELECT id,version,payload FROM entries WHERE kind=? AND id>? ORDER BY id LIMIT ?",
                (kind, after, limit),
            )
        else:
            rows = self.sql(
                CATALOG_SQLITE if self.sqlite else CATALOG_DSQL,
                (kind, after, json.dumps(memberships), limit),
            )
        return [self.decode(kind, row) for row in rows]

    @staticmethod
    def audit_index_key(row):
        return row["trace"].replace("-", "") + "/" + row["id"].removeprefix("y/")

    def record_audit(self, row):
        index = self.audit_index_key(row)
        if not row["id"].startswith("y/" + row["document"] + "/") or len(index) > 100:
            raise ValueError("監査索引のキーが不正です。")
        self.put("audit", row)
        self.put("audit-trace", {"id": index, "event": row["id"]})
        return row

    def indexed_audit(self, trace):
        prefix = trace.replace("-", "") + "/"
        keys = []
        for key, data in self.sql(TRACE_RANGE, (prefix, prefix[:-1] + "0")):
            entry = json.loads(data)
            event = entry["event"]
            if not event.startswith("y/") or key != entry["id"] or key != prefix + event[2:]:
                raise ValueError("監査索引の対応が一致しません。")
            keys.append(event)
        for offset in range(0, len(keys), 400):
            batch = keys[offset : offset + 400]
            observed = set()
            params = ",".join("?" for _ in batch)
            for key, _, data in self.sql(
                f"SELECT id,version,payload FROM entries WHERE kind=? AND id IN ({params})", ("audit", *batch)
            ):
                row = json.loads(data)
                if (
                    key != row["id"]
                    or row.get("trace") != trace
                    or not key.startswith("y/" + row["document"] + "/")
                ):
                    raise ValueError("監査索引の対応が一致しません。")
                observed.add(key)
                yield row
            if observed != set(batch):
                raise ValueError("監査索引の参照先がありません。")
        # y/ の行だけが同一トランザクションで索引登録される。旧版の追記も読み落とさない。
        for (data,) in chain(self.sql(LEGACY_AUDIT, ("y/",)), self.sql(AUDIT_AFTER, ("y0",))):
            row = json.loads(data)
            if row.get("trace") == trace:
                yield row

    def document_audit(self, document):
        for version in ("y/", "z/"):
            prefix = version + document + "/"
            for (data,) in self.sql(AUDIT_RANGE, (prefix, prefix[:-1] + "0")):
                row = json.loads(data)
                if row["document"] != document or not row["id"].startswith(prefix):
                    raise ValueError("監査の文書が一致しません。")
                yield row
        for (data,) in chain(self.sql(LEGACY_AUDIT, ("y/",)), self.sql(AUDIT_BETWEEN, ("y0", "z/"))):
            row = json.loads(data)
            if row["document"] == document:
                yield row

    def put(self, kind, row):
        key = row["id"]
        data = json.dumps(row, ensure_ascii=False, separators=(",", ":"))
        version = self.versions.get((kind, key))
        if version is None:
            self.sql("INSERT INTO entries(kind,id,version,payload) VALUES(?,?,1,?)", (kind, key, data))
        else:
            changed = self.sql(
                "UPDATE entries SET version=version+1,payload=? WHERE kind=? AND id=? AND version=?",
                (data, kind, key, version),
            )
            if changed.rowcount != 1:
                raise Conflict()
        self.lookup.pop((kind, key), None)
        self.versions[kind, key] = (version or 0) + 1
        return row

    def remove(self, kind, key):
        if kind == "audit" and key.startswith("y/"):
            row = self.get("audit", key)
            if row:
                self.remove("audit-trace", self.audit_index_key(row))
        self.sql("DELETE FROM entries WHERE kind=? AND id=?", (kind, key))
        self.lookup.pop((kind, key), None)
        self.versions.pop((kind, key), None)


@contextmanager
def transaction(write=False):
    conn = connect()
    try:
        if isinstance(conn, sqlite3.Connection):
            conn.execute("BEGIN IMMEDIATE" if write else "BEGIN")
        yield Store(conn)
        conn.commit()
    except Exception as exc:
        conn.rollback()
        if getattr(exc, "sqlstate", "") in ("40001", "23505", "OC000", "OC001") or isinstance(
            exc, sqlite3.IntegrityError
        ):
            raise Conflict() from exc
        raise
    finally:
        conn.close()


class Objects:
    def __init__(self):
        self.bucket = os.environ.get("BODY_BUCKET")
        if self.bucket:
            import boto3
            from botocore.config import Config

            self.s3 = boto3.client(
                "s3", config=Config(connect_timeout=2, read_timeout=4, retries={"total_max_attempts": 1})
            )

    def save(self, revision, payload):
        data = json.dumps(payload, ensure_ascii=False).encode()
        if self.bucket:
            self.s3.put_object(Bucket=self.bucket, Key="revisions/" + revision, Body=data, IfNoneMatch="*")
        else:
            path = Path(os.environ.get("WIKI_OBJECTS", "build/objects"))
            path.mkdir(exist_ok=True, parents=True)
            with (path / revision).open("xb") as dest:
                dest.write(data)

    def read(self, revision):
        if self.bucket:
            body = self.s3.get_object(Bucket=self.bucket, Key="revisions/" + revision)["Body"]
            try:
                return json.loads(body.read())
            finally:
                body.close()
        path = Path(os.environ.get("WIKI_OBJECTS", "build/objects")) / revision
        return json.loads(path.read_bytes())
