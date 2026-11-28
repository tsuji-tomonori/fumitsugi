from __future__ import annotations

import json
import os
import sqlite3
from contextlib import contextmanager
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

        client = boto3.client("dsql")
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

    def sql(self, query, args=()):
        return self.conn.execute(query if self.sqlite else query.replace("?", "%s"), args)

    def decode(self, kind, row):
        key, version, data = row
        self.versions[kind, key] = version
        return json.loads(data)

    def get(self, kind, key):
        row = self.sql("SELECT id,version,payload FROM entries WHERE kind=? AND id=?", (kind, key)).fetchone()
        return self.decode(kind, row) if row else None

    def rows(self, kind):
        rows = self.sql("SELECT id,version,payload FROM entries WHERE kind=? ORDER BY id", (kind,))
        return [self.decode(kind, row) for row in rows]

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
        self.versions[kind, key] = (version or 0) + 1
        return row

    def remove(self, kind, key):
        self.sql("DELETE FROM entries WHERE kind=? AND id=?", (kind, key))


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

            self.s3 = boto3.client("s3")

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
