import base64
from typing import Annotated, Literal

from pydantic import BaseModel, BeforeValidator, ConfigDict, Field, StrictBool, StringConstraints, model_validator

from packages.backend.src.spreadsheet import Workbook, validate_sections

Text = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1, max_length=200, pattern=r"\S"),
    Field(json_schema_extra={"x-strip-whitespace": True}),
]
DocumentKey = Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{32}$")]
Keys = Annotated[list[Text], Field(max_length=32)]
PERSONAL_DRAFT_TEXT_MAX_BYTES = 50_000
CUSTOM_METADATA_KEY_MAX = 63
CUSTOM_METADATA_KEY = rf"[a-z][a-z0-9-]{{0,{CUSTOM_METADATA_KEY_MAX - 1}}}"


def require_json_number(value: object) -> object:
    if type(value) not in (int, float):
        raise ValueError("JSONの数値で整数を指定してください。")
    return value


# JSON Schema の integer は数値の積分値。Pydantic の整数変換は維持し、
# 数値文字列・真偽値を含む非数値型を事前に拒否する。
JsonInteger = Annotated[int, BeforeValidator(require_json_number)]


class Input(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Invitation(Input):
    email: Annotated[
        str,
        StringConstraints(strip_whitespace=True, max_length=254, pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$"),
        Field(json_schema_extra={"x-strip-whitespace": True}),
    ]
    name: Text
    display_name: Text


class MetadataField(Input):
    label: Text
    visibility: Literal["全員", "所属者", "所属者と上長"]
    expected: JsonInteger = 0


StageId = Annotated[str, StringConstraints(pattern=r"^[A-Za-z0-9_-]{1,24}$")]
StoredStage = Annotated[str, StringConstraints(pattern=r"^stage:", max_length=16384)]
PlanStage = Annotated[str, StringConstraints(pattern=r"^plan:", max_length=16384)]


class ApprovalStage(Input):
    id: StageId
    assignee: Text
    after: Annotated[list[StageId], Field(max_length=32)] = []
    when_any: Keys = []
    unless_any: Keys = []


RouteEntries = Annotated[list[Text | ApprovalStage | StoredStage], Field(max_length=32)]


class RouteSettings(Input):
    auto_values: Keys = []
    steps: RouteEntries = []
    access_steps: RouteEntries = []
    expected: JsonInteger = 0


def _text_for_action(action, field):
    return {
        "if": {"properties": {"action": {"const": action}}, "required": ["action"]},
        "then": {"properties": {field: {"type": "string"}}, "required": [field]},
        "else": {"properties": {field: {"type": "null"}}},
    }


class OrganizationChange(Input):
    model_config = ConfigDict(json_schema_extra=_text_for_action("移管", "parent"))
    action: Literal["移管", "削除", "付与", "剥奪", "利用停止"]
    target: Text
    parent: Text | None = None

    @model_validator(mode="after")
    def require_destination(self):
        if (self.action == "移管") != (self.parent is not None):
            raise ValueError("移管するときだけ移管先を指定してください。")
        return self


class ConfirmChange(Input):
    change: OrganizationChange
    receipt: Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{64}$")]


class Group(RouteSettings):
    aliases: Keys = []
    keywords: Keys = []
    exclusions: Keys = []
    name: Text
    kind: Text
    parent: Text | None = None
    leaders: Annotated[list[Text], Field(min_length=1, max_length=64)]
    members: Annotated[list[Text], Field(max_length=1000)] = []
    viewers: Keys = []


class Document(RouteSettings):
    request_access: StrictBool = False
    project: Text
    viewers: Keys = []


class ApprovalPreview(Input):
    applicant: Text
    settings: Document


class Section(Input):
    heading: Text
    text: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=0, max_length=8000),
        Field(json_schema_extra={"x-strip-whitespace": True}),
    ]


AttachmentName = Annotated[str, StringConstraints(pattern=r"^[^/\\\x00-\x1f]{1,100}$")]


class Attachment(Input):
    name: AttachmentName
    data: Annotated[str, Field(max_length=700000, json_schema_extra={"contentEncoding": "base64"})]


def check_attachments(files):
    if len({a.name for a in files}) != len(files):
        raise ValueError("添付名が重複しています。")
    if sum(len(base64.b64decode(a.data, validate=True)) for a in files) > 1000000:
        raise ValueError("添付の合計は1 MB以内にしてください。")


