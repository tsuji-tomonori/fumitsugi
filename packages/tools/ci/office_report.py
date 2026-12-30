"""Officeの受入条件に対応する実装、操作、回帰試験、実機の観測範囲を集める。"""

import json
import re
from collections import Counter, defaultdict
from collections.abc import Iterator
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from xml.etree import ElementTree

from packages.model.src.office_catalog import catalog as operations
from packages.model.src.office_compatibility import KNOWN, MODES, NAME, OPERATIONS
from packages.tools.ci.registry import catalog
from packages.tools.design_docs import save

REQUIRED = frozenset({"取込", "編集", "出力", "再取込"})
TARGET = {"system": "Windows", "edition": "Microsoft 365", "language": "ja-JP"}

ROOT = Path(__file__).resolve().parents[3]
RECEIPTS = ROOT / "tests/office_evidence"
OUTCOMES = ("合格", "不合格", "未測定")
IMPLEMENTATION = {
    455: "compatibility package workspace",
    456: "opc package external embedded sources",
    457: "workspace pdf",
    458: "package book document",
    459: "compatibility workspace",
    460: "workspace comparison",
    461: "book sheet elements",
    462: "formula functions styles",
    463: "functions arrays formula lookup",
    464: "styles rules",
    465: "tables filter clipboard paste",
    466: "pivot pivot_fields slicer",
    467: "chart chartx drawing",
    468: "print notes",
    469: "external local",
    470: "analysis sensitivity template",
    471: "document markdown word",
    472: "typography word",
    473: "japanese paper",
    474: "sections paper pdf",
    475: "outline references field_update index",
    476: "word_table table_text table_style table_paper",
    477: "media shapes word_chart",
    478: "changes review tracking comparison",
    479: "footnotes bibliography equation math_picture",
    480: "search proof word_paste",
    481: "form protection template",
    482: "merge recipients",
}
ACTIONS = {
    455: "inspect import",
    456: "inspect import original",
    457: "preview original editable distribution",
    458: "inspect sync restore",
    459: "create import editable",
    460: "sync edit undo redo restore",
}
ENDPOINT = "POST /api/documents/{key}/office"
TRIALS = {
    "journeys": 3,
    "formulas": 3,
    "arguments": 8,
    "excel": 28,
    "word": 33,
    "release": 23,
    "round": 12,
    "browser": 3,
}
SUBSCRIPTIONS = {
    "Microsoft 365",
    "O365ProPlusRetail",
    "O365BusinessRetail",
    "O365ProPlusEEANoTeamsRetail",
    "O365BusinessEEANoTeamsRetail",
}


def condition(issue, number):
    if issue not in range(455, 483) or number not in {1, 2, 3}:
        raise ValueError("Office の受入条件に該当しません。")
    return f"PUB-{455 + (issue - 455) * 3 + number - 1:03d}"


def identity(fmt, standard, part, operation, environment):
    if operation not in OPERATIONS or standard not in ("Strict", "Transitional"):
        raise ValueError("試験の操作と規格を指定してください。")
    return dict(
        format=fmt,
        standard=standard,
        application=NAME[fmt],
        part=part,
        operation=operation,
        **{k: environment.get(k, "") for k in ("system", "edition", "build", "language")},
    )


def grade(key, samples):
    if key["part"] not in KNOWN or not all(key.values()):
        return "未検証"
    rows = [
        row
        for row in samples
        if all(row.get(k) == v for k, v in key.items() if k != "operation")
        and row.get("source") == "実機"
        and row.get("evidence")
    ]
    candidates = [r for r in rows if r["operation"] == key["operation"]]
    if not candidates or any(row.get("success") is not True for row in rows):
        return "未検証"
    result = candidates[0].get("mode")
    if result not in MODES or any(row.get("mode") != result for row in rows):
        return "未検証"
    trials: dict[tuple, set[str]] = {}
    for row in rows:
        trial = row["evidence"], row.get("id"), row.get("probe")
        trials.setdefault(trial, set()).add(row["operation"])
    if result == "編集可能" and not any(REQUIRED | {key["operation"]} <= seen for seen in trials.values()):
        return "未検証"
    return result


def browser_sources():
    web = ROOT / "packages/frontend/src/web_app"
    return [web / "pages/workspace.py", *sorted(web.glob("*/office*.py"))]


