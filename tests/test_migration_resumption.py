"""現在のDDLと将来の形式を区別した停止、再開、互換性の確認。"""

import json
import sqlite3
import subprocess
from contextlib import closing
from pathlib import Path

from packages.backend.src import worker
from packages.infra.approval_graph_floor import deployment_configuration
from packages.tools.testing import migration_lab as lab
from packages.tools.testing.native_spreadsheet_compatibility import archive_checkout
from tests import migration_apps419 as apps
from tests import migration_stops419 as experiment


def test_ddl_resumption(tmp_path, monkeypatch, request, expected_error):
    """管理担当者は現行のDDLと権限文の前後で停止しても別接続で再開し、元の全行と権限を保持できる。"""
    proofs = []
    grants = sorted([experiment.ROLE, *experiment.BINDINGS, experiment.TABLE])
    for index in range(len(experiment.STATEMENTS)):
        for side in ("before", "after"):
            path = tmp_path / f"{index}-{side}.sqlite"
            role = experiment.setup_role(path, monkeypatch)
            before = experiment.snapshot(path)

            def stop(point):
                if point == (side, index):
                    raise experiment.Stop

            role.execute_at = stop
            with expected_error(experiment.Stop):
                worker.migrate({}, None)
            completed = index + int(side == "after")
            assert role.calls == list(range(completed))
            assert role.rights == sorted(experiment.STATEMENTS[2:completed])
            assert experiment.snapshot(path) == before
            role.execute_at = lambda point: None
            starts = []
            for _ in range(2):
                offset = len(role.calls)
                found = experiment.ROLE in role.rights
                assert worker.migrate({}, None) == {"migrated": True}
                sequence = role.calls[offset:]
                assert sequence == ([0, 1, 3, 4, 5] if found else [0, 1, 2, 3, 4, 5])
                assert role.rights == grants and experiment.snapshot(path) == before
                starts.append(sequence)
            proofs.append(dict(point=[side, index], completed=completed, starts=starts, rights=len(role.rights)))
    assert len(proofs) == 12
    request.node.user_properties.append(("ddl_stops", json.dumps(proofs)))


def test_double_migration(tmp_path, monkeypatch, request, expected_error):
    """二重起動で先発と後発が利用ロール未作成を観測しても、重複を失敗として再実行し、補填も一度に保つ。"""
    path = tmp_path / "two.sqlite"
    role = experiment.setup_role(path, monkeypatch)
    before = experiment.snapshot(path)
    inner = []

    def race(point):
        if point == ("before", 2):
            role.execute_at = lambda point: None
            inner.append(worker.migrate({}, None))

    role.execute_at = race
    with expected_error(sqlite3.IntegrityError):
        worker.migrate({}, None)
    assert inner == [{"migrated": True}]
    assert worker.migrate({}, None) == {"migrated": True}
    assert role.calls == [0, 1, 0, 1, 2, 3, 4, 5, 0, 1, 3, 4, 5]
    assert experiment.snapshot(path) == before
    assert role.rights == sorted([experiment.ROLE, *experiment.BINDINGS, experiment.TABLE])
    logical = tmp_path / "logical.sqlite"
    experiment.prepare(logical)
    floor, rows, schema = experiment.logical_race(logical)
    assert floor == 1 and schema == before[2]
    assert rows == [experiment.BASE[0], ("doc", "a", 8, '{"id":"a","access_epoch":0}'), experiment.BASE[2]]
    request.node.user_properties.append(
        ("double_migration", json.dumps(dict(statements=role.calls, floor=floor, versions=[r[2] for r in rows])))
    )


