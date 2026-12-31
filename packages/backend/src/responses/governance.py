from typing import Annotated, Literal

from pydantic import ConfigDict, Field, StringConstraints, model_validator

from packages.backend.src.responses.common import Output
from packages.backend.src.schemas import OrganizationChange


class Identity(Output):
    subject: str
    display_name: str | None = Field(default=None, exclude_if=lambda value: value is None)
    auditor: bool
    admin: bool
    approval_graph_enabled: bool | None = None
    native_spreadsheets: bool | None = Field(default=None, exclude_if=lambda value: value is None)
    catalog_paging: Literal[True] | None = Field(default=None, exclude_if=lambda value: value is None)
    catalog_views: Literal[True] | None = Field(default=None, exclude_if=lambda value: value is None)


class FieldDefinition(Output):
    id: str
    label: str
    visibility: str
    generation: int


class Policy(Output):
    id: str
    steps: list[str]
    access_steps: list[str]
    generation: int


class PreviewRoute(Output):
    publication: list[str]
    access: list[str]
    audience: bool
    editor: bool
    requires_access: bool


class ResolvedStage(Output):
    id: str
    assignee: str
    after: list[str]


class GraphPreviewRoute(PreviewRoute):
    publication_graph: list[ResolvedStage]
    access_graph: list[ResolvedStage]
    publication_blocked: list[str]
    access_blocked: list[str]


class PendingRoute(Output):
    steps: list[str]
    status: str


class ApprovalPreview(Output):
    document: str
    applicant: str
    sequence: int
    saved: GraphPreviewRoute | PreviewRoute
    candidate: GraphPreviewRoute | PreviewRoute
    pending_publication: PendingRoute | None
    pending_access: PendingRoute | None


class GroupSummary(Output):
    id: str
    kind: str
    name: str


class GroupRecord(GroupSummary):
    generation: int
    leaders: list[str]
    members: list[str]


class Profile(Output):
    id: str
    name: str
    display_name: str


class Membership(Output):
    subject: str
    name: str | None
    display_name: str | None
    source: str
    group: str
    membership: str
    role: str
    status: Literal["有効", "利用停止"] = "有効"


class VisibleGroup(GroupSummary):
    is_member: bool
    can_list_members: bool


class Stage(Output):
    label: str
    status: str
    actor: str | None


class GraphStageProgress(Stage):
    id: str
    after: list[str]
    can_vote: bool


class AccessRequest(Output):
    id: str
    document: str
    author: str
    steps: list[str]
    votes: list[str]
    generation: int
    status: str


class AccessTask(AccessRequest):
    task_kind: str
    assignee: str | None
    next_action: str
    title: str
    can_revoke: bool
    can_vote: bool
    stages: list[GraphStageProgress | Stage]


class ChangeImpact(Output):
    receipt: str
    generation: int
    groups: list[str]
    documents: list[str]
    references: int
    sole: list[str] | None = Field(default=None, exclude_if=lambda value: value is None)
    tickets: list[str] | None = Field(default=None, exclude_if=lambda value: value is None)
    pending: list[str] | None = Field(default=None, exclude_if=lambda value: value is None)
    reviews: list[str] | None = Field(default=None, exclude_if=lambda value: value is None)
    grants: list[str] | None = Field(default=None, exclude_if=lambda value: value is None)
    admin_possible: list[str] | None = Field(default=None, exclude_if=lambda value: value is None)
    admin_retained: str | None = Field(default=None, exclude_if=lambda value: value is None)
    basis: str | None = Field(default=None, exclude_if=lambda value: value is None)
    profile_generation: int | None = Field(default=None, exclude_if=lambda value: value is None)


class ChangeAudit(Output):
    id: str
    actor: str
    time: str
    impact: ChangeImpact
    command: OrganizationChange


class OwnProfile(Profile):
    generation: int


class OwnProfileContact(OwnProfile):
    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "oneOf": [
                {"not": {"anyOf": [{"required": ["contact_status"]}, {"required": ["verified_contact"]}]}},
                {
                    "required": ["contact_status"],
                    "properties": {"contact_status": {"const": "未確認"}},
                    "not": {"required": ["verified_contact"]},
                },
                {
                    "required": ["contact_status", "verified_contact"],
                    "properties": {
                        "contact_status": {"const": "確認済み"},
                        "verified_contact": {"type": "string"},
                    },
                },
            ],
        },
    )
    contact_status: Literal["確認済み", "未確認"] | None = Field(
        default=None, exclude_if=lambda value: value is None
    )
    verified_contact: (
        Annotated[str, StringConstraints(max_length=254, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")] | None
    ) = Field(default=None, exclude_if=lambda value: value is None)

    @model_validator(mode="after")
    def contact_matches_status(self):
        if (self.verified_contact is not None) != (self.contact_status == "確認済み"):
            raise ValueError("確認済みの連絡先と確認状態が一致しません。")
        return self
