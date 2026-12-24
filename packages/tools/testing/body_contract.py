"""本文入力の独立な正常形と境界例。業務上の存在確認は個別の正常系で検査する。"""

import hashlib
import json
from copy import deepcopy
from typing import NamedTuple

from packages.tools.testing.request_contract import ROUTES

GROUP = {"name": "合成", "kind": "部署", "leaders": ["contract"]}
DOC = {"project": "a" * 32}
CHANGE = {"action": "削除", "target": "a" * 32}
FILE = {"name": "file.txt", "data": "YWJj"}
SECTION = {"heading": "節", "text": "本文"}
FACT = {"check": "項目", "document": "a" * 32, "revision": "b" * 32, "section": 1, "quote": "本文", "holds": True}
STAGE = {"id": "s1", "assignee": "admin"}
SAMPLES = {
    "ProfileUpdate": {"expected": 0, "name": "氏名", "display_name": "表示名"},
    "MetadataField": {"label": "属性", "visibility": "全員"},
    "RouteSettings": {},
    "AccessVote": {"expected": 0, "accept": True},
    "ExpectedGeneration": {"expected": 0},
    "Group": GROUP,
    "OrganizationChange": CHANGE,
    "ConfirmChange": {"change": CHANGE, "receipt": "a" * 64},
    "Invitation": {"email": "synthetic@example.invalid", "name": "氏名", "display_name": "表示名"},
    "Document": DOC,
    "ApprovalPreview-Input": {"applicant": "contract", "settings": DOC},
    "ShelfChange": {"action": "追加", "revision": "b" * 32},
    "Revision": {"title": "題名", "expected": 0, "sections": [SECTION]},
    "Vote": {"revision": "b" * 32, "accept": True},
    "InquiryAction": {"expected": 0, "action": "引受"},
    "Query": {"query": "検索"},
    "AnswerQuery": {"query": "質問"},
    "PersonalDraft": {"title": "題名", "text": "本文", "expected": 0, "generation": 0},
    "PublicationControl": {"expected": 0, "action": "掲載停止"},
    "Bulletin": {"target": "a" * 32, "title": "題名", "nonce": "合成"},
    "Rule": {"project": "a" * 32, "title": "規程", "checks": ["観点"]},
    "Evaluation": {"facts": [FACT]},
}

# 文字列、整数、真偽、配列、列挙、形式を独立に固定。required は正常形のキーから取り出す。
# 同じ入力モデルを共有するHTTP操作にも別々の実HTTPを行う。
ROUTE_FIELDS = {
    "auto_values": "keys",
    "steps": "stages",
    "access_steps": "stages",
    "expected": "integer",
}
DOC_FIELDS = ROUTE_FIELDS | {"project": "text", "request_access": "boolean", "viewers": "keys"}
VOTE_FIELDS = {"expected": "integer", "stage_id": "text", "accept": "boolean", "reason": "text"}
FORM_FIELDS = {
    "ProfileUpdate": {"expected": "integer", "name": "text", "display_name": "text"},
    "MetadataField": {"label": "text", "visibility": "enum", "expected": "integer"},
    "RouteSettings": ROUTE_FIELDS,
    "AccessVote": VOTE_FIELDS,
    "ExpectedGeneration": {"expected": "integer"},
    "Group": ROUTE_FIELDS
    | {
        "name": "text",
        "kind": "text",
        "parent": "text",
        "aliases": "keys",
        "keywords": "keys",
        "exclusions": "keys",
        "leaders": "leaders",
        "members": "members",
        "viewers": "keys",
    },
    "OrganizationChange": {"action": "enum", "target": "text", "parent": "text"},
    "ConfirmChange": {"change": "object", "receipt": "hex"},
    "Invitation": {"email": "email", "name": "text", "display_name": "text"},
    "Document": DOC_FIELDS,
    "ApprovalPreview-Input": {"applicant": "text", "settings": "object"},
    "ShelfChange": {"action": "enum", "revision": "text"},
    "Revision": {
        "title": "text",
        "expected": "integer",
        "reason": "text",
        "metadata": "keys",
        "sections": "sections",
        "expected_route": "plan",
        "spreadsheet": "object",
        "attachments": "attachments",
        "cover_attachment": "filename",
    },
    "Vote": VOTE_FIELDS | {"revision": "text"},
    "InquiryAction": {"expected": "integer", "action": "enum", "answer": "text"},
    "Query": {"query": "text"},
    "AnswerQuery": {"query": "text", "document": "hex"},
    "PersonalDraft": {
        "title": "text",
        "text": "drafttext",
        "expected": "integer",
        "generation": "integer",
        "reason": "text",
        "spreadsheet": "object",
        "attachments": "attachments",
        "metadata": "keys",
        "cover_attachment": "filename",
    },
    "PublicationControl": {"expected": "integer", "action": "enum"},
    "Bulletin": {"target": "text", "title": "text", "nonce": "text", "receipt": "text"},
    "Rule": {"project": "text", "title": "text", "checks": "checks"},
    "Evaluation": {"facts": "facts"},
}