class Revision(Input):
    reason: Text | None = None
    model_config = ConfigDict(
        json_schema_extra={
            "x-text-max-bytes": 50000,
            "x-files-max-bytes": 1000000,
            "x-unique-attachment-names": True,
        }
    )
    metadata: Keys | None = None
    title: Text
    expected: JsonInteger
    sections: Annotated[list[Section], Field(min_length=1, max_length=50)]
    expected_route: Annotated[list[Text | PlanStage], Field(max_length=320)] | None = None
    spreadsheet: Workbook | None = None
    attachments: Annotated[list[Attachment], Field(max_length=5)] = []
    cover_attachment: AttachmentName | None = Field(
        default=None, description="この版の静止PNG添付のファイル名。指定しない場合はカバーを表示しません。"
    )

    @model_validator(mode="after")
    def check_size(self):
        validate_sections(
            [s.model_dump() for s in self.sections],
            self.spreadsheet.model_dump() if self.spreadsheet is not None else None,
        )
        if sum(len(s.text.encode()) for s in self.sections) > 50000:
            raise ValueError("本文は50 KB以内にしてください。")
        check_attachments(self.attachments)
        return self


class Vote(Input):
    stage_id: Text | None = None
    expected: JsonInteger | None = None
    revision: Text
    accept: StrictBool
    reason: Text | None = None


class ExpectedGeneration(Input):
    expected: JsonInteger


class AccessVote(ExpectedGeneration):
    stage_id: Text | None = None
    accept: StrictBool
    reason: Text | None = None


class Query(Input):
    query: Text


class AnswerQuery(Query):
    document: DocumentKey | None = None


class Rule(Input):
    project: Text
    title: Text
    checks: Annotated[
        list[Text],
        Field(
            min_length=1, max_length=24, json_schema_extra={"uniqueItems": True, "x-distinct-after-strip": True}
        ),
    ]

    @model_validator(mode="after")
    def distinct(self):
        if len(set(self.checks)) != len(self.checks):
            raise ValueError("観点は一度ずつ指定してください。")
        return self


class Fact(Input):
    check: Text
    document: Text
    revision: Text
    section: Annotated[int, Field(ge=1), BeforeValidator(require_json_number)]
    quote: Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=1500, pattern=r"\S"),
        Field(json_schema_extra={"x-strip-whitespace": True}),
    ]
    holds: StrictBool


class Evaluation(Input):
    facts: Annotated[list[Fact], Field(max_length=24)]


class InquiryAction(ExpectedGeneration):
    model_config = ConfigDict(json_schema_extra=_text_for_action("回答", "answer"))
    action: Literal["引受", "引継", "回答", "確認"]
    answer: Text | None = None

    @model_validator(mode="after")
    def fields(self):
        if (self.action == "回答") != (self.answer is not None):
            raise ValueError("回答時だけ回答本文を指定してください。")
        return self


class ShelfChange(Input):
    action: Literal["追加", "解除", "履歴から削除"]
    revision: Text


class Bulletin(Input):
    target: Text
    title: Text
    nonce: Text
    receipt: Text | None = None


class ProfileUpdate(ExpectedGeneration):
    name: Text
    display_name: Text


class PersonalDraft(Input):
    model_config = ConfigDict(
        json_schema_extra={
            "x-text-max-bytes": PERSONAL_DRAFT_TEXT_MAX_BYTES,
            "x-files-max-bytes": 1000000,
            "x-unique-attachment-names": True,
        }
    )
    title: Text
    text: Annotated[str, StringConstraints(min_length=1, max_length=PERSONAL_DRAFT_TEXT_MAX_BYTES)]
    reason: Text | None = None
    expected: JsonInteger
    generation: JsonInteger
    retry_id: Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{32}$")] | None = None
    spreadsheet: Workbook | None = None
    attachments: Annotated[list[Attachment], Field(max_length=5)] | None = None
    metadata: Keys | None = None
    cover_attachment: AttachmentName | None = None

    @model_validator(mode="after")
    def check_size(self):
        if len(self.text.encode()) > PERSONAL_DRAFT_TEXT_MAX_BYTES:
            raise ValueError("本文は50 KB以内にしてください。")
        if self.attachments is not None:
            check_attachments(self.attachments)
        return self


class PublicationControl(ExpectedGeneration):
    action: Literal["掲載停止", "再公開", "受付停止", "受付再開"]