def inputs(suite=""):
    paths = sorted(
        path
        for root in ("packages/model/src", "packages/backend/src")
        for path in (ROOT / root).glob("office*.py")
    )
    paths.append(ROOT / "packages/model/src/fonts/NotoSansMath-Regular.ttf")
    if suite == "browser":
        paths.extend([*browser_sources(), ROOT / "tests/local/office_journey.cjs"])
    data = {p.relative_to(ROOT).as_posix(): sha256(p.read_bytes()).hexdigest() for p in paths}
    return sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def junit(path):
    results: dict[str, int] = {}
    if path.is_file():
        for case in ElementTree.parse(path).iter("testcase"):
            props = case.findall('./properties/property[@name="nodeid"]')
            if props:
                test = props[0].attrib["value"].partition("[")[0]
                status = 0
                if case.find("failure") is not None or case.find("error") is not None:
                    status = 2
                elif case.find("skipped") is not None:
                    status = 1
                results[test] = max(status, results.get(test, 0))
    return {key: ("合格", "未測定", "不合格")[value] for key, value in results.items()}


def probes(record) -> Iterator[tuple[dict, dict]]:
    suite = record["suite"]
    data = record["observations"]
    if suite == "journeys":
        details = data["review"]
        yield (
            details,
            dict(
                issue=459,
                ac=1,
                format="docx",
                name="出張規程の校閲・目次更新・文書の新規作成",
                success=data["source"].get("wordSaved") == ["source.docx"]
                and details.get("wordSaved") == ["returned.docx"]
                and data["created"].get("wordSaved") == ["reverse.docx"]
                and details["wordAccepted"]
                and details["wordUpdated"]
                and details["finalPages"] == 4
                and data["reverse"]["accepted"] == 2,
            ),
        )
        yield (
            details,
            dict(
                issue=459,
                ac=1,
                name="旅費台帳の無編集・部分編集・双方向の再編集",
                success=(
                    details["afterRefresh"] == [7000, 4000, 7000, 7000]
                    and details["restored"] == [6500, 6500, 3500]
                    and data["reverse"]["values"] == [4000, 500]
                ),
            ),
        )
        checks = data["sdk"]["validations"]
        yield (
            details,
            dict(
                issue=459,
                ac=2,
                name="原本との比較とOpen XML SDKの追加指摘",
                success=all(
                    item["alerts"] and not item["readOnly"]
                    for action in ("source", "unmodified", "review", "created")
                    for item in data[action]["normalOpen"]
                )
                and all(
                    finding == checks["source.xlsx"]
                    if key in {"unchanged.xlsx", "edited.xlsx", "returned.xlsx"}
                    else key == "source.xlsx" or not finding["count"]
                    for key, finding in checks.items()
                ),
            ),
        )
    elif suite == "formulas":
        for issue, ac, key in [(462, 1, "演算子と型"), (463, 1, "関数")]:
            start = data["operators"]
            selected = [i for i in range(1, data["formulaRows"] + 1) if (i <= start) == (issue == 462)]
            count = len(set(selected) & set(data["matched"]))
            yield (
                data,
                dict(
                    issue=issue,
                    ac=ac,
                    name=f"{key} {count}/{len(selected)}式が一致",
                    success=count == len(selected),
                ),
            )
        yield (
            data,
            dict(
                issue=462,
                ac=2,
                name="1900・1904日付方式の59〜61",
                success=data["dateDisplays"]
                == ["1900-02-28", "1900-02-29", "1900-03-01", "1904-02-29", "1904-03-01", "1904-03-02"],
            ),
        )
    else:
        for row in data["checks"]:
            secondary = suite == "excel" and (
                row["issue"] in {461, 462, 463, 464, 469} or row["ac"] == 3 and row["issue"] in {465, 466, 470}
            )
            yield data["books" if secondary else "desktop"], row


def recorded(when, files):
    try:
        return bool(
            datetime.fromisoformat(when).tzinfo
            and files
            and all(re.fullmatch("[0-9a-f]{64}", v) for v in files.values())
        )
    except TypeError, ValueError:
        return False


