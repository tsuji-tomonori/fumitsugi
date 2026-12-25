"""ページごとの実HTTP読取り量と計測条件を掲載する。"""

import json
import math

NODE = "tests/test_storage.py::test_catalog_pages"
KEY = "paging125"
KINDS = {"catalog": "rev", "notice": "rev", "roster": "profile"}
POS = ("legacy", "first", "middle", "last")
REMAINING_NODE = "tests/test_storage.py::test_paged_candidates_remaining"
REMAINING_KEY = "paging_remaining138"
WORKSPACE_NODE = "tests/test_storage.py::test_workspace_metrics_sql_boundaries"
WORKSPACE_KEY = "workspace_sql165"
RECEIPTS = {NODE: KEY, REMAINING_NODE: REMAINING_KEY, WORKSPACE_NODE: WORKSPACE_KEY}


def check_timing(row, count):
    raw = row.get("elapsed_ms")
    p95 = row.get("p95_ms")
    if (
        type(row.get("samples")) is not int
        or row["samples"] != count
        or not isinstance(raw, list)
        or len(raw) != count
        or any(type(n) not in (int, float) or not math.isfinite(n) or n <= 0 for n in raw)
        or type(p95) not in (int, float)
        or not math.isfinite(p95)
        or p95 <= 0
        or p95 != round(sorted(raw)[math.ceil(count * 0.95) - 1], 3)
    ):
        raise ValueError("ページ計測の原標本・p95が欠落または不一致です。")


def render(values, node):
    key = RECEIPTS.get(node)
    found = set(values) & set(RECEIPTS.values())
    if key is None:
        if found:
            raise ValueError("ページ計測の受入条件が不一致です。")
        return []
    if found != {key} or len(values[key]) != 1:
        raise ValueError("ページ計測結果が欠落または重複しています。")
    report = json.loads(values[key][0])
    if key == REMAINING_KEY:
        return remaining_report(report)
    if key == WORKSPACE_KEY:
        return workspace_report(report)
    return base_report(report)


