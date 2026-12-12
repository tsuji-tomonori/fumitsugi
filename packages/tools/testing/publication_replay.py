"""同じ操作列・期待状態をQuintと実装の双方で再生する。"""

import json
import subprocess
import tempfile
from pathlib import Path

MODEL = Path("tests/formal/publication.qnt")
CASES = Path("tests/formal/publication-cases.json")


def replay_model(source, scenarios):
    from packages.tools.testing.interruptions import trace

    runs = [trace()]
    for name, steps in scenarios.items():
        run = f"run {name}ReplayTest = init"
        for op, published, draft, votes in steps:
            action = {"save0": "save(0)", "save2": "save(2)", "approve": "approve", "reject": "reject"}[op]
            run += f".then({action}).expect(state.published == {published} and state.draft == {draft} and state.votes == {votes})"
        runs.append(run)
    body, end = source.rstrip().rsplit("}", 1)
    if end:
        raise ValueError("モデルの終端が不正です。")
    return body + "\n" + "\n".join(runs) + "\n}\n"


def main():
    source = replay_model(MODEL.read_text(), json.loads(CASES.read_text()))
    command = ["npx", "--yes", "--package", "@informalsystems/quint@0.29.1", "quint", "test"]
    with tempfile.TemporaryDirectory() as temp:
        model = Path(temp) / MODEL.name
        model.write_text(source)
        subprocess.run([*command, str(model)], check=True, timeout=180)
        guard = "state.votes + 1 == state.required"
        if source.count(guard) != 1:
            raise ValueError("承認ガードが一意ではありません。")
        model.write_text(source.replace(guard, "true"))
        run = subprocess.run([*command, str(model)], capture_output=True, text=True, timeout=180)
        print(run.stdout, run.stderr)
        if run.returncode != 1 or "twoStagesReplayTest" not in run.stdout or "failed" not in run.stdout:
            raise ValueError("早期公開の変異をモデルの再生で検出できません。")


if __name__ == "__main__":
    main()
