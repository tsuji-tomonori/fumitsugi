"""合成した保存経路で実際の発行文、仕様、Lean命題の対応を検証する。"""

import copy
import json
from contextlib import closing, nullcontext
from unittest.mock import Mock

from packages.tools.ci import sql_proofs as proof
from packages.tools.testing import sql_meaning as model
from packages.tools.testing import sql_replay as db


def dialects():
    lite = db.sqlite()
    other = copy.deepcopy(lite)
    for row in other["rows"]:
        row["sql"] = row["sql"].replace(db.store.CATALOG_SQLITE, db.store.CATALOG_DSQL).replace("?", "%s")
    other["statements"] = db.compare(other["rows"], "postgres")
    return {"sqlite": lite, "postgres": other}


def test_sql_projection(request, monkeypatch, tmp_path, expected_error):
    """検証者は実SQLの物理キー、NULL、所属候補、重複、競合と拒否後の全行を独立例と照合できる。"""
    result = db.sqlite()
    assert result["index"] == {"primary": ["kind", "id"], "non_null": ["kind", "id", "version", "payload"]}
    assert [row["name"] for row in result["rows"]] == list(db.CASES)
    for row in result["rows"]:
        assert row["actual"] == db.expected(row["name"])
        assert row["args"] == db.parameters(row["name"])
    assert db.expected("stale")["rows"] == db.initial()
    assert db.expected("null")["status"] == "null"
    assert db.expected("already")["status"] == "duplicate"
    request.node.user_properties.append(("sql_projection", json.dumps(result)))
    server = Mock()
    server.execute.side_effect = [[("kind",), ("id",)], [("kind",), ("id",), ("version",), ("payload",)]]
    assert db.physical(server, "postgres") == result["index"]
    with monkeypatch.context() as patch:
        run = Mock()
        patch.setattr(db.subprocess, "run", run)
        patch.setattr(db.psycopg, "connect", Mock(return_value=server))
        patch.setenv("PGHOST", "outside")
        patch.setenv("AWS_REGION", "test")
        with expected_error(RuntimeError, match="停止"):
            with db.postgres(tmp_path) as connection:
                assert connection is server
                raise RuntimeError("途中停止")
        assert [call.args[0][-1] for call in run.call_args_list] == ["--auth-host=reject", "start", "stop"]
        assert "listen_addresses=''" in run.call_args_list[1].args[0][-3]
        assert all(not ({"PGHOST", "AWS_REGION"} & set(call.kwargs["env"])) for call in run.call_args_list)
        server.close.assert_called_once()
    with monkeypatch.context() as patch:
        patch.setattr(db, "physical", lambda *_: {})
        with expected_error(ValueError, match="主キー"):
            db.sqlite()


def test_sql_model_errors(expected_error, monkeypatch):
    """検証者は実装だけ・変換器だけの条件削除、バインドの取違え、未知構文、旧スキーマを拒否できる。"""
    result = db.sqlite()
    update = result["statements"]["replaceEntry"]["sql"]
    with expected_error(ValueError, match="主キー"):
        model.schema(db.store.SCHEMA.replace("kind, id", "id, kind"))
    for statement in (
        "UNKNOWN",
        model.SELECT + "id=?",
        model.SELECT + "id=? AND id=?",
        update.replace("version=?", "version>=?"),
        model.SELECT + "version=?",
        model.SELECT + "id=%s",
        db.store.CATALOG_SQLITE.replace("IN (SELECT", "NOT IN (SELECT"),
    ):
        with expected_error(ValueError):
            model.contract(model.parse(statement, "sqlite"), [])
    with expected_error(ValueError, match="バインド記号"):
        model.parse(update, "postgres")
    for sql in (
        update.replace(" AND version=?", ""),
        update.replace("kind=? AND id=?", "id=? AND kind=?"),
        db.store.CATALOG_SQLITE.replace(" AND " + model.FILTERS["sqlite"], ""),
    ):
        with expected_error(ValueError, match="順"):
            model.contract(model.parse(sql, "sqlite"), [0] * 4)
    original = db.store.Store.sql

    def wrong_backend(self, sql, args=()):
        if sql == update:
            sql = sql.replace(" AND version=?", "")
            args = args[:-1]
        return original(self, sql, args)

    with monkeypatch.context() as patch:
        patch.setattr(db.store.Store, "sql", wrong_backend)
        with closing(db.sqlite3.connect(":memory:", isolation_level=None)) as conn:
            conn.execute(db.store.SCHEMA)
            stale = db.execute(conn, "stale")
            assert stale["actual"]["count"] == 1 and stale["actual"] != db.expected("stale")
        with expected_error(ValueError, match="操作・引数の取違えです。current"):
            db.sqlite()
    with monkeypatch.context() as patch:
        patch.setattr(model, "ordered", lambda rows: rows)
        with expected_error(ValueError, match="不一致"):
            db.sqlite()
    with monkeypatch.context() as patch:
        normal = model.parse

        def missing(sql, dialect):
            plan = normal(sql, dialect)
            if "version" in plan["conditions"]:
                plan["conditions"].remove("version")
            return plan

        patch.setattr(model, "parse", missing)
        with expected_error(ValueError, match="バインド"):
            db.sqlite()
    with expected_error(ValueError, match="取違え"):
        db.compare(list(reversed(result["rows"])), "sqlite")
    with expected_error(ValueError):
        db.compare(result["rows"][:-1], "sqlite")
    other = copy.deepcopy(result["rows"])
    other[0]["args"].reverse()
    with expected_error(ValueError, match="取違え"):
        db.compare(other, "sqlite")
    with monkeypatch.context() as patch:
        patch.setitem(db.CASES, "specific", ("point", ["doc", "d"], ["unknown"]))
        with expected_error(ValueError, match="初期行"):
            db.expected("specific")


