"""追跡ファイルと収集した検査を起点に、開発規則の適用範囲と実績を照合する。"""

import ast
import hashlib
import json
import re
import subprocess
import tomllib
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from urllib.parse import quote

import yaml

from packages.tools.ci import assurance, python_policy, requirements, ui_controls
from packages.tools.ci.registry import catalog
from packages.tools.ci.suite_layout import SUITES, in_tests
from packages.tools.design_docs import save
from packages.tools.testing.evidence import item_name

COMPARISON = "rules/reference/comparison.toml"
UPSTREAM = "https://github.com/tsuji-tomonori/tsugite-api/blob/5a80ae39be25a2d9df824471657aa65838a189e5/"
BASIS = {
    "project": "文継の受入条件・障害の再現と配布境界を根拠とする。外部の直接的な実証はない。",
    "ssdf": "[NIST SSDF PW.5・PW.7](https://csrc.nist.gov/pubs/sp/800/218/final)",
    "coverage": "[coverage.py の分岐計測](https://coverage.readthedocs.io/en/latest/branch.html)",
    "pep8": "[PEP 8](https://peps.python.org/pep-0008/)",
    "wcag": "[WCAG 2.2 名前・役割・値](https://www.w3.org/WAI/WCAG22/Understanding/name-role-value.html)",
    "sql": "[OWASP パラメーター化](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)",
}

POLICIES = (
    "rules/api/policy.toml",
    "rules/architecture/policy.toml",
    "rules/coding/policy.toml",
    "rules/database/policy.toml",
    "rules/dependencies/policy.toml",
    "rules/deployment/policy.toml",
    "rules/documentation/policy.toml",
    "rules/formal/policy.toml",
    "rules/frontend/policy.toml",
    "rules/governance/policy.toml",
    "rules/infrastructure/policy.toml",
    "rules/models/policy.toml",
    "rules/observability/policy.toml",
    "rules/repository/policy.toml",
    "rules/requirements/policy.toml",
    "rules/security/policy.toml",
    "rules/testing/policy.toml",
)
RULE_DIGEST = "8e37b4ce98da92255c31140d2cb86faad55e4848799a0073c8fe16986990eef1"
REFERENCE_DIGEST = "c4f7e78a643ac595e8dbbe3d98c9d66a007945ff9b63690a70ecad95aae8db96"