def measurements(root):
    records = []
    samples = []
    code = inputs()
    ui_code = inputs("browser")
    for path in sorted([*root.glob("*.json"), *root.glob("microsoft365/*.json")]):
        report = json.loads(path.read_text(encoding="utf-8"))
        if "suite" not in report:
            continue
        observations = report["observations"]
        source = report["kind"]
        suite = report["suite"]
        current = report["code"] == (ui_code if suite == "browser" else code)
        filename = path.relative_to(root).as_posix()
        for machine, row in probes(report):
            language = machine["language"]
            environment = dict(
                system=report["system"],
                edition=machine["product"],
                build=machine["version"],
                language="ja-JP" if language.lower() == "ja-jp" else language,
            )
            cid = condition(row["issue"], row["ac"])
            fmt = row.get("format", "xlsx")
            app = "Excel" if fmt in {"xlsx", "xltx"} else "Word"
            usable = bool(
                current
                and recorded(machine.get("utc"), observations["files"])
                and machine.get(app, {}).get("build")
                and machine.get(app.lower() + "Font")
                and all(environment.values())
            )
            target = (
                usable
                and source == "実機"
                and environment["edition"] in SUBSCRIPTIONS
                and all(environment[k] == v for k, v in TARGET.items() if k != "edition")
                and (
                    fmt in {"xlsx", "docx"}
                    or (row["issue"], row["ac"], fmt) in {(470, 3, "xltx"), (481, 1, "dotx")}
                )
                and row.get("standard", "Transitional") == "Transitional"
                and machine[app].get("language") == 1041
            )
            proof: dict = dict(
                id=cid,
                environment=environment,
                source=source,
                trial=suite,
                evidence=filename,
                utc=machine["utc"],
                current=current,
                name=row["name"],
                application=app,
                format=fmt,
                parts=row.get("parts", []),
                standard=row.get("standard", "Transitional"),
                font=machine.get(app.lower() + "Font"),
                appBuild=machine.get(app, {}).get("build"),
                success=row["success"],
                target=target,
                complete=False,
                usable=usable,
            )
            if report["suite"] == "arguments":
                proof["comparison"] = dict(
                    dateSystem=row["system"],
                    total=row["tests"],
                    differences=[
                        dict(
                            expression=observations["expressions"][index - 1],
                            app=machine["app" + row["system"]][index - 1],
                            excel=machine["serial" + row["system"]][index - 1],
                        )
                        for index in row["mismatches"]
                    ],
                )
            records.append(proof)
            for operation in row.get("operations", []):
                for part in row["parts"]:
                    key = identity(fmt, row["standard"], part, operation, environment)
                    samples.append(
                        key
                        | dict(
                            mode=row["mode"],
                            source=source,
                            evidence=filename if usable else None,
                            success=row["success"],
                            id=cid,
                            probe=row["name"],
                        )
                    )

    check_scope(records)
    return records, [r | {"grade": grade(r, samples)} for r in samples]


def check_scope(records):
    """版をまたいで測定を補わず、各条件の全検体を同一ビルドで照合する。"""
    required: dict[str, set[tuple]] = defaultdict(set)
    attempts: dict[str, list[dict]] = defaultdict(list)

    def probe(row):
        return (
            row["trial"],
            row["format"],
            row["standard"],
            tuple(sorted(row["parts"])),
            row.get("comparison", {}).get("dateSystem"),
        )

    for row in records:
        row["complete"] = False
        if row["target"]:
            attempts[row["id"]].append(row)
        if row["usable"] and row["source"] == "実機" and row["evidence"] == row["trial"] + ".json":
            required[row["id"]].add(probe(row))

    if len(required) != 84 or Counter(k[0] for keys in required.values() for k in keys) != TRIALS:
        return
    for cid, rows in attempts.items():
        builds = {(r["environment"]["edition"], r["environment"]["build"]) for r in rows}
        same_app = {(r["application"], r["appBuild"]) for r in rows}
        if len(builds) != 1 or len(same_app) != len({r["application"] for r in rows}):
            continue
        if len(rows) == len(required[cid]) and {probe(r) for r in rows} == required[cid]:
            for row in rows:
                row["complete"] = True


def outcome(rows, target):
    selected = [r for r in rows if r["usable"] and (r["target"] if target else r["source"] == "実機")]
    if any(r["success"] is not True for r in selected):
        return "不合格"
    if not selected or target and not any(r["complete"] for r in selected):
        return "未測定"
    return "合格"


def counts(rows, field):
    totals = Counter(r[field] for r in rows)
    return {"分母": len(rows), **{k: totals[k] for k in OUTCOMES}}