class Invalid(NamedTuple):
    label: str
    value: object
    error: str
    suffix: tuple = ()


def list_errors(maximum, item, *, minimum=False):
    return (
        Invalid("count-over", [item] * (maximum + 1), "too_long"),
        *((Invalid("empty", [], "too_short"),) if minimum else ()),
        Invalid("non-array", "invalid", "list_type"),
    )


def string_errors(maximum, *, allow_empty=False, strip=True):
    return (
        *((Invalid("empty", "", "string_too_short"),) if not allow_empty else ()),
        *((Invalid("blank", " \t\n", "string_too_short"),) if strip and not allow_empty else ()),
        Invalid("length-over", "字" * (maximum + 1), "string_too_long"),
        Invalid("non-string", {"unexpected": True}, "string_type"),
    )


def nested(label, value, error, *suffix):
    return Invalid(label, value, error, suffix)


ERRORS = {
    "text": string_errors(200),
    "drafttext": string_errors(50000, strip=False),
    "integer": (Invalid("non-integer", "invalid", "int_parsing"),),
    "boolean": (Invalid("non-boolean", "invalid", "bool_parsing"),),
    "enum": (Invalid("unknown-choice", "invalid", "literal_error"),),
    "object": (Invalid("non-object", "invalid", "model_attributes_type"),),
    "hex": (Invalid("malformed", "invalid", "string_pattern_mismatch"),),
    "email": (
        Invalid("malformed", "not-an-address", "string_pattern_mismatch"),
        Invalid("length-over", "a" * 253 + "@x.y", "string_too_long"),
    ),
    "filename": (Invalid("malformed", "../file.txt", "string_pattern_mismatch"),),
    "keys": list_errors(32, "item")
    + (
        nested("item-length-over", ["字" * 201], "string_too_long", 0),
        nested("item-blank", [" "], "string_too_short", 0),
    ),
    "stages": list_errors(32, "admin")
    + (
        nested("stage-id", [STAGE | {"id": "a" * 25}], "string_pattern_mismatch", 0, "ApprovalStage", "id"),
        nested(
            "stage-assignee", [STAGE | {"assignee": "字" * 201}], "string_too_long", 0, "ApprovalStage", "assignee"
        ),
        nested(
            "stage-condition", [STAGE | {"when_any": ["item"] * 33}], "too_long", 0, "ApprovalStage", "when_any"
        ),
        nested("stage-predecessor", [STAGE | {"after": ["item"] * 33}], "too_long", 0, "ApprovalStage", "after"),
    ),
    "leaders": list_errors(64, "contract", minimum=True)
    + (nested("item-length-over", ["字" * 201], "string_too_long", 0),),
    "members": list_errors(1000, "contract") + (nested("item-length-over", ["字" * 201], "string_too_long", 0),),
    "plan": list_errors(320, "admin"),
    "checks": list_errors(24, "item", minimum=True)
    + (nested("item-length-over", ["字" * 201], "string_too_long", 0),),
    "sections": list_errors(50, SECTION, minimum=True)
    + (
        nested("heading-over", [SECTION | {"heading": "字" * 201}], "string_too_long", 0, "heading"),
        nested("text-over", [SECTION | {"text": "a" * 8001}], "string_too_long", 0, "text"),
    ),
    "attachments": list_errors(5, FILE)
    + (nested("file-path", [FILE | {"name": "../file.txt"}], "string_pattern_mismatch", 0, "name"),),
    "facts": list_errors(24, FACT)
    + (
        nested("section-min", [FACT | {"section": 0}], "greater_than_equal", 0, "section"),
        nested("quote-over", [FACT | {"quote": "字" * 1501}], "string_too_long", 0, "quote"),
        nested("holds-type", [FACT | {"holds": "invalid"}], "bool_parsing", 0, "holds"),
    ),
}


