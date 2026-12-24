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
    data, plans = report["measurements"], report["plans"]
    candidate_plan = report["candidate_plan"]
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
    result = [
        "#### 805文書・807名簿の実HTTPページ計測（PUB-052）",
        "SQLiteとFastAPIの合成データ。各操作20回。p95はローカル実測で、実DSQL・ネットワーク遅延、SLOの保証ではない。",
        "SQLはStoreのSELECT発行数、行数はDBから取得・復号した行数。物理走査数やRPUではない。転送はHTTP応答本文（UTF-8）のバイト数。",
        "カタログは現在の所属で文書viewerの候補をSQLで絞り、親組織・閲覧申請・停止・版の権限をPythonで再判定する。総件数等のため候補は全件評価する。DB内部の物理全走査がなくなった保証はない。",
        "旧SELECTとの実HTTP応答一致：旧writer相当の変更前36条件・変更後36条件（4主体×9照会）。同じ原本を参照し、掲載停止・所属/文書の変更・閲覧承認を再評価した。",
        "DSQLはSQL文字列とバインドの契約のみ実測。[公式対応データ型・JSON関数](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/working-with-postgresql-compatibility-supported-data-types.html)を根拠とし、実クラスタの実行計画・実測は未確認。",
        "| 操作 | SELECT数 | 文書行 | 版行 | 通知行 | 名簿行 | HTTP bytes | p95 ms |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for kind, selected in KINDS.items():
        full = data[f"{kind}-legacy"]
        for pos in POS:
            row = data[f"{kind}-{pos}"]
            reads = row["rows"]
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
                or (kind == "catalog" and pos != "legacy" and (reads["doc"] != 407 or row["sql"] > 11))
            ):
                raise ValueError("ページ計測値が不足、不正、または全件読取へ退行しています。")
            result.append(
                f"|{kind}-{pos}|{row['sql']}|{reads.get('doc', 0)}|{reads.get('rev', 0)}|{reads.get('notice', 0)}|{reads.get('profile', 0)}|{row['bytes']}|{row['p95_ms']}|"
            )
    result.extend(
        [
            "実行計画（SQLite）:",
            *[f"- `{plan}`" for plan in plans],
            "候補絞込みの実行計画（SQLite）:",
            *[f"- `{plan}`" for plan in candidate_plan],
        ]
    )
    return result
