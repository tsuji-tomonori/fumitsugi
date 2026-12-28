"""SQL欠陥の実行結果を判定する検査器の正負対照。"""

import json
import sqlite3
from contextlib import closing
from pathlib import Path
from xml.etree import ElementTree as ET

from packages.tools.testing import migration_lab
from packages.tools.testing import sql_mutations as defects


def test_sql_mutation_evidence(tmp_path, monkeypatch, expected_error):
    """検証担当者はSQLの単独欠陥を狙った検査式と確定行で判定し、別の失敗や未判定を除く。"""
    required = {f"QA-{i}" for i in range(520, 530)}
    assert required == defects.DEFECTS.keys() == defects.REQUIRED.keys()
    assert {cid for cid, *_ in defects.INJECTIONS} == required
    assert all(old and old != new for _, old, new, _ in defects.DEFECTS.values())
    assert [
        defects.verdict(flag, code, exact)
        for flag, code, exact in (
            (None, 0, False),
            (True, 0, False),
            (False, 0, False),
            (False, 2, False),
            (False, 1, False),
            (False, 1, True),
        )
    ] == ["未判定", "等価", "生存", "実行不能", "別の失敗", "検出"]
    cid = "QA-520"
    node = defects.TEST + "::test_sql_primary_key"
    reason = defects.DEFECTS[cid][-1]
    line, expression, removed = defects.target(node, reason)
    assert reason not in removed and len(expression) == 64
    with expected_error(ValueError, match="指定テスト"):
        defects.target("tests/other.py::test_sql_primary_key", reason)
    with expected_error(ValueError, match="検査式"):
        defects.target(node, "他の検査")
    path = tmp_path / defects.TEST
    path.parent.mkdir()
    path.write_text(Path(defects.TEST).read_text())
    rows = {"floor": 0, "rows": [["doc", "a", 1, "{}"]]}
    insert = "INSERT INTO entries VALUES ('doc','a',4,'{}')"
    normal = dict(
        setup=["seed"],
        sql=["CREATE TABLE entries (kind,id,PRIMARY KEY (kind, id))", insert, "ROLLBACK"],
        before=rows,
        after=rows,
        observed="conflict",
    )
    mutant = normal | dict(
        sql=["CREATE TABLE entries (kind,id)", insert, "COMMIT"],
        after=rows | {"rows": [*rows["rows"], ["doc", "a", 4, "{}"]]},
        observed="inserted",
    )

    def report(observation, *, passed=False, failed=False):
        root = ET.Element("testsuite")
        case = ET.SubElement(root, "testcase")
        props = ET.SubElement(case, "properties")
        for key, value in [("nodeid", node), ("sql_execution", json.dumps(observation))]:
            ET.SubElement(props, "property", name=key, value=value)
        if passed:
            ET.SubElement(props, "property", name="assertion_line", value=str(line))
        if failed:
            failure = ET.SubElement(case, "failure", message="AssertionError: " + reason)
            failure.text = f"{defects.TEST}:{line}: AssertionError"
        return root

    clean, broken = report(normal, passed=True), report(mutant, failed=True)
    from packages.tools.testing import mutation

    with expected_error(ValueError, match="受入テストの不一致"):
        mutation.validate(clean, node + "[elsewhere]", 0, "")
    with expected_error(ValueError, match="生存"):
        mutation.validate(clean, node, 0, reason)
    with expected_error(ValueError, match="実行不能"):
        mutation.validate(broken, node, 2, reason)
    source = {"sha": "a" * 40, "run": "123"}
    proof = defects.replay(tmp_path, cid, node, clean, broken, lambda folder, case: report(mutant), source, 3)
    assert proof["assertion"] == line and proof["expression"] == expression
    assert proof["normal"] == normal and proof["mutant"] == mutant
    assert path.read_text() == removed
    with expected_error(ValueError, match="欠落"):
        defects.target(node, reason, tmp_path)
    with expected_error(ValueError, match="JUnit"):
        defects.read(broken, node, line, "")
    with expected_error(ValueError, match="異なる"):
        defects.read(broken, node, line + 1, reason)
    with expected_error(ValueError, match="削除"):
        defects.prove(cid, node, [*proof["junit"][:2], ET.tostring(report(normal))], source, 3)
    for key, value in [
        ("setup", []),
        ("sql", []),
        ("sql", [insert, "BEGIN"]),
        ("sql", ["COMMIT"]),
        ("sql", normal["sql"]),
        ("before", mutant["after"]),
        ("after", rows),
        ("after", {"rows": []}),
    ]:
        with expected_error(ValueError):
            defects.effect(cid, normal, mutant | {key: value})
    filtered = dict(normal, sql=["SELECT id,version FROM entries WHERE viewer.value IN ('x')", "COMMIT"])
    unfiltered = dict(filtered, sql=["SELECT id,version FROM entries", "COMMIT"])
    with expected_error(ValueError, match="返却差分"):
        defects.effect("QA-525", filtered, unfiltered)
    defects.effect("QA-525", filtered, unfiltered | {"observed": ["foreign"]})
    item = {"condition": cid, "node": node, "comparison": {"database": proof}}
    events = {node: {"sql_execution": [json.dumps(normal)]}}
    with expected_error(ValueError, match="分母"):
        defects.validate([item], events, source, 3)
    for attr in ("REQUIRED", "DEFECTS"):
        monkeypatch.setattr(defects, attr, {cid: getattr(defects, attr)[cid]})
    defects.validate([item], events, source, 3)
    for wrong, attempt in [(source, 2), (source | {"sha": "b" * 40}, 3)]:
        with expected_error(ValueError, match="受入原本"):
            defects.validate([item], events, wrong, attempt)
    events[node]["sql_execution"] = [json.dumps(mutant)]
    with expected_error(ValueError, match="受入原本"):
        defects.validate([item], events, source, 3)


def test_migration_lab(tmp_path, expected_error):
    """検証担当者は補填と版記録の前後を観測し、未知の読取形式には更新をかけない。"""
    path = tmp_path / "upgrade.sqlite"
    sql, points = [], []
    migration_lab.migrate(path, points.append, sql.append)
    assert tuple(points) == migration_lab.POINTS
    assert sql[0] == "BEGIN IMMEDIATE" and sql[-2:] == ["PRAGMA user_version=1", "COMMIT"]
    assert sql[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries")
    assert sql[3].startswith("UPDATE entries SET version=version+1")
    migration_lab.migrate(path, points.append)
    with closing(sqlite3.connect(path)) as db:
        assert db.execute("PRAGMA user_version").fetchone() == (1,)
        db.execute("PRAGMA user_version=2")
    with expected_error(ValueError, match="形式"):
        migration_lab.migrate(path, points.append, sql.append)
    assert tuple(points) == migration_lab.POINTS * 2
    assert sql[-1] == "ROLLBACK"
