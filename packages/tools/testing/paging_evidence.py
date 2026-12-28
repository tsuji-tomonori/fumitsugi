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
        "summary_plan",
        "aggregate_plan",
        "key_plan",
        "reverse_key_plan",
        "original_candidate_bytes",
        "version_plan",
        "equivalent",
        "dsql_sql_contract",
        "metadata_pages",
    }:
        raise ValueError("ページ計測の観測項目が欠落しています。")
    data, plans = report["measurements"], report["plans"]
    candidate_plan = report["candidate_plan"]
    summary_plan = report["summary_plan"]
    aggregate_plan, key_plan = report["aggregate_plan"], report["key_plan"]
    reverse_key_plan = report["reverse_key_plan"]
    original_candidate_bytes = report["original_candidate_bytes"]
    version_plan = report["version_plan"]
    if report["equivalent"] != [36, 36] or report["dsql_sql_contract"] is not True:
        raise ValueError("旧読取経路との互換またはDSQL SQL契約の実測が不足しています。")
    if set(data) != (
        {f"{kind}-{pos}" for kind in KINDS for pos in POS} | {f"catalog-{pos}-before" for pos in POS[1:]}
    ) or plans != [
        "SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id>?)",
        "SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id=?)",
    ]:
        raise ValueError("ページ計測・索引実行計画に不足があります。")
    if (
        any(
            not any("SEARCH entries USING INDEX" in line and "kind=? AND id>?" in line for line in plan)
            or any("TEMP B-TREE FOR ORDER BY" in line for line in plan)
            for plan in (candidate_plan, summary_plan)
        )
        or type(original_candidate_bytes) is not int
        or original_candidate_bytes <= 0
    ):
        raise ValueError("候補絞込みの索引実行計画が不正です。")
    if not all(
        any("SEARCH entries USING INDEX" in line and "(kind=?)" in line for line in plan)
        for plan in (aggregate_plan, key_plan, reverse_key_plan)
    ) or any("TEMP B-TREE FOR ORDER BY" in line for plan in (key_plan, reverse_key_plan) for line in plan):
        raise ValueError("集約・ページ順序の索引計画が不足しています。")
    if version_plan != ["SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id=?)"]:
        raise ValueError("最新の物理世代を主キーで照合する実行計画が不正です。")
    result = [
        "#### 805文書・807名簿の実HTTPページ計測（PUB-052）",
        "SQLiteとFastAPIの合成データ。各操作20回。p95はローカル実測で、実DSQL・ネットワーク遅延、SLOの保証ではない。",
        "SQLはStoreのSELECT発行数。原本行・投影行とJSON論理bytesを別計測する。版照合行数は本文なしのID・物理世代のみの実返却行数、論理bytesはIDと世代表示の合計。物理走査数・RPU・DB転送量ではない。HTTP bytesは応答本文（UTF-8）のバイト数。",
        "認可・版の変更を最新読取境界で確認する。カタログの集約・頁キーの再照合を含む業務SELECT上限は11回、版照合SELECTと本人状態の再確認の1SELECTは別計測する。",
        "通常公開一覧と利用状況は所属候補をSQLで絞り、プロジェクト別件数と頁のID/物理世代だけを取得する。原本は選択ページと必要な直接参照だけ。更新後snapshotでは集約、頁キー、group集合と取得原本の物理世代を照合し、権限はPythonで再判定する。メタデータ・作業・外部審査の複雑条件は既存経路を維持する。末尾に近い頁は総件数から短い逆順OFFSETを選び返却順は昇順を維持する。DB内部のGROUP BY・OFFSETは走査を伴い、物理全走査排除とは異なる。",
        "旧SELECTとの実HTTP応答一致：旧writer相当の変更前36条件・変更後36条件（4主体×9照会）。同じ原本を参照し、掲載停止・所属/文書の変更・閲覧承認を再評価した。",
        "DSQLはSQL文字列とバインドの契約のみ実測。[公式対応データ型・JSON関数](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/working-with-postgresql-compatibility-supported-data-types.html)を根拠とし、実クラスタの実行計画・実測は未確認。",
        f"旧候補原本407件の論理bytes: {original_candidate_bytes}。新経路は集約結果・頁キー・原本を別計測。旧新交互20組（組ごとに実行順を反転）でp95も比較する。",
        "| 操作 | SELECT数 | 文書原本行 | 集約行 | 頁キー行 | 所属キー行 | 文書原本+集約/キー bytes | 版行 | 通知行 | 名簿行 | HTTP bytes | p95 ms | 版照合SELECT | 版照合返却行 | 論理bytes |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for kind, selected in KINDS.items():
        full = data[f"{kind}-legacy"]
        positions = (*POS, *(f"{pos}-before" for pos in POS[1:])) if kind == "catalog" else POS
        for pos in positions:
            row = data[f"{kind}-{pos}"]
            before = pos.endswith("-before")
            page = pos.removesuffix("-before")
            aggregate = kind == "catalog" and pos != "legacy" and not before
            if not isinstance(row, dict) or set(row) != {
                "samples",
                "sql",
                "rows",
                "decoded_bytes",
                "bytes",
                "p95_ms",
                "elapsed_ms",
                "version_sql",
                "version_keys",
                "identity_sql",
                "version_rows",
                "version_logical_bytes",
                "query_rows",
                "query_bytes",
            }:
                raise ValueError("ページ計測の観測項目が欠落しています。")
            check_timing(row, 20)
            reads = row["rows"]
            decoded_bytes = row["decoded_bytes"]
            positive_counts(reads, decoded_bytes)
            query_rows, query_bytes = row["query_rows"], row["query_bytes"]
            if query_rows or query_bytes:
                positive_counts(query_rows, query_bytes)
            elif query_rows != {} or query_bytes != {}:
                raise ValueError("集約計測の行とbytesが不正です。")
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
                or (
                    aggregate
                    and (
                        reads.get("doc") != (5 if page == "last" else 10)
                        or query_rows != {"aggregate": 2, "page-key": 2 * reads["doc"], "group-key": 4}
                        or decoded_bytes.get("doc", 0) + sum(query_bytes.values()) >= original_candidate_bytes
                        or ordinary_sql > 11
                        or row["bytes"] != data[f"catalog-{page}-before"]["bytes"]
                        or row["sql"] > data[f"catalog-{page}-before"]["sql"]
                    )
                )
                or (
                    before
                    and (
                        reads.get("doc") != 407
                        or reads.get("rev") != (5 if page == "last" else 10)
                        or decoded_bytes.get("doc") != original_candidate_bytes
                    )
                )
                or (not aggregate and (query_rows or query_bytes))
                or "doc-summary" in reads
            ):
                raise ValueError("ページ計測値が不足、不正、または全件読取へ退行しています。")
            result.append(
                f"|{kind}-{pos}|{row['sql']}|{reads.get('doc', 0)}|{query_rows.get('aggregate', 0)}|{query_rows.get('page-key', 0)}|{query_rows.get('group-key', 0)}|{decoded_bytes.get('doc', 0) + sum(query_bytes.values())}|{reads.get('rev', 0)}|{reads.get('notice', 0)}|{reads.get('profile', 0)}|{row['bytes']}|{row['p95_ms']}|{row['version_sql']}|{sum(version_rows.values())}|{sum(version_bytes.values())}|"
            )
    result.extend(
        [
            "実行計画（SQLite）:",
            *[f"- `{plan}`" for plan in plans],
            "候補絞込みの実行計画（SQLite）:",
            *[f"- `{plan}`" for plan in candidate_plan],
            "必要項目だけの投影計画（SQLite）:",
            *[f"- `{plan}`" for plan in summary_plan],
            "件数集約計画（SQLite）:",
            *[f"- `{plan}`" for plan in aggregate_plan],
            "頁キー順序計画（SQLite）:",
            *[f"- `{plan}`" for plan in key_plan],
            "逆順頁キー計画（SQLite）:",
            *[f"- `{plan}`" for plan in reverse_key_plan],
            "物理世代の主キー照合（SQLite）:",
            *[f"- `{plan}`" for plan in version_plan],
        ]
    )
    return result + sample_lines(sorted(data.items())) + metadata_report(report["metadata_pages"])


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
            "query_rows",
            "query_bytes",
            "aggregation_sql",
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
        query_rows, query_bytes = row["query_rows"], row["query_bytes"]
        if query_rows or query_bytes:
            positive_counts(query_rows, query_bytes)
        elif query_rows != {} or query_bytes != {}:
            raise ValueError("集約計測の行とbytesが不正です。")
        if (
            not isinstance(rows, dict)
            or not isinstance(bytes_read, dict)
            or set(rows) != set(bytes_read)
            or any(type(n) is not int or n < 0 for n in rows.values())
            or any(type(n) is not int or n < rows[key] for key, n in bytes_read.items())
            or not isinstance(row["aggregation_sql"], list)
            or any(not isinstance(item, str) or not item.startswith("SELECT ") for item in row["aggregation_sql"])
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
    from packages.database.src.store import (
        CATALOG_COUNTS_SQLITE,
        CATALOG_KEYS_SQLITE,
        CATALOG_REVERSE_KEYS_SQLITE,
        CATALOG_SQLITE,
    )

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
        "205文書・許可候補43文書、各11回の合成SQLite実HTTP。執筆・審査は承認優先順と総件数のため許可候補すべての版を取得する。利用状況はプロジェクト別集約と頁キーを照合し、ページ分の原本と版だけを取得する。実DSQLは未実行。",
        "|操作|ページ|SELECT数|文書原本行|集約/頁/所属キー行|版行|文書原本+集約/キー論理bytes|HTTP bytes|p95 ms|物理版照合文書行|",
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
                row["decoded_rows"].get("doc") != (43 if view == "workspace" else 10)
                or "doc-summary" in row["decoded_rows"]
                or row["query_rows"]
                != ({} if view == "workspace" else {"aggregate": 2, "page-key": 20, "group-key": 3})
                or row["aggregation_sql"]
                != (
                    []
                    if view == "workspace"
                    else [CATALOG_COUNTS_SQLITE, CATALOG_REVERSE_KEYS_SQLITE if page == 3 else CATALOG_KEYS_SQLITE]
                    * 2
                )
                or row["decoded_bytes"].get("doc", 0) + sum(row["query_bytes"].values())
                >= old["decoded_bytes"].get("doc", 0)
                or row["response_bytes"] >= old["response_bytes"]
                or (
                    row["doc_sql"] != [CATALOG_SQLITE] * 2
                    if view == "workspace"
                    else len(row["doc_sql"]) != 1
                    or not row["doc_sql"][-1].startswith(
                        "SELECT id,version,payload FROM entries WHERE kind=? AND id IN ("
                    )
                )
                or len(row["doc_version_sql"]) != 1
                or row["version_rows"].get("doc") != (43 if view == "workspace" else 10)
                or row["decoded_rows"].get("rev") != (43 if view == "workspace" else 10)
            ):
                raise ValueError("執筆・審査と利用状況のページ取得が退行しています。")
            measured.append((f"{view}/{page}", row))
            lines.append(
                f"|{view}|{page}|{row['sql_count']}|{row['decoded_rows']['doc']}|{sum(row['query_rows'].values())}|"
                f"{row['decoded_rows'].get('rev', 0)}|{row['decoded_bytes']['doc'] + sum(row['query_bytes'].values())}|{row['response_bytes']}|"
                f"{row['p95_ms']}|{row['version_rows']['doc']}|"
            )
    return lines + plan_lines(report["plan"]) + sample_lines(measured)


