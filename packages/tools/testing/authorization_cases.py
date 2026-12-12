"""有限モデルに各役割・段階の操作を問い、実装で再生する期待値を生成する。"""

import argparse
import json
import subprocess
from itertools import product
from typing import TypedDict

ACTORS = ("owner", "approver", "reader", "outside")
STAGES = ("draft", "pending", "granted", "revoked", "removed")
CONDITIONS = {
    "read": "ACCESS-003",
    "attachment": "ACCESS-009",
    "sections": "KNOW-003",
    "search": "KNOW-006",
    "citation": "KNOW-004",
    "workspace": "PUB-003",
    "publish_vote": "PUB-006",
    "access_vote": "ACCESS-014",
}


class Case(TypedDict):
    actor: str
    stage: str
    permit: dict[str, bool]


def permitted(actor: str, stage: str, operation: str) -> bool:
    if actor not in ACTORS or stage not in STAGES:
        return False
    team = actor in {"owner", "approver"}
    if operation == "publish_vote":
        return stage == "draft" and actor == "approver"
    if operation == "access_vote":
        return stage == "pending" and team
    if operation == "workspace":
        return team
    if operation not in {"read", "attachment", "sections", "search", "citation"}:
        return False
    return stage != "draft" and (team or actor == "reader" and stage == "granted")


CASES: list[Case] = [
    Case(actor=actor, stage=stage, permit={op: permitted(actor, stage, op) for op in CONDITIONS})
    for actor, stage in product(ACTORS, STAGES)
]


def generate(binary):
    cases = list(product(ACTORS, STAGES))
    expressions = []
    for actor, stage in cases:
        calls = [f'permits("{actor}","{stage}","{op}")' for op in CONDITIONS]
        expressions.append("List(" + ",".join(calls) + ")")
    result = subprocess.run(
        [binary, "repl", "-q", "-r", "tests/formal/document_authorization.qnt::document_authorization"],
        input="\n".join(expressions) + "\n",
        text=True,
        capture_output=True,
        check=True,
    )
    vectors = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
    return [
        {"actor": actor, "stage": stage, "permit": dict(zip(CONDITIONS, row, strict=True))}
        for (actor, stage), row in zip(cases, vectors, strict=True)
    ]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("binary")
    args = parser.parse_args()
    if generate(args.binary) != CASES:
        raise SystemExit("形式モデルと実装の再生ケースが一致しません。")
    print(f"Quintの{len(ACTORS) * len(STAGES) * len(CONDITIONS)}判定を照合しました。")
