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
    "OfficeCommand": {"action": "open"},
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
DOC_FIELDS = ROUTE_FIELDS | {"project": "text", "request_access": "strict_boolean", "viewers": "keys"}
VOTE_FIELDS = {"expected": "integer", "stage_id": "text", "accept": "strict_boolean", "reason": "text"}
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
    "ApprovalPreview-Input": {"applicant": "text", "settings": "document-settings"},
    "ShelfChange": {"action": "enum", "revision": "text"},
    "OfficeCommand": {
        "action": "enum",
        "generation": "integer",
        "revision": "retryhex",
        "retry_id": "retryhex",
        "source": "office-source",
        "change": "office-change",
        "sheet": "text",
        "area": "text",
        "format": "enum",
        "mode": "enum",
        "consent": "strict_boolean",
    },
    "Revision": {
        "office": "office-binding",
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
        "retry_id": "retryhex",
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


INTEGER_ERRORS = (
    Invalid("non-integer", "invalid", "value_error"),
    Invalid("numeric-string", "0", "value_error"),
    Invalid("boolean-true", True, "value_error"),
    Invalid("boolean-false", False, "value_error"),
    Invalid("fraction", 0.5, "int_from_float"),
    Invalid("object-integer", {}, "value_error"),
    Invalid("array-integer", [], "value_error"),
)


ERRORS = {
    "text": string_errors(200),
    "drafttext": string_errors(50000, strip=False),
    "integer": INTEGER_ERRORS,
    "strict_boolean": (Invalid("non-boolean", "invalid", "bool_type"),),
    "enum": (Invalid("unknown-choice", "invalid", "literal_error"),),
    "office-binding": (
        Invalid("non-object", "invalid", "dataclass_type"),
        nested("no-scope", {}, "missing", "area"),
        nested("bad-fingerprint", {"receipt": "a" * 63}, "string_pattern_mismatch", "receipt"),
        nested("consent-type", {"consent": 1}, "bool_type", "consent"),
        nested("bad-generation", {"generation": True}, "value_error", "generation"),
    ),
    "office-change": (
        Invalid("non-object", "invalid", "dataclass_type"),
        nested("empty-target", {"target": " "}, "string_too_short", "target"),
        nested("value-over", {"value": "字" * 32768}, "string_too_long", "value"),
        nested("options-over", {"options": {str(i): "x" for i in range(25)}}, "too_long", "options"),
        nested("option-over", {"options": {"rule": "x" * 8193}}, "string_too_long", "options", "rule"),
        nested("unexpected", {"unknown": "x"}, "unexpected_keyword_argument", "unknown"),
    ),
    "office-source": (
        Invalid("non-object", "invalid", "dataclass_type"),
        nested("bad-name", {"name": "../文書.docx"}, "string_pattern_mismatch", "name"),
        nested("bad-fingerprint", {"fingerprint": "G" * 64}, "string_pattern_mismatch", "fingerprint"),
        nested("source-type", {"data": True}, "string_type", "data"),
    ),
    "object": (Invalid("non-object", "invalid", "model_attributes_type"),),
    "document-settings": (Invalid("non-object", "invalid", "model_attributes_type"),)
    + tuple(
        nested("expected-" + item.label, DOC | {"expected": item.value}, item.error, "expected")
        for item in INTEGER_ERRORS
    ),
    "hex": (Invalid("malformed", "invalid", "string_pattern_mismatch"),),
    "retryhex": (
        Invalid("empty", "", "string_pattern_mismatch"),
        Invalid("malformed", "g" * 32, "string_pattern_mismatch"),
        Invalid("short", "a" * 31, "string_pattern_mismatch"),
        Invalid("long", "a" * 33, "string_pattern_mismatch"),
        Invalid("uppercase", "A" * 32, "string_pattern_mismatch"),
        Invalid("padded", " " + "a" * 32, "string_pattern_mismatch"),
        Invalid("non-string", {"unexpected": True}, "string_type"),
        Invalid("non-string-number", 1, "string_type"),
        Invalid("non-string-boolean", True, "string_type"),
    ),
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
        nested("holds-type", [FACT | {"holds": "invalid"}], "bool_type", 0, "holds"),
        *(
            nested("section-" + item.label, [FACT | {"section": item.value}], item.error, 0, "section")
            for item in INTEGER_ERRORS
        ),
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
    "OfficeBinding": "ee163e1d5f0cbc4b61f61103034b568b21dd82bb505a7f37ffb09893c77270d3",
    "OfficeChange": "f933c845917ff9bba078612409cec6cec8c96db49be50beee27969840ac22b7e",
    "OfficeCommand": "f532c6e42eec5ec64b09258091d1207d4a8c368550d972c3e1eb1a0fa30174de",
    "OfficeSource": "25184099a54a4ba23b4f3efcc025a82bdc51d850ad74657ac7c4d8ed4701ad15",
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
    "ChartPlacement": "1374fe6ec341802c0e5cf846cb2d28b420114325a9995c762b733fb97ca6472a",
    "ChartSeries": "e3c165c634e750ab3a6f15f68262a628ecfb9a9af5977233773a09e6689af3c0",
    "ChartView": "d82b096243789a3d906f6597ed235decd2c835613ea013ddb34f80226e64041c",
    "ConditionalRule": "7f2457c3769b76a647d167c8b95631561797430813edff190f30be29ebaadb57",
    "ConfirmChange": "5e504f8d90207289c1ebf0f0a0e687310449937150ea0283b3e8a22aacfdd5ee",
    "DataFilter": "b540cdbb6a6f76557823f8f8bdf35d78d0e93fdd5d2a51d4875ab01adf983ae5",
    "Document": "abf26dc8c78094b8c7ea2809302f4cd560bc4d31f5ff362b489241d1e99b88c9",
    "Evaluation": "78fe68564ebdea3f90af6c99616e98120c2c13c041bd1ab098831387817ce40d",
    "ExpectedGeneration": "f283da345502744dced197ba903cfba95b6092ca91676ba50dfbc906f16d19bc",
    "Fact": "1130c5b6ebd0bfe365a52f62098c93499489f397f1dbe2df187ea01ced3b311e",
    "Group": "ad7b525175e5e4e563bb7cc902c2725762d5964142f1e69b6ba6329786a99f87",
    "InquiryAction": "74a1b349119986fc1b422f2058e043d24bbac501dfe109e8bc3f5c7e6fdd5b39",
    "Invitation": "d93ae7e8fe8f02a95bdeae46f13206199c8a39dcca7312b51472dc01ce7ef436",
    "MetadataField": "d1e55b491745550fffdefdf44f3aa2775e7ad4d5f7014a79b669e717106545b7",
    "NamedDataTable": "6becbcb4c102c78f05678a4b7fed6590f553d6dc59f87abc3755b47ac5c9a409",
    "OrganizationChange": "090506d7e916b8f0dba83d073607ce7ed437be2a58c1587f08f5f6d9467dc949",
    "PersonalDraft": "23b44081a33d14ff96353518c4fd0e934f51912e19f7fb402b88c1dee6479b51",
    "Pivot": "bd9ba2d10dff9edd144842d68d500cf0b64d988ac17216be74f50c4f6a5700c5",
    "PivotAxis": "9ea239a9854b14489a343a87ebd4a072d377bd6ea6092c24d3de0666d36a5d94",
    "PivotDestination": "03e1e78ad0be810c25e5843852248c4cb7bedaf38356a2eb6266c7cef44488b1",
    "PivotValue": "d945096b567ab90aec2357c44af15d03dccc73776b9a729e9bc0148e6f73f8d1",
    "PivotView": "826865ddf928f872c091f9b8d6eca451e1e727d33ec2816854035f3557fdf37d",
    "Placement": "1faae47d571a0ee45538b1957d1825e4b1ae5a8d258f82a6f1d46bce7985ae0e",
    "ProfileUpdate": "551c5005a8287b04597be4c73da3ca29629a76de98b23059bb78bc4098b1e7dd",
    "Protection": "8d0e191b9cd13c41ce89b51723ab720ffb0b6bb3b440f3f005c7478dfe50bc81",
    "PublicationControl": "15cd4145231521164085181b6acdb9a580a6f1836bfa4a182694e343e3777ea4",
    "Query": "f2fb2567ba4f9bb4bcb30dd0c8073147dd5879703c88bfe23dfcb66adc7e9b21",
    "Range": "c3a147ec53bd8cc3b57c6df3c65ef5ee851753db969d478c0af37e9785f4c126",
    "Revision": "63d1cc0b4e8f8f68f7a82a8cbbea6342fbb42524e2ec9831bc5656d1f9118edf",
    "RouteSettings": "daba39f3ca67cb8d053c4dd6028764f376a5039607cdea3667b3038020fe8394",
    "Rule": "846a693a1bf1d44fb12dd7372073c22568577abeb0e936698e7431fca674fa82",
    "Section": "b4635d1ebe160a93aa49449eb74a45386f9a7a71e991c5dde2b1f0e9dc4aac2b",
    "Sheet": "7cc3ff4c70ceb42dd2b183c7aa80abfcafe371c7577aeed0629ec0d55b1900c7",
    "ShelfChange": "cd151cd23e545f53cc616e18dfdb4e881fbfc0a0396533dc1636eadc1b7ff067",
    "Style": "e17873a97669da3316c0bf79f7ea10f6f4b2e03375b1751b872175f98ade5de5",
    "Table": "c97fa7c30c51c4e47e3659208f7f5e5a067166ddc7af762b15c2f67a2820253e",
    "ValidationRule": "9cabdadcdeae6ae2b694d5cbffb00b059bf7e7577e4de53fe63487cdc4b1baf4",
    "Value": "a6b48c4486f15ee1f445d8f3325fa19afeaeeca26a8dce47c839b0be026b9834",
    "Vote": "e473b814a2f59ff43328c1c8c7909df199ae2cd6899cf107a079bb1c1ccac5a5",
    "Workbook": "9d387d19934b15e03a0bb926a6ac374a9ddc89227f4fce30ad9895b237f6ce3b",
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


# 表計算の各値の意味的制約と正規化後容量は、構造上のフィールド検査と別の実HTTP境界。
NATIVE_VALUE_ERRORS = {
    "text-type": {"kind": "text", "value": 1},
    "number-type": {"kind": "number", "value": "1"},
    "number-boolean": {"kind": "number", "value": True},
    "boolean-type": {"kind": "boolean", "value": 1},
    "blank-type": {"kind": "blank", "value": ""},
    "text-over": {"kind": "text", "value": "😀" * 8001},
    "error-over": {"kind": "error", "value": "字" * 8001},
    "number-upper": {"kind": "number", "value": 10**15 + 1},
    "number-lower": {"kind": "number", "value": -(10**15 + 1)},
    "time-invalid": {"kind": "time", "value": "24:00"},
    "datetime-invalid": {"kind": "datetime", "value": "2023-02-29T23:59"},
    "date-invalid": {"kind": "date", "value": "2023-02-29"},
}
NATIVE_STYLE_ERRORS = {
    "font-size-lower": {"font_size": 7},
    "font-size-upper": {"font_size": 41},
    "font-size-type": {"font_size": True},
    "orientation-invalid": {"orientation": "unsupported"},
}
NATIVE_PATHS = {
    "publication": ("POST", "/api/documents/{key}/revisions"),
    "personal-draft": ("PUT", "/api/documents/{key}/personal-draft"),
}
NATIVE_BOUNDARIES = {
    **{
        f"{mode}-{case}": (*route, 422)
        for mode, route in NATIVE_PATHS.items()
        for case in (*NATIVE_VALUE_ERRORS, *NATIVE_STYLE_ERRORS, "normalized-byte-over")
    },
    "publication-typed-error": (*NATIVE_PATHS["publication"], 422),
    "typed-publication": (*NATIVE_PATHS["publication"], 201),
    "typed-publication-read": ("GET", "/api/documents/{key}", 200),
    "typed-personal-draft": (*NATIVE_PATHS["personal-draft"], 200),
    "typed-personal-draft-read": ("GET", "/api/documents/{key}/personal-draft", 200),
    "max-personal-draft": (*NATIVE_PATHS["personal-draft"], 200),
    "max-personal-draft-read": ("GET", "/api/documents/{key}/personal-draft", 200),
    "max-publication": (*NATIVE_PATHS["publication"], 201),
    "max-publication-read": ("GET", "/api/documents/{key}", 200),
}


# 表の入力規則・条件書式・保護範囲の型と同時成立条件は、Value/Styleの既存境界と別に実測する。
RULE_INVALID_CASES = (
    "validation-empty-list",
    "validation-list-over",
    "validation-list-duplicate",
    "validation-list-blank",
    "validation-list-error",
    "validation-extra-minimum",
    "validation-extra-formula",
    "validation-mode",
    "validation-missing-maximum",
    "validation-mismatched-type",
    "validation-reversed",
    "validation-integer-fraction",
    "validation-length-negative",
    "validation-length-upper",
    "validation-formula-missing",
    "validation-formula-clock",
    "validation-formula-over",
    "format-missing-value",
    "format-blank-value",
    "format-error-value",
    "format-extra-value",
    "format-extra-formula",
    "format-missing-style",
    "format-color",
    "format-icon",
    "format-operator",
    "format-bar-type",
    "format-formula-clock",
    "validation-count-over",
    "format-count-over",
    "protection-count-over",
    "removed-count-over",
    "rule-id-conflict",
    "rule-id-reused",
    "scope-over",
    "total-scope-over",
    "scope-invalid-axis",
    "scope-reversed",
    "partial-merge",
)
RULE_POSITIVE_CASES = ("maximum-counts", "maximum-scope")
RULE_BOUNDARIES = {
    **{mode + "-" + case: (*route, 422) for mode, route in NATIVE_PATHS.items() for case in RULE_INVALID_CASES},
    **{
        case + "-" + action: route
        for case in RULE_POSITIVE_CASES
        for action, route in (
            ("publication", ("POST", "/api/documents/{key}/revisions", 201)),
            ("publication-read", ("GET", "/api/documents/{key}", 200)),
            ("draft", ("PUT", "/api/documents/{key}/personal-draft", 200)),
            ("draft-read", ("GET", "/api/documents/{key}/personal-draft", 200)),
        )
    },
}

LAYOUT_INVALID_CASES = (
    "version-bool",
    "version-float",
    "version-zero",
    "version-two",
    "version-text",
    "legacy-with-layout",
    "initial-null",
    "initial-unknown",
    "initial-hidden",
    "all-hidden",
    "empty",
    "too-many",
    "duplicate-id",
    "duplicate-name",
    "name-empty",
    "name-over",
    "invalid-hidden",
    "removed-duplicate",
    "removed-reused",
    "removed-over",
)
LAYOUT_BOUNDARIES = {
    **{mode + "-" + case: (*route, 422) for mode, route in NATIVE_PATHS.items() for case in LAYOUT_INVALID_CASES},
    "legacy-publication": ("POST", "/api/documents/{key}/revisions", 201),
    "legacy-read": ("GET", "/api/documents/{key}", 200),
    "configured-publication": ("POST", "/api/documents/{key}/revisions", 201),
    "configured-read": ("GET", "/api/documents/{key}", 200),
    "configured-draft": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "configured-draft-read": ("GET", "/api/documents/{key}/personal-draft", 200),
    "legacy-archive": ("GET", "/api/documents/{key}/versions/{revision}", 200),
    "publication-downgrade": ("POST", "/api/documents/{key}/revisions", 409),
    "publication-omitted-sheet": ("POST", "/api/documents/{key}/revisions", 409),
    "publication-lost-tombstone": ("POST", "/api/documents/{key}/revisions", 409),
    "personal-draft-downgrade": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "personal-draft-omitted-sheet": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "personal-draft-lost-tombstone": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "reader-original": ("GET", "/api/documents/{key}", 200),
    "hidden-search": ("POST", "/api/search", 200),
    "hidden-answer": ("POST", "/api/answers", 200),
    "publication-reader-write": ("POST", "/api/documents/{key}/revisions", 403),
    "personal-draft-reader-write": ("PUT", "/api/documents/{key}/personal-draft", 403),
    "explicit-delete-draft": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "explicit-delete-draft-read": ("GET", "/api/documents/{key}/personal-draft", 200),
    "published-after-draft-delete": ("GET", "/api/documents/{key}", 200),
    "explicit-delete-publication": ("POST", "/api/documents/{key}/revisions", 201),
    "explicit-delete-publication-read": ("GET", "/api/documents/{key}", 200),
    "configured-archive": ("GET", "/api/documents/{key}/versions/{revision}", 200),
    "publication-formula-false-cache": ("POST", "/api/documents/{key}/revisions", 422),
    "publication-formula-unmarked": ("POST", "/api/documents/{key}/revisions", 422),
    "publication-formula-unmanaged-cache": ("POST", "/api/documents/{key}/revisions", 422),
    "publication-formula-outside-table": ("POST", "/api/documents/{key}/revisions", 422),
    "personal-draft-formula-false-cache": ("PUT", "/api/documents/{key}/personal-draft", 422),
    "personal-draft-formula-unmarked": ("PUT", "/api/documents/{key}/personal-draft", 422),
    "personal-draft-formula-unmanaged-cache": ("PUT", "/api/documents/{key}/personal-draft", 422),
    "personal-draft-formula-outside-table": ("PUT", "/api/documents/{key}/personal-draft", 422),
    "formula-publication": ("POST", "/api/documents/{key}/revisions", 201),
    "formula-publication-read": ("GET", "/api/documents/{key}", 200),
    "formula-named-draft": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "formula-named-draft-read": ("GET", "/api/documents/{key}/personal-draft", 200),
    "publication-deleted-source-cache": ("POST", "/api/documents/{key}/revisions", 422),
    "personal-draft-deleted-source-cache": ("PUT", "/api/documents/{key}/personal-draft", 422),
    "publication-deleted-source-error": ("POST", "/api/documents/{key}/revisions", 422),
    "deleted-source-draft": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "deleted-source-draft-read": ("GET", "/api/documents/{key}/personal-draft", 200),
    "source-deletion-publication-unchanged": ("GET", "/api/documents/{key}", 200),
    "publication-pivot-source-unknown": ("POST", "/api/documents/{key}/revisions", 422),
    "publication-pivot-source-legacy": ("POST", "/api/documents/{key}/revisions", 422),
    "personal-draft-pivot-source-unknown": ("PUT", "/api/documents/{key}/personal-draft", 422),
    "personal-draft-pivot-source-legacy": ("PUT", "/api/documents/{key}/personal-draft", 422),
    "pivot-publication": ("POST", "/api/documents/{key}/revisions", 201),
    "pivot-publication-read": ("GET", "/api/documents/{key}", 200),
    "pivot-source-search": ("POST", "/api/search", 200),
    "pivot-hide-source-publication": ("POST", "/api/documents/{key}/revisions", 201),
    "pivot-hide-source-read": ("GET", "/api/documents/{key}", 200),
    "pivot-hide-source-search": ("POST", "/api/search", 200),
    "pivot-hide-source-answer": ("POST", "/api/answers", 200),
}


RETRY_RECEIPTS = {
    "old-save": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "old-repeat": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "null-save": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "null-repeat": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "first-retry-save": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "lost-response-replay": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "same-id-title": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "same-id-text": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "same-id-reason": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "same-id-metadata": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "same-id-spreadsheet": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "same-id-attachment": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "same-id-cover-presence": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "same-id-generation": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "same-id-expected": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "different-id-old-gen": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "private-draft-read": ("GET", "/api/documents/{key}/personal-draft", 200),
    "next-id-save": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "first-id-stale": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "second-id-replay": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "outdated-version-replay": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "other-actor-id-save": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "other-actor-id-replay": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "other-document-id-save": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "revoked-retry": ("PUT", "/api/documents/{key}/personal-draft", 403),
    "concurrent-winner-replay": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "concurrent-loser-replay": ("PUT", "/api/documents/{key}/personal-draft", 409),
    "duplicate-id-converges": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "capacity-initial-save": ("PUT", "/api/documents/{key}/personal-draft", 200),
    "capacity-initial-candidate-rejected": ("PUT", "/api/documents/{key}/personal-draft", 422),
}
