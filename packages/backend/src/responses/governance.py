from packages.backend.src.responses.common import Output
from packages.backend.src.schemas import OrganizationChange


class Identity(Output):
    subject: str
    auditor: bool
    admin: bool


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


class PendingRoute(Output):
    steps: list[str]
    status: str


class ApprovalPreview(Output):
    document: str
    applicant: str
    sequence: int
    saved: PreviewRoute
    candidate: PreviewRoute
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


class VisibleGroup(GroupSummary):
    is_member: bool
    can_list_members: bool


class Stage(Output):
    label: str
    status: str
    actor: str | None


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
    stages: list[Stage]


class ChangeImpact(Output):
    receipt: str
    generation: int
    groups: list[str]
    documents: list[str]
    references: int


class ChangeAudit(Output):
    id: str
    actor: str
    time: str
    impact: ChangeImpact
    command: OrganizationChange


class OwnProfile(Profile):
    generation: int
