"""文書の検索・深いページ・監査を合成データで実測する。"""

import argparse
import json
import os
import platform
import sqlite3
from contextlib import closing
from hashlib import sha256
from math import ceil
from time import perf_counter

from packages.backend.src.errors import Problem
from packages.backend.src.wiki import Wiki
from packages.database.src.store import SCHEMA, Store
from packages.frontend.src.web_app.routing.navigation import document_page
from packages.tools.testing.audit_scale import measure


def dataset(projects, documents_per_project=24, revisions=3, events=12):
    for p in range(projects):
        project = f"p{p:04}"
        group = dict(
            id=project,
            name=project,
            kind="プロジェクト",
            parent=None,
            leaders=[],
            members=["auditor"],
            viewers=[],
            steps=[],
        )
        yield "group", group
        for n in range(documents_per_project):
            doc = f"{project}-d{n:03}"
            current = f"{doc}-v{revisions}"
            yield (
                "doc",
                dict(
                    id=doc,
                    project=project,
                    owner="author",
                    viewers=[],
                    published=current,
                    draft=None,
                    sequence=revisions,
                    request_access=n % 4 == 0,
                    steps=[],
                ),
            )
            for v in range(1, revisions + 1):
                revision = f"{doc}-v{v}"
                yield "rev", dict(id=revision, document=doc, number=v, title=f"合成手順 {doc}", metadata=[])
                yield "index", dict(id=revision, sections=[{"heading": "手順", "text": f"合成本文 {revision}"}])
            for event in range(events):
                key = f"z/{doc}/{event:04}"
                yield (
                    "audit",
                    dict(
                        id=key,
                        document=doc,
                        actor="synthetic-reader",
                        kind="閲覧",
                        revision=current,
                        time=f"2026-01-01T00:00:{event:02}+00:00",
                    ),
                )


class MeasuredStore(Store):
    def __init__(self, conn):
        super().__init__(conn)
        self.queries = 0
        self.read_bytes = 0

    def sql(self, query, args=()):
        self.queries += 1
        return super().sql(query, args)

    def decode(self, kind, row):
        self.read_bytes += len(row[2].encode())
        return super().decode(kind, row)


def enforce(report, budgets):
    for key, allowed in budgets.items():
        if report[key] > allowed:
            raise ValueError(f"{key} の予算超過: {report[key]} > {allowed}")


def workload(projects, samples=11):
    documents = projects * 24
    authorized = [f"p{p:04}-d{n:03}" for p in range(projects) for n in range(24) if n % 4]
    digest = sha256()
    with closing(sqlite3.connect(":memory:")) as conn:
        conn.execute(SCHEMA)
        for kind, item in dataset(projects):
            payload = json.dumps(item, ensure_ascii=False, sort_keys=True)
            digest.update((kind + payload).encode())
            conn.execute("INSERT INTO entries VALUES (?,?,1,?)", (kind, item["id"], payload))
        measurements = []
        for _ in range(samples):
            store = MeasuredStore(conn)
            wiki = Wiki(store, None, "reader")
            start = perf_counter()
            hits = list(wiki.evidence_sections())
            measurements.append((perf_counter() - start) * 1000)
            ids = [hit["document"] for hit in hits]
            if ids != authorized or any(hit["revision"] != hit["document"] + "-v3" for hit in hits):
                raise ValueError("検索の順序・許可版が期待と異なります。")
            _, last, page = document_page(ids, 10**6)
            if last != ceil(len(ids) / 10) or page != authorized[10 * (last - 1) :]:
                raise ValueError("末尾ページの内容が異なります。")
        stats = {
            "queries": store.queries,
            "decoded_payload_bytes": store.read_bytes,
            "p95_ms": round(sorted(measurements)[ceil(0.95 * len(measurements)) - 1], 3),
        }
        budgets = {
            "queries": 4 + projects + 3 * ceil(documents / 400),
            "decoded_payload_bytes": documents * 800,
            "p95_ms": max(1500, projects * 150),
        }
        enforce(stats, budgets)
        auditor = Wiki(Store(conn), None, "auditor", auditor=True)
        history = auditor.metrics(authorized[-1], detail=True)
        if [r["id"] for r in history] != [f"z/{authorized[-1]}/{i:04}" for i in reversed(range(12))]:
            raise ValueError("監査明細の出力が異なります。")
        try:
            wiki.metrics(authorized[-1], detail=True)
        except Problem as error:
            if error.code != 403:
                raise
        else:
            raise ValueError("監査担当者以外に明細が開示されました。")
    return {
        "engine": "SQLite",
        "version": sqlite3.sqlite_version,
        "environment": platform.platform(),
        "commit": os.environ.get("VERIFIED_COMMIT"),
        "dataset_sha256": digest.hexdigest(),
        "projects": projects,
        "documents": documents,
        "revisions": documents * 3,
        "audit_events": documents * 12,
        "requires_approval": documents // 4,
        "authorized": len(authorized),
        "samples": samples,
        "search": stats,
        "budgets": budgets,
        "audit_index": measure(documents * 12),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--scheduled", action="store_true")
    args = parser.parse_args()
    print(json.dumps(workload(200 if args.scheduled else 8), ensure_ascii=False, indent=2))
