"""実行済みの受入条件と操作後の画面を、項目別の証跡にまとめる。"""

import hashlib
import json
import os
import re
from pathlib import Path
from xml.etree import ElementTree

OUT = Path("build/evidence")
SCREENS = Path("tests/e2e/screens.json")
LINKS = Path("tests/e2e/evidence-links.json")


def block(language, content):
    longest = max((len(run) for run in re.findall(r"`+", content)), default=0)
    fence = "`" * max(3, longest + 1)
    return f"{fence}{language}\n{content}\n{fence}"


def item_name(key):
    return re.sub(r"[^A-Za-z0-9_-]", "-", key)[:100] + "-" + hashlib.sha256(key.encode()).hexdigest()[:10] + ".md"


def cases(out, requirements, linked=()):
    from packages.tools.testing.http_trace import render
    from packages.tools.testing.paging_evidence import render as paging_render
    from packages.tools.testing.recovery_evidence import render as recovery_render
    from packages.tools.testing.storage_evidence import receipt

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
        exchanges = render(values, observations)
        if key in linked and not exchanges:
            raise ValueError(f"画面と結び付けたケースのHTTP実測がありません。{node}")
        yield (
            node,
            requirements[key],
            [
                f"検査項目 `{node}`",
                "[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)",
                "#### 実行コマンド",
                block("sh", command),
                *exchanges,
                *receipt(values, key),
                *paging_render(values, key),
                *recovery_render(values, key),
                "#### 実行した検査式・期待値と観測結果",
                block("text", "\n".join(observations)),
            ],
        )
    if len(planned) != len(seen) or set(planned) != seen:
        raise ValueError(f"収集したケースと実行結果が一致しません。{sorted(set(planned) ^ seen)}")
    if not matched or matched != requirements.keys():
        raise ValueError(f"未実行の受入条件があります。{sorted(requirements.keys() - matched)}")


def screen_links(requirements, screens):
    """受入テストと画面の双方に存在する対応だけを採用する。"""

    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("操作と画面の対応に受入テストの重複があります。")
        return result

    links = json.loads(LINKS.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(links, dict) or not links:
        raise ValueError("操作と画面の対応がありません。")
    for node, shots in links.items():
        if (
            node not in requirements
            or not isinstance(shots, list)
            or not shots
            or any(not isinstance(shot, str) or shot not in screens for shot in shots)
            or len(shots) != len(set(shots))
        ):
            raise ValueError(f"操作と画面の対応に未登録か重複があります。{node}")
    return links


def pages(out, requirements, screens):
    links = screen_links(requirements, screens)
    observed = {}
    for node, claim, proof in cases(out, requirements, links):
        related = links.get(node.partition("[")[0], ())
        if related:
            proof.append("#### 関連する実ブラウザーの画面（別の合成データ）")
            for shot in related:
                proof.append(f"- [{screens[shot]}]({item_name('browser-' + shot)})")
                observed.setdefault(shot, []).append((node, claim))
        yield node, claim, proof
    if not screens:
        raise ValueError("画面の検査項目がありません。")
    for key, claim in screens.items():
        if not re.fullmatch(r"[a-z0-9-]+", key):
            raise ValueError(key)
        path = out / "screenshots" / f"{key}.png"
        data = path.read_bytes()
        if not (data.startswith(b"\x89PNG\r\n\x1a\n") and b"IHDR" in data[:16] and data[-8:-4] == b"IEND"):
            raise ValueError(f"操作後のPNG画像が不正です。{path}")
        proof = [f"![{claim}](../screenshots/{key}.png)"]
        if related := observed.get(key):
            proof.append("#### 関連するHTTP検査（別の合成データ）")
            proof.extend(
                f"- [{description}：`{node.split('::')[-1]}`]({item_name(node)})"
                for node, description in sorted(related)
            )
        yield "browser-" + key, claim, proof


def validate_cases(out=OUT):
    """画面撮影を待たずに、受入実行・対応表・観測結果の同じ検査を先に完了する。"""
    requirements = json.loads((out / "requirements.json").read_text(encoding="utf-8"))
    screens = json.loads(SCREENS.read_text(encoding="utf-8"))
    links = screen_links(requirements, screens)
    return sum(1 for _ in cases(out, requirements, links))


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
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--cases-only", action="store_true")
    args = parser.parse_args()
    if args.cases_only:
        print(f"受入証跡の先行照合: {validate_cases()} 件")
    else:
        report()