def test_sql_proof_receipt(tmp_path, expected_error, monkeypatch):
    """審査者は証明した発行位置と未証明を区別し、旧SHA、誤った命題、未検査のSQLを公開前に拒否できる。"""
    engines = dialects()
    positive, negative, scope = proof.build(engines)
    assert len(scope["covered"]) + len(scope["unproved"]) == len(proof.statements())
    assert all(row["reason"] for row in scope["unproved"].values())
    assert "r.version = expected" in positive.split("def query_sqlite_replaceEntry")[1]
    assert "r.version = expected" not in negative.split("def query_sqlite_replaceEntry")[1]
    assert "theorem equal_postgres_candidates" in positive
    assert all(set(values["statements"]) == set(model.SLOTS) for values in engines.values())
    with expected_error(ValueError, match="方言"):
        proof.build(engines | {"other": {}})
    bad = copy.deepcopy(engines)
    bad["sqlite"]["statements"]["candidates"] = bad["sqlite"]["statements"]["point"]
    with expected_error(ValueError, match="対応"):
        proof.build(bad)
    with monkeypatch.context() as patch:
        patch.setattr(proof, "statements", lambda: {})
        with expected_error(ValueError, match="不足"):
            proof.scope()
    with monkeypatch.context() as patch:
        actual = proof.statements()
        duplicate = next(row for row in actual.values() if row["syntax"][0] == "get")
        patch.setattr(proof, "statements", lambda: actual | {"duplicate": duplicate})
        with expected_error(ValueError, match="重複"):
            proof.scope()
    with monkeypatch.context() as patch:
        patch.setitem(proof.lean.FLOOR, "SqlSpec.lean", "different")
        with expected_error(ValueError, match="独立仕様"):
            proof.build(engines)
    with monkeypatch.context() as patch:
        patch.setattr(db.store, "CATALOG_DSQL", "different")
        with expected_error(ValueError, match="原本"):
            proof.build(engines)
    source = {"sha": "a" * 40, "run": "5", "event": "push", "pr": "", "repository": "here/test"}
    file = tmp_path / proof.REPORT
    monkeypatch.setattr(proof, "identity", lambda: source)
    monkeypatch.setattr(proof, "attempt", lambda: 2)
    monkeypatch.setattr(db, "postgres", lambda _: nullcontext("remote"))
    monkeypatch.setattr(db, "replay", lambda conn, name: engines[name])
    outputs = [
        "\n".join(
            f"'Fumitsugi.equal_{d}_{k}' does not depend on any axioms" for d in proof.DIALECTS for k in model.SLOTS
        ),
        "replaying Translated",
        proof.NEGATIVE + " replaceEntry",
    ]

    def invoke(folder, extra, *args):
        assert (folder / "Missing.lean").read_text() == negative
        assert (folder / "Translated.lean").read_text() == positive
        return dict(args=list(args), exit=int(args[-1] == "Missing.lean"), log=outputs.pop(0))

    monkeypatch.setattr(proof.lean, "invoke", invoke)
    proof.main([str(file), "--postgres", str(tmp_path)])
    assert not outputs
    proof.main([str(file), "--check-attempt", "2"])
    with expected_error(ValueError, match="未来"):
        proof.main([str(file), "--check-attempt", "3"])
    raw = json.loads(file.read_text())
    for key, value in (
        ("source", source | {"sha": "b" * 40}),
        ("positive", "bad"),
        ("positions", {}),
        ("sources", {}),
        ("attempt", True),
    ):
        with expected_error(ValueError, match="試行"):
            proof.validate(raw | {key: value}, source, 2)
    for index in range(3):
        bad = copy.deepcopy(raw["steps"])
        bad[index]["log"] = "wrong"
        with expected_error(ValueError):
            proof.audit(bad)
    with expected_error(ValueError, match="実行|検査"):
        proof.audit([])
    (tmp_path / "tools-cli-coverage.json").write_text('{"attempt":2}')
    values = [json.dumps(engines["sqlite"])]
    graph = dict(source=source, attempt=1, observations={proof.TEST: {"sql_projection": values}})
    proof.write(tmp_path, graph)
    assert "未証明" in (tmp_path / "sql-meaning.md").read_text()
    values[0] = "{}"
    with expected_error(ValueError, match="受入原本"):
        proof.write(tmp_path, graph)
