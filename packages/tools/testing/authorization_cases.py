"""有限モデルに各役割・段階の操作を問い、実装で再生する期待値を生成する。"""

import argparse
import json
import subprocess
from itertools import product
from pathlib import Path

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
CASES = Path("tests/formal/document-authorization.json")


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
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    data = json.dumps(generate(args.binary), ensure_ascii=False, indent=2) + "\n"
    if args.write:
        CASES.write_text(data)
    elif CASES.read_text() != data:
        raise SystemExit("形式モデルと実装の再生ケースが一致しません。")
    print(f"Quintの{len(ACTORS) * len(STAGES) * len(CONDITIONS)}判定を照合しました。")
