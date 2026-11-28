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