def assemble(requirements, results, root) -> dict:
    registry = catalog()["PUB"]
    assert ENDPOINT in registry["operations"]
    sites = {s.partition("::")[2]: s for s in requirements if "::test_office_" in s}
    screens = json.loads((ROOT / "tests/e2e/condition_guide_map.json").read_text(encoding="utf-8"))
    measurements_by_test, samples = measurements(root)
    rows = []
    commands = {fmt: operations(fmt == "xlsx")["commands"] for fmt in ("xlsx", "docx")}
    for issue, modules in IMPLEMENTATION.items():
        sources = ["packages/model/src/office_" + module + ".py" for module in modules.split()]
        sources.append("packages/backend/src/office.py")
        if issue in (457, 458, 460):
            sources.append("packages/backend/src/office_versions.py")
        if issue == 482:
            sources.append("packages/backend/src/office_letters.py")
        if not all((ROOT / source).is_file() for source in sources):
            raise ValueError(f"#{issue} の実装がありません。")
        names = [
            f"{fmt}.{key}"
            for fmt, items in commands.items()
            for key, spec in items.items()
            if spec["issue"] == issue or issue == 463 and key in {"cell", "define", "recalculate"}
        ]
        for ac in (1, 2, 3):
            cid = condition(issue, ac)
            test = sites[registry["conditions"][cid]]
            evidence = [item for item in measurements_by_test if item["id"] == cid]
            links = [r["evidence"] for r in evidence]
            if issue == 458 and ac in (1, 2):
                links.append("boundary.json" if ac == 1 else "capacity.json")
            guide = screens["user"].get(cid, {})
            rows.append(
                dict(
                    id=cid,
                    issue=issue,
                    ac=ac,
                    requirement=requirements[test],
                    test=test,
                    source=sources,
                    contract=ENDPOINT,
                    actions=ACTIONS.get(issue, "open analyze edit editable").split(),
                    commands=names,
                    screens=guide.get("screens", []),
                    guide=guide.get("guide", []),
                    outside=screens["outside"].get(cid),
                    evidence=sorted(set(links)),
                    observations=evidence,
                    ci=results.get(test, "未測定"),
                    desktop=outcome(evidence, False),
                    target=outcome(evidence, True),
                )
            )
    totals = {field: counts(rows, field) for field in ("ci", "desktop", "target")}
    builds = {
        (r["environment"]["edition"], r["environment"]["build"])
        for r in measurements_by_test
        if r["target"] and r["complete"]
    }
    applications = {
        (r["application"], r["appBuild"]) for r in measurements_by_test if r["target"] and r["complete"]
    }
    ready = (
        len(builds) == 1
        and len(applications) == 2
        and {name for name, _ in applications} == {"Excel", "Word"}
        and all(totals[k]["合格"] == len(rows) == 84 for k in ("ci", "target"))
    )
    return dict(
        target=TARGET,
        totals=totals,
        complete=ready,
        rows=rows,
        commands=commands,
        samples=samples,
        modes=list(MODES),
        operations=list(OPERATIONS),
    )


def md(value):
    return str(value).replace("|", "\\|").replace("\n", " ")


def operation_guide(commands):
    yield "## 編集の手順"
    yield ""
    yield "文書の執筆画面で Office ファイルを選び、取込前の形式・保持・拒否の一覧を確認して確定します。新規作成も同じ画面で選べます。"
    yield "対象のシート・段落を開き、操作、対象、値、必要な詳細項目を選びます。変更後は同期済みを確認します。"
    yield "申請する範囲をプレビューし、配布から除く項目を確認して申請します。承認後の配布用には公開範囲の内容だけを含めます。"
    yield "Officeで編集を続ける場合は編集用を取得し、変更後に同じ文書へ取り込みます。競合を表示した場合は両方の内容を確認してから再試行します。"
    for fmt, specs in commands.items():
        yield ""
        yield "### " + fmt
        yield ""
        yield "| 操作 | 対象 | 値 | 詳細・選択肢 |"
        yield "| --- | --- | --- | --- |"
        for key, spec in specs.items():
            options = []
            for option in spec["options"]:
                choices = "、".join(option["choices"].values()) or option["sample"]
                options.append(option["label"] + ("（" + choices + "）" if choices else ""))
            name = f"#{spec['issue']} {spec['group']} › {spec['label']}（{key}）"
            yield (
                "| "
                + " | ".join(md(v) for v in (name, spec["target"], spec["value"], " ／ ".join(options)))
                + " |"
            )


