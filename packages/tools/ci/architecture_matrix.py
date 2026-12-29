"""差分検査の担当、JUnit、独立計測と合成テンプレートを同一試行で結ぶ。"""

import argparse
import json
import os
import re
import shutil
from pathlib import Path
from xml.etree import ElementTree

from packages.tools.ci.difference import ARCH, SUITE, binding, read, require
from packages.tools.ci.obligation_scope import digest
from packages.tools.ci.provenance import digest as hash_file
from packages.tools.ci.provenance import identity

BUILD = Path("build")
RECEIPT = "architecture-matrix.json"
CDK = ARCH + "test_infrastructure.py"
TEMPLATE = "Fumitsugi.template.json"


def plan_from(path, expected):
    plan = read(path.read_bytes())
    if digest(plan) != os.environ["PLAN"]:
        raise ValueError("分割計画の原本が一致しません。")
    require(plan, expected)
    return plan


def exclusions(plan, part):
    if part not in plan["parts"]:
        raise ValueError("未登録の分割です。")
    return ["--ignore=" + key for key in sorted(set(SUITE) - set(plan["parts"][part]))]


def executed(path):
    nodes = []
    for case in ElementTree.parse(path).iter("testcase"):
        properties = case.findall('./properties/property[@name="nodeid"]')
        if len(properties) != 1 or any(case.find(tag) is not None for tag in ("skipped", "error", "failure")):
            raise ValueError("実行結果に失敗・未実行・識別不能があります。")
        nodes.append(properties[0].attrib["value"])
    return sorted(nodes)


def measure(plan, part, folder, results):
    names = plan["parts"][part]
    nodes = executed(results)
    if not nodes or len(set(nodes)) != len(nodes) or sorted({name.partition("::")[0] for name in nodes}) != names:
        raise ValueError("実行ファイルの欠落、重複または誤分割があります。")
    coverage = folder / "coverage"
    if not coverage.is_file() or coverage.is_symlink() or not coverage.stat().st_size:
        raise ValueError("独立計測がありません。")
    shutil.copyfile(results, folder / "junit.xml")
    row = dict(plan=digest(plan), part=part, nodes=nodes, coverage=hash_file(coverage), junit=hash_file(results))
    if CDK in names:
        source = Path(os.environ["RUNNER_TEMP"]) / "architecture/synth0/cdk.out" / TEMPLATE
        shutil.copyfile(source, folder / TEMPLATE)
        row["template"] = hash_file(source)
    (folder / "result.json").write_text(json.dumps(row, sort_keys=True) + "\n")


def verify(data, expected, nodes, template):
    plan = data["plan"]
    require(plan, expected)
    rows = data["rows"]
    if set(rows) != set(plan["parts"]) or digest(plan) != os.environ["PLAN"]:
        raise ValueError("分割結果と元の検査計画が異なります。")
    combined = []
    for part, names in plan["parts"].items():
        row = rows[part]
        if (
            row["part"] != part
            or row["plan"] != digest(plan)
            or sorted({node.partition("::")[0] for node in row["nodes"]}) != names
            or not all(re.fullmatch("[a-f0-9]{64}", row[key]) for key in ("coverage", "junit"))
            or (CDK in names) != ("template" in row)
            or (CDK in names and row["template"] != hash_file(template))
        ):
            raise ValueError("担当、実行元または独立計測の記録が不正です。")
        combined.extend(row["nodes"])
    if len(combined) != len(set(combined)) or sorted(combined) != sorted(
        node for node in nodes if node.startswith(ARCH)
    ):
        raise ValueError("全件収集と分割実行の検査が一致しません。")


def combine(plan, root, target, nodes, expected):
    prefix = f"architecture-{expected['attempt']}-"
    if {p.name for p in root.iterdir()} != {prefix + key for key in plan["parts"]}:
        raise ValueError("分割成果物の不足・余剰があります。")
    rows = {}
    template = target / "synthetic-lifecycle-template.json"
    for part, names in plan["parts"].items():
        directory = root / (prefix + part)
        files = {"coverage", "junit.xml", "result.json"} | ({TEMPLATE} if CDK in names else set())
        if (
            directory.is_symlink()
            or {p.name for p in directory.iterdir()} != files
            or any(not p.is_file() or p.is_symlink() for p in directory.iterdir())
        ):
            raise ValueError("分割成果物の構成が異なります。")
        rows[part] = read((directory / "result.json").read_bytes())
        results = directory / "junit.xml"
        if rows[part]["junit"] != hash_file(results) or rows[part]["nodes"] != executed(results):
            raise ValueError("分割したJUnit原本と実行結果が一致しません。")
        if rows[part]["coverage"] != hash_file(directory / "coverage"):
            raise ValueError("分割した計測原本が一致しません。")
        if CDK in names:
            shutil.copyfile(directory / TEMPLATE, template)
        shutil.copyfile(directory / "coverage", target / ("provenance-coverage." + part))
    receipt = dict(plan=plan, rows=rows)
    verify(receipt, expected, nodes, template)
    (target / RECEIPT).write_text(json.dumps(receipt, sort_keys=True, ensure_ascii=False, indent=2) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("operation", choices=["select", "measure", "combine", "check"])
    parser.add_argument("directory", type=Path)
    args = parser.parse_args(argv)
    directory = args.directory
    expected = binding(identity(), int(os.environ["GITHUB_RUN_ATTEMPT"]))
    if args.operation == "check":
        verify(
            read((directory / RECEIPT).read_bytes()),
            expected,
            read((BUILD / "evidence/test-plan.json").read_bytes()),
            directory / "synthetic-lifecycle-template.json",
        )
        return
    plan = plan_from(BUILD / "difference.json", expected)
    if args.operation == "combine":
        combine(plan, directory, BUILD, read((BUILD / "architecture.json").read_bytes()), expected)
    elif args.operation == "select":
        (directory / "arguments").write_text("".join(item + "\n" for item in exclusions(plan, os.environ["PART"])))
    else:
        measure(plan, os.environ["PART"], directory, BUILD / "architecture.xml")


if __name__ == "__main__":
    main()
