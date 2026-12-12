"""同じ操作列・期待状態をQuintと実装の双方で再生する。"""

import subprocess
import tempfile
from pathlib import Path
from typing import Literal, NamedTuple

MODEL = Path("tests/formal/publication.qnt")


class Step(NamedTuple):
    operation: Literal["save0", "save2", "approve", "reject"]
    published: int
    draft: int
    votes: int


CASES = {
    "twoStages": (
        Step("save0", 1, 0, 0),
        Step("save2", 1, 2, 0),
        Step("approve", 1, 2, 1),
        Step("approve", 2, 0, 0),
    ),
    "rejectRetry": (
        Step("save0", 1, 0, 0),
        Step("save2", 1, 2, 0),
        Step("approve", 1, 2, 1),
        Step("reject", 1, 0, 0),
        Step("save2", 1, 3, 0),
        Step("approve", 1, 3, 1),
        Step("approve", 3, 0, 0),
    ),
    "replace": (
        Step("save2", 0, 1, 0),
        Step("approve", 0, 1, 1),
        Step("save2", 0, 2, 0),
        Step("approve", 0, 2, 1),
    ),
}


def verify_steps(name, executed):
    if tuple(executed) != CASES[name]:
        raise ValueError("操作順・観測結果の重複または欠落です。")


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
    source = replay_model(MODEL.read_text(), CASES)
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
