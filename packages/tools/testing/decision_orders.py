"""Quintが許す競合の結果と監査件数をDB結合テストの期待値に結び付ける。"""

import json
import subprocess
import sys
from pathlib import Path


def check(binary):
    command = [binary, "repl", "-q", "-r", "tests/formal/decision_race.qnt::decision_race"]
    expression = "List(outcomes(true)._1, outcomes(false)._1)\nList(outcomes(true)._2, outcomes(false)._2)\n"
    result = subprocess.run(command, input=expression, text=True, capture_output=True, check=True)
    outcomes, counts = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
    if dict(zip(outcomes, counts, strict=True)) != json.loads(
        Path("tests/formal/decision-orders.json").read_text()
    ):
        raise ValueError("競合結果・監査件数の期待値がQuintと一致しません。")


if __name__ == "__main__":
    check(sys.argv[1])
