"""実DBと公開モデルが同じ順で確認する中断境界。"""

from typing import NamedTuple


class Step(NamedTuple):
    operation: str
    published: int
    draft: int
    queued: int
    indexed: int


STEPS = (
    Step("body", 0, 0, 0, 0),
    Step("rev", 0, 0, 0, 0),
    Step("save", 0, 1, 0, 0),
    Step("outbox", 0, 1, 0, 0),
    Step("doc", 0, 1, 0, 0),
    Step("approve", 1, 0, 1, 0),
    Step("timeout", 1, 0, 1, 0),
    Step("index", 1, 0, 1, 0),
    Step("notice", 1, 0, 1, 0),
    Step("deliver", 1, 0, 0, 1),
    Step("duplicate", 1, 0, 0, 1),
)


def trace():
    run = "run recoveryReplayTest = init"
    for step in STEPS:
        action = {"save": "save(1)", "approve": "approve", "deliver": "deliver"}.get(step.operation, "interrupt")
        run += f".then({action}).expect(state.published == {step.published} and state.draft == {step.draft} and state.queued == {step.queued} and state.indexed == {step.indexed})"
    return run
