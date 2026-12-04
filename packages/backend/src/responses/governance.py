from packages.backend.src.responses.common import Output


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


class GroupSummary(Output):
    id: str
    kind: str
    name: str


class GroupRecord(GroupSummary):
    generation: int
    leaders: list[str]
    members: list[str]


class VisibleGroup(GroupSummary):
    is_member: bool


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
    title: str
    can_revoke: bool
    can_vote: bool
    stages: list[Stage]
