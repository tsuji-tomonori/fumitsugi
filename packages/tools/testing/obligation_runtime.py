"""テスト本体が呼んだ配布関数と永続化箇所を記録する。引数値や本文は残さない。"""

import json
import os
import sys
from contextlib import contextmanager
from functools import lru_cache
from pathlib import Path

import pytest

ROOT = Path.cwd().resolve()
STORE = "packages/database/src/store.py"
TOOL = sys.monitoring.PROFILER_ID
ENTRIES = {
    ("api.py", "handler"): "api",
    ("directory.py", "provision"): "provision",
    ("operations.py", "notify"): "notify",
    ("browser_session.py", "handler"): "session",
    ("outbox.py", "dispatch"): "dispatch",
    ("outbox.py", "recover"): "recover",
    ("verification_cleanup.py", "handler"): "verification",
    ("verification_cleanup.py", "cleanup"): "cleanup",
    ("worker.py", "consume"): "consume",
    ("worker.py", "process"): "process",
    ("worker.py", "migrate"): "migrate",
    ("index.py", "handler"): "cognito",
}


def location(code):
    return source_location(code.co_filename, code.co_name, code.co_firstlineno)


@lru_cache(maxsize=8192)
def source_location(filename, name, line):
    if name.startswith("<") or not filename.startswith(str(ROOT / "packages") + "/"):
        return None
    path = Path(filename).relative_to(ROOT)
    if path.suffix != ".py" or not (ROOT / path).is_file():
        return None
    return path.as_posix(), line


@lru_cache(maxsize=256)
def columns(code):
    return tuple(column for _, _, column, _ in code.co_positions())


def sql_point(frame):
    from packages.tools.testing.storage_trace import operation

    previous = frame.f_back
    if not previous or location(previous.f_code) is None:
        return None
    args = frame.f_locals
    try:
        verb, kind, _ = operation(args["query"], args["args"])
    except ValueError, IndexError, TypeError, KeyError:
        return None
    column = columns(previous.f_code)[previous.f_lasti // 2]
    return location(previous.f_code)[0], previous.f_lineno, column, verb, kind


def stack_entries(frame):
    while frame:
        code = frame.f_code
        if code.co_name in (
            "handler",
            "consume",
            "process",
            "dispatch",
            "recover",
            "cleanup",
            "notify",
            "provision",
            "migrate",
        ) and (site := location(code)):
            if name := ENTRIES.get((site[0].rsplit("/", 1)[-1], code.co_name)):
                yield name
        frame = frame.f_back


class Recorder:
    def __init__(self):
        from packages.tools.testing.storage_inventory import INVARIANTS

        self.kinds = INVARIANTS
        self.active = False
        self.calls = set()
        self.sql = set()
        self.sites = set()
        self.entry_sql = set()

    def observe(self, code, offset):
        entry = location(code)
        if not entry:
            return sys.monitoring.DISABLE
        if not self.active:
            return None
        self.calls.add(entry)
        if entry[0] == STORE and code.co_qualname.startswith("Store."):
            frame = sys._getframe(1)
            if code.co_name == "sql":
                if point := sql_point(frame):
                    self.sql.add(point)
                    self.entry_sql.update((name, *point[3:]) for name in stack_entries(frame.f_back))
            elif (kind := frame.f_locals.get("kind")) in self.kinds:
                caller = frame.f_back
                if caller and (site := location(caller.f_code)):
                    self.sites.add((site[0], caller.f_lineno, code.co_name, kind))
        return None

    @contextmanager
    def monitor(self):
        tool = next(number for number in (TOOL, 3, 4) if sys.monitoring.get_tool(number) is None)
        sys.monitoring.use_tool_id(tool, "fumitsugi.obligations")
        try:
            sys.monitoring.register_callback(tool, sys.monitoring.events.PY_START, self.observe)
            sys.monitoring.set_events(tool, sys.monitoring.events.PY_START)
            yield
        finally:
            sys.monitoring.set_events(tool, 0)
            sys.monitoring.register_callback(tool, sys.monitoring.events.PY_START, None)
            sys.monitoring.free_tool_id(tool)

    @contextmanager
    def case(self, node, source, attempt):
        if self.active:
            raise ValueError("検証義務の二重計測です。")
        self.calls.clear()
        self.sql.clear()
        self.sites.clear()
        self.entry_sql.clear()
        self.active = True
        try:
            yield
        finally:
            self.active = False
        row = dict(
            node=node.nodeid,
            source=source,
            attempt=attempt,
            calls=sorted(self.calls),
            sql=sorted(self.sql),
            entry_sql=sorted(self.entry_sql),
            sites=sorted(self.sites),
        )
        node.user_properties.append(("obligation", json.dumps(row, separators=(",", ":"))))


class Observation:
    def __init__(self, source, attempt):
        self.recorder = Recorder()
        self.source = source
        self.attempt = attempt

    @pytest.hookimpl(wrapper=True)
    def pytest_runtestloop(self, session):
        with self.recorder.monitor():
            return (yield)

    @pytest.hookimpl(wrapper=True)
    def pytest_runtest_call(self, item):
        with self.recorder.case(item, self.source, self.attempt):
            return (yield)


def pytest_configure(config):
    from packages.tools.ci.provenance import identity

    if not config.getoption("xmlpath"):
        raise ValueError("検証義務の計測にJUnit原本が必要です。")
    config.pluginmanager.register(Observation(identity(), int(os.environ["GITHUB_RUN_ATTEMPT"])))