def checksum(data):
    return hashlib.sha256(json.dumps(data, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def declarations():
    found = {p.as_posix() for p in Path("rules").rglob("*") if p.is_file()}
    if found != {*POLICIES, COMPARISON}:
        raise ValueError("未登録の規則ファイルまたは分野の欠落です。")
    rows = []
    for name in POLICIES:
        data = tomllib.loads(Path(name).read_text())
        if set(data) != {"rule"} or not data["rule"]:
            raise ValueError(f"規則のない分野です。{name}")
        rows.extend(data["rule"])
    return rows, tomllib.loads(Path(COMPARISON).read_text())["reference"]


def validate(rows, refs):
    by_id = {row["id"]: row for row in rows}
    if len(by_id) != len(rows) or len({row["name"].strip() for row in rows}) != len(rows):
        raise ValueError("規則のIDまたは名前が重複しています。")
    if set(by_id) != {f"DEV-{i:03}" for i in range(1, len(rows) + 1)}:
        raise ValueError("開発規則に欠番があります。")
    fields = "name risk reason exception positive negative step job command threshold".split()
    tests = {cid: name for goal in catalog().values() for cid, name in goal["conditions"].items() if name}
    for key, row in by_id.items():
        if not all(row.get(f, "").strip() for f in fields) or row["basis"] not in BASIS:
            raise ValueError(f"根拠または説明がありません。{key}")
        if not row["conditions"] or not set(row["conditions"]) <= tests.keys():
            raise ValueError(f"担当検査の参照が不正です。{key}")
    if any(tests[by_id[old.identifier]["conditions"][0]] != old.test for old in assurance.RULES):
        raise ValueError("既存の開発規則から担当検査を変更できません。")
    if checksum(by_id) != RULE_DIGEST:
        raise ValueError("確認済みの適用範囲・規則・担当検査との差異があります。")
    for row in refs:
        link = row["link"]
        if not row["reason"].strip() or not {
            "採用済": link in by_id,
            "適用候補": bool(re.fullmatch(r"#\d+", link)),
            "非対象": not link,
            "未判定": not link,
        }.get(row["status"]):
            raise ValueError("比較元の判定根拠または参照が不正です。")
    if len(refs) != 170 or checksum(refs) != REFERENCE_DIGEST:
        raise ValueError("比較元170規則の原本または採否に差異があります。")
    return dict(sorted(by_id.items()))


def mandatory(jobs):
    seen = set()
    todo = ["test"]
    while todo:
        name = todo.pop()
        if name not in seen:
            seen.add(name)
            needs = jobs[name].get("needs", [])
            todo.extend([needs] if isinstance(needs, str) else needs)
    return seen


def assigned(rules, jobs):
    required = mandatory(jobs)
    steps = defaultdict(list)
    for key, row in rules.items():
        name = row["job"]
        job = jobs[name]
        matches = [s for s in job["steps"] if s.get("name") == row["step"]]
        if name not in required or len(matches) != 1:
            raise ValueError(f"必須工程の参照が不正です。{key}")
        step = matches[0]
        commands = [line.strip() for line in step.get("run", "").splitlines() if not line.lstrip().startswith("#")]
        if (
            job.get("if")
            or job.get("continue-on-error")
            or step.get("continue-on-error")
            or step.get("if") not in (None, "${{ !cancelled() }}")
            or not any(row["command"] in cmd and "|| true" not in cmd for cmd in commands)
        ):
            raise ValueError(f"検査の実行条件・コマンドが不正です。{key}")
        steps[name + " / " + row["step"]].append(key)
    return dict(sorted(steps.items()))


def suppression_checks(source, path):
    assurance.suppressions(source)
    if not in_tests(path):
        return
    tree = ast.parse(source)
    aliases = {
        alias.asname or alias.name: alias.name
        for n in ast.walk(tree)
        if isinstance(n, ast.ImportFrom) and n.module == "pytest"
        for alias in n.names
    }
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            for dec in node.decorator_list:
                if isinstance(dec, ast.Attribute) and dec.attr in {"skip", "xfail"}:
                    raise ValueError(f"追跡先と理由がない試験の除外です。{path} L{dec.lineno}")
        if not isinstance(node, ast.Call):
            continue
        name = getattr(node.func, "id", getattr(node.func, "attr", ""))
        method = aliases.get(name, name)
        if method not in ("skip", "skipif", "importorskip", "xfail"):
            continue
        default = node.args[0] if node.args and method in ("skip", "xfail") else None
        why = next((v.value for v in node.keywords if v.arg == "reason"), default)
        if (
            not isinstance(why, ast.Constant)
            or not isinstance(why.value, str)
            or not re.search(r"#\d+", why.value)
            or len(re.sub(r"#\d+", "", why.value).strip()) < 4
        ):
            raise ValueError(f"追跡先と理由がない試験の除外です。{path} L{node.lineno}")


def targets(rules, paths):
    index = defaultdict(set)
    files = {p: PurePosixPath(p) for p in paths}
    for key, row in rules.items():
        for pattern in row["targets"]:
            matches = [p for p, obj in files.items() if obj.full_match(pattern)]
            if not matches:
                raise ValueError(f"検査対象のない規則です。{key} {pattern}")
            for file in matches:
                index[file].add(key)
    if files.keys() != index.keys():
        raise ValueError(f"適用規則がないファイルです。{sorted(files.keys() - index.keys())}")
    return {file: sorted(index[file]) for file in sorted(index)}


def inventory():
    paths = subprocess.check_output(["git", "ls-files", "-z"]).decode().rstrip("\0").split("\0")
    tests = {}
    for path in paths:
        if path.endswith(".py"):
            source = Path(path).read_text()
            suppression_checks(source, path)
            if in_tests(path) and Path(path).match("test_*.py"):
                tests.update(requirements.acceptance(source, path))
    if {p.split("::")[0] for p in tests} != {p for p in SUITES if p.endswith(".py")}:
        raise ValueError("検査の配置に差異があります。")
    return paths, tests


def inspect_checks(rules, tests, graph):
    owners = defaultdict(list)
    for key, row in rules.items():
        for cid in row["conditions"]:
            owners[cid].append(key)
    expected = {name: cid for goal in catalog().values() for cid, name in goal["conditions"].items() if name}
    results = {}
    for test, description in sorted(tests.items()):
        cid = expected[test.split("::")[-1]]
        if test.startswith("tests/architecture/") and cid not in owners:
            raise ValueError(f"開発検査の規則がありません。{test}")
        if cid not in owners:
            continue
        entry = graph["forward"][cid]
        if list(entry["test"]) != [test] or not entry["case"]:
            raise ValueError(f"担当検査の差し替えまたは未実行です。{cid}")
        cases = []
        for node in entry["case"]:
            item = graph["observations"][node]
            checked = item["checked"]
            if (
                node.partition("[")[0] != test
                or item["item"] != "items/" + item_name(node)
                or not any(checked.values())
            ):
                raise ValueError(f"検査式の未観測または参照切れです。{node}")
            cases.append(dict(node=node, item=item["item"], checks=checked))
        results[cid] = dict(test=test, description=description, cases=cases, rules=owners[cid])
    if owners.keys() != results.keys():
        raise ValueError("宣言した検査が実在しません。")
    return results


def definition(source):
    data = yaml.safe_load(source)
    if not isinstance(data, dict):
        raise ValueError("設定には名前付きの項目が必要です。")
    return data


def collect(graph):
    rules = validate(*declarations())
    paths, tests = inventory()
    workflow = definition(Path(".github/workflows/check.yml").read_text())
    return dict(
        source=graph["source"],
        attempt=graph["attempt"],
        rules=rules,
        files=targets(rules, paths),
        steps=assigned(rules, workflow["jobs"]),
        checks=inspect_checks(rules, tests, graph),
        syntax=python_policy.inspect_all(paths, tests),
        controls=ui_controls.report(),
    )


def links(ids):
    return " ".join(f"[{rid}](development-rules.md#{rid.lower()})" for rid in ids)


def details(data):
    refs = declarations()[1]
    yield "# 開発規則"
    yield ""
    yield header(data)
    yield "[完了条件と検査・工程・適用ファイルからの逆引き](development-done.md)"
    yield "[配布Pythonの責務・規模と個別上限](development-python.md)"
    yield ""
    yield "## 操作部品の適用範囲"
    yield ""
    yield "閲覧・実行・危険な変更はネイティブボタンで表示する。権限ごとのリンクを実際のメニューと照合し、Escapeで閉じた後は元のボタンにフォーカスを戻す。"
    yield "一覧は折り返し、部品間の余白、重ね順と警告色は共通の変数を使う。特別な入力規則を持つ編集部品と利用者指定色は文書の表示と編集の範囲に限定する。"
    yield ""
    yield "| 配布元 | 行 | 操作区分 | 処理 |"
    yield "|---|---:|---|---|"
    for path, line, purpose, handler in data["controls"]["sites"]:
        yield f"| {path} | {line} | {purpose} | {handler} |"
    yield ""
    for path, count in data["controls"]["editors"].items():
        yield f"- 編集専用の操作　{path}　{count}か所"
    yield ""
    yield "出典は一般原則や計測方法の参考資料。固有の数値と適用範囲の根拠は規則ごとに示す。"
    for key, row in data["rules"].items():
        yield ""
        yield f"## {key}"
        yield ""
        yield f"**{row['name']}**"
        yield ""
        yield "- 対象　" + "、".join(row["targets"])
        yield f"- 危険　{row['risk']}。{row['reason']}。"
        yield f"- 境界　{row['exception']}。"
        yield f"- 採用根拠　{BASIS[row['basis']]}　{row['threshold']}"
        yield f"- 正例　{row['positive']}　負例　{row['negative']}"
        yield f"- 必須工程　{row['job']} / {row['step']}（{row['command']}）"
        yield "- 合格　" + " ".join(f"[{cid}](development-done.md#{cid.lower()})" for cid in row["conditions"])
        sources = [r["id"] for r in refs if r["link"] == key]
        if sources:
            yield "- 継手の比較元　" + "、".join(sources)
    yield ""
    yield "## 継手の固定版との比較"
    yield ""
    counts = Counter(r["status"] for r in refs)
    yield "、".join(f"{status} {counts[status]} 件" for status in ("採用済", "適用候補", "非対象", "未判定"))
    yield ""
    yield "採用済みの行は文継で検査する範囲へリンクする。候補と対象外は検査の実績に含めない。"
    yield ""
    for r in refs:
        ref = links([r["link"]]) if r["status"] == "採用済" else r["link"]
        yield f"- {r['id']} [{Path(r['path']).stem}]({UPSTREAM}{quote(r['path'])})　{r['status']} {ref}　{r['reason']}"


def header(data):
    return f"対象版 {data['source']['sha']}　実行 {data['source']['run']}　試行 {data['attempt']}"


def done(data):
    yield "# 開発規則の完了条件"
    yield ""
    yield header(data)
    yield ""
    yield f"規則 {len(data['rules'])} 件、検査 {len(data['checks'])} 条件、担当工程 {len(data['steps'])} 件、追跡ファイル {len(data['files'])} 件。"
    yield "担当検査の全ケースで検査式に到達し、適用先と必須工程から規則を逆引きできること。"
    yield "実測は受入結果と照合した。配備の可否は同じ実行での全必須ジョブの成功で決める。"
    yield ""
    yield "## 必須工程"
    yield ""
    for name, keys in data["steps"].items():
        yield f"- {name}　{links(keys)}"
    for cid, result in sorted(data["checks"].items()):
        yield ""
        yield f"## {cid}"
        yield ""
        yield f"{result['description']}　{links(result['rules'])}"
        yield ""
        for case in result["cases"]:
            points = sum(map(len, case["checks"].values()))
            yield f"- 合格　[{case['node'].replace('[', '［').replace(']', '］')}]({case['item']})　検査式 {points} 箇所"
    yield ""
    yield "## 適用ファイル"
    yield ""
    for name, keys in data["files"].items():
        yield f"- {name}　{links(keys)}"


def write(out, graph):
    data = collect(graph)
    save(out / "development-rules.md", details(data))
    save(out / "development-done.md", done(data))
    python_policy.write(out, data["syntax"])
    (out / "development-rules.json").write_text(json.dumps(data, ensure_ascii=False, sort_keys=True) + "\n")