class BodyCase(NamedTuple):
    method: str
    path: str
    model: str
    field: str
    invalid: Invalid

    @property
    def key(self):
        return f"{self.method}-{self.path}-{self.field}-{self.invalid.label}"

    @property
    def location(self):
        return ["body", self.field, *self.invalid.suffix]

    def body(self):
        data = deepcopy(SAMPLES[self.model])
        if self.invalid.label == "required":
            del data[self.field]
        else:
            data[self.field] = deepcopy(self.invalid.value)
        return data


CASES = tuple(
    BodyCase(method, path, model, name, failure)
    for method, path, model in ROUTES
    if model is not None
    for name, kind in FORM_FIELDS[model].items()
    for failure in (
        *((Invalid("required", None, "missing"),) if name in SAMPLES[model] else ()),
        *ERRORS[kind],
    )
)


def reachable_schemas(schemas):
    names = set(SAMPLES)

    def references(node):
        if isinstance(node, dict):
            if "$ref" in node:
                yield node["$ref"].rsplit("/", 1)[-1]
            for value in node.values():
                yield from references(value)
        elif isinstance(node, list):
            for value in node:
                yield from references(value)

    pending = list(names)
    while pending:
        for name in references(schemas[pending.pop()]):
            if name not in names:
                pending.append(name)
                names.add(name)
    return names


def fingerprint(value):
    # property名のtitleやdescriptionも業務入力の一部になり得るため、削除しない。
    return hashlib.sha256(
        json.dumps(value, sort_keys=True, ensure_ascii=True, separators=(",", ":")).encode()
    ).hexdigest()


