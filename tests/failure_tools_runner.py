"""既存の障害配信模擬検査器の実位置と実測受領を封印する。"""

import argparse
import json
import os
import sys
from hashlib import sha256
from pathlib import Path

SOURCE = "packages/tools/testing/failure_delivery.py"
RUNNER = "tests/failure_tools_runner.py"
SHARED = "tests/synthetic_tools_runner.py"
REPORT = "failure-delivery-coverage.json"


def collect(directory, architecture, evidence):
    from packages.tools.ci.provenance import identity
    from packages.tools.testing.coverage_gate import verify_failure_tools
    from tests.synthetic_tools_runner import combine_positions

    root = Path.cwd().resolve()
    coverage = combine_positions(directory, architecture, SOURCE)
    sources = (SOURCE, SOURCE + ".lock", RUNNER, SHARED)
    originals = ("failure-delivery.json", "synthetic-lifecycle-template.json")
    record = {
        "source": identity(),
        "attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]),
        "sources": {name: sha256((root / name).read_bytes()).hexdigest() for name in sources},
        "receipts": {name: sha256((evidence / name).read_bytes()).hexdigest() for name in originals},
        "coverage": coverage,
    }
    counts = verify_failure_tools(root, evidence, record, record["source"], record["attempt"])
    (evidence / REPORT).write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n")
    print("合成障害配信検査器の独立位置と実Moto原本:", counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare", type=Path)
    parser.add_argument("--collect", type=Path)
    parser.add_argument("--architecture", type=Path)
    parser.add_argument("--evidence", type=Path)
    parser.add_argument("--verify", type=Path)
    parser.add_argument("--check-attempt", type=int)
    args = parser.parse_args()
    sys.path.insert(0, str(Path.cwd()))
    if args.prepare is not None:
        from tests.synthetic_tools_runner import prepare

        prepare(args.prepare, SOURCE)
    elif args.collect is not None:
        collect(args.collect, args.architecture, args.evidence)
    elif args.verify is not None:
        from packages.tools.ci.provenance import identity
        from packages.tools.testing.coverage_gate import verify_failure_tools

        verify_failure_tools(
            Path.cwd(), args.verify, json.loads((args.verify / REPORT).read_text()), identity(), args.check_attempt
        )
        print("同じ実Moto障害配送記録と独立測定を照合済み")
    else:
        parser.error("prepare, collect or verify is required")
