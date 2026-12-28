"""形式対応・受入条件とは独立の分母と動的観測を照合する。"""

import json
from contextlib import contextmanager
from copy import deepcopy
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock
from xml.etree import ElementTree as ET

from packages.tools.ci import obligation_scope as scope
from packages.tools.ci import obligations as graph
from packages.tools.testing import obligation_runtime as runtime


def test_obligation_scope(tmp_path, expected_error, monkeypatch):
    """開発者は全入口、物理スキーマと収集ケースから主張の適用範囲を照合し、仮定のすり替えや検査式の削除を検出できる。"""
    from packages.backend.src.api import app
    from packages.tools.ci.registry import catalog
    from packages.tools.testing.storage_inventory import physical_schema, sources
    from tests.architecture.test_infrastructure import synthesize

    plan = scope.collect()
    infrastructure = synthesize(tmp_path / "cdk").to_json()
    data = scope.discover(plan, infrastructure)
    generated = data["deployment"]["generated"]
    application = data["deployment"]["application"]
    [helper] = generated
    [identity] = [name for name, row in application.items() if row["handler"] == "index.handler"]
    assert application[identity]["path"] == "Fumitsugi/TestIdentity/Resource"
    assert generated[helper]["handler"] == "index.handler"
    assert "CDK" in generated[helper]["reason"]
    assert {
        name for name, row in infrastructure["Resources"].items() if row["Type"] == "AWS::Lambda::Function"
    } == application.keys() | generated.keys()
    assert [row["handler"] for row in application.values()].count("index.handler") == 1
    publisher = generated[helper]["publisher"]
    for name in (helper, identity):
        broken = deepcopy(infrastructure)
        del broken["Resources"][name]
        with expected_error(ValueError, match="合成と入口"):
            scope.deployed_entries(broken, scope.handlers())
    broken = deepcopy(infrastructure)
    broken["Resources"]["duplicate"] = broken["Resources"][identity]
    with expected_error(ValueError, match="合成と入口"):
        scope.deployed_entries(broken, scope.handlers())
    broken = deepcopy(infrastructure)
    broken["Resources"][publisher]["Properties"]["ServiceToken"] = {"Fn::GetAtt": [identity, "Arn"]}
    with expected_error(ValueError, match="補助関数"):
        scope.deployed_entries(broken, scope.handlers())
    broken = deepcopy(infrastructure)
    broken["Resources"][helper]["Properties"]["Handler"] = "external.invoke"
    with expected_error(ValueError, match="補助関数"):
        scope.deployed_entries(broken, scope.handlers())
    broken = deepcopy(infrastructure)
    broken["Resources"][publisher]["Metadata"]["FumitsugiConstruct"] = "Fumitsugi/PublishSite/Resource"
    with expected_error(ValueError, match="構築位置"):
        scope.deployed_entries(broken, scope.handlers())
    expected = scope.load(scope.LOCK)
    assert scope.render(expected) + "\n" == scope.LOCK.read_text()
    assert scope.validate(data, expected) is data
    assert data["routes"].keys() == {
        f"{method} {route.path_format}" for route in app.routes for method in route.methods
    }
    assert data["tables"] == {"entries": [list(row) for row in physical_schema()]}
    assert data["sites"] == [list(row) for row in sources()]
    assert data["handlers"].keys() == scope.HANDLERS.keys() | scope.WORK.keys()
    assert set(scope.workers()) == scope.WORK.keys() | {
        "packages.backend.src.worker.consume",
        "packages.backend.src.worker.migrate",
    }
    assert {
        tuple(item["syntax"]) for item in data["sql"].values()
    } == scope.storage.STORE_SQL | scope.storage.DIRECT
    scope.compare(expected, expected, None)
    for name in ("conditions", "http", "handlers"):
        smaller = deepcopy(expected)
        smaller[name].pop(next(iter(smaller[name])))
        with expected_error(ValueError, match="対象外"):
            scope.compare(expected, smaller, None)
    for index in range(4):
        smaller = deepcopy(expected)
        smaller["conditions"]["PUB-001"][index] = "elsewhere" if not index else -1
        with expected_error(ValueError, match="付替え"):
            scope.compare(expected, smaller, {})
    revised = deepcopy(expected)
    revised["conditions"]["PUB-001"][-1] = "other"
    with expected_error(ValueError, match="PR本文"):
        scope.compare(expected, revised, {})
    scope.compare(expected, revised, {"PUB-001": data["claims"]["PUB-001"]["test"]})
    revised["http"][next(iter(revised["http"]))] = "QA"
    with expected_error(ValueError, match="除外理由"):
        scope.compare(expected, revised, None)
    assert sorted(case for row in data["claims"].values() for case in row["cases"]) == sorted(plan)
    assert data["claims"]["ACCESS-028"]["models"] == ["tests/formal/admin.qnt"]
    assert data["claims"]["ACCESS-014"]["models"] == ["tests/formal/access.qnt"]
    assert data["claims"]["PUB-001"]["checks"]
    for key in ("assumption", "test", "checks", "scope", "precondition", "cases", "models"):
        bad = deepcopy(data)
        bad["claims"]["ACCESS-028"][key] = bad["claims"]["PUB-001"][key]
        with expected_error(ValueError, match="ACCESS-028"):
            scope.validate(bad, expected)
    for key in ("claims", "routes", "handlers", "tables"):
        bad = deepcopy(data)
        bad[key].pop(next(iter(bad[key])))
        with expected_error(ValueError, match="未確認"):
            scope.validate(bad, expected)
    with expected_error(ValueError, match="合成"):
        scope.discover(plan, {"Resources": {}})
    with expected_error(ValueError, match="実登録"):
        scope.scope(catalog(), plan, app.routes[1:], scope.handlers())
    with expected_error(ValueError, match="二重"):
        scope.scope(catalog(), plan, [*app.routes, app.routes[0]], scope.handlers())
    path = tmp_path / "sample.py"
    path.write_text('def test_empty():\n    """主張"""\n    return True\n')
    with expected_error(ValueError, match="観測点"):
        list(scope.checks(path))
    points = {"tests/test_storage.py::test_one": ("申請", [[1, "assertions", "x"]])}
    with expected_error(ValueError, match="収集"):
        scope.claims({}, points, list(points))
    with expected_error(ValueError, match="目的"):
        scope.claims({"QA": {"conditions": {"PUB-001": "test_one"}}}, points, list(points))
    with monkeypatch.context() as patch:
        patch.setitem(scope.ASSUMPTIONS, "OPS-999", "未登録")
        patch.setattr(scope, "checks", lambda _: ())
        patch.setattr(scope.storage, "DIRECT", set())
        with expected_error(ValueError, match="SQL定義"):
            scope.statements()
        patch.setattr(scope, "claims", lambda *args: data["claims"])
        with expected_error(ValueError, match="孤立"):
            scope.scope(catalog(), plan, app.routes, scope.handlers())


