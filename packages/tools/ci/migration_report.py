"""停止・再開、再適用と共同読取床での実行を同一の検証版に結ぶ。"""

import json
from pathlib import Path

from packages.infra.approval_graph_floor import deployment_configuration, reader_contract
from packages.tools.ci.obligation_scope import digest, unique
from packages.tools.design_docs import save

SUITE = "tests/test_migration_resumption.py::"
ORIGINS = {
    "ddl_stops": SUITE + "test_ddl_resumption",
    "double_migration": SUITE + "test_double_migration",
    "format_stops": SUITE + "test_format_resumption",
    "migration_matrix": SUITE + "test_app_format_matrix",
}
SQL = ["BEGIN", "PRAGMA", "CREATE", "UPDATE", "PRAGMA", "COMMIT"]
POINTS = {
    "before-schema": 2,
    "after-schema": 3,
    "before-backfill": 3,
    "after-backfill": 4,
    "before-floor": 4,
    "after-floor": 5,
    "before-commit": 5,
    "after-commit": 6,
}


def expected(sha, floor, reader):
    fresh = [0, 1, 2, 3, 4, 5]
    known = [0, 1, 3, 4, 5]
    ddl = []
    for index in range(6):
        for side in ("before", "after"):
            completed = index + int(side == "after")
            ddl.append(
                dict(
                    point=[side, index],
                    completed=completed,
                    starts=[fresh if completed < 3 else known, known],
                    rights=4,
                )
            )
    logical = {}
    for index, (point, steps) in enumerate(POINTS.items()):
        done = point == "after-commit"
        logical[point] = dict(
            stages=list(POINTS)[: index + 1],
            interrupted=int(done),
            sql=SQL[:steps] + ([] if done else ["ROLLBACK"]),
            resumed=[SQL, SQL],
            restored=0,
        )
    cases = {}
    for name, version, contract in (("old", floor["source_sha"], floor["reader_contract"]), ("new", sha, reader)):
        for number in (0, 1):
            cases[f"{name}-{number}"] = dict(
                app=version,
                format=number,
                revisions=number + 1,
                audits=["添付取得", "閲覧"],
                reply={
                    "replay": 409,
                    "denied": 404,
                    "attachment": 404,
                    "graph": 1,
                    "native": 2,
                    "contract": contract,
                },
            )
    return {
        "ddl_stops": ddl,
        "double_migration": {"statements": [0, 1, *fresh, *known], "floor": 1, "versions": [5, 8, 9]},
        "format_stops": logical,
        "migration_matrix": {"floor": floor, "cases": cases},
    }


def validate(observations, baseline):
    values = {}
    for label, node in ORIGINS.items():
        if [key for key, row in observations.items() if row[label]] != [node]:
            raise ValueError(f"移行の試験原本が一致しません。{label}")
        [raw] = observations[node][label]
        values[label] = json.loads(raw, object_pairs_hook=unique)
        if digest(values[label]) != digest(baseline[label]):
            raise ValueError(f"移行の停止位置、確定順、再適用または互換性床に差があります。{label}")
    return values


def write(out, graph):
    settings = deployment_configuration(
        Path("deploy/approval-graph.json"), Path("deploy/native-spreadsheet.json"), {}
    )
    floor = settings["approval_graph"]["floor"]
    source = graph["source"]
    baseline = expected(source["sha"], floor, reader_contract(Path.cwd()))
    data = validate(graph["observations"], baseline)
    result = dict(
        source=source,
        attempt=graph["attempt"],
        measurements=data,
        origins=ORIGINS,
        environment={"physical": "SQLite", "permissions": "合成権限", "dsql": None, "cost": None, "rto": None},
    )
    (out / "migration-resumption.json").write_text(json.dumps(result, ensure_ascii=False, sort_keys=True) + "\n")
    lines = [
        "# 移行停止と旧新形式の相互運用",
        "",
        f"対象版 `{source['sha']}`　実行 {source['run']}　試行 {graph['attempt']}",
        "",
        f"共同読取床の配備元 `{floor['source_sha']}`　配備実行 {floor['production_run']}　関数版 {floor['version']}。",
        "",
        "現行の entries 作成・ロール確認・作成・二つの割当と表権限の前後12点を再適用した。物理表はSQLite、権限は合成台帳。自動確定した割当は取り消さず先へ進む。二重起動のロール作成競合は失敗として検出し、改めて実行する。",
        "閲覧世代の補填は将来形式の隔離実験。8点で停止し、確定前の可逆な取消と確定後の別バックアップからの復元を照合した。実DSQLでの復元、費用、時間はいずれも未計測。",
        "",
        "|アプリと形式|本文と添付の版数|権限外|旧承認の再送|",
        "|---|---:|---:|---:|",
    ]
    for key, case in data["migration_matrix"]["cases"].items():
        lines.append(f"|{key}|{case['revisions']}|{case['reply']['denied']}|{case['reply']['replay']}|")
    lines.extend(["", "[全停止位置・配備元・監査の実測](migration-resumption.json)"])
    save(out / "migration-resumption.md", lines)
