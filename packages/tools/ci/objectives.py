"""利用者の要求を受入テストの検査項目と結び付ける。"""

import json
from collections import defaultdict
from pathlib import Path

from packages.tools.design_docs import save
from packages.tools.testing.evidence import item_name

CATALOG = Path(__file__).with_name("conditions.json")


def catalog():
    def unique(pairs):
        values = {}
        for key, value in pairs:
            if key in values:
                raise ValueError(f"要求・条件IDの重複: {key}")
            values[key] = value
        return values

    return json.loads(CATALOG.read_text(encoding="utf-8"), object_pairs_hook=unique)


def trace(out, requirements, nodes=(), *, verify=False):
    objectives = catalog()
    by_test = {
        name: (key, condition_id)
        for key, record in objectives.items()
        for condition_id, name in record["conditions"].items()
        if name is not None
    }
    if len(by_test) != sum(sum(v is not None for v in r["conditions"].values()) for r in objectives.values()):
        raise ValueError("受入テストの要求が重複しています。")
    grouped = defaultdict(list)
    seen = set()
    for path, condition in requirements.items():
        name = path.split("::")[-1]
        key = by_test.get(name)
        if key:
            objective, condition_id = key
            if name in seen:
                raise ValueError(f"テスト名が重複しています。{path}")
            grouped[objective].append((condition_id, path, condition))
            seen.add(name)
        elif verify:
            raise ValueError(f"要求の対応先がありません。{path}")
    if verify and seen != set(by_test):
        raise ValueError(f"受入テストが存在しません。{sorted(set(by_test) - seen)}")
    cases = defaultdict(list)
    for node in nodes:
        cases[node.partition("[")[0]].append(node)
    lines = ["# 要求と受入条件"]
    for key, record in objectives.items():
        goal = record["goal"]
        lines.extend(["", f"## {key}　{goal}"])
        for condition_id, path, condition in sorted(grouped[key]):
            lines.extend(["", f"- **{condition_id}** {condition}", f"  - 検査：`{path}`"])
            for node in cases[path]:
                lines.append(f"  - [実行結果 `{node.split('::')[-1]}`](items/{item_name(node)})")
    save(Path(out) / "objectives.md", lines)