def base_report(report):
    if not isinstance(report, dict) or set(report) != {
        "measurements",
        "plans",
        "candidate_plan",
        "version_plan",
        "equivalent",
        "dsql_sql_contract",
    }:
        raise ValueError("ページ計測の観測項目が欠落しています。")
    data, plans = report["measurements"], report["plans"]
    candidate_plan = report["candidate_plan"]
    version_plan = report["version_plan"]
    if report["equivalent"] != [36, 36] or report["dsql_sql_contract"] is not True:
        raise ValueError("旧読取経路との互換またはDSQL SQL契約の実測が不足しています。")
    if set(data) != {f"{kind}-{pos}" for kind in KINDS for pos in POS} or plans != [
        "SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id>?)",
        "SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id=?)",
    ]:
        raise ValueError("ページ計測・索引実行計画に不足があります。")
    if not any(
        "SEARCH entries USING INDEX" in line and "kind=? AND id>?" in line for line in candidate_plan
    ) or any("TEMP B-TREE FOR ORDER BY" in line for line in candidate_plan):
        raise ValueError("候補絞込みの索引実行計画が不正です。")
    if version_plan != ["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id=?)"]:
        raise ValueError("最新の物理世代を主キーで照合する実行計画が不正です。")
    result = [
        "#### 805文書・807名簿の実HTTPページ計測（PUB-052）",
        "SQLiteとFastAPIの合成データ。各操作20回。p95はローカル実測で、実DSQL・ネットワーク遅延、SLOの保証ではない。",
        "SQLはStoreのSELECT発行数、業務行数はDBから取得・復号した行数。版照合行数は本文なしのID・物理世代のみの実返却行数。論理bytesはIDと世代表示の合計で、物理走査数・RPU・DB転送量ではない。転送はHTTP応答本文（UTF-8）のバイト数。",
        "認可・版の変更を最新読取境界で確認する。通常の業務SELECT上限は維持し、版照合SELECTと本人状態の再確認の1SELECTを別計測する。",
        "カタログは現在の所属で文書viewerの候補をSQLで絞り、親組織・閲覧申請・停止・版の権限をPythonで再判定する。総件数等のため候補は全件評価する。DB内部の物理全走査がなくなった保証はない。",
        "旧SELECTとの実HTTP応答一致：旧writer相当の変更前36条件・変更後36条件（4主体×9照会）。同じ原本を参照し、掲載停止・所属/文書の変更・閲覧承認を再評価した。",
        "DSQLはSQL文字列とバインドの契約のみ実測。[公式対応データ型・JSON関数](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/working-with-postgresql-compatibility-supported-data-types.html)を根拠とし、実クラスタの実行計画・実測は未確認。",
        "| 操作 | SELECT数 | 文書行 | 版行 | 通知行 | 名簿行 | HTTP bytes | p95 ms | 版照合SELECT | 版照合返却行 | 論理bytes |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for kind, selected in KINDS.items():
        full = data[f"{kind}-legacy"]
        for pos in POS:
            row = data[f"{kind}-{pos}"]
            if not isinstance(row, dict) or set(row) != {
                "samples",
                "sql",
                "rows",
                "bytes",
                "p95_ms",
                "elapsed_ms",
                "version_sql",
                "version_keys",
                "identity_sql",
                "version_rows",
                "version_logical_bytes",
            }:
                raise ValueError("ページ計測の観測項目が欠落しています。")
            check_timing(row, 20)
            reads = row["rows"]
            keys, version_rows, version_bytes = (
                row["version_keys"],
                row["version_rows"],
                row["version_logical_bytes"],
            )
            if (
                type(row["version_sql"]) is not int
                or row["identity_sql"] != 2
                or type(row["identity_sql"]) is not int
                or set(keys) != set(version_rows)
                or set(keys) != set(version_bytes)
                or not keys
                or any(type(n) is not int or n < 1 for n in keys.values())
                or any(type(n) is not int or n < 0 or n > keys[k] for k, n in version_rows.items())
                or any(
                    type(n) is not int or n < version_rows[k] or (n == 0) != (version_rows[k] == 0)
                    for k, n in version_bytes.items()
                )
                or any(version_rows.get(k, 0) != n for k, n in reads.items())
                or row["version_sql"] != sum(math.ceil(n / 400) for n in keys.values())
                or type(row["sql"]) is not int
                or row["sql"] <= row["version_sql"] + 1
            ):
                raise ValueError("最新世代照合の実測が不足または不正です。")
            ordinary_sql = row["sql"] - row["version_sql"] - 1
            if (
                row["samples"] != 20
                or type(row["sql"]) is not int
                or row["sql"] < 1
                or type(row["bytes"]) is not int
                or row["bytes"] < 1
                or not math.isfinite(row["p95_ms"])
                or row["p95_ms"] <= 0
                or any(type(n) is not int or n < 1 for n in reads.values())
                or (pos != "legacy" and (not 1 <= reads[selected] <= 10 or row["bytes"] * 5 >= full["bytes"]))
                or (kind == "notice" and pos != "legacy" and (reads["doc"] > 100 or row["sql"] >= full["sql"]))
                or (kind == "catalog" and pos != "legacy" and (reads["doc"] != 407 or ordinary_sql > 11))
            ):
                raise ValueError("ページ計測値が不足、不正、または全件読取へ退行しています。")
            result.append(
                f"|{kind}-{pos}|{row['sql']}|{reads.get('doc', 0)}|{reads.get('rev', 0)}|{reads.get('notice', 0)}|{reads.get('profile', 0)}|{row['bytes']}|{row['p95_ms']}|{row['version_sql']}|{sum(version_rows.values())}|{sum(version_bytes.values())}|"
            )
    result.extend(
        [
            "実行計画（SQLite）:",
            *[f"- `{plan}`" for plan in plans],
            "候補絞込みの実行計画（SQLite）:",
            *[f"- `{plan}`" for plan in candidate_plan],
            "物理世代の主キー照合（SQLite）:",
            *[f"- `{plan}`" for plan in version_plan],
        ]
    )
    return result + sample_lines(sorted(data.items()))


def sample_lines(measured):
    return [
        "",
        "原標本（ms、実行順。p95はnearest-rankを小数3桁に丸める）:",
        *[f"- `{name}`: `{json.dumps(row['elapsed_ms'], separators=(',', ':'))}`" for name, row in measured],
    ]


def plan_lines(plan):
    if (
        not isinstance(plan, list)
        or not plan
        or any(
            not isinstance(row, list)
            or len(row) != 4
            or any(type(value) is not int for value in row[:3])
            or not isinstance(row[3], str)
            for row in plan
        )
    ):
        raise ValueError("ページ計測の実行計画が欠落または不正です。")
    lines = [row[3] for row in plan]
    if not any("SEARCH entries USING INDEX" in line and "kind=? AND id>?" in line for line in lines) or any(
        "TEMP B-TREE FOR ORDER BY" in line for line in lines
    ):
        raise ValueError("候補絞込みの索引実行計画が不正です。")
    return ["実行計画（SQLite）:", *[f"- `{line}`" for line in lines]]


def positive_counts(rows, bytes_read):
    if (
        not isinstance(rows, dict)
        or not rows
        or not isinstance(bytes_read, dict)
        or set(rows) != set(bytes_read)
        or any(type(n) is not int or n < 1 for n in rows.values())
        or any(type(n) is not int or n < 1 for n in bytes_read.values())
    ):
        raise ValueError("ページ計測の読取行・論理bytesが不正です。")


def measured_cost(row, *, workspace=False):
    fields = {"samples", "p95_ms", "elapsed_ms", "decoded_bytes"}
    if workspace:
        fields |= {
            "sql_count",
            "decoded_rows",
            "response_bytes",
            "doc_sql",
            "doc_version_sql",
            "version_rows",
            "version_logical_bytes",
        }
        sql, data, size, statements = "sql_count", "decoded_rows", "response_bytes", "doc_sql"
    else:
        fields |= {"sql", "rows", "bytes", "document_statements"}
        sql, data, size, statements = "sql", "rows", "bytes", "document_statements"
    if not isinstance(row, dict) or set(row) != fields:
        raise ValueError("ページ計測の観測項目が欠落しています。")
    check_timing(row, 11)
    positive_counts(row[data], row["decoded_bytes"])
    if (
        any(type(row[name]) is not int or row[name] < 1 for name in (sql, size))
        or not isinstance(row[statements], list)
        or any(not isinstance(item, str) or not item.startswith("SELECT ") for item in row[statements])
    ):
        raise ValueError("ページ計測のSQL発行数・応答量が不正です。")
    if workspace:
        rows, bytes_read = row["version_rows"], row["version_logical_bytes"]
        if (
            not isinstance(rows, dict)
            or not isinstance(bytes_read, dict)
            or set(rows) != set(bytes_read)
            or any(type(n) is not int or n < 0 for n in rows.values())
            or any(type(n) is not int or n < rows[key] for key, n in bytes_read.items())
            or not isinstance(row["doc_version_sql"], list)
            or any(
                not isinstance(item, str)
                or not item.startswith("SELECT id,version FROM entries WHERE kind=? AND id IN (")
                for item in row["doc_version_sql"]
            )
        ):
            raise ValueError("ページ計測の物理世代照合が不正です。")


def remaining_report(report):
    from packages.database.src.store import CATALOG_SQLITE

    labels = (
        {
            f"{actor}-{endpoint}-{pos}"
            for actor in ("reader", "outsider")
            for endpoint in ("documents", "notices")
            for pos in POS[1:]
        }
        | {"reader-search", "outsider-search", "owner-search-tail"}
        | {f"roster-{pos}" for pos in POS[1:]}
    )
    if (
        not isinstance(report, dict)
        or set(report)
        != {
            "dataset_documents",
            "dataset_roster",
            "plan",
            "measurements",
            "revocation_rechecked",
            "dsql_execution",
        }
        or type(report["dataset_documents"]) is not int
        or report["dataset_documents"] != 805
        or type(report["dataset_roster"]) is not int
        or report["dataset_roster"] != 807
        or report["revocation_rechecked"] is not True
        or report["dsql_execution"] is not False
        or not isinstance(report["measurements"], dict)
        or set(report["measurements"]) != labels
    ):
        raise ValueError("文書・通知・名簿の旧新比較計測が欠落しています。")
    lines = [
        "#### 文書・通知・名簿・検索の旧新SQL比較（QA-138）",
        "805文書・807名簿、実FastAPIと合成SQLiteの各11回。旧候補取得と同じ応答を照合し、失効も再確認。実DSQLは未実行。",
        "|操作|比較|SELECT数|文書行|版行|通知行|名簿行|文書論理bytes|HTTP bytes|p95 ms|",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    measured = []
    for label, pair in sorted(report["measurements"].items()):
        roster = label.startswith("roster-")
        old_key = "legacy_all" if roster else "before"
        if not isinstance(pair, dict) or set(pair) != {old_key, "after"}:
            raise ValueError("旧新のページ比較が欠落しています。")
        old, new = pair[old_key], pair["after"]
        for key, row in ((old_key, old), ("after", new)):
            measured_cost(row)
            measured.append((label + "/" + key, row))
            rows = row["rows"]
            lines.append(
                f"|{label}|{key}|{row['sql']}|{rows.get('doc', 0)}|{rows.get('rev', 0)}|"
                f"{rows.get('notice', 0)}|{rows.get('profile', 0)}|{row['decoded_bytes'].get('doc', 0)}|"
                f"{row['bytes']}|{row['p95_ms']}|"
            )
        if roster:
            expected = 7 if label.endswith("-last") else 10
            ok = (
                old["rows"].get("profile") == 807
                and new["rows"].get("profile") == expected
                and new["bytes"] * 5 < old["bytes"]
            )
        elif label == "owner-search-tail":
            ok = (
                old["rows"].get("doc", 0) == new["rows"].get("doc")
                and new["rows"].get("doc", 0) >= 805
                and new["document_statements"].count(CATALOG_SQLITE) == 3
                and old["bytes"] == new["bytes"]
            )
        else:
            ok = (
                0 < new["rows"].get("doc", 0) < old["rows"].get("doc", 0)
                and 0 < new["decoded_bytes"].get("doc", 0) < old["decoded_bytes"].get("doc", 0)
                and new["sql"] <= old["sql"]
                and new["bytes"] == old["bytes"]
                and CATALOG_SQLITE in new["document_statements"]
                and CATALOG_SQLITE not in old["document_statements"]
            )
        if not ok:
            raise ValueError("文書・通知・名簿の旧新比較が退行しています。")
    return lines + plan_lines(report["plan"]) + sample_lines(measured)


def workspace_report(report):
    from packages.database.src.store import CATALOG_SQLITE

    if (
        not isinstance(report, dict)
        or set(report)
        != {"dataset_documents", "permitted_candidates", "plan", "dsql_execution", "workspace", "metrics"}
        or type(report["dataset_documents"]) is not int
        or report["dataset_documents"] != 205
        or type(report["permitted_candidates"]) is not int
        or report["permitted_candidates"] != 43
        or report["dsql_execution"] is not False
    ):
        raise ValueError("執筆・審査と利用状況のページ計測が欠落しています。")
    lines = [
        "#### 執筆・審査と利用状況のページ計測（QA-165）",
        "205文書・許可候補43文書、各11回の合成SQLite実HTTP。執筆・審査は承認優先順と総件数のため許可候補すべての版を取得する。利用状況はページ分の版だけを取得する。実DSQLは未実行。",
        "|操作|ページ|SELECT数|文書行|版行|文書論理bytes|HTTP bytes|p95 ms|物理版照合文書行|",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    measured = []
    for view, expected in (("workspace", [1, 3, 5]), ("metrics", [1, 2, 3])):
        section = report[view]
        if (
            not isinstance(section, dict)
            or set(section) != {"legacy", "pages", "all_eligible_revision_reads"}
            or section["all_eligible_revision_reads"] is not (view == "workspace")
            or not isinstance(section["pages"], list)
            or any(not isinstance(page, dict) or type(page.get("page")) is not int for page in section["pages"])
            or [page["page"] for page in section["pages"]] != expected
        ):
            raise ValueError("執筆・審査と利用状況の先頭・中間・末尾の計測が欠落しています。")
        old = section["legacy"]
        measured_cost(old, workspace=True)
        if old["decoded_rows"].get("doc") != 205 or old["version_rows"].get("doc") != 205:
            raise ValueError("旧一覧の比較母集団が不正です。")
        for page, row in [
            ("旧", old),
            *[(p["page"], {k: v for k, v in p.items() if k != "page"}) for p in section["pages"]],
        ]:
            measured_cost(row, workspace=True)
            if page != "旧" and (
                row["decoded_rows"].get("doc") != 43
                or row["decoded_bytes"].get("doc", 0) >= old["decoded_bytes"].get("doc", 0)
                or row["response_bytes"] >= old["response_bytes"]
                or row["doc_sql"] != [CATALOG_SQLITE, CATALOG_SQLITE]
                or len(row["doc_version_sql"]) != 1
                or row["version_rows"].get("doc") != 43
                or row["decoded_rows"].get("rev") != (43 if view == "workspace" else 10)
            ):
                raise ValueError("執筆・審査と利用状況のページ取得が退行しています。")
            measured.append((f"{view}/{page}", row))
            lines.append(
                f"|{view}|{page}|{row['sql_count']}|{row['decoded_rows']['doc']}|"
                f"{row['decoded_rows'].get('rev', 0)}|{row['decoded_bytes']['doc']}|{row['response_bytes']}|"
                f"{row['p95_ms']}|{row['version_rows']['doc']}|"
            )
    return lines + plan_lines(report["plan"]) + sample_lines(measured)
