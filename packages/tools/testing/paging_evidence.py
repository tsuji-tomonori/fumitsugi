"""ページごとの実HTTP読取り量と計測条件を掲載する。"""

import json
import math

NODE = "tests/test_storage.py::test_catalog_pages"
KEY = "paging125"
KINDS = {"catalog": "rev", "notice": "rev", "roster": "profile"}
POS = ("legacy", "first", "middle", "last")


def render(values, node):
    if node != NODE:
        if KEY in values:
            raise ValueError("ページ計測の受入条件が不一致です。")
        return []
    if len(values.get(KEY, [])) != 1:
        raise ValueError("ページ計測結果が欠落または重複しています。")
    report = json.loads(values[KEY][0])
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
                "version_sql",
                "version_keys",
                "identity_sql",
                "version_rows",
                "version_logical_bytes",
            }:
                raise ValueError("ページ計測の観測項目が欠落しています。")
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
    return result