def test_format_resumption(tmp_path, request, expected_error):
    """移行担当者は未補填だけを更新し、全停止位置で補填と版が同時に確定するか旧形式に戻ることを確認できる。"""
    proofs = {}
    for point in lab.POINTS:
        path = tmp_path / f"{point}.sqlite"
        experiment.prepare(path)
        before = experiment.snapshot(path)
        sql = []
        backup = path.with_suffix(".backup")
        with closing(sqlite3.connect(path)) as live, closing(sqlite3.connect(backup)) as copy:
            live.backup(copy)
        seen = []

        def stop(current):
            seen.append(current)
            if current == point:
                raise experiment.Stop

        with expected_error(experiment.Stop):
            lab.migrate(path, stop, sql.append)
        interrupted = experiment.snapshot(path)
        complete = (
            1,
            [experiment.BASE[0], ("doc", "a", 8, '{"id":"a","access_epoch":0}'), experiment.BASE[2]],
            before[2],
        )
        assert interrupted == (complete if point == "after-commit" else before)
        assert seen == list(lab.POINTS[: lab.POINTS.index(point) + 1])
        assert sql[-1] == ("COMMIT" if point == "after-commit" else "ROLLBACK")
        attempts = []
        for _ in range(2):
            retry = []
            lab.migrate(path, lambda step: None, retry.append)
            assert experiment.snapshot(path) == complete
            assert retry[2].strip().startswith("CREATE TABLE IF NOT EXISTS entries")
            assert retry[3].startswith("UPDATE entries SET version=version+1")
            assert retry[4:] == ["PRAGMA user_version=1", "COMMIT"]
            attempts.append([q.split()[0] for q in retry])
        restored = path.with_suffix(".restored")
        with closing(sqlite3.connect(backup)) as copy, closing(sqlite3.connect(restored)) as target:
            copy.backup(target)
        initial = experiment.snapshot(restored)
        assert initial == before and experiment.snapshot(path) == complete
        proofs[point] = dict(
            restored=initial[0],
            stages=seen,
            interrupted=interrupted[0],
            sql=[q.split()[0] for q in sql],
            resumed=attempts,
        )
    assert len(proofs) == 8
    request.node.user_properties.append(("format_stops", json.dumps(proofs)))


def test_app_format_matrix(tmp_path, request):
    """利用者は共同読取床と現行版で移行前後の本文と添付を読み、旧画面の再送、権限外の読取を拒否される。"""
    floor = deployment_configuration(
        Path("deploy/approval-graph.json"), Path("deploy/native-spreadsheet.json"), {}
    )["approval_graph"]["floor"]
    source = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    versions = {"old": floor["source_sha"], "new": source}
    assert versions["old"] != versions["new"]
    for name, sha in versions.items():
        location = tmp_path / name
        location.mkdir()
        archive_checkout(Path.cwd(), sha, location)
    folder = tmp_path / "database"
    folder.mkdir()
    apps.execute(tmp_path / "new", folder, "new")
    path = folder / "db.sqlite"
    experiment.document_legacy(path)
    proofs = {}
    for number in (0, 1):
        if number:
            lab.migrate(path, lambda step: None)
            apps.execute(tmp_path / "new", folder, "append")
        for name in ("old", "new"):
            before = experiment.stable_state(folder)
            reply = apps.execute(tmp_path / name, folder, "read")
            after = experiment.stable_state(folder)
            assert before[0] == after[0] == number
            assert before[1] == after[1] and before[4] == after[4]
            assert before[2].items() <= after[2].items() and before[3].items() <= after[3].items()
            observed = sorted(row[1]["kind"] for key, row in after[2].items() if key not in before[2])
            assert observed == ["添付取得", "閲覧"]
            assert len(after[3]) - len(before[3]) == 2
            assert reply["replay"] == 409 and reply["denied"] == reply["attachment"] == 404
            assert reply["native"] >= 2 and reply["graph"] >= 1
            if name == "old":
                assert reply["contract"] == floor["reader_contract"]
            [doc] = [row for (kind, _), (_, row) in after[1].items() if kind == "doc"]
            assert doc.get("access_epoch") == (0 if number else None)
            assert doc["viewers"] == [doc["project"]]
            revisions = [key for (kind, key) in after[1] if kind == "rev"]
            assert len(revisions) == len(after[4]) == number + 1
            proofs[f"{name}-{number}"] = dict(
                app=versions[name], format=number, revisions=len(revisions), audits=observed, reply=reply
            )
    assert len(proofs) == 4
    request.node.user_properties.append(("migration_matrix", json.dumps(dict(floor=floor, cases=proofs))))