def write(out, requirements, root=RECEIPTS):
    path = out / "tests.xml"
    if not path.exists() and out == Path("build/evidence"):
        path = out.parent / "tests.xml"
    data = assemble(requirements, junit(path), root)
    (out / "office.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Officeの操作と検証範囲",
        "",
        "対象は Windows 日本語版 Microsoft 365 の xlsx・docx です。"
        "実機欄は下記の検体で観測した範囲に限ります。対象版の記録がない条件は未検証です。",
        "",
        "互換性の完了判定　" + ("完了" if data["complete"] else "未完了"),
        "",
        "| 検査 | 分母 | 合格 | 不合格 | 未測定 |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for key, title in (("ci", "自動回帰"), ("desktop", "実機の個別検体"), ("target", "対象版での全条件の検証")):
        lines.append("| " + title + " | " + " | ".join(str(v) for v in data["totals"][key].values()) + " |")
    lines += [
        "",
        "承認と権限に関する release.json は、Excel・Wordで合成原本を作成し、隔離した文継のHTTP経路で申請・配布・失効を検査し、各配布物と復元版を実機で開いた記録です。",
        "browser.json は編集者、承認者、読者を異なるChromiumセッションに分け、承認された編集用ファイルをExcel・Wordで再編集し、同じ文書へ取り込んだ記録です。",
        "Wordの通常保存は合成用の作業コピーに限定し、検証用の識別子と実機で保存したファイル名を記録します。",
        "記録の保存先は tests/office_evidence です。実装と検体の測定時点が異なる場合は集計から外し、旧記録として明記します。",
        "実機試験は警告を有効にして通常モードで開きます。Open XML SDKの指摘は元の検体とExcelで再保存した検体ごとに部品・位置・種類を照合します。",
        "Windows日本語版の実測を追加するには、WSLで `python -m tests.office_trials 検証先 --sdk 検証用DLL` を実行します。検査にはOpen XML SDK 2.20.0、PDFの比較にはpdftoppmとffmpegを使います。",
        "ブラウザー試験はローカルの画面をビルドし、PlaywrightとChromiumを準備した環境で上記に `--suites browser` を追加します。",
        "対象版では `--microsoft365` を付けるとブラウザーを含む全検体を実行し、検証先の microsoft365/ に記録します。"
        "既存の検体は残し、対象版の条件ごとに同一ビルドの全検体を照合します。"
        "ひな形からの作成はXLTX・DOTXと作成後のXLSX・DOCXを別々に検査します。"
        "8組の実測、84件の回帰と両アプリの版が揃うまで完了しません。",
        "負荷測定では `python -m tests.office_capacity 作業先` で合成検体を準備し、隔離したローカルの試験サーバーのポートを `FUMITSUGI_TEST_PORT` に設定して `node tests/local/office_input.cjs 作業先` を実行します。",
        "製品名は[Microsoftの製品ID一覧](https://learn.microsoft.com/en-us/microsoft-365/troubleshoot/installation/product-ids-supported-office-deployment-click-to-run)と照合します。テンプレートとStrictは通常形式と区別します。",
        "詳細は [操作・入力項目・実装・試験・実機の観測値と互換判定](office.json) を参照してください。",
        "",
        "| 条件 | 受入条件 | 回帰 | 実機の検体 | 対象版 | 画面・検査結果 |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for row in data["rows"]:
        links = [
            f"[{s}](screenshots/{s}.png)" if (out / "screenshots" / (s + ".png")).is_file() else s
            for s in row["screens"]
        ] + row["evidence"]
        for check in row["observations"]:
            env = check["environment"]
            result = "合格" if check["success"] is True else "不合格"
            if not check["usable"]:
                result = "未測定" if check["current"] else "旧記録"
            links.append(
                f"{env['edition']} {env['build']} {check['application']}（{check['format']}）{check['name']}［{result}］"
            )
        cols = [
            f"#{row['issue']} AC-{row['ac']:02d} {row['id']}",
            row["requirement"],
            row["ci"],
            row["desktop"],
            row["target"],
            " ／ ".join(links),
        ]
        lines.append("| " + " | ".join(md(v) for v in cols) + " |")
    lines += [
        "",
        "## 数式の照合",
        "",
        "表示は式を再計算した実機の製品・ビルドに限ります。未測定の引数や別の版は未検証です。動的配列の起点と展開先は別に確認します。",
        "",
        "| 実機 | 日付方式 | 条件 | 一致 / 検体数 | 差があった関数 |",
        "| --- | --- | --- | ---: | --- |",
    ]
    for row in data["rows"]:
        for check in row["observations"]:
            if not (comparison := check.get("comparison")) or not check["usable"] or check["source"] != "実機":
                continue
            differences = comparison["differences"]
            env = check["environment"]
            names = "、".join(sorted({item["expression"].partition("(")[0] for item in differences}))
            total = comparison["total"]
            fields = [
                env["edition"] + " " + env["build"],
                comparison["dateSystem"],
                row["id"],
                f"{total - len(differences)} / {total}",
                names or "なし",
            ]
            lines.append("| " + " | ".join(map(md, fields)) + " |")
    lines += ["", *operation_guide(data["commands"])]
    save(out / "office.md", lines)
    return data
