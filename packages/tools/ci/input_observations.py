"""入力宣言を、通常画面・表計算の実行範囲と受入検査の成否に結び付ける。"""

import ast
import json
from pathlib import Path

from packages.tools.ci.guide_stage_ranges import (
    ALL,
    checked_samples,
    collected,
    combine_status,
    digest,
    occurrence_status,
    spans,
)

INVENTORY = Path("tests/architecture/input_inventory.json")
NATIVE = "native"
NATIVE_SCRIPT = "tests/e2e/native_tables.cjs"
NAME = "input-observations"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def native_sources(checkout):
    return {
        name: (checkout / name).read_text(encoding="utf-8")
        for name in sorted(
            {
                row.split("#", 1)[0]
                for group in load(checkout / INVENTORY)["entries"]
                for row in group["evidence"]
                if row.startswith("tests/e2e/native_") and ".cjs#" in row
            }
        )
    }


def capture_native(directory, checkout):
    files = native_sources(checkout)
    return {
        "files": {name: digest(text.encode()) for name, text in files.items()},
        "command": ["node", NATIVE_SCRIPT],
        **collected(directory, checkout, files),
    }


def native_evidence(record, checkout):
    files = native_sources(checkout)
    hashes = {name: digest(text.encode()) for name, text in files.items()}
    if not files or record.get("files") != hashes or record.get("command") != ["node", NATIVE_SCRIPT]:
        raise ValueError("表計算の入力検査と計測元が一致しません。")
    expected = {
        "files": {NATIVE: hashes},
        "lengths": {NATIVE: {name: len(text.encode("utf-16-le")) // 2 for name, text in files.items()}},
    }
    checked_samples({k: v for k, v in record.items() if k != "files"}, NATIVE, expected, official=False)
    return record["ranges"]


def python_case(file, marker, text, conditions):
    lines = text.splitlines()
    names = [
        node.name
        for node in ast.parse(text).body
        if isinstance(node, ast.FunctionDef)
        and node.name.startswith("test_")
        and (
            node.name == marker
            if marker.startswith("test_")
            else any(marker in s for s in lines[node.lineno - 1 : node.end_lineno])
        )
    ]
    if len(names) != 1:
        raise ValueError(f"入力の観測根拠から受入条件を特定できません。{file}#{marker}")
    target = file + "::" + names[0]
    matched = [(cid, row) for cid, row in conditions.items() if row["test"] == names[0]]
    if len(matched) != 1:
        raise ValueError(f"入力の受入条件が未登録または重複しています。{target}")
    cid, row = matched[0]
    cases = row["cases"]
    if (
        row["status"] != "合格"
        or not cases
        or any(case["node"].split("[", 1)[0] != target or case["result"] != "合格" for case in cases)
    ):
        raise ValueError(f"入力の受入結果を確認できません。{target}")
    return {"condition": cid, "test": target, "cases": [case["item"] for case in cases]}


def browser_case(file, marker, text, measurements):
    stages = [stage for stage, ranges in measurements.items() if file in ranges]
    if len(stages) != 1:
        raise ValueError(f"入力検査の工程が未接続または重複しています。{file}")
    stage = stages[0]
    points = spans(text, marker)
    outcomes = [occurrence_status(point, measurements[stage][file]) for point in points]
    status = combine_status(outcomes)
    if status != ALL:
        raise ValueError(f"入力の観測点を実行していません。{file}#{marker} {status}")
    return {"stage": stage, "offsets": [list(pair) for pair in points], "status": status}


def report(checkout, acceptance, ordinary, native):
    source = acceptance["source"]
    if (
        native["source"] != source
        or ordinary["source"] != source
        or ordinary["attempt"] != acceptance["attempt"]
        or type(native["input_attempt"]) is not int
        or native["input_attempt"] != acceptance["attempt"]
        or ordinary["mode"] != "正式全工程"
        or native["scope"] != "isolated-synthetic-only"
    ):
        raise ValueError("入力検査の実行元・試行・対象範囲が一致しません。")
    measured = {key: value["ranges"] for key, value in ordinary["stage_samples"].items()}
    measured[NATIVE] = native_evidence(native["input_ranges"], checkout)
    data = load(checkout / INVENTORY)
    observations = {}
    for item in data["entries"]:
        if not any(".cjs#" in name for name in item["evidence"]):
            raise ValueError(f"入力のブラウザー観測点がありません。{item['screens']}")
        for ref in item["evidence"]:
            if ref in observations:
                continue
            file, marker = ref.split("#", 1)
            text = (checkout / file).read_text(encoding="utf-8")
            if file.endswith(".py"):
                row = python_case(file, marker, text, acceptance["conditions"])
            else:
                row = browser_case(file, marker, text, measured)
                if row["stage"] != NATIVE and ordinary["files"][row["stage"]][file] != digest(text.encode()):
                    raise ValueError(f"入力検査と計測元が一致しません。{file}")
            observations[ref] = {"sha256": digest(text.encode()), **row}
    return {
        "source": source,
        "attempt": acceptance["attempt"],
        "inventory": digest((checkout / INVENTORY).read_bytes()),
        "groups": data["entries"],
        "observations": observations,
    }


def write(out, checkout=Path(".")):
    data = report(
        checkout,
        load(out / "condition-results.json"),
        load(out / "guide-node-ranges.json"),
        load(out / "native-spreadsheet-browser.json"),
    )
    lines = [
        "# 画面入力の観測結果",
        "",
        f"配備元候補 `{data['source']['sha']}`、試行 {data['attempt']}。",
        "",
        "入力宣言と試験の対応は静的に照合し、受入条件は全ケースの合格、ブラウザーは成功した工程でのNode実行範囲を確認します。",
        "個々の表明の真偽や実機・本番での操作を実行範囲からは判定しません。外部の認証画面は対象外です。",
        "",
        f"[宣言・根拠・ソースの照合結果]({NAME}.json)",
        "",
        "| 画面 | 宣言数 | 通常の観測点 | 表計算の観測点 | 受入条件 | 追加の確認事項 |",
        "| --- | ---: | ---: | ---: | --- | --- |",
    ]
    for group in data["groups"]:
        refs = [data["observations"][key] for key in group["evidence"]]
        ordinary = sum("stage" in r and r["stage"] != NATIVE for r in refs)
        isolated = sum(r.get("stage") == NATIVE for r in refs)
        checks = sorted({f"[{row['condition']}]({row['cases'][0]})" for row in refs if "condition" in row})
        rest = " / ".join(group["remaining"]).replace("|", "｜")
        lines.append(
            f"| {group['screens']} | {len(group['sites'])} | {ordinary} | {isolated} | {' '.join(checks) or '—'} | {rest or '—'} |"
        )
    (out / (NAME + ".json")).write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    (out / (NAME + ".md")).write_text("\n".join(lines) + "\n")
