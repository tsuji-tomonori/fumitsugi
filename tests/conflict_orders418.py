"""別接続の読取点を固定し、処理順を時計やスレッドの偶然に依存させない。"""

import sqlite3
from collections import Counter
from contextlib import ExitStack, closing, contextmanager
from types import SimpleNamespace

from packages.backend.src import authentication, worker
from packages.backend.src import organization_changes as changes
from packages.backend.src.apis import knowledge
from packages.backend.src.errors import Problem
from packages.backend.src.schemas import AnswerQuery, OrganizationChange, Query
from packages.backend.src.wiki import Wiki
from packages.database.src import store
from packages.database.src.objects import Objects as RevisionObjects
from packages.tools.testing.storage_trace import changed, snapshot
from tests.test_business_decisions import ACCESS, seed

COMMANDS = {
    "demote": ("operator", OrganizationChange(action="剥奪", target="other")),
    "disable": ("other", OrganizationChange(action="利用停止", target="operator")),
    "transfer": ("operator", OrganizationChange(action="移管", target="team", parent="destination")),
}


def prepare(directory, monkeypatch, subject):
    for name in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL", "ENCODER"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("ORIGIN_SECRET", "synthetic-local-session")
    monkeypatch.setenv("WIKI_DB", str(directory) + ".db")
    monkeypatch.setenv("WIKI_OBJECTS", str(directory))
    seed(
        "publish" if subject == "publish" else "read",
        {"state": "pending" if subject in {"grant", "epoch"} else "granted"},
    )
    with closing(store.connect()) as conn:
        if conn.execute("PRAGMA journal_mode=WAL").fetchone()[0] != "wal":
            raise ValueError("独立した読取点を保持できません。")
    with store.transaction(write=True) as db:
        db.put("profile", {"id": "operator", "name": "管理担当"})
        db.put("profile", {"id": "unrelated", "name": "変更しない"})
        db.put(
            "group",
            {
                "id": "destination",
                "kind": "部署",
                "parent": None,
                "generation": 1,
                "name": "移管先",
                "leaders": ["owner"],
                "members": [],
                "viewers": [],
                "steps": [],
            },
        )
        if subject == "worker":
            db.put("outbox", {"id": "r5", "document": "doc", "trace": "synthetic"})
    return snapshot()


class Trace:
    def __init__(self):
        self.events = []
        self.sql = []
        self.slots = []

    def emit(self, name, stage):
        self.events.append([name, stage])

    def watch(self, conn, name):
        if any(c is conn for c in self.slots):
            raise ValueError("異なる要求に同一接続が使われました。")
        self.slots.append(conn)
        steps = set()

        def traced(statement):
            verb = statement.split()[0]
            self.sql.append([name, verb])
            phase = {
                "SELECT": "read",
                "UPDATE": "write",
                "INSERT": "write",
                "DELETE": "write",
                "COMMIT": "commit",
                "ROLLBACK": "rollback",
            }.get(verb)
            if phase and phase not in steps:
                self.emit(name, phase)
                steps.add(phase)

        conn.set_trace_callback(traced)

    def result(self, before):
        after = snapshot()
        keys = changed(before, after)
        impact = Counter(k for k, _ in keys)
        versions = {}
        for key in sorted(keys):
            versions.setdefault(key[0], []).append([before.get(key, [0])[0], after.get(key, [0])[0]])
        admin = after["governance", "administrators"][1]
        doc = after["doc", "doc"][1]
        ticket = after["access", ACCESS][1]
        return dict(
            events=self.events,
            sql=self.sql,
            connections=len(self.slots),
            changes=dict(impact),
            versions={k: sorted(rows) for k, rows in versions.items()},
            audit=sorted(row["kind"] for (kind, _), (_, row) in after.items() if kind == "audit"),
            admins=sorted(a for a, flag in admin["roles"].items() if flag and a not in admin.get("disabled", [])),
            disabled=admin.get("disabled", []),
            sequence=doc["sequence"],
            epoch=doc["access_epoch"],
            published=doc["published"],
            parent=after["group", "team"][1]["parent"],
            generation=ticket["generation"],
            status=ticket["status"],
            unchanged=all(
                after.get(k) == v
                for k, v in before.items()
                if k in {("profile", "unrelated"), ("group", "elsewhere")}
            ),
            notifications=sorted([name, key] for name, key in after if name in ("outbox", "index", "notice")),
        )


def actor(db, kind):
    return (
        Wiki(db, RevisionObjects(), COMMANDS[kind][0], admin=True)
        if kind in COMMANDS
        else Wiki(db, RevisionObjects(), "approver")
    )


def intent(db, kind):
    w = actor(db, kind)
    if kind in COMMANDS:
        return changes.preview(w, COMMANDS[kind][1])["receipt"]
    doc = w.row("doc", "doc")
    if kind == "publish":
        return doc["draft"], doc["sequence"]
    return w.row("access", ACCESS)["generation"]


