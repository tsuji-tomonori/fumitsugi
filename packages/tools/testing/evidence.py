"""実行済みの受入条件と操作後の画面を、項目別の証跡にまとめる。"""

import hashlib
import json
import os
import re
from pathlib import Path
from xml.etree import ElementTree

OUT = Path("build/evidence")
SCREENS = Path("tests/e2e/screens.json")


def block(language, content):
    longest = max((len(run) for run in re.findall(r"`+", content)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{language}\n{content}\n{fence}"


def item_name(key):
    return re.sub(r"[^A-Za-z0-9_-]", "-", key)[:100] + "-" + hashlib.sha256(key.encode()).hexdigest()[:10] + ".md"


def cases(out, requirements):
    from packages.tools.testing.http_trace import render

    planned = json.loads((out / "test-plan.json").read_text(encoding="utf-8"))
    seen = set()
    matched = set()
    for case in ElementTree.parse(out / "tests.xml").iter("testcase"):
        props = case.findall("./properties/property")
        values = {}
        for prop in props:
            values.setdefault(prop.attrib["name"], []).append(prop.attrib["value"])
        (node,) = values.get("nodeid", [""])
        key = node.partition("[")[0]
        if (
            key not in requirements
            or node in seen
            or any(case.find(tag) is not None for tag in ("error", "failure", "skipped"))
        ):
            raise ValueError(f"未対応・重複・未成功の検査です。{node}")
        seen.add(node)
        matched.add(key)
        (command,) = values.get("command", [""])
        observations = [value for value in values.get("observation", []) if value.strip()]
        if not command.strip() or not observations:
            raise ValueError(f"コマンドまたは観測結果がありません。{node}")
        yield (
            node,
            requirements[key],
            [
                f"検査項目 `{node}`",
                "[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)",
                "#### 実行コマンド",
                block("sh", command),
                *render(values, observations),
                "#### 実行した検査式・期待値と観測結果",
                block("text", "\n".join(observations)),
            ],
        )
    if len(planned) != len(seen) or set(planned) != seen:
        raise ValueError(f"収集したケースと実行結果が一致しません。{sorted(set(planned) ^ seen)}")
    if not matched or matched != requirements.keys():
        raise ValueError(f"未実行の受入条件があります。{sorted(requirements.keys() - matched)}")


def pages(out, requirements, screens):
    yield from cases(out, requirements)
    if not screens:
        raise ValueError("画面の検査項目がありません。")
    for key, claim in screens.items():
        if not re.fullmatch(r"[a-z0-9-]+", key):
            raise ValueError(key)
        path = out / "screenshots" / f"{key}.png"
        data = path.read_bytes()
        if not (data.startswith(b"\x89PNG\r\n\x1a\n") and b"IHDR" in data[:16] and data[-8:-4] == b"IEND"):
            raise ValueError(f"操作後のPNG画像が不正です。{path}")
        yield "browser-" + key, claim, [f"![{claim}](../screenshots/{key}.png)"]


def report(out=OUT, *, check=False):
    requirements = json.loads((out / "requirements.json").read_text(encoding="utf-8"))
    screens = json.loads(SCREENS.read_text(encoding="utf-8"))
    items = out / "items"
    items.mkdir(parents=True, exist_ok=True)
    expected = set()
    index = ["# 受入条件別の証跡", ""]
    sha = os.environ.get("VERIFIED_COMMIT") or os.environ.get("GITHUB_SHA")
    if sha:
        repo = os.environ["GITHUB_REPOSITORY"]
        run = os.environ["GITHUB_RUN_ID"]
        index.extend(
            [
                f"検証コミット [{sha}](https://github.com/{repo}/commit/{sha}) · "
                f"[実行記録](https://github.com/{repo}/actions/runs/{run})",
                "",
            ]
        )
    for key, claim, proof in pages(out, requirements, screens):
        filename = item_name(key)
        path = items / filename
        expected.add(filename)
        body = "\n\n".join([f"# {claim}", *proof]) + "\n"
        if check:
            if path.read_text(encoding="utf-8") != body:
                raise ValueError(f"項目の本文と実行証跡が一致しません。{path}")
        else:
            path.write_text(body, encoding="utf-8")
        index.append(f"- [{claim}](items/{filename})")
    extra = {p.name for p in items.glob("*.md")} - expected
    if extra:
        raise ValueError(f"実行結果のない項目があります。{sorted(extra)}")
    content = "\n".join(index) + "\n"
    path = out / "evidence.md"
    if check:
        if path.read_text(encoding="utf-8") != content:
            raise ValueError("証跡の目次が一致しません。")
    else:
        path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    report()