def test_obligation_runtime(tmp_path, monkeypatch, expected_error):
    """検証担当者はテスト本体の関数・SQL発行と保存操作をケース単位で観測し、引数や別ケースの混入を防げる。"""
    import subprocess
    import sys

    from packages.backend.src import worker
    from packages.database.src.store import transaction
    from packages.tools.ci import provenance

    script = (
        "import sys,packages.tools.testing.obligation_runtime;"
        "print(*[m for m in sys.modules if m.startswith(('packages.database.', 'packages.backend.', 'packages.frontend.'))])"
    )
    assert subprocess.check_output([sys.executable, "-c", script], text=True).strip() == ""

    config = Mock()
    config.getoption.return_value = None
    with expected_error(ValueError, match="JUnit"):
        runtime.pytest_configure(config)
    config.getoption.return_value = "result.xml"
    source = {"sha": "a" * 40, "run": "27"}
    monkeypatch.setattr(provenance, "identity", lambda: source)
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "3")
    runtime.pytest_configure(config)
    plugin = config.pluginmanager.register.call_args.args[0]
    node = SimpleNamespace(nodeid="test::first", user_properties=[])
    monkeypatch.delenv("DSQL_HOST", raising=False)
    monkeypatch.setenv("WIKI_DB", str(tmp_path / "db"))
    with contextmanager(plugin.pytest_runtestloop)(None):
        with contextmanager(plugin.pytest_runtest_call)(node):
            with expected_error(ValueError, match="二重"):
                with plugin.recorder.case(node, source, 3):
                    pass
            with transaction(write=True) as db:
                db.put("profile", {"id": "secret-id", "name": "private-value"})
                assert db.get("profile", "secret-id")["name"] == "private-value"
                db.sql("SELECT 1")
                list(db.document_audit("missing"))
            worker.process("missing")
        follow = SimpleNamespace(nodeid="test::second", user_properties=[])
        with contextmanager(plugin.pytest_runtest_call)(follow):
            pass
    [(key, raw)] = node.user_properties
    result = json.loads(raw)
    assert key == "obligation" and result["source"] == source and result["attempt"] == 3
    assert result["node"] == "test::first" and "secret-id" not in raw and "private-value" not in raw
    assert any(file == runtime.STORE for file, _ in result["calls"])
    assert all(type(column) is int and column > 0 for _, _, column, _, _ in result["sql"])
    assert any(verb == "INSERT" and kind == "profile" for _, _, _, verb, kind in result["sql"])
    assert any(kind == "outbox" for _, _, _, kind in result["sites"])
    assert ["process", "SELECT", "outbox"] in result["entry_sql"]
    audit = [(line, col) for _, line, col, _, kind in result["sql"] if kind == "audit"]
    assert len(audit) == 3 and len({line for line, _ in audit}) == 2
    assert all(
        [runtime.STORE, line, col] in [s["entry"] for s in scope.statements().values()] for line, col in audit
    )
    assert not json.loads(follow.user_properties[0][1])["sql"]
    assert runtime.sql_point(SimpleNamespace(f_back=None)) is None
    from packages.database.src.store import Store

    # CPython は監視コールバック内部を再計測しないので通常呼出しでも境界を検査する。
    runtime.source_location.cache_clear()
    observer = runtime.Recorder()
    assert observer.observe(test_obligation_runtime.__code__, 0) is sys.monitoring.DISABLE
    assert observer.observe(worker.process.__code__, 0) is None
    assert not observer.calls
    caller = worker.process.__code__
    missing = caller.replace(co_filename=str(runtime.ROOT / "packages/absent_worker.py"))
    assert runtime.location(missing) is None
    chain = SimpleNamespace(f_code=caller, f_back=None)
    other = caller.replace(co_filename=str(runtime.ROOT / runtime.STORE))
    assert list(runtime.stack_entries(SimpleNamespace(f_code=other, f_back=chain))) == ["process"]
    assert not list(runtime.stack_entries(SimpleNamespace(f_code=missing, f_back=None)))
    observer.active = True
    kind = "unregistered"
    observer.observe(Store.get.__code__, 0)
    assert not observer.sites and kind not in observer.kinds
    kind = "profile"
    for fn in (Store.get, Store.sql, worker.process):
        observer.observe(fn.__code__, 0)
    assert (runtime.STORE, Store.get.__code__.co_firstlineno) in observer.calls
    assert not observer.sql and not observer.sites and kind == "profile"
    with monkeypatch.context() as patch:
        query, args = "SELECT * FROM entries WHERE kind=?", (kind,)
        patch.setattr(runtime, "location", lambda code: (runtime.STORE, 1))
        observer.observe(Store.sql.__code__, 0)
        observer.observe(Store.get.__code__, 0)
        assert next(iter(observer.sql))[3:] == ("SELECT", kind)
        assert next(iter(observer.sites))[2:] == ("get", kind)
        assert query and args == (kind,)
    assert (
        runtime.sql_point(SimpleNamespace(f_back=SimpleNamespace(f_code=worker.process.__code__), f_locals={}))
        is None
    )


