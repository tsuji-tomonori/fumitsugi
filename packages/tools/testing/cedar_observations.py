"""HTTP再生のJUnitから全役割・段階の実測結果を抽出する。"""

import json
from itertools import product
from pathlib import Path
from xml.etree.ElementTree import parse

from packages.tools.testing.archive_policy96 import extract_archive96
from packages.tools.testing.authorization_cases import ACTORS, CONDITIONS, STAGES
from packages.tools.testing.graph_policy96 import extract_parallel96
from packages.tools.testing.lifecycle_policy96 import extract_lifecycle96
from packages.tools.testing.native_policy96 import extract_native96
from packages.tools.testing.operations_policy96 import extract_operations96
from packages.tools.testing.remaining_policy96 import extract_remaining96


def extract(path):
    rows = {}
    for item in parse(path).findall(".//property[@name='observations']"):
        actor, stage, decisions = json.loads(item.attrib["value"])
        if (actor, stage) in rows or decisions.keys() != set(CONDITIONS) | {"unknown"}:
            raise ValueError("HTTP判定の重複または欠落")
        rows[actor, stage] = decisions
    if set(rows) != set(product(ACTORS, STAGES)):
        raise ValueError("役割・段階の欠落")
    return [
        {"actor": actor, "stage": stage, "operation": op, "allowed": value}
        for (actor, stage), decisions in sorted(rows.items())
        for op, value in sorted(decisions.items())
    ]


if __name__ == "__main__":
    Path("build/cedar-observations.json").write_text(json.dumps(extract("build/model-http.xml")))
    Path("build/cedar-operations96.json").write_text(
        json.dumps(extract_operations96("build/model-http.xml"), ensure_ascii=False)
    )

    Path("build/cedar-lifecycle96.json").write_text(
        json.dumps(extract_lifecycle96("build/model-http.xml"), ensure_ascii=False)
    )

    Path("build/cedar-remaining96.json").write_text(
        json.dumps(extract_remaining96("build/model-http.xml"), ensure_ascii=False)
    )

    Path("build/cedar-archive96.json").write_text(
        json.dumps(extract_archive96("build/model-http.xml"), ensure_ascii=False)
    )

    Path("build/cedar-parallel96.json").write_text(
        json.dumps(extract_parallel96("build/model-http.xml"), ensure_ascii=False)
    )

    Path("build/cedar-native96.json").write_text(
        json.dumps(extract_native96("build/model-http.xml"), ensure_ascii=False)
    )