# 既存入力の業務契約を固定した値。スキーマだけ変更し、境界検査を据え置くことはできない。
SCHEMA_DIGESTS = {
    "AccessVote": "0548232cc8625f83a7bbfaf52830ee49a3f009155f51de0c0c4d3100b29a3765",
    "AnswerQuery": "bc0fa70d751e04b0ba0e9a5030c4f832b76ffaea7d0f732f1142edc77cebe890",
    "ApprovalPreview-Input": "6f292ab86a769c6715a1b398a0a6d032027f06a86e5fa8461c7d2f1431424d7c",
    "ApprovalStage": "b893bba4e3bb6299ce82a7687253c84dbf8f0f2567fb508826f56261d8dacd26",
    "Attachment": "816b2c6ddab635582c3e5fb6ce0894a600ad034b4e6f2fa253b9f50706449dd2",
    "Axis": "30004d460bfa9403b306471ca3e2bca974db24562ab1eec09366b07dbf362127",
    "Border": "81e7cd61515c62277c7b32cf1517c91b6cccbd6943e41e97d6d0a7d4dbda9478",
    "Bulletin": "326e952288e3bb2bdf70563aa0393ed79105edc53fdf19b7bbb7cd2351a095e8",
    "Cell": "6bdc2bb360a6d677cff94fee21e50fe069d9d56dc7bd42b14da70783c44a3c65",
    "Chart": "25271ebaa29969cca42022729dc4a456149d9e7873f75344390468b5b07e3d6b",
    "ConfirmChange": "5e504f8d90207289c1ebf0f0a0e687310449937150ea0283b3e8a22aacfdd5ee",
    "Document": "abf26dc8c78094b8c7ea2809302f4cd560bc4d31f5ff362b489241d1e99b88c9",
    "Evaluation": "78fe68564ebdea3f90af6c99616e98120c2c13c041bd1ab098831387817ce40d",
    "ExpectedGeneration": "f283da345502744dced197ba903cfba95b6092ca91676ba50dfbc906f16d19bc",
    "Fact": "1130c5b6ebd0bfe365a52f62098c93499489f397f1dbe2df187ea01ced3b311e",
    "Group": "ad7b525175e5e4e563bb7cc902c2725762d5964142f1e69b6ba6329786a99f87",
    "InquiryAction": "74a1b349119986fc1b422f2058e043d24bbac501dfe109e8bc3f5c7e6fdd5b39",
    "Invitation": "d93ae7e8fe8f02a95bdeae46f13206199c8a39dcca7312b51472dc01ce7ef436",
    "MetadataField": "d1e55b491745550fffdefdf44f3aa2775e7ad4d5f7014a79b669e717106545b7",
    "OrganizationChange": "090506d7e916b8f0dba83d073607ce7ed437be2a58c1587f08f5f6d9467dc949",
    "PersonalDraft": "8cca24daec4f9c5abdc7b7f5280e64ab70c3c655488ef41825084f3bac07c4cb",
    "Pivot": "bd9ba2d10dff9edd144842d68d500cf0b64d988ac17216be74f50c4f6a5700c5",
    "Placement": "1faae47d571a0ee45538b1957d1825e4b1ae5a8d258f82a6f1d46bce7985ae0e",
    "ProfileUpdate": "551c5005a8287b04597be4c73da3ca29629a76de98b23059bb78bc4098b1e7dd",
    "PublicationControl": "15cd4145231521164085181b6acdb9a580a6f1836bfa4a182694e343e3777ea4",
    "Query": "f2fb2567ba4f9bb4bcb30dd0c8073147dd5879703c88bfe23dfcb66adc7e9b21",
    "Range": "c3a147ec53bd8cc3b57c6df3c65ef5ee851753db969d478c0af37e9785f4c126",
    "Revision": "4770a10119e0a21df0248a5597dab147d3d23c0408342dd55cf980b2a317e434",
    "RouteSettings": "daba39f3ca67cb8d053c4dd6028764f376a5039607cdea3667b3038020fe8394",
    "Rule": "846a693a1bf1d44fb12dd7372073c22568577abeb0e936698e7431fca674fa82",
    "Section": "b4635d1ebe160a93aa49449eb74a45386f9a7a71e991c5dde2b1f0e9dc4aac2b",
    "Sheet": "9c3a2385dd1fa863cb617706635dbe50f557f76017b1b9ac5dd7e571101cfd17",
    "ShelfChange": "cd151cd23e545f53cc616e18dfdb4e881fbfc0a0396533dc1636eadc1b7ff067",
    "Style": "b9c0b8cfad80a29bc6d293fb2a96d70bda7d9967dbd58c1c4d02c9fbda0e0d86",
    "Table": "4ca1d14b6b724f9888a1f36ac4de52cd1baaadc02911d388ea03f831cd537d57",
    "Value": "9d29cb5de7f0a8d7f54df42d1fc60326b7c284d0586194079070d44103cf72db",
    "Vote": "e473b814a2f59ff43328c1c8c7909df199ae2cd6899cf107a079bb1c1ccac5a5",
    "Workbook": "21ec26009073ac1d8a7f646f2bd586cda9ece1f067bb37a100ef10dfda969e65",
}


def body_inventory(spec):
    schemas = spec["components"]["schemas"]
    if SAMPLES.keys() != FORM_FIELDS.keys() or SAMPLES.keys() != {model for _, _, model in ROUTES if model}:
        raise ValueError("入力モデルの母集団と検査台帳の差分があります。")
    for name, fields in FORM_FIELDS.items():
        schema = schemas[name]
        if (
            schema.get("additionalProperties") is not False
            or set(schema.get("required", [])) != SAMPLES[name].keys()
            or schema.get("properties", {}).keys() != fields.keys()
        ):
            raise ValueError(f"本文入力の必須項目・追加禁止・フィールドの差分: {name}")
    actual = {name: fingerprint(schemas[name]) for name in reachable_schemas(schemas)}
    if actual != SCHEMA_DIGESTS:
        changed = sorted(
            name for name in actual.keys() | SCHEMA_DIGESTS.keys() if actual.get(name) != SCHEMA_DIGESTS.get(name)
        )
        raise ValueError(f"本文入力スキーマの境界・型・既定値・組合せの差分: {changed}")
    return CASES