def test_obligation_graph(tmp_path, monkeypatch, expected_error):
    """検証担当者は主張から検査式・実通信・SQL・移行・変異・モデルを逆引きし、古い試行や未実行を拒否できる。"""
    monkeypatch.chdir(tmp_path)
    path = Path("packages/unit.py")
    path.parent.mkdir()
    path.write_text("def read():\n    return 1\n")
    test = Path("tests/test_sample.py")
    test.parent.mkdir()
    test.write_text('def test_item():\n    """読取"""\n    assert read() == 1\n')
    node = str(test) + "::test_item"
    cid = "PUB-001"
    source = {"sha": "a" * 40, "run": "25"}
    details = {
        "source": source,
        "node": node,
        "attempt": 3,
        "calls": [[str(path), 1]],
        "entry_sql": [["process", "INSERT", "outbox"]],
        "sites": [[str(path), 2, "put", "doc"]],
        "sql": [
            [str(path), 2, 0, verb, kind]
            for verb, kind in (("INSERT", "outbox"), ("INSERT", "rev"), ("UPDATE", "doc"))
        ],
    }
    entry = [str(path), 1]
    statement = {
        "id": "claim/" + cid,
        "statement": "読取",
        "scope": "文書",
        "precondition": "権限",
        "assumption": "同じ版",
        "required_sql": sorted(scope.REQUIRED[cid]),
        "test": node,
        "checks": [[3, "assertions", "case"]],
        "cases": [node],
        "models": ["model.qnt"],
        "mutations": [["unit.py", "欠陥", "change"]],
    }
    data = {
        "routes": {"GET /doc": {"entry": entry, "objective": "PUB"}},
        "claims": {cid: statement},
        "kinds": dict.fromkeys(["doc", "outbox", "rev"]),
        "tables": {"entries": []},
        "handlers": {"worker": {"entry": entry, "condition": cid}},
        "sql": {"key": {"entry": [str(path), 2, 0], "syntax": ["put", "UPDATE"]}},
        "ddl": "entries",
        "sites": [],
        "retired": {},
        "models": {"doc": ["model.qnt", "valid", "check", str(test), "test_item"]},
    }
    mutation = {
        "condition": cid,
        "node": node,
        "observation": "欠陥",
        "baseline": "成功",
        "mutation": "検出",
        "comparison": {"case": node, "observation": "欠陥"},
    }
    out = tmp_path / "evidence"
    out.mkdir()
    junit = out / "tests.xml"

    def xml(record):
        root = ET.Element("testsuite")
        case = ET.SubElement(root, "testcase")
        props = ET.SubElement(case, "properties")
        for key, value in (
            ("nodeid", node),
            ("http_response", '["GET","/doc",200]'),
            ("assertion_line", "3"),
            ("obligation", json.dumps(record)),
        ):
            ET.SubElement(props, "property", name=key, value=value)
        ET.ElementTree(root).write(junit)

    for patch in (
        {"attempt": True},
        {"attempt": 2},
        {"node": "different"},
        {"source": source | {"sha": "b" * 40}},
        {"source": source | {"run": "26"}},
    ):
        xml(details | patch)
        with expected_error(ValueError, match="実行元"):
            graph.evidence(junit, source, 3)
    xml(details)
    events = graph.evidence(junit, source, 3)

    def build(observed, mutants=None):
        return graph.connect(data, observed, [mutation] if mutants is None else mutants, source, 3)

    result = build(events)
    assert result["forward"][cid]["migration"] == ["packages.backend.src.worker.migrate"]
    assert result["reverse"]["check"]["tests/test_sample.py#L3"] == [cid]
    assert result["reverse"]["calls"]["packages/unit.py#L1"] == [cid]
    assert result["reverse"]["table"]["entries"] == [cid]
    assert result["reverse"]["ddl"]["entries"] == [cid]
    assert result["reverse"]["issued_statement"]["key"] == [cid]
    assert result["reverse"]["proof_obligation"]["tests/formal/model.qnt valid check doc"] == [cid]
    assert result["reverse"]["route"]["packages/unit.py#L1"] == [cid]
    assert result["reverse"]["entry_sql"]["process INSERT outbox"] == [cid]
    with monkeypatch.context() as patch:
        patch.setitem(data["sql"], "duplicate", data["sql"]["key"])
        with expected_error(ValueError, match="重複"):
            build(events)
    with monkeypatch.context() as patch:
        patch.setitem(data, "retired", {"PUB-002": "置換済み"})
        assert any("置換済み" in line for line in graph.markdown(build(events)))
    assert result["reverse"]["model"]["model.qnt"] == [cid]
    assert result["reverse"]["mutation"]["欠陥"] == [cid]
    assert result["reverse"]["executed_handler"]["worker"] == [cid]
    assert result["reverse"]["http"]["GET /doc"] == [cid]
    assert not result["exclusions"][cid]
    for label, rows in (
        ("calls", [entry, entry]),
        ("sql", []),
        ("entry_sql", [["process", "DELETE", "doc"]]),
        ("checked", {}),
        ("http", []),
        ("sites", [[str(path), 2, "put", "x"]]),
        ("http", [["POST", "/doc", 200]]),
        ("sql", [[str(path), 2, 0, "DELETE", "x"]]),
        ("sql", [[str(path), 2, None, "INSERT", "outbox"]]),
    ):
        with expected_error(ValueError):
            build({node: events[node] | {label: rows}})
    with expected_error(ValueError, match="過不足"):
        build({})
    with expected_error(ValueError, match="指定変異"):
        build(events, [])
    with expected_error(ValueError, match="実行結果"):
        build(events, [mutation | {"node": "elsewhere"}])
    with expected_error(ValueError, match="重複"):
        graph.reverse({cid: {"check": ["x", "x"]}})
    with expected_error(ValueError, match="領域外"):
        graph.source_point({}, "../outside.py", 1)
    with expected_error(ValueError, match="行が存在"):
        graph.source_point({}, str(path), 3)

    records = {"PUB": {"conditions": {cid: "test_item"}}}
    monkeypatch.setattr(scope, "discover", lambda plan, template: data)
    monkeypatch.setattr(graph, "identity", lambda: source)
    monkeypatch.setattr(graph.sql_mutations, "validate", Mock())
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "3")
    monkeypatch.setattr(graph, "catalog", lambda: records)
    scope.LOCK.write_text(json.dumps(scope.contract(data)))
    (out / "test-plan.json").write_text(json.dumps([node]))
    (out / "mutations.json").write_text(json.dumps([mutation]))
    report = {
        "source": source,
        "attempt": 3,
        "conditions": graph.condition_results.summarize(records, [node], junit),
    }
    record = out / "condition-results.json"
    record.write_text(json.dumps(report | {"attempt": 2}))
    with expected_error(ValueError, match="実行原本"):
        graph.write(out, {})
    record.write_text(json.dumps(report))
    with expected_error(ValueError, match="証跡"):
        graph.write(out, {})
    item = out / events[node]["item"]
    item.parent.mkdir()
    item.write_text("観測済み")
    graph.write(out, {})
    assert scope.load(out / "obligations.json") == result
    graph.sql_mutations.validate.assert_called_once_with([mutation], events, source, 3)
    assert "未接続 0" in (out / "obligations.md").read_text()
    statement["models"] = []
    assert any("形式証明の対象外" in line for line in graph.markdown(build(events)))
