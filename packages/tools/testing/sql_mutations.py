"""独立したSQL欠陥の分母と、変更前・注入時・検査式削除時の証拠を照合する。"""

import ast
import hashlib
import json
import re
from pathlib import Path
from xml.etree import ElementTree

STORE = "database/src/store.py"
LAB = "tools/testing/migration_lab.py"
TEST = "tests/test_sql_defects.py"
DEFECTS = {
    "QA-520": (STORE, ",\n    PRIMARY KEY (kind, id)", "", "[sql-primary-key] 同じ種別とIDの重複を拒否する"),
    "QA-521": (STORE, "payload text NOT NULL", "payload text", "[sql-not-null] 内容のNULLを拒否する"),
    "QA-522": (
        STORE,
        "AND id=? AND version=?",
        "AND id=? AND ? IS NOT NULL",
        "[sql-stale] 旧物理版の上書きを拒否する",
    ),
    "QA-523": (STORE, "SET version=version+1", "SET version=version", "[sql-version] 更新した行の物理版を進める"),
    "QA-524": (
        STORE,
        "SELECT id,version,payload FROM entries WHERE kind=? AND id=?",
        "SELECT id,version,payload FROM entries WHERE ? IS NOT NULL AND id=? ORDER BY kind",
        "[sql-kind] 種別の違う同一IDを返さない",
    ),
    "QA-525": (
        STORE,
        'WHERE viewer.value IN (SELECT value FROM json_each(?))) "\n    "ELSE 1 END ORDER BY id LIMIT ? OFFSET ?',
        'WHERE ? IS NOT NULL) "\n    "ELSE 1 END ORDER BY id LIMIT ? OFFSET ?',
        "[sql-audience] 未所属の文書を一覧から除く",
    ),
    "QA-526": (
        STORE,
        "\n        conn.rollback()",
        "\n        conn.commit()",
        "[sql-rollback] 未確定の削除を取り消す",
    ),
    "QA-527": (
        LAB,
        '            checkpoint("after-" + step)',
        '            if step == "backfill":\n                db.commit()\n            checkpoint("after-" + step)',
        "[sql-partial] 移行途中の補填を確定しない",
    ),
    "QA-528": (LAB, "'$.access_epoch',0", "'$.access_epoch',9", "[sql-default] 不在の閲覧世代をゼロに補う"),
    "QA-529": (
        LAB,
        " AND json_type(payload,'$.access_epoch') IS NULL",
        "",
        "[sql-overwrite] 既存の閲覧世代を上書きしない",
    ),
}
INJECTIONS = [(cid, path, old, new, "sql_defects", reason) for cid, (path, old, new, reason) in DEFECTS.items()]

# 変異アンカーとは別に、実際の発行文で失われる制約と観測の種類を指定する。
REQUIRED = {
    "QA-520": ("PRIMARY KEY (kind, id)", "INSERT INTO entries VALUES", "rows"),
    "QA-521": ("payload text NOT NULL", "INSERT INTO entries VALUES", "rows"),
    "QA-522": ("AND version=", "UPDATE entries SET", "rows"),
    "QA-523": ("version=version+1", "UPDATE entries SET", "rows"),
    "QA-524": ("WHERE kind='profile'", "SELECT id,version,payload", "read"),
    "QA-525": ("WHERE viewer.value IN", "SELECT id,version FROM", "read"),
    "QA-526": ("ROLLBACK", "DELETE FROM entries", "rows"),
    "QA-527": ("ROLLBACK", "UPDATE entries SET", "rows"),
    "QA-528": ("'$.access_epoch',0", "UPDATE entries SET", "rows"),
    "QA-529": ("AND json_type(payload,'$.access_epoch') IS NULL", "UPDATE entries SET", "rows"),
}


def verdict(equivalent, code, exact):
    if equivalent is None:
        return "未判定"
    if equivalent:
        return "等価"
    if code == 0:
        return "生存"
    if code != 1:
        return "実行不能"
    return "検出" if exact else "別の失敗"


