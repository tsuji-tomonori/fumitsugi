"""規程判定。

入出力：必須条件と観測事実を受け取り、適合・不適合・根拠不足の判定を返す。
副作用：外部への読み書きは行わない。
"""

from enum import StrEnum


class Verdict(StrEnum):
    PASS = "OK"
    FAIL = "NG"
    UNKNOWN = "根拠不足"


def decide(required: list[str], facts: dict[str, bool]) -> Verdict:
    observations = [facts.get(key) for key in required]
    if any(value is False for value in observations):
        return Verdict.FAIL
    if observations and all(value is True for value in observations):
        return Verdict.PASS
    return Verdict.UNKNOWN
