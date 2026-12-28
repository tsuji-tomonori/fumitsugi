"""移行検証の分母と途中結果の差替えを検査する。"""

import json
from copy import deepcopy

from packages.tools.ci import migration_report as report


def test_migration_report(tmp_path, monkeypatch, expected_error):
    """運用担当者は停止・補填・再適用・旧画面再送・権限・共同床の欠落や差替えを検出し、実環境の未測定を区別できる。"""
    floor = {"source_sha": "a" * 40, "version": 2, "production_run": 15, "reader_contract": "c" * 64}
    source = {"sha": "b" * 40, "run": "25"}
    baseline = report.expected(source["sha"], floor, "d" * 64)
    assert len(baseline["ddl_stops"]) == 12 and len(baseline["format_stops"]) == 8
    assert set(baseline["migration_matrix"]["cases"]) == {"new-0", "old-0", "new-1", "old-1"}
    assert baseline["format_stops"]["before-floor"]["interrupted"] == 0
    assert baseline["double_migration"]["versions"] == [5, 8, 9]
    monkeypatch.setattr(report, "deployment_configuration", lambda *_: {"approval_graph": {"floor": floor}})
    monkeypatch.setattr(report, "reader_contract", lambda *_: "d" * 64)

    def observed(values):
        return {
            node: {
                label: [json.dumps(values[label])] if owner == node else []
                for label, owner in report.ORIGINS.items()
            }
            for node in report.ORIGINS.values()
        }

    graph = dict(source=source, attempt=3, observations=observed(baseline))
    report.write(tmp_path, graph)
    result = json.loads((tmp_path / "migration-resumption.json").read_text())
    assert result["measurements"] == baseline and result["source"] == source and result["attempt"] == 3
    assert result["environment"] == {
        "physical": "SQLite",
        "permissions": "合成権限",
        "dsql": None,
        "cost": None,
        "rto": None,
    }
    assert "未計測" in (tmp_path / "migration-resumption.md").read_text()
    with expected_error(ValueError, match="原本"):
        report.validate({}, baseline)
    for keys, value in (
        (("ddl_stops", 2, "rights"), 3),
        (("ddl_stops", 1, "starts"), []),
        (("double_migration", "versions"), [5, 8, 10]),
        (("format_stops", "after-backfill", "interrupted"), 1),
        (("format_stops", "before-backfill", "sql"), ["BEGIN", "PRAGMA", "COMMIT"]),
        (("format_stops", "after-commit", "restored"), 1),
        (("migration_matrix", "floor", "source_sha"), source["sha"]),
        (("migration_matrix", "cases", "old-1", "app"), source["sha"]),
        (("migration_matrix", "cases", "new-1", "revisions"), 1),
        (("migration_matrix", "cases", "old-1", "reply", "denied"), 200),
        (("migration_matrix", "cases", "new-0", "reply", "replay"), 200),
        (("migration_matrix", "cases", "old-0", "reply", "native"), 1),
        (("migration_matrix", "cases", "old-1", "audits"), []),
        (("migration_matrix", "cases"), {}),
    ):
        edited = deepcopy(baseline)
        at = edited
        for key in keys[:-1]:
            at = at[key]
        at[keys[-1]] = value
        with expected_error(ValueError, match="再適用"):
            report.validate(observed(edited), baseline)