def target(node, reason, root=Path(".")):
    path, function = node.split("::")
    if path != TEST:
        raise ValueError("SQL欠陥の指定テストではありません。")
    source = (root / path).read_text()
    [body] = [n for n in ast.parse(source).body if isinstance(n, ast.FunctionDef) and n.name == function]
    checks = [
        n
        for n in body.body
        if isinstance(n, ast.Assert) and isinstance(n.msg, ast.Constant) and n.msg.value == reason
    ]
    if len(checks) != 1 or checks[0] is not body.body[-1]:
        raise ValueError("指定した最後の検査式が欠落・重複しています。")
    check = checks[0]
    lines = source.splitlines(keepends=True)
    return (
        check.lineno,
        hashlib.sha256(ast.dump(check).encode()).hexdigest(),
        "".join(lines[: check.lineno - 1] + lines[check.end_lineno :]),
    )


def read(root, node, line, reason, removed=False):
    [test] = list(root.iter("testcase"))

    def values(name):
        return [p.get("value") for p in test.findall("./properties/property") if p.get("name") == name]

    failure = test.find("failure")
    if (
        values("nodeid") != [node]
        or test.findall("error") + test.findall("skipped")
        or len(test.findall("failure")) != int(bool(reason))
        or values("assertion_line") != ([] if removed or reason else [str(line)])
    ):
        raise ValueError("SQL欠陥のJUnitまたは実行した検査式が一致しません。")
    if reason and (
        failure.get("message", "").partition("\n")[0] != "AssertionError: " + reason
        or not re.search(rf"(?m)^{re.escape(TEST)}:{line}: AssertionError", failure.text or "")
    ):
        raise ValueError("SQL欠陥と異なる検査式の失敗です。")
    [execution] = values("sql_execution")
    return json.loads(execution)


def effect(cid, normal, mutant):
    token, issued, change = REQUIRED[cid]
    for row in (normal, mutant):
        if (
            not row["setup"]
            or not row["sql"]
            or not row["before"]["rows"]
            or not row["after"]["rows"]
            or not any(q.strip().startswith(issued) for q in row["sql"])
            or row["sql"][-1] not in {"COMMIT", "ROLLBACK"}
        ):
            raise ValueError("SQLの実行記録または確定行がありません。")
    if (
        normal["before"] != mutant["before"]
        or token not in "\n".join(normal["sql"])
        or token in "\n".join(mutant["sql"])
        or normal["sql"] == mutant["sql"]
    ):
        raise ValueError("SQLの制約または独立した入力が一致しません。")
    if change == "read":
        if (
            normal["observed"] == mutant["observed"]
            or normal["after"] != mutant["after"]
            or normal["before"] != normal["after"]
        ):
            raise ValueError("SQLの返却差分を確認できません。")
    elif normal["after"]["rows"] == mutant["after"]["rows"]:
        raise ValueError("変更前後の物理行差分がありません。")


def prove(cid, node, results, source, attempt):
    path, old, new, reason = DEFECTS[cid]
    line, check, _ = target(node, reason)
    roots = [ElementTree.fromstring(row) for row in results]
    clean, broken, removed = roots
    normal = read(clean, node, line, "")
    observed = read(broken, node, line, reason)
    if read(removed, node, line, "", removed=True) != observed:
        raise ValueError("検査式の削除で実行内容まで変わりました。")
    effect(cid, normal, observed)
    return dict(
        source=source,
        attempt=attempt,
        assertion=line,
        expression=check,
        junit=results,
        status=verdict(old == new, 1, True),
        scope="将来形式・隔離SQLite" if path == LAB else "現行Store・SQLite",
        normal=normal,
        mutant=observed,
    )


def replay(folder, cid, node, clean, broken, run, source, attempt):
    _, _, text = target(node, DEFECTS[cid][-1], folder)
    (folder / TEST).write_text(text)
    removed = run(folder, node)
    results = [ElementTree.tostring(root, encoding="unicode") for root in (clean, broken, removed)]
    return prove(cid, node, results, source, attempt)


def validate(records, events, source, attempt):
    rows = [r for r in records if r["condition"] in REQUIRED or "database" in r["comparison"]]
    if (
        len(rows) != len(REQUIRED)
        or {r["condition"] for r in rows} != REQUIRED.keys()
        or REQUIRED.keys() != DEFECTS.keys()
    ):
        raise ValueError("必須SQL欠陥の分母が異なります。")
    for row in rows:
        proof = row["comparison"]["database"]
        expected = prove(row["condition"], row["node"], proof["junit"], source, attempt)
        [actual] = events[row["node"]]["sql_execution"]
        if proof != expected or proof["status"] != "検出" or json.loads(actual) != proof["normal"]:
            raise ValueError("SQL欠陥の版・実行結果・受入原本が一致しません。")
