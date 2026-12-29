"""受入、役割ごとの案内、実際の追試から記事の索引を作る。"""

import argparse
import json
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

from packages.frontend.src.web_app.routing.navigation import PATHS, address
from packages.frontend.src.web_app.runtime.articles import START
from packages.frontend.src.web_app.runtime.guide import GUIDES, PUBLIC_GUIDES
from packages.tools.ci.guide_traceability import ROLES, load
from packages.tools.ci.registry import catalog
from packages.tools.ci.requirements import acceptance
from packages.tools.ci.suite_layout import SUITES
from packages.tools.testing.manual_actions import procedures

ROOT = Path(__file__).resolve().parents[3]
MAP = ROOT / "tests/e2e/condition_guide_map.json"
TRIAL = ROOT / "tests/e2e/guide_followups.json"


def examples():
    ids = {name: cid for goal in catalog().values() for cid, name in goal["conditions"].items() if name}
    results = {}
    for path in SUITES:
        if path.endswith(".py"):
            for node, text in acceptance((ROOT / path).read_text(), path).items():
                cid = ids[node.split("::")[-1]]
                if cid in results:
                    raise ValueError(f"記事の条件が重複しています。{cid}")
                results[cid] = text
    return results


def entries(manifest, routes, instructions, trials):
    keys = {}
    roles = {name: code for code, name in ROLES.items()}
    for role, steps in instructions.items():
        for page, key, text in steps:
            if key in keys or page not in routes or key not in trials:
                raise ValueError(f"操作の重複・廃止画面または追試の欠落です。{key}")
            expected, screen, link, cid = trials[key]
            if (role, page, address(page), text) != (expected, screen, link, manifest["manual_steps"].get(key)):
                raise ValueError(f"役割・操作文または入口が異なります。{key}")
            keys[key] = {
                "actor": roles[role],
                "page": page,
                "conditions": [cid, *manifest["guide_aliases"].get(key, [])],
            }
    if (
        keys.keys() != trials.keys()
        or keys.keys() != manifest["manual_steps"].keys()
        or manifest["guide_aliases"].keys() - keys.keys()
    ):
        raise ValueError("操作と追試の集合が異なります。")
    return keys


def compose(manifest, results, trials, routes=PATHS, instructions=GUIDES):
    actions = entries(manifest, routes, instructions, trials)
    users, outside = manifest["user"], manifest["outside"]
    if (
        users.keys() & outside.keys()
        or users.keys() | outside.keys() != results.keys()
        or not all(reason.strip() for reason in outside.values())
    ):
        raise ValueError("案内の対象条件と対象外理由を照合できません。")
    if START.keys() != instructions.keys() or any(
        len(keys) != len(set(keys))
        or not keys
        or any(k not in actions or ROLES[actions[k]["actor"]] != role for k in keys)
        for role, keys in START.items()
    ):
        raise ValueError("役割別の開始手順が一致しません。")
    articles = {}
    public = {}
    isolated = []
    for cid, row in users.items():
        if row.get("public_guide"):
            for key in row["public_guide"]:
                if (
                    key not in PUBLIC_GUIDES
                    or PUBLIC_GUIDES[key] != (cid, manifest["public_steps"][key][1])
                    or key in public
                ):
                    raise ValueError("ログイン手順の対応が異なります。")
                public[key] = cid
            continue
        if row.get("scope") and not row["guide"]:
            isolated.append(cid)
            continue
        links = {}
        for key in row["guide"]:
            if key in links or key not in actions or cid not in actions[key]["conditions"]:
                raise ValueError(f"別条件または重複した手順です。{cid} {key}")
            role = actions[key]["actor"]
            route = routes[actions[key]["page"]]
            titles = [label for who, where, label in row["locations"] if (who, where) == (role, route)]
            if not titles or any(not title.strip() for title in titles):
                raise ValueError(f"操作名または画面の登録がありません。{cid} {ROLES[role]}")
            links[key] = titles
        if not links or not results[cid].strip():
            raise ValueError(f"操作または結果がありません。{cid}")
        articles[cid] = {"steps": links, "result": results[cid]}
    if set(routes) != {action["page"] for action in actions.values()} or len(set(routes.values())) != len(routes):
        raise ValueError("全画面と操作の索引が一致しません。")
    for key, entry in actions.items():
        expected = sorted(cid for cid, row in articles.items() if key in row["steps"])
        if not expected or expected != sorted(entry["conditions"]):
            raise ValueError(f"追試から記事を逆引きできません。{key}")
    if public.keys() != PUBLIC_GUIDES.keys() or len(articles) + len(public) < 121 or len(isolated) < 65:
        raise ValueError("通常案内、公開手順または専用の表計算の分母が不足しています。")
    return dict(
        articles=articles,
        routes=routes,
        public=public,
        isolated=sorted(isolated),
        procedures=procedures(manifest["operations"], trials),
    )


def build():
    return compose(load(MAP), examples(), load(TRIAL))


def serialize(data):
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def verify(directory):
    data = build()
    content = (directory / "manual.json").read_bytes()
    if content != serialize(data):
        raise ValueError("操作案内が現在の受入・追試と異なります。")
    return dict(
        hash=sha256(content).hexdigest(),
        articles=len(data["articles"]),
        public=len(data["public"]),
        isolated=len(data["isolated"]),
        routes=len(data["routes"]),
    )


def public(directory, portal, sha):
    report = verify(directory)
    with urlopen(f"{portal.rstrip('/')}/manual.json?sha={sha}", timeout=25) as response:
        if (
            response.headers.get_content_type() != "application/json"
            or sha256(response.read()).hexdigest() != report["hash"]
        ):
            raise ValueError("配備した操作案内と同じ版の正本が一致しません。")
    return {**report, "sha": sha}


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    parser.add_argument("--portal", required=True)
    parser.add_argument("--sha", required=True)
    args = parser.parse_args(argv)
    print(json.dumps(public(args.directory, args.portal, args.sha), sort_keys=True))


if __name__ == "__main__":
    main()
