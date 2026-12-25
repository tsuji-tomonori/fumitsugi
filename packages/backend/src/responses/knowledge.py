from typing import Literal

from packages.backend.src.responses.common import Output


class NativeCitation(Output):
    kind: Literal["cell", "pivot", "chart"]
    table: str
    sheet: str
    range: str | None = None
    source_range: str | None = None
    source_sheet: str | None = None
    source_sheet_name: str | None = None
    row: int
    column: int
    target: str | None = None


class Citation(Output):
    document: str
    revision: str
    number: int
    title: str
    section: int
    heading: str
    text: str
    native: NativeCitation | None = None


class Answer(Output):
    request_id: str
    inquiry_proof: str
    answer: str
    citations: list[Citation]
    status: Literal["引用", "根拠不足"]


class RuleRecord(Output):
    id: str
    project: str
    title: str
    checks: list[str]
    author: str
    approved_by: str | None


class ReviewTrace(Output):
    criterion_id: str
    check: str
    evidence: dict | None


class ReviewRecord(Output):
    id: str
    rule: str
    reviewer: str
    time: str
    trace: list[ReviewTrace]
    project: str
    verdict: Literal["OK", "NG", "根拠不足"]