def metadata_report(report):
    """分類付き公開一覧の旧新HTTP同値と、原本・投影・再照合を分けた実測。"""
    import re

    expected = [
        [f"{i + 1:032x}", f"{i + 1000:032x}"]
        for i in range(805)
        if (i % 2 == 0 or i < 9) and i not in (10, 12) and i % 3 == 0
    ]
    positions = {"first": 1, "middle": len(expected) // 20 + 1, "last": math.ceil(len(expected) / 10)}
    if (
        not isinstance(report, dict)
        or set(report) != {"dataset_documents", "object_reads", "dsql_execution", "pages"}
        or type(report["dataset_documents"]) is not int
        or report["dataset_documents"] != 805
        or type(report["object_reads"]) is not int
        or report["object_reads"] != 0
        or report["dsql_execution"] is not False
        or not isinstance(report["pages"], dict)
        or set(report["pages"]) != positions.keys()
    ):
        raise ValueError("分類付きページ計測の欠落または母集団が不正です。")
    lines = [
        "#### 分類付き公開一覧の旧新実HTTP計測（PUB-052）",
        "同一805文書の分類一致を先頭・中間・末尾で旧新交互11回。全HTTP bytes同値、本文読取0。"
        "SQLiteのSQL返却・復号論理bytesを観測し、実DSQL・物理走査・RPU・実ネットワーク転送量は未測定。",
        "投影では版原本の取得量を減らすが、候補キーの投影と全候補の物理世代照合は必要。"
        "総論理bytesやp95、SQL発行数が常に減るとは限らない。",
        "|頁/比較|SQL|文書原本行|版原本行|版原本bytes|投影行|投影bytes|版再照合行|版再照合bytes|"
        "版原本+投影bytes|HTTP bytes|p95 ms|",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    samples = []
    plan_lines_ = []
    comparisons = []
    for label, page in positions.items():
        item = report["pages"][label]
        if (
            not isinstance(item, dict)
            or set(item) != {"page", "total", "rows", "costs"}
            or type(item["page"]) is not int
            or item["page"] != page
            or type(item["total"]) is not int
            or item["total"] != len(expected)
            or item["rows"] != expected[(page - 1) * 10 : page * 10]
            or not isinstance(item["costs"], dict)
            or set(item["costs"]) != {"before", "after"}
        ):
            raise ValueError("分類付きページの件数・順序・旧新応答が不正です。")
        for mode in ("before", "after"):
            row = item["costs"][mode]
            if (
                not isinstance(row, dict)
                or set(row)
                != {
                    "samples",
                    "elapsed_ms",
                    "p95_ms",
                    "sql",
                    "window_sql",
                    "projection_sql",
                    "rows",
                    "decoded_bytes",
                    "version_rows",
                    "version_logical_bytes",
                    "query_rows",
                    "query_bytes",
                    "http_bytes",
                    "http_sha256",
                    "plans",
                }
                or any(type(row[k]) is not int or row[k] < 1 for k in ("sql", "window_sql", "http_bytes"))
                or type(row["projection_sql"]) is not int
                or not 0 <= row["projection_sql"] <= row["window_sql"]
                or row["sql"] < row["window_sql"] + row["projection_sql"]
                or not isinstance(row["http_sha256"], str)
                or not re.fullmatch("[a-f0-9]{64}", row["http_sha256"])
            ):
                raise ValueError("分類付きページの観測項目が欠落または不正です。")
            check_timing(row, 11)
            positive_counts(row["rows"], row["decoded_bytes"])
            if any(row["decoded_bytes"][k] < count for k, count in row["rows"].items()):
                raise ValueError("分類付きページの原本論理bytesが不正です。")
            if (
                "doc-summary" in row["rows"]
                or row["rows"].get("doc") != 407
                or row["rows"].get("rev") != (405 if mode == "before" else len(expected))
            ):
                raise ValueError("分類付きページの候補原本読取りが退行しています。")
            versions, bytes_ = row["version_rows"], row["version_logical_bytes"]
            if (
                not isinstance(versions, dict)
                or not isinstance(bytes_, dict)
                or set(versions) != set(bytes_)
                or any(type(v) is not int or v < 0 for v in versions.values())
                or any(
                    type(v) is not int or v < versions[k] or (v == 0) != (versions[k] == 0)
                    for k, v in bytes_.items()
                )
                or versions.get("rev") != 405
                or any(versions.get(k, 0) != v for k, v in row["rows"].items() if k != "rev")
            ):
                raise ValueError("分類付きページの全候補物理世代照合が不足しています。")
            queries, query_bytes = row["query_rows"], row["query_bytes"]
            if mode == "after":
                positive_counts(queries, query_bytes)
                if (
                    queries != {"metadata-key": 405}
                    or query_bytes["metadata-key"] < queries["metadata-key"]
                    or row["projection_sql"] < 1
                ):
                    raise ValueError("分類付きページの投影行・SQLが不足しています。")
            elif queries != {} or query_bytes != {} or row["projection_sql"] != 0:
                raise ValueError("分類付きページの旧読取り経路が不正です。")
            plans = row["plans"]
            roles = {"window", "revision", "revision-version"} | ({"projection"} if mode == "after" else set())
            if not isinstance(plans, dict) or set(plans) != roles:
                raise ValueError("分類付きページの実SQL計画が欠落しています。")
            for role, alternatives in sorted(plans.items()):
                if (
                    not isinstance(alternatives, list)
                    or not alternatives
                    or any(
                        not isinstance(plan, list) or not plan or any(not isinstance(v, str) for v in plan)
                        for plan in alternatives
                    )
                    or len({tuple(plan) for plan in alternatives}) != len(alternatives)
                ):
                    raise ValueError("分類付きページの実SQL計画が不正です。")
                for plan in alternatives:
                    needle = "kind=? AND id>?" if role == "window" else "kind=? AND id=?"
                    if not any(
                        "SEARCH entries USING INDEX" in detail and needle in detail for detail in plan
                    ) or any("SCAN entries" in detail or "TEMP B-TREE FOR ORDER BY" in detail for detail in plan):
                        raise ValueError("分類付きページの実SQLで主キー索引が利用されていません。")
                    plan_lines_.append(f"- {label}/{mode}/{role}: " + " / ".join(f"`{detail}`" for detail in plan))
            projected = query_bytes.get("metadata-key", 0)
            rev_bytes = row["decoded_bytes"]["rev"]
            lines.append(
                f"|{label}/{mode}|{row['sql']}|{row['rows']['doc']}|{row['rows']['rev']}|{rev_bytes}|"
                f"{queries.get('metadata-key', 0)}|{projected}|{versions['rev']}|{bytes_['rev']}|"
                f"{rev_bytes + projected}|{row['http_bytes']}|{row['p95_ms']}|"
            )
            samples.append((f"metadata-{label}/{mode}", row))
        before, after = item["costs"]["before"], item["costs"]["after"]
        if (
            before["http_bytes"] != after["http_bytes"]
            or before["http_sha256"] != after["http_sha256"]
            or before["window_sql"] != after["window_sql"]
            or before["version_rows"] != after["version_rows"]
            or before["version_logical_bytes"] != after["version_logical_bytes"]
            or after["decoded_bytes"]["rev"] >= before["decoded_bytes"]["rev"]
            or after["sql"] > before["sql"] + after["projection_sql"]
        ):
            raise ValueError("分類付きページの旧新HTTP応答・原本削減・SQL上限が不一致です。")
        old_bytes = before["decoded_bytes"]["rev"]
        new_bytes = after["decoded_bytes"]["rev"] + after["query_bytes"]["metadata-key"]
        comparisons.append(
            f"- {label}: 版原本+投影 {old_bytes}→{new_bytes} bytes ({(new_bytes - old_bytes) / old_bytes:+.1%})、"
            f"SQL {before['sql']}→{after['sql']}、p95 {before['p95_ms']}→{after['p95_ms']} ms。"
            "原本行削減とは別の計測結果。"
        )
    return (
        lines
        + ["旧新の総量比較:", *comparisons, "実際に発行されたSQLの実行計画（SQLite）:", *plan_lines_]
        + sample_lines(samples)
    )
