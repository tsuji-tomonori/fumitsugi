from typing import Literal

from pydantic import Field, JsonValue

from packages.backend.src.responses.common import Output
from packages.backend.src.spreadsheet import Workbook


class DocumentRecord(Output):
    id: str
    project: str
    owner: str
    published: str | None
    draft: str | None
    sequence: int
    steps: list[str]
    viewers: list[str]


class NewDocument(DocumentRecord):
    publication_plan: list[str]


class DocumentSummary(Output):
    id: str
    title: str
    revision: str | None
    metadata: dict[str, str]
    requires_request: bool
    can_view_metrics: bool
    pending: bool
    sequence: int


class PermittedVersion(Output):
    id: str
    revision: str
    project: str | None
    metadata: list[str]


class CatalogPage(Output):
    number: int
    total: int
    rows: list[DocumentSummary]
    spaces: list[str]
    work: bool
    metrics: bool
    permitted: list[PermittedVersion]
    pending_total: int | None = Field(default=None, exclude_if=lambda value: value is None)


class SectionContent(Output):
    heading: str
    text: str


class AttachmentDetails(Output):
    name: str
    media_type: str
    size: int


class CoverImage(Output):
    name: str
    media_type: Literal["image/png"]
    size: int
    width: int
    height: int


class TextChange(Output):
    removed: list[str]
    added: list[str]


class NativeChange(Output):
    kind: str
    target: str
    before: JsonValue
    after: JsonValue


class PublicationComparison(Output):
    base: str | None
    base_number: int | None
    proposed: str
    reason: str | None
    changes: list[TextChange]
    spreadsheet_changes: list[NativeChange]


class DocumentVersion(Output):
    id: str
    document: str
    title: str
    author: str
    created: str
    published_on: str | None = None
    edit_project: str | None = Field(default=None, exclude_if=lambda value: value is None)
    number: int
    status: str
    sections: list[SectionContent]
    spreadsheet: Workbook | None = Field(default=None, exclude_if=lambda value: value is None)
    publication_comparison: PublicationComparison | None = Field(
        default=None, exclude_if=lambda value: value is None
    )
    attachments: list[str]
    attachment_details: list[AttachmentDetails]
    cover: CoverImage | None = None
    metadata: dict[str, str]


class Metrics(Output):
    views: int
    readers: int
    citations: int


class AuditEvent(Output):
    id: str
    time: str
    actor: str
    kind: str
    document: str
    revision: str | None


class Activity(Output):
    time: str
    kind: str
    trace: str | None


class Inquiry(Output):
    id: str
    reporter: str
    time: str
    trace: str
    status: str


class InquiryThread(Inquiry):
    generation: int
    assignee: str | None
    answer: str | None
    history: list[dict[str, str]]
    actions: list[str]


class Favorite(Output):
    favorite: bool


class BulletinPreview(Output):
    target: str
    kind: str
    count: int
    title: str
    receipt: str
    sent: bool


class Message(Output):
    id: str
    kind: str
    title: str
    action: bool
    target: str | None
    read: bool


class Feed(Output):
    items: list[Message]
    unread: int
    pending: int


class Usage(Metrics):
    document: str
    title: str
    audience: int
    arrivals: int


class AuditDecision(Output):
    id: str
    actor: str
    time: str
    result: str
    reason_recorded: bool


class ExportedEvent(AuditEvent):
    trace: str | None
    reason_recorded: bool | None = None
    decision: AuditDecision | None = None


class AuditPage(Output):
    rows: list[ExportedEvent]
    total: int
    page: int
    pages: int
    as_of: str
    snapshot: str


class DraftAttachment(Output):
    name: str
    data: str


class SavedDraft(Output):
    title: str
    text: str
    reason: str | None
    expected: int
    generation: int
    attachments: list[DraftAttachment] = []
    metadata: list[str] | None = None
    cover_attachment: str | None = None
    spreadsheet: Workbook | None = Field(default=None, exclude_if=lambda value: value is None)


class DraftLookup(Output):
    draft: SavedDraft | None


class ArchivedVersion(Output):
    id: str
    document: str
    title: str
    author: str
    created: str
    number: int
    sections: list[SectionContent]
    spreadsheet: Workbook | None = Field(default=None, exclude_if=lambda value: value is None)


class PublishedVersion(Output):
    id: str
    title: str
    number: int
    time: str
    current: bool
    reason: str | None