def act(db, kind, command):
    w = actor(db, kind)
    if kind in COMMANDS:
        return changes.apply(w, COMMANDS[kind][1], command)
    if kind == "publish":
        return w.vote("doc", command[0], True, command[1])
    if kind == "grant":
        return w.access_vote(ACCESS, command, True)
    return w.revoke_access(ACCESS, command)


def race(before, first, second):
    trace = Trace()
    commands = {}
    with ExitStack() as stack:
        dbs = {}
        for slot, kind in (("A", first), ("B", second)):
            conn = stack.enter_context(closing(store.connect()))
            trace.watch(conn, slot)
            conn.execute("BEGIN")
            dbs[slot] = store.Store(conn)
            if kind.startswith("resend-"):
                commands[slot] = intent(dbs[slot], kind.removeprefix("resend-"))
            else:
                commands[slot] = intent(dbs[slot], kind)
            trace.emit(slot, "decide")
        if first.startswith("resend-") or second.startswith("resend-"):
            if commands["A"] != commands["B"]:
                raise ValueError("再送内容の不一致です。")
        first = first.removeprefix("resend-")
        second = second.removeprefix("resend-")
        act(dbs["A"], first, commands["A"])
        dbs["A"].conn.commit()
        trace.emit("A", "reply")
        try:
            act(dbs["B"], second, commands["B"])
        except sqlite3.OperationalError as exc:
            if exc.sqlite_errorcode != sqlite3.SQLITE_BUSY_SNAPSHOT:
                raise
            dbs["B"].conn.rollback()
            trace.emit("B", "busy-snapshot")
        else:
            raise ValueError("古い読取点からの書込みが拒否されませんでした。")
    try:
        with store.transaction(write=True) as db:
            trace.watch(db.conn, "retry")
            w = actor(db, second)
            changes.administrators(db)
            trace.emit("retry", "reauthorize")
            if second in COMMANDS:
                changes.require_active_admin(w)
            act(db, second, commands["B"])
    except Problem as exc:
        trace.emit("retry", "reject-" + str(exc.code))
    else:
        trace.emit("retry", "reply")
    return trace.result(before)


def cancel(trace):
    with store.transaction(write=True) as db:
        trace.watch(db.conn, "cancel")
        command = intent(db, "revoke")
        trace.emit("cancel", "decide")
        act(db, "revoke", command)
    trace.emit("cancel", "reply")


def lookup(trace, kind, interleave=False, slot="lookup"):
    path = "/api/search" if kind == "search" else "/api/answers"
    request = SimpleNamespace(method="POST", scope={"route": SimpleNamespace(path_format=path)})
    with contextmanager(authentication.session)(request, ("reader", False, False)) as w:
        trace.watch(w.db.conn, slot)
        renew = w.refresh

        def barrier():
            trace.emit(slot, "decide")
            if interleave:
                cancel(trace)
            renew()
            trace.emit(slot, "reauthorize")

        w.refresh = barrier
        query = "保存された手順"
        hits = (
            knowledge.search(Query(query=query), w)
            if kind == "search"
            else knowledge.answer(AnswerQuery(query=query), w)["citations"]
        )
    trace.emit(slot, "reply")
    return [[hit["document"], hit["revision"]] for hit in hits]


def read_race(before, kind, cancel_first):
    trace = Trace()
    hits = lookup(trace, kind, cancel_first)
    if not cancel_first:
        cancel(trace)
    latest = lookup(trace, kind, slot="latest")
    return trace.result(before) | dict(hits=hits, latest=latest)


def worker_race(before, cancel_first, monkeypatch):
    trace = Trace()

    def deliver(slot):
        original = store.connect

        def watched():
            conn = original()
            trace.watch(conn, slot)
            return conn

        with monkeypatch.context() as patch:
            original_get = store.Store.get

            def decision(db, kind, key):
                row = original_get(db, kind, key)
                if (kind == "rev" and row) or (kind == "outbox" and row is None):
                    trace.emit(slot, "decide")
                return row

            patch.setattr(store.Store, "get", decision)
            patch.setattr(store, "connect", watched)
            worker.process("r5")
        trace.emit(slot, "lost" if slot == "worker" else "reply")

    if cancel_first:
        cancel(trace)
    deliver("worker")
    if not cancel_first:
        cancel(trace)
    committed = snapshot()
    deliver("redelivery")
    repeated = snapshot()
    latest = lookup(trace, "search", slot="latest")
    return trace.result(before) | dict(duplicate=committed != repeated, latest=latest)


def lost_response(before, kind):
    trace = Trace()
    slot = "original"
    with store.transaction(write=True) as db:
        trace.watch(db.conn, slot)
        command = intent(db, kind)
        trace.emit(slot, "decide")
        act(db, kind, command)
    committed = snapshot()
    trace.emit(slot, "lost")
    try:
        with store.transaction(write=True) as db:
            trace.watch(db.conn, "resend")
            changes.administrators(db)
            trace.emit("resend", "reauthorize")
            act(db, kind, command)
    except Problem as exc:
        trace.emit("resend", "reject-" + str(exc.code))
    return trace.result(before) | dict(duplicate=snapshot() != committed)
