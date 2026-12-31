"""画面案内と入力部品の実装を検証する。"""

import ast
import json
from contextlib import ExitStack
from pathlib import Path

from packages.backend.src.schemas import Group, Revision, Rule
from packages.frontend.src.web_app.runtime.guide import GUIDES

FRONT = Path("packages/frontend/src/web_app")


def load_screen(function, ns):
    path = Path(function.co_filename).resolve()
    assert path.is_relative_to(FRONT.resolve()) and path.is_file()
    exec(function, ns)


def screen_call(source, function, label):
    (call,) = (
        node
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.Call)
        and ast.unparse(node.func) == function
        and node.args
        and isinstance(node.args[0], ast.Constant)
        and node.args[0].value == label
    )
    return [ast.unparse(arg) for arg in call.args[1:]], {kw.arg: ast.unparse(kw.value) for kw in call.keywords}


def test_required_fields_match_models():
    """文書・組織・規程の必須入力を共通部品に表示し、文書名が空白だけなら修正案内を残し、修正後の確定は一度だけ保存する。"""
    from packages.backend.src.schemas import Invitation, MetadataField, OrganizationChange, Query

    bindings = {
        Invitation: {"invite-email": "email", "invite-name": "name", "invite-display_name": "display_name"},
        MetadataField: {"field-label": "label"},
        OrganizationChange: {"change-target": "target"},
        Query: {"question": "query"},
        Revision: {"title": "title", "body": "sections"},
        Group: {"kind": "kind", "name": "name", "leaders": "leaders", "members": "members"},
        Rule: {"rule-project": "project", "rule-title": "title", "checks": "checks"},
    }
    from packages.tools.build_frontend import editor_contract

    contract = editor_contract()
    inputs = {}
    for path in FRONT.rglob("*.py"):
        module = ast.parse(path.read_text(encoding="utf-8"))
        shared_fields = {
            alias.asname or alias.name
            for node in module.body
            if isinstance(node, ast.ImportFrom) and node.module == "components.ui"
            for alias in node.names
            if alias.name in {"field", "choices"}
        }
        # 表計算のChartControls.fieldなど別部品は独自の接頭辞を持つ。
        # 同じ短いローカル引数を、共通フォームのDOM契約として誤って上書きしない。
        for call in ast.walk(module):
            if isinstance(call, ast.Call) and isinstance(call.func, ast.Name) and call.func.id in shared_fields:
                if call.args and isinstance(call.args[0], ast.Constant):
                    required = any(
                        k.arg == "required"
                        and (
                            (isinstance(k.value, ast.Constant) and k.value.value is True)
                            or (isinstance(k.value, ast.Name) and contract.get(k.value.id) is True)
                        )
                        for k in call.keywords
                    )
                    inputs.setdefault(call.args[0].value, set()).add(required)
    for model, keys in bindings.items():
        for key, attr in keys.items():
            definition = contract["FORM_FIELDS"][key]
            assert inputs[key] == {model.model_fields[attr].is_required()} == {definition["required"]}, key
            property_schema = model.model_json_schema()["properties"][attr]
            assert definition["maximum"] == property_schema.get("maxLength")
            assert definition["pattern"] == property_schema.get("pattern")
            assert definition["maximum_items"] == property_schema.get("maxItems")
    assert contract["FORM_FIELDS"]["invite-email"]["maximum"] == 254
    # JSON Schema の pattern は部分一致検索。実画面の関数を正本から取り出して、
    # 非空白の短文を拒否しないこととアンカー指定の従来形式を維持することを確認。
    import re
    from types import SimpleNamespace

    source = ast.parse((FRONT / "components/ui.py").read_text(encoding="utf-8"))
    validator = next(
        node for node in source.body if isinstance(node, ast.FunctionDef) and node.name == "invalid_field"
    )
    namespace = {
        "re": re,
        "exceeded_line_limit": lambda _item: None,
        "exceeded_line_length": lambda _item: None,
        "exceeded_character_limit": lambda _item: None,
        "exceeded_selection_limit": lambda _item: None,
        "repeated_lines": lambda _item: False,
    }
    load_screen(
        compile(ast.Module(body=[validator], type_ignores=[]), str(FRONT / "components/ui.py"), "exec"), namespace
    )

    def invalid(field, value):
        pattern = contract["FORM_FIELDS"][field]["pattern"]
        item = SimpleNamespace(
            value=value,
            required=True,
            matches=lambda _selector: False,
            checkValidity=lambda: True,
            getAttribute=lambda name: pattern if name == "data-input-pattern" else None,
        )
        return namespace["invalid_field"](item)

    assert not invalid("title", "運用手順の説明")
    assert invalid("title", "　 ")
    assert not invalid("field-key", "example-key")
    assert invalid("field-key", "Aexample-key") and invalid("field-key", "example-key!")
    assert not invalid("invite-email", "sample@example.invalid")
    assert invalid("invite-email", "x@sample@example.invalid")
    dictionary = Group.model_json_schema()["properties"]
    for key in ("aliases", "keywords", "exclusions"):
        definition = contract["FORM_FIELDS"][key]
        assert definition["attribute"] == key and not definition["required"]
        assert definition["maximum_items"] == dictionary[key]["maxItems"]
    for key in ("aliases", "keywords", "exclusions", "members", "leaders"):
        assert contract["FORM_FIELDS"][key]["maximum_item_length"] == dictionary[key]["items"]["maxLength"]


def test_bulletin_inputs_use_the_api_contract():
    """周知の対象と内容だけを入力欄に結び付け、必須・文字数はAPI定義に従う。"""
    from packages.backend.src.schemas import Bulletin
    from packages.tools.build_frontend import editor_contract

    fields = editor_contract()["FORM_FIELDS"]
    schema = Bulletin.model_json_schema()
    page = ast.parse((FRONT / "app.py").read_text(encoding="utf-8"))
    notifications = next(
        node for node in page.body if isinstance(node, ast.FunctionDef) and node.name == "notifications"
    )
    inputs = {
        call.args[0].value: (call.func.id, {keyword.arg for keyword in call.keywords})
        for call in ast.walk(notifications)
        if isinstance(call, ast.Call)
        and isinstance(call.func, ast.Name)
        and call.func.id in {"choices", "field"}
        and call.args
        and isinstance(call.args[0], ast.Constant)
    }
    bindings = {"audience-id": ("target", "choices"), "bulletin-title": ("title", "field")}
    assert inputs.keys() == bindings.keys()
    for key, (attribute, component) in bindings.items():
        assert inputs[key][0] == component and not inputs[key][1] & {"required", "maxlength"}, key
        assert fields[key]["model"] == "Bulletin" and fields[key]["attribute"] == attribute, key
        assert fields[key]["required"] == (attribute in schema["required"]), key
        assert fields[key]["maximum"] == schema["properties"][attribute]["maxLength"], key
    assert {entry["attribute"] for entry in fields.values() if entry["model"] == "Bulletin"} == {"target", "title"}


def test_profile_inputs_use_the_api_contract():
    """氏名と表示名だけを更新入力に結び、必須・文字数はAPI定義に従う。"""
    from packages.backend.src.schemas import ProfileUpdate
    from packages.tools.build_frontend import editor_contract

    fields = editor_contract()["FORM_FIELDS"]
    schema = ProfileUpdate.model_json_schema()
    module = ast.parse((FRONT / "pages/workspace.py").read_text(encoding="utf-8"))
    organization = next(
        node for node in module.body if isinstance(node, ast.FunctionDef) and node.name == "organizations"
    )
    names = {"my-name": "name", "my-display": "display_name"}
    calls = {
        call.args[0].value: {keyword.arg: keyword.value for keyword in call.keywords}
        for call in ast.walk(organization)
        if isinstance(call, ast.Call)
        and isinstance(call.func, ast.Name)
        and call.func.id == "field"
        and call.args
        and isinstance(call.args[0], ast.Constant)
        and call.args[0].value in names
    }
    assert calls.keys() == names.keys()
    for key, attribute in names.items():
        assert not calls[key].keys() & {"required", "maxlength"}, key
        flag = calls[key]["count_characters"]
        assert isinstance(flag, ast.Constant) and flag.value is True, key
        assert fields[key]["model"] == "ProfileUpdate" and fields[key]["attribute"] == attribute, key
        assert fields[key]["required"] == (attribute in schema["required"]), key
        assert fields[key]["maximum"] == schema["properties"][attribute]["maxLength"], key
    assert {entry["attribute"] for entry in fields.values() if entry["model"] == "ProfileUpdate"} == set(
        names.values()
    )


def test_approval_policy_orders_use_the_route_contract():
    """管理者が承認順を修正する間は入力を保ち、修正前は送信せず、保存の連続操作でも一度だけ反映する。"""
    from packages.backend.src.schemas import RouteSettings
    from packages.tools.build_frontend import editor_contract

    schema = RouteSettings.model_json_schema()
    for field, attribute in (("publish-order", "steps"), ("read-order", "access_steps")):
        contract = editor_contract()["FORM_FIELDS"][field]
        assert contract["attribute"] == attribute
        assert contract["required"] is False
        assert contract["default"] == schema["properties"][attribute]["default"] == []
        assert contract["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32
    assert 'line_unit="段"' in (FRONT / "components/ui.py").read_text(encoding="utf-8")
    assert 'save_policy, style="primary", cancel=True, validate=True' in (
        FRONT / "pages/governance_ui.py"
    ).read_text(encoding="utf-8")
    scenario = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert "[policy-limit-keeps-order]" in scenario
    assert "[policy-limit-no-write]" in scenario
    assert "[policy-single-in-flight-write]" in scenario
    assert "[policy-single-write]" in scenario


def test_metadata_label_keeps_over_limit_value_for_correction():
    """管理者が項目名を直す間、入力と公開範囲を保ち、修正前は送信しない。"""
    from packages.backend.src.schemas import MetadataField
    from packages.tools.build_frontend import editor_contract

    schema = MetadataField.model_json_schema()
    label = editor_contract()["FORM_FIELDS"]["field-label"]
    assert label["required"] == ("label" in schema["required"])
    assert label["maximum"] == schema["properties"]["label"]["maxLength"] == 200
    source = (FRONT / "pages/governance_ui.py").read_text(encoding="utf-8")
    assert 'field("field-label", "項目名", item.get("label", ""), required=True, count_characters=True)' in source
    scenario = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert "[metadata-label-keeps-value]" in scenario
    assert "[metadata-label-before-request]" in scenario


def test_metadata_inputs_use_the_api_contract():
    """管理者が新規属性のキーを切り詰めずに検証し、編集では既存キーの公開範囲を更新できる。"""
    from packages.backend.src.api import app
    from packages.backend.src.schemas import CUSTOM_METADATA_KEY, CUSTOM_METADATA_KEY_MAX, MetadataField
    from packages.tools.build_frontend import editor_contract

    fields = editor_contract()["FORM_FIELDS"]
    path = fields["field-key"]
    assert path["source"] == "path" and path["operation"] == "PUT /api/metadata/{key}"
    assert path["attribute"] == "key" and path["model"] is None
    assert path["pattern"] == rf"^(?:{CUSTOM_METADATA_KEY})$" and path["maximum"] == CUSTOM_METADATA_KEY_MAX == 63
    assert MetadataField.model_fields.keys() == {"label", "visibility", "expected"}
    keys = app.openapi()["paths"]["/api/metadata/{key}"]["put"]["parameters"]
    key = next(item for item in keys if item["in"] == "path" and item["name"] == "key")
    assert key["required"] is path["required"] is True
    assert key["schema"]["pattern"] == "^(部署|プロジェクト|" + CUSTOM_METADATA_KEY + ")$"
    scope = fields["field-scope"]
    assert scope["model"] == MetadataField.__name__ and scope["attribute"] == "visibility"
    assert scope["required"] is MetadataField.model_fields["visibility"].is_required() is True
    assert scope["default"] is None
    module = ast.parse((FRONT / "pages/governance_ui.py").read_text(encoding="utf-8"))
    render = next(
        node for node in module.body if isinstance(node, ast.FunctionDef) and node.name == "configuration"
    )
    (guard,) = [
        node
        for node in ast.walk(render)
        if isinstance(node, ast.If) and ast.unparse(node.test) == "'id' not in item"
    ]
    (call,) = [
        node
        for node in ast.walk(render)
        if isinstance(node, ast.Call)
        and node.args
        and isinstance(node.args[0], ast.Constant)
        and node.args[0].value == "field-key"
    ]
    assert call in list(ast.walk(guard)) and call.func.id == "field"
    assert {arg.arg: ast.literal_eval(arg.value) for arg in call.keywords} == {"count_characters": True}
    portal = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert "[metadata-key-preserves-invalid]" in portal and "[metadata-key-before-request]" in portal


def test_public_question_preserves_over_limit_input():
    """公開文書への質問が上限を超えたら入力を保って送信せず、修正した質問だけを一度送る。"""
    from packages.backend.src.schemas import Query
    from packages.tools.build_frontend import editor_contract

    definition = editor_contract()["FORM_FIELDS"]["question"]
    assert definition["model"] == Query.__name__ and definition["attribute"] == "query"
    assert definition["required"] is Query.model_fields["query"].is_required() is True
    assert definition["maximum"] == Query.model_json_schema()["properties"]["query"]["maxLength"] == 200
    module = ast.parse((FRONT / "app.py").read_text(encoding="utf-8"))
    (field_call,) = [
        node
        for node in ast.walk(module)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "field"
        and node.args
        and isinstance(node.args[0], ast.Constant)
        and node.args[0].value == "question"
    ]
    assert {arg.arg: ast.literal_eval(arg.value) for arg in field_call.keywords} == {
        "required": True,
        "count_characters": True,
    }
    portal = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert "[question-preserves-over-limit]" in portal and "[question-before-request]" in portal


def test_document_question_preserves_over_limit_input():
    """文書内の質問が上限を超えたら入力と会話を保持し、修正後は同じ文書に一度だけ質問する。"""
    from packages.backend.src.schemas import AnswerQuery
    from packages.tools.build_frontend import editor_contract

    definition = editor_contract()["FORM_FIELDS"]["reader-question"]
    assert definition["model"] == AnswerQuery.__name__ and definition["attribute"] == "query"
    assert definition["required"] is AnswerQuery.model_fields["query"].is_required() is True
    assert definition["maximum"] == AnswerQuery.model_json_schema()["properties"]["query"]["maxLength"] == 200
    source = (FRONT / "actions/reader_ai.py").read_text(encoding="utf-8")
    assert 'id="validation-for-reader-question"' in source and 'validate_inline="reader-question"' in source
    flow = Path("tests/e2e/flows/reader_anchor145.cjs").read_text(encoding="utf-8")
    assert "[reader-question-keeps-original]" in flow and "[reader-question-before-request]" in flow


def test_group_cancel_preserves_saved_settings():
    """保存前の組織編集を破棄するか確認し、中止しても更新せず一覧から元の値を開ける。"""
    source = (FRONT / "pages/workspace.py").read_text(encoding="utf-8")
    assert (
        '"保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True'
        in source
    )
    assert 'return validation(document.getElementById("group-settings"), errors)' in source
    flow = Path("tests/e2e/flows/group115.cjs").read_text(encoding="utf-8")
    for marker in ("keeps-draft", "keeps-saved", "avoids-writes"):
        assert f"[group-cancel-{marker}]" in flow


def test_personal_draft_body_bytes_before_request(expected_error):
    """個人下書きの本文が上限を超えたら入力を保って通信せず、修正後は一度だけ保存する。"""
    from pydantic import ValidationError

    from packages.backend.src.schemas import PersonalDraft
    from packages.tools.build_frontend import editor_contract

    limit = editor_contract()["PERSONAL_DRAFT_BODY_MAX_BYTES"]
    assert limit == PersonalDraft.model_json_schema()["properties"]["text"]["maxLength"] == 50_000
    boundary = "字" * (limit // 3) + "a" * (limit % 3)
    values = {"title": "合成の下書き", "expected": 1, "generation": 1}
    assert len(PersonalDraft(text=boundary, **values).text.encode()) == limit
    with expected_error(ValidationError, match="本文は50 KB"):
        PersonalDraft(text=boundary + "a", **values)
    flow = Path("tests/e2e/flows/publication_control110.cjs").read_text(encoding="utf-8")
    assert "[personal-draft-byte-limit]" in flow and "[personal-draft-before-request]" in flow


def test_rule_checks_follow_list_size_contract(expected_error):
    """規程の観点が件数・1行の上限を超えるか重複するとき、修正欄を示し、送信せず入力を保つ。"""
    from pydantic import ValidationError

    from packages.tools.build_frontend import editor_contract

    definition = Rule.model_json_schema()["properties"]["checks"]
    contract = editor_contract()["FORM_FIELDS"]["checks"]
    maximum = definition["maxItems"]
    assert maximum == 24 == contract["maximum_items"]
    assert definition["uniqueItems"] is contract["unique_items"] is True
    assert definition["items"]["maxLength"] == contract["maximum_item_length"] == 200
    assert len(Rule(project="project-1", title="規程", checks=[str(i) for i in range(maximum)]).checks) == maximum
    with expected_error(ValidationError) as failure:
        Rule(project="project-1", title="規程", checks=[str(i) for i in range(maximum + 1)])
    assert failure.value.errors()[0]["loc"] == ("checks",)
    for invalid in (["字" * 201], ["復旧", "　復旧　"]):
        with expected_error(ValidationError):
            Rule(project="project-1", title="規程", checks=invalid)
    review = (FRONT / "pages/review_ui.py").read_text(encoding="utf-8")
    assert 'multiline=True, required=True, line_unit="件"' in review
    evidence = Path("tests/e2e/flows/rule_review.cjs").read_text(encoding="utf-8")
    assert "[rule-limit-focus]" in evidence and "[rule-limit-no-mutation]" in evidence
    assert "[rule-item-length-no-mutation]" in evidence and "[rule-duplicate-no-mutation]" in evidence
    screens = json.loads(Path("tests/e2e/screens.json").read_text(encoding="utf-8"))
    assert screens["115-rule-checks-duplicate"].startswith("UI-075：")


def test_rule_proposal_can_discard_without_submitting():
    """規程の提案では未保存の入力を確認し、破棄するまでは入力を保ち、破棄しても送信しない。"""
    review = ast.parse((FRONT / "pages/review_ui.py").read_text(encoding="utf-8"))
    buttons = [
        node
        for node in ast.walk(review)
        if isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "button"
        and node.args
        and isinstance(node.args[0], ast.Constant)
        and node.args[0].value == "承認を依頼"
    ]
    assert len(buttons) == 1
    button = buttons[0]
    assert isinstance(button.args[1], ast.Name) and button.args[1].id == "propose"
    assert {
        item.arg for item in button.keywords if isinstance(item.value, ast.Constant) and item.value.value is True
    } == {
        "validate",
        "cancel",
        "preserve_on_error",
    }
    evidence = Path("tests/e2e/flows/rule_review.cjs").read_text(encoding="utf-8")
    for assertion in ("[rule-cancel-keeps-input]", "[rule-discard-clears-only-draft]", "[rule-no-mutation]"):
        assert assertion in evidence


def test_document_creation_requires_member_project():
    """執筆者は所属先と承認順を指定でき、作成を拒否されても入力を保ってやり直せる。"""
    from packages.backend.src.schemas import Document, RouteSettings
    from packages.tools.build_frontend import editor_contract

    descriptor = Document.model_json_schema()
    assert "project" in descriptor["required"]
    assert "default" not in descriptor["properties"]["project"]
    assert descriptor["properties"]["project"]["minLength"] == 1
    assert descriptor["properties"]["project"]["maxLength"] == 200
    workspace = (FRONT / "pages/workspace.py").read_text(encoding="utf-8")
    args, options = screen_call(workspace, "choices", "project")
    assert args == ["'プロジェクト'", "[(g['id'], g['name']) for g in state['projects']]"]
    assert options["required"] == "True"
    assert "blank_options(create_doc, pending_create)" in workspace
    creation = (FRONT / "pages/intake_ui.py").read_text()
    args, options = screen_call(creation, "button", "執筆を始める")
    assert args == ["create_doc", "pending"]
    assert options["style"] == "'primary'" and options["cancel"] == "True"
    assert options["validate"] == "'details.create'"
    ui = (FRONT / "components/ui.py").read_text(encoding="utf-8")
    assert 'g["kind"] == "プロジェクト" and g["is_member"]' in ui
    evidence = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert "[document-project-keeps-input]" in evidence
    assert "[document-project-refused-before-write]" in evidence
    schema = RouteSettings.model_json_schema()
    fields = editor_contract()["FORM_FIELDS"]
    for key, policy_key, attribute in (
        ("step-order", "publish-order", "steps"),
        ("access-order", "read-order", "access_steps"),
    ):
        assert fields[key] == fields[policy_key]
        assert fields[key]["maximum_items"] == schema["properties"][attribute]["maxItems"] == 32
    assert "[document-route-no-write]" in evidence


def test_inquiry_answer_uses_conditional_api_contract():
    """回答時だけ本文を必須とし、回答の文字数をAPI定義から取り出す。"""
    from packages.backend.src.schemas import InquiryAction
    from packages.tools.build_frontend import editor_contract

    schema = InquiryAction.model_json_schema()
    entry = editor_contract()["FORM_FIELDS"]["inquiry-answer"]
    text_options = [option for option in schema["properties"]["answer"]["anyOf"] if option["type"] == "string"]
    assert len(text_options) == 1
    assert entry["maximum"] == text_options[0]["maxLength"]
    assert entry["required"] == ("answer" in schema["then"]["required"])
    assert entry["action"] == schema["if"]["properties"]["action"]["const"] == "回答"
    assert entry["default"] is None and schema["else"]["properties"]["answer"]["type"] == "null"

    app = (FRONT / "app.py").read_text(encoding="utf-8")
    assert 'field("reply-" + row["id"], "回答", count_characters=True)' in app
    assert 'validate_inline="reply-" + row["id"] if action == "回答" else None' in app


def test_access_return_reason_uses_optional_api_contract():
    """閲覧差戻し理由は任意のまま、文字数はAccessVoteの定義に従う。"""
    from packages.backend.src.schemas import AccessVote
    from packages.tools.build_frontend import editor_contract

    model = AccessVote.model_json_schema()
    (text,) = (item for item in model["properties"]["reason"]["anyOf"] if item["type"] == "string")
    contract = editor_contract()["FORM_FIELDS"]["access-reason"]
    assert (contract["model"], contract["attribute"]) == ("AccessVote", "reason")
    assert contract["maximum"] == text["maxLength"]
    assert contract["required"] == ("reason" in model.get("required", [])) is False
    assert AccessVote(expected=1, accept=False).reason is None


def test_review_return_uses_vote_reason_length():
    """差戻し理由の上限はVoteから読み、承認では理由の入力を要求しない。"""
    from packages.backend.src.schemas import Vote
    from packages.tools.build_frontend import editor_contract

    reason = Vote.model_json_schema()["properties"]["reason"]
    (text,) = (option for option in reason["anyOf"] if option["type"] == "string")
    contract = editor_contract()["FORM_FIELDS"]["vote-reason"]
    assert (contract["model"], contract["attribute"]) == ("Vote", "reason")
    assert contract["maximum"] == text["maxLength"]
    assert contract["accept"] is False and contract["required"] is True
    assert Vote(revision="draft", accept=True).reason is None

    for marker in ("return-reason-unavailable", "return-reason-retained", "return-reason-retry-once"):
        assert f"[{marker}]" in Path("tests/e2e/flows/review_diff145.cjs").read_text()
    args, options = screen_call((FRONT / "pages/workspace.py").read_text(), "button", "差し戻す")
    assert args == ["vote", "False"]
    assert options["validate_inline"] == "'vote-reason'" and options["preserve_on_error"] == "True"


def test_revision_reason_uses_optional_api_contract():
    """改訂理由を任意とし、下書きと改訂申請の共通の長さに従う。"""
    from packages.backend.src.schemas import PersonalDraft
    from packages.tools.build_frontend import editor_contract

    draft_schema, revision_schema = PersonalDraft.model_json_schema(), Revision.model_json_schema()
    draft_reason = draft_schema["properties"]["reason"]
    revision_reason = revision_schema["properties"]["reason"]
    entry = editor_contract()["FORM_FIELDS"]["revision-reason"]
    assert draft_reason == revision_reason
    assert "reason" not in draft_schema["required"] and "reason" not in revision_schema["required"]
    assert entry["required"] is False and entry["default"] is None
    assert entry["maximum"] == next(
        option["maxLength"] for option in revision_reason["anyOf"] if option["type"] == "string"
    )

    workspace = (FRONT / "pages/workspace.py").read_text(encoding="utf-8")
    assert 'field("revision-reason", "改訂理由", saved.get("reason") or "", count_characters=True)' in workspace


def test_invitation_input_contract(expected_error):
    """招待の形式を送信前に検査し、中止や形式違反では送信せず、失敗後は同じ入力で一度だけ再試行できる。"""
    from pydantic import ValidationError

    from packages.backend.src.schemas import Invitation
    from packages.tools.build_frontend import editor_contract

    compiled = editor_contract()["FORM_FIELDS"]["invite-email"]
    fields = Invitation.model_json_schema()["properties"]["email"]
    assert compiled["pattern"] == fields["pattern"] and compiled["maximum"] == fields["maxLength"]
    boundary = {
        "email": "a" * 64 + "@" + "b" * 63 + "." + "c" * 63 + "." + "d" * 53 + ".invalid",
        "name": "𠮷" * 200,
        "display_name": "𠮷" * 199 + "名",
    }
    assert Invitation(**boundary).model_dump() == boundary
    assert len(boundary["email"]) == 254
    for key in boundary:
        with expected_error(ValidationError):
            Invitation(**(boundary | {key: boundary[key] + ("x" if key == "email" else "𠮷")}))
    assert "data_input_pattern" in (FRONT / "components/ui.py").read_text(encoding="utf-8")
    assert 'input_mode="email"' in (FRONT / "pages/workspace.py").read_text(encoding="utf-8")
    script = Path("tests/e2e/flows/invitation115.cjs").read_text(encoding="utf-8")
    assert all(
        script.count(f"[{key}]") == 1
        for key in (
            "invite-empty-cancel",
            "invite-format",
            "invite-no-mutation",
            "invite-once",
            "invite-over-limit-before-request",
            "invite-boundary-once",
        )
    )
    assert 'require("./flows/invitation115.cjs")' in Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")


def test_reader_deadline_feedback():
    """文書の質問で回答待ちと時間切れが操作位置から見え、同じ入力を保って再試行できる。"""
    from packages.tools.ci.provenance import READER_PANEL_VIEWPORTS

    script = Path("tests/e2e/flows/reader_panel.cjs").read_text(encoding="utf-8")
    markers = ("reader-deadline-pending", "reader-deadline-inline", "reader-deadline-cleared")
    assert all(script.count(f"[{key}]") == 1 for key in markers)
    assert 'await readerPanelFlow(browser,path.join(output,"reader-panel"),captureOn)' in Path(
        "tests/e2e/demo_review.cjs"
    ).read_text(encoding="utf-8")
    assert READER_PANEL_VIEWPORTS["deadline-keeps-question"] == (1440, 600)


def test_drawer_deadline_feedback():
    """狭い画面の質問パネルで待機と時間切れを読み、閉じても入力と本文の位置を保つ。"""
    from packages.tools.ci.provenance import READER_PANEL_VIEWPORTS

    script = Path("tests/e2e/flows/reader_panel.cjs").read_text(encoding="utf-8")
    for marker in ("reader-drawer-pending", "reader-drawer-deadline", "reader-drawer-cleared"):
        assert script.count(f"[{marker}]") == 1
    assert READER_PANEL_VIEWPORTS["drawer-deadline-390"] == (390, 560)
    assert READER_PANEL_VIEWPORTS["drawer-deadline-820"] == (820, 600)
    assert 'await readerPanelFlow(browser,path.join(output,"reader-panel"),captureOn)' in Path(
        "tests/e2e/demo_review.cjs"
    ).read_text(encoding="utf-8")


def test_reader_visibility_request_boundary():
    """タブを非表示にして消去した会話は遅れて届いた回答で復活せず、表示に戻ると操作終了後に再確認する。"""
    import asyncio
    from types import SimpleNamespace

    from packages.frontend.src.web_app.runtime.reader_state import (
        begin_reader_request,
        clear_reader_chat,
        finish_reader_request,
        hide_unconfirmed_reader_chat,
        prune_reader_chat,
        public_revisions,
        refresh_visible_results,
    )

    node = next(
        item
        for item in ast.parse((FRONT / "actions/reader_ai.py").read_text()).body
        if isinstance(item, ast.AsyncFunctionDef) and item.name == "ask_reader"
    )

    async def trial(kind):
        started, release = asyncio.Event(), asyncio.Event()
        state = {"reader_question": "期限", "reader_scope": "all", "busy": True, "url": "here"}
        doc = {"title": "合成文書", "document": "current", "id": "rev"}
        response = {"answer": "合成回答", "citations": [{"document": "restricted", "revision": "old"}]}
        messages = []
        current = []
        positions = []

        async def request(path, method, data):
            assert (path, method, data) == ("answers", "POST", {"query": "期限"})
            started.set()
            await release.wait()
            if kind == "late-timeout":
                raise TimeoutError()
            if kind == "late-error":
                raise ValueError("通信失敗")
            return response

        async def refresh(href):
            assert not state["busy"]
            current.append(href)

        dom = SimpleNamespace(hidden=False)

        async def recheck(result):
            assert result is response
            return ["restricted"], [{"id": "restricted", "revision": "old"}]

        namespace = {
            "asyncio": asyncio,
            "state": state,
            "window": SimpleNamespace(scrollY=0),
            "document": dom,
            "reader_feedback": lambda text, **kwargs: messages.append((text, kwargs)),
            "current_access": lambda: None,
            "request": request,
            "ResponseDeadline": TimeoutError,
            "DEADLINE": "時間切れ",
            "MAX_TURNS": 12,
            "begin_reader_request": begin_reader_request,
            "finish_reader_request": finish_reader_request,
            "recheck_reader_citations": recheck,
            "hide_unconfirmed_reader_chat": hide_unconfirmed_reader_chat,
            "prune_reader_chat": prune_reader_chat,
            "public_revisions": public_revisions,
            "RECHECK": "再認可できません",
            "remember_reader_position": lambda state, revision: positions.append(revision),
        }
        load_screen(
            compile(ast.Module(body=[node], type_ignores=[]), str(FRONT / "actions/reader_ai.py"), "exec"),
            namespace,
        )
        task = asyncio.create_task(namespace["ask_reader"](doc))
        await started.wait()
        assert state.get("reader_request") is not None
        if kind != "normal":
            dom.hidden = True
            clear_reader_chat(state)
            state["refresh_results"] = "here"
            dom.hidden = False
            refreshing = asyncio.create_task(refresh_visible_results(state, "here", lambda: dom.hidden, refresh))
            await asyncio.sleep(0)
            assert state["refresh_results"] == "here" and not current
        release.set()
        await task
        assert "reader_request" not in state
        if kind == "normal":
            assert state["reader_turns"][0]["result"] is response
            assert state["reader_question"] == ""
            assert messages[-1] == ("", {})
            assert positions == ["rev"]
            return
        assert not positions
        assert "reader_turns" not in state and "reader_question" not in state
        assert messages == [("回答を待っています…", {})]
        state["busy"] = False
        await refreshing
        assert current == ["here"] and "refresh_results" not in state

    async def superseded():
        state = {"busy": False, "url": "other", "refresh_results": "here"}
        calls = []

        async def refresh(href):
            calls.append(href)

        await refresh_visible_results(state, "here", lambda: True, refresh)
        assert state["refresh_results"] == "here" and not calls
        await refresh_visible_results(state, "here", lambda: False, refresh)
        assert "refresh_results" not in state and not calls
        first = begin_reader_request(state)
        clear_reader_chat(state)
        second = begin_reader_request(state)
        assert not finish_reader_request(state, first)
        assert state["reader_request"] is second
        assert finish_reader_request(state, second)
        assert not finish_reader_request(state, second)
        assert "reader_request" not in state

    async def interrupted_refresh(mode):
        # 操作待機中の非表示・別文書への遷移・再確認の取消は、古い文書の再取得を起こさない。
        state = {"busy": True, "url": "here", "refresh_results": "here", "reader_question": "入力を保持"}
        dom = SimpleNamespace(hidden=False)
        calls = []

        async def refresh(href):
            calls.append(href)

        pending = asyncio.create_task(refresh_visible_results(state, "here", lambda: dom.hidden, refresh))
        await asyncio.sleep(0)
        assert not pending.done() and state["refresh_results"] == "here" and not calls
        if mode == "hidden":
            dom.hidden = True
            expected = "here"
        elif mode == "replaced":
            state.update(url="other", refresh_results="other")
            expected = "other"
        elif mode == "cancelled":
            state.pop("refresh_results")
            expected = None
        else:
            state.update(url="other", busy=False)
            expected = None
        await asyncio.wait_for(pending, 1)
        assert not calls and state.get("refresh_results") == expected
        assert state["reader_question"] == "入力を保持"
        # 再表示後は現在の文書の確認を一度だけ行い、古い要求は二重実行しない。
        state.update(busy=False, url="other", refresh_results="other")
        dom.hidden = False
        await refresh_visible_results(state, "here", lambda: dom.hidden, refresh)
        assert state["refresh_results"] == "other" and not calls
        await refresh_visible_results(state, "other", lambda: dom.hidden, refresh)
        await refresh_visible_results(state, "other", lambda: dom.hidden, refresh)
        assert calls == ["other"] and "refresh_results" not in state

    for case in ("normal", "late-answer", "late-timeout", "late-error"):
        asyncio.run(trial(case))
    asyncio.run(superseded())
    for case in ("hidden", "replaced", "cancelled", "navigated"):
        asyncio.run(interrupted_refresh(case))

    flow = Path("tests/e2e/flows/reader_panel.cjs").read_text()
    for marker in ("reader-hidden-old-response", "reader-visible-recheck", "reader-visible-current-answer"):
        assert flow.count(f"[{marker}]") == 1
    assert "await readerVisibilityFlow(browser)" in flow
    app_source = (FRONT / "app.py").read_text()
    assert "refresh_visible_results(" in app_source and "clear_reader_chat(state)" in app_source


def test_reader_answer_preserves_reading_position():
    """回答待ちに読み進めた原文の位置と次の質問を保ち、PCでは引用した文と回答を並べて読める。"""
    import asyncio
    from types import SimpleNamespace

    from packages.frontend.src.web_app.runtime.reader_state import (
        begin_reader_request,
        clear_reader_chat,
        finish_reader_request,
        hide_unconfirmed_reader_chat,
        prune_reader_chat,
        public_revisions,
    )

    def source_function(name, path):
        node = next(
            item for item in ast.parse((FRONT / path).read_text()).body if getattr(item, "name", None) == name
        )
        return compile(ast.Module(body=[node], type_ignores=[]), str(FRONT / path), "exec")

    revision = "current-revision"
    focus = SimpleNamespace(id="reader-question", closest=lambda selector: selector == ".reading-layout")
    dom = SimpleNamespace(hidden=False, activeElement=focus)
    position = [(True, (1, -50), 1700)]
    events = []

    def reader_position():
        return position[-1]

    ns = {"document": dom, "reader_position": reader_position}
    load_screen(source_function("remember_reader_position", "pages/reader.py"), ns)
    remember = ns["remember_reader_position"]
    state = {"view": {"id": revision}}
    remember(state, revision)
    assert state["reader_resume"] == (revision, "reader-question", position[-1])
    clear_reader_chat(state)
    assert "reader_resume" not in state
    for unavailable in ({"reader_drawer": {"kind": "ai"}}, {"view": {"id": "other"}}, {"view": None}):
        changed = state | unavailable
        remember(changed, revision)
        assert "reader_resume" not in changed
    dom.hidden = True
    remember(state, revision)
    assert "reader_resume" not in state
    dom.hidden = False

    async def trial(kind):
        held, started = asyncio.Event(), asyncio.Event()
        state = {"reader_question": "合成の期限", "view": {"id": revision}}
        captured = []

        async def request(path, method, data):
            assert path == "answers" and method == "POST"
            assert data == {"query": "合成の期限", "document": "doc"}
            started.set()
            await held.wait()
            if kind == "timeout":
                raise TimeoutError()
            if kind == "service":
                raise ValueError("一時停止")
            return {"answer": "合成の回答", "citations": []}

        def remember_now(current, key):
            remember(current, key)
            captured.append(current.get("reader_resume"))

        async def recheck(result):
            assert result is None or result["citations"] == []
            return [], []

        namespace = {
            "state": state,
            "document": dom,
            "asyncio": asyncio,
            "request": request,
            "reader_feedback": lambda text, **kwargs: events.append((text, kwargs)),
            "current_access": lambda: None,
            "MAX_TURNS": 12,
            "ResponseDeadline": TimeoutError,
            "DEADLINE": "期限切れ",
            "begin_reader_request": begin_reader_request,
            "finish_reader_request": finish_reader_request,
            "recheck_reader_citations": recheck,
            "hide_unconfirmed_reader_chat": hide_unconfirmed_reader_chat,
            "prune_reader_chat": prune_reader_chat,
            "public_revisions": public_revisions,
            "RECHECK": "再認可できません",
            "remember_reader_position": remember_now,
        }
        load_screen(source_function("ask_reader", "actions/reader_ai.py"), namespace)
        task = asyncio.create_task(namespace["ask_reader"]({"id": revision, "document": "doc", "title": "合成"}))
        await started.wait()
        position.append((True, (2, -182), 3700))
        held.set()
        if kind in ("timeout", "service"):
            try:
                await task
            except ValueError as exc:
                assert str(exc) == ("期限切れ" if kind == "timeout" else "一時停止")
            else:
                raise AssertionError("通信の失敗が失われました。")
            assert state["reader_question"] == "合成の期限"
            assert "reader_turns" not in state
        else:
            await task
            assert state["reader_question"] == ""
            assert len(state["reader_turns"]) == 1
        assert captured == [(revision, "reader-question", position[-1])]
        assert "restore_scroll" not in state  # 絶対Yへ強制的に戻して原文位置を上書きしない。

    for kind in ("success", "timeout", "service"):
        asyncio.run(trial(kind))
    assert events
    anchor = Path("tests/e2e/flows/reader_anchor145.cjs").read_text()
    revoked = Path("tests/e2e/flows/revocation145.cjs").read_text()
    for marker in (
        "reader-desktop-current-position",
        "reader-desktop-retry-once",
        "reader-answer-alongside-quote",
        "reader-next-question",
        "reader-drawer-service-error-position",
    ):
        assert anchor.count(f"[{marker}]") == 1
    assert revoked.count("[reader-revoked-position]") == 1


def test_reader_citation_reauthorization(expected_error):
    """再質問で閲覧できなくなった引用を消し、表示中の文書への質問に別の版で回答しない。"""
    import asyncio
    from types import SimpleNamespace
    from urllib.parse import parse_qs, urlencode, urlsplit

    from packages.frontend.src.web_app.routing.navigation import catalog_support
    from packages.frontend.src.web_app.runtime.reader_state import (
        begin_reader_request,
        clear_reader_chat,
        finish_reader_request,
        hide_unconfirmed_reader_chat,
        prune_reader_chat,
        public_revisions,
    )

    tree = ast.parse((FRONT / "actions/reader_ai.py").read_text())
    functions = {
        node.name: compile(ast.Module(body=[node], type_ignores=[]), str(FRONT / "actions/reader_ai.py"), "exec")
        for node in tree.body
        if getattr(node, "name", None) in {"ask_reader", "recheck_reader_citations"}
    }
    current = {"document": "a", "revision": "r1"}
    revoked = {"document": "b", "revision": "r0"}
    old = {"answer": "以前の根拠", "citations": [revoked]}
    good = {"answer": "正当な根拠", "citations": [current]}
    identity = {"subject": "reader", "admin": False, "auditor": False}

    async def trial(mode):
        state = {
            "me": identity | ({} if mode == "legacy" else {"catalog_paging": True}),
            "reader_turns": [
                {"question": "以前の質問", "result": old},
                {"question": "正当な質問", "result": good},
            ],
            "reader_excerpt": "古い強調",
            "reader_native": {"range": "A1"},
            "reader_question": "新しい質問",
        }
        dom = SimpleNamespace(hidden=False)
        calls, notices, renders = [], [], []
        started, release = asyncio.Event(), asyncio.Event()
        allowed = [{"id": "a", "revision": "r1"}, {"id": "b", "revision": "r2"}]

        async def request(path, method="GET", data=None, *, fresh=False):
            calls.append((path, method, data, fresh))
            if method == "POST":
                assert path == "answers" and data == {"query": "新しい質問", "document": "a"} and not fresh
                if mode == "answer-failure":
                    raise ValueError("回答一時停止")
                if mode == "republished":
                    allowed[0]["revision"] = "r3"
                    return {"answer": "新版の回答", "citations": [{"document": "a", "revision": "r3"}]}
                return good
            assert fresh
            if mode == "legacy":
                assert path == "documents"
                return allowed + [{"id": "not-requested", "revision": "r0"}]
            assert urlsplit(path).path == "catalog" and parse_qs(urlsplit(path).query) == {
                "references": ["a", "b"]
            }
            if mode == "catalog-failure":
                raise ValueError("再認可の一時停止")
            if mode == "hidden":
                started.set()
                await release.wait()
            if mode == "malformed":
                return {"permitted": allowed + [allowed[0]]}
            if mode == "unauthorized-shape":
                return {"permitted": [{"id": "unrelated", "revision": "r0"}]}
            if mode == "requires-request":
                return {"permitted": [{"id": "a", "revision": "r1", "requires_request": True}]}
            return {"permitted": allowed}

        ns = {
            "state": state,
            "document": dom,
            "asyncio": asyncio,
            "request": request,
            "urlencode": urlencode,
            "catalog_support": catalog_support,
            "reader_feedback": lambda text, **kwargs: notices.append((text, kwargs)),
            "current_access": lambda: None,
            "MAX_TURNS": 12,
            "ResponseDeadline": TimeoutError,
            "DEADLINE": "期限切れ",
            "RECHECK": "再認可できません",
            "begin_reader_request": begin_reader_request,
            "finish_reader_request": finish_reader_request,
            "hide_unconfirmed_reader_chat": hide_unconfirmed_reader_chat,
            "prune_reader_chat": prune_reader_chat,
            "public_revisions": public_revisions,
            "remember_reader_position": lambda *_: None,
            "render": lambda: renders.append([turn.get("result") for turn in state.get("reader_turns", ())]),
        }
        for function in functions.values():
            load_screen(function, ns)
        task = asyncio.create_task(ns["ask_reader"]({"id": "r1", "document": "a", "title": "合成"}))
        if mode == "hidden":
            await started.wait()
            clear_reader_chat(state)
            release.set()
        if mode == "republished":
            with expected_error(ValueError, match="表示中の版と異なります"):
                await task
            assert renders == [[None, None]]
            assert state["reader_question"] == "新しい質問"
            assert "新版の回答" not in str(state)
            return
        if mode in ("catalog-failure", "malformed", "unauthorized-shape", "answer-failure"):
            with expected_error(
                ValueError, match="回答一時停止" if mode == "answer-failure" else "再認可できません"
            ):
                await task
        else:
            await task
        assert len(calls) == 2 and calls[0][1] == "POST" and calls[1][1] == "GET"
        assert "reader_request" not in state
        if mode == "hidden":
            assert "reader_turns" not in state and "reader_question" not in state
            assert not renders
            return
        turns = state["reader_turns"]
        assert turns[0]["result"] is None and turns[0]["unavailable"]
        if mode in ("catalog-failure", "malformed", "unauthorized-shape"):
            assert all(turn["result"] is None and turn["unverified"] for turn in turns)
            assert state["reader_question"] == "新しい質問"
            assert not state.get("reader_excerpt") and not state.get("reader_native")
            assert renders == [[None, None]]
        elif mode == "requires-request":
            assert len(turns) == 3
            assert all(turn["result"] is None for turn in turns)
            assert "reader_excerpt" not in state and "reader_native" not in state
        elif mode == "answer-failure":
            assert turns[1]["result"] == good and len(turns) == 2
            assert state["reader_question"] == "新しい質問"
            assert renders == [[None, good]]
        else:
            assert turns[1]["result"] == turns[2]["result"] == good
            assert state["reader_question"] == ""

    for case in (
        "success",
        "legacy",
        "catalog-failure",
        "republished",
        "malformed",
        "unauthorized-shape",
        "answer-failure",
        "requires-request",
        "hidden",
    ):
        asyncio.run(trial(case))

    async def bounds():
        async def unexpected(*args, **kwargs):
            raise AssertionError("参照上限外または空で通信しました。")

        current = {"reader_turns": [], "me": identity | {"catalog_paging": True}}
        namespace = {
            "state": current,
            "request": unexpected,
            "RECHECK": "再認可できません",
            "catalog_support": catalog_support,
            "urlencode": urlencode,
        }
        load_screen(functions["recheck_reader_citations"], namespace)
        recheck = namespace["recheck_reader_citations"]
        assert await recheck(None) == ([], [])
        too_many = {"citations": [{"document": str(index)} for index in range(201)]}
        with expected_error(ValueError, match="再認可できません"):
            await recheck(too_many)

    asyncio.run(bounds())
    assert "[reader-no-silent-upgrade]" in Path("tests/e2e/flows/reader_panel.cjs").read_text()
    flow = Path("tests/e2e/flows/reader_reauth356.cjs").read_text()
    for marker in (
        "reader-reauth-revoked",
        "reader-reauth-permitted",
        "reader-reauth-unconfirmed",
        "reader-reauth-retry",
        "reader-reauth-legacy-capability",
    ):
        assert flow.count(f"[{marker}]") == 1
    assert Path("tests/e2e/portal.cjs").read_text().count('require("./flows/reader_reauth356.cjs")') == 1
    assert "[reader-revoked-old-answer-hidden]" in Path("tests/e2e/flows/revocation145.cjs").read_text()


def test_field_validation_accessible_description():
    """共通の入力検査は、未入力欄と修正案内を結び、正しい値に戻ると既存のガイドを残して解除する。"""
    sources = (FRONT / "components/ui.py").read_text(encoding="utf-8")
    names = {
        node.name: ast.get_source_segment(sources, node)
        for node in ast.parse(sources).body
        if isinstance(node, ast.FunctionDef)
    }
    assert 'setAttribute("aria-invalid", "true")' in names["field_description"]
    assert 'removeAttribute("aria-invalid")' in names["field_description"]
    assert 'getAttribute("aria-describedby")' in names["field_description"]
    assert "field_description(item, invalid=True)" in names["validation"]
    assert "field_description(target, invalid=False)" in names["mark_dirty"]
    route = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert route.count("[field-validation-a11y]") == 1
    assert 'getAttribute("aria-describedby"),"test-title-guide validation-for-title"' in route


def test_admin_move_destination_follows_action():
    """移管先は移管のときだけ必須とし、未入力と中止では組織を変えない。"""
    source = (FRONT / "pages/workspace.py").read_text(encoding="utf-8")
    definitions = {
        node.name: ast.get_source_segment(source, node)
        for node in ast.parse(source).body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    }
    assert "on_change=change_destination" in definitions["change_controls"]
    assert "field.required = moving" in definitions["change_destination"]
    assert "field.disabled = not moving" in definitions["change_destination"]
    assert "field.parentElement.hidden = not moving" in definitions["change_destination"]
    preview = definitions["preview_admin_change"]
    assert 'if action == "移管":' in preview and 'command["parent"] = value("change-parent")' in preview
    script = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert script.count("[org-transfer-required]") == 1
    assert script.count("[org-transfer-no-mutation]") == 1


def test_guide_steps_have_browser_evidence():
    """各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。"""
    screens = json.loads(Path("tests/e2e/screens.json").read_text(encoding="utf-8"))
    import re

    from packages.tools.ci.guide_traceability import browser_sources

    script = "\n".join(source for files in browser_sources().values() for source in files.values())
    keys = [key for steps in GUIDES.values() for _, key, _ in steps]
    assert len(keys) == len(set(keys))
    for key in keys:
        assert key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ), key
    # 監査出力は利用集計とは別の期間を使い、検索票を取得してから実際の全行を保存する。
    instruction = next(text for _, key, text in GUIDES["監査担当"] if key == "100-audit-export")
    assert "監査用の開始日・終了日" in instruction
    assert instruction.index("「監査記録を検索」") < instruction.index("「監査記録を出力」")
    assert "同じ検索時点" in instruction
    portal = Path("tests/e2e/portal.cjs").read_text()
    helper = Path("tests/e2e/flows/usage126.cjs").read_text().split("module.exports.auditExport=", 1)[1]
    assert 'require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn)' in portal
    assert helper.index('"監査記録を検索"') < helper.index('page.waitForEvent("download")')
    assert all(
        marker in helper
        for marker in (
            "[usage-audit-search-required]",
            "[usage-audit-all-columns]",
            "[usage-audit-viewport-restored]",
            "[usage-audit-export-snapshot]",
            "[usage-audit-export-all-pages]",
            "[usage-audit-export-file]",
        )
    )


def test_guide_followups_match_registered_steps_and_conditions(tmp_path, monkeypatch, expected_error):
    """役割ごとの案内を対応する画面・受入条件と照合し、案内を削除しても検査対象から外さない。"""
    from packages.frontend.src.web_app.routing.navigation import address
    from packages.tools.ci.registry import catalog
    from tests.e2e.model_fixture100_checks import verify_guide_model_fixture_only_changes_named_synthetic_inputs

    with monkeypatch.context() as isolated:
        verify_guide_model_fixture_only_changes_named_synthetic_inputs(isolated)

    followups = json.loads(Path("tests/e2e/guide_followups.json").read_text(encoding="utf-8"))
    active = {key for req in catalog().values() for key, test in req["conditions"].items() if test}
    actual = {key: (role, page) for role, steps in GUIDES.items() for page, key, _ in steps}
    assert actual.keys() == followups.keys()
    for key, (role, page, route, condition) in followups.items():
        assert actual[key] == (role, page), key
        assert address(page) == route, key
        assert condition in active, key

    from copy import deepcopy

    from packages.tools.ci.browser_runs import COMMANDS, RUN_RECEIPT
    from packages.tools.ci.guide_traceability import MAP, condition_items, load, validate, verify_browser, write
    from packages.tools.ci.requirements import main

    main(tmp_path)
    requirements = load(tmp_path / "requirements.json")
    current, manifest, screens, _, _, _ = validate(requirements)
    assert manifest["user"]["UI-084"]["followups"]
    assert manifest["user"]["UI-085"]["followups"]
    assert manifest["user"]["UI-086"]["followups"]
    assert manifest["user"]["ACCESS-044"]["locations"]
    write(tmp_path, requirements)
    report = (tmp_path / "guide-traceability.md").read_text(encoding="utf-8")
    ordinary = {cid: row for cid, row in manifest["user"].items() if not row.get("scope")}
    isolated = load(Path("tests/e2e/native_guide_map.json"))
    assert ordinary.keys() | isolated.keys() == manifest["user"].keys()
    assert ordinary.keys().isdisjoint(isolated)
    assert len(ordinary) >= 121 and len(isolated) >= 65
    assert all(row["screens"] and (row["guide"] or row.get("public_guide")) for row in ordinary.values())
    assert all(row["images"] and row["guide"] and row["cases"] for row in isolated.values())
    dedicated = (tmp_path / "native-guide-traceability.md").read_text(encoding="utf-8")
    for cid in isolated:
        assert f"[専用索引](native-guide-traceability.md#{cid.lower()})" in report
        assert f"## [{cid}](guide-traceability.md#{cid.lower()})" in dedicated
    assert f"通常画面の登録 {len(ordinary)}/{len(ordinary)}条件" in report
    assert f"隔離画面の登録 {len(isolated)}/{len(isolated)}条件" in report
    assert "- 未完了：" not in report and "本番OFF" not in report and "既定OFF" not in report
    assert "画面の登録網羅：登録完了" in report
    assert "実行結果と画像は未確認" in report
    assert all(f"### {cid}\n" in report for cid in manifest["user"])
    assert all(f"| {cid}：" in report for cid in manifest["outside"])

    cases = [
        (lambda bad: bad["user"].pop("UI-084"), "分類"),
        (lambda bad: bad["outside"].update({"UI-084": "誤分類"}), "分類"),
        (lambda bad: bad["outside"].update({next(iter(bad["outside"])): ""}), "対象外"),
        (lambda bad: bad["user"]["PUB-003"].update({"screens": ["search"]}), "誤リンク"),
        (
            lambda bad: bad["user"]["UI-084"].update({"locations": [["reader", "settings", "設定"]]}),
            "入口|操作ガイド",
        ),
        (lambda bad: bad["user"]["PUB-003"].update({"screen_gap": "偽の不足"}), "不足理由"),
        (lambda bad: bad["manual_steps"].update({"search": "別の操作"}), "操作ガイド"),
        (lambda bad: bad["public_steps"].pop("100-login"), "公開ログイン手順"),
        (lambda bad: bad["user"]["ACCESS-001"].pop("public_guide"), "公開ログイン手順"),
        (lambda bad: bad["user"]["ACCESS-001"].pop("followups"), "観測点"),
        (lambda bad: bad["guide_aliases"].update({"org-transfer": ["UI-084"]}), "共通の操作案内"),
        (lambda bad: bad["user"]["UI-084"]["followups"][0].__setitem__(2, "存在しない観測点"), "観測点"),
        (lambda bad: bad["legacy_screens"].update({"余剰": ["PUB-001"]}), "実画面"),
        (lambda bad: bad["user"]["UI-084"]["followups"].append(bad["user"]["UI-084"]["followups"][0]), "重複"),
    ]
    for change, error in cases:
        bad = deepcopy(manifest)
        change(bad)
        with expected_error(ValueError, match=error):
            validate(requirements, bad)
    wrong = deepcopy(followups)
    wrong["access-vote"][-1] = "ACCESS-009"
    with expected_error(ValueError):
        validate(requirements, manifest, followups=wrong)
    duplicate = tmp_path / "duplicate.json"
    duplicate.write_text('{"UI-084": {}, "UI-084": {}}')
    with expected_error(ValueError, match="重複"):
        load(duplicate)
    assert MAP.is_file()
    source = {"sha": "verified", "run": "1"}
    receipt = {
        "source": source,
        "workers": 1,
        "stages": [{"id": stage, "result": "成功", "elapsed_ms": 1} for stage in COMMANDS],
    }
    path = tmp_path / RUN_RECEIPT.name
    path.write_text(json.dumps(receipt))
    with expected_error(ValueError, match="実行元"):
        verify_browser(tmp_path, screens, {"sha": "old"})
    with expected_error(ValueError, match="実画面"):
        verify_browser(tmp_path, screens, source)
    from tests.distribution_fixtures import _png, guide_image_evidence

    (tmp_path / "screenshots").mkdir()
    for index, shot in enumerate(sorted(screens)):
        (tmp_path / "screenshots" / f"{shot}.png").write_bytes(_png(320 + index, 80))
    guide_image_evidence(tmp_path / "screenshots" / "guide-images")
    assert verify_browser(tmp_path, screens, source) == receipt
    from packages.tools.ci import provenance

    monkeypatch.setattr(provenance, "identity", lambda: source)
    from packages.tools.testing.evidence import item_name

    (tmp_path / "items").mkdir()
    from xml.etree import ElementTree

    conditions = {}
    # ここは集約器の入力形式だけを検査する合成の記録。実受入・ブラウザー証跡ではない。
    suite = ElementTree.Element("testsuite")
    plan = []
    for cid, (node, claim) in current.items():
        item = "items/" + item_name(node)
        (tmp_path / item).write_text(f"# {claim}\n\n検査項目 `{node}`\n\n合成fixture\n", encoding="utf-8")
        plan.append(node)
        case = ElementTree.SubElement(suite, "testcase")
        props = ElementTree.SubElement(case, "properties")
        ElementTree.SubElement(props, "property", name="nodeid", value=node)
        conditions[cid] = {
            "status": "合格",
            "test": node.split("::")[-1],
            "cases": [{"node": node, "result": "合格", "item": item}],
        }
    results_path = tmp_path / "condition-results.json"
    (tmp_path / "test-plan.json").write_text(json.dumps(plan))
    ElementTree.ElementTree(suite).write(tmp_path / "tests.xml", encoding="utf-8")
    results_path.write_text(json.dumps({"source": source, "conditions": conditions}))
    assert len(condition_items(tmp_path, current, source)) == len(current)
    with expected_error(ValueError, match="版"):
        condition_items(tmp_path, current, {"sha": "old"})
    from packages.tools.ci.native_guide_index import DIRECTORY as NATIVE_GUIDES
    from packages.tools.ci.native_guide_index import check as check_isolated
    from packages.tools.ci.native_spreadsheet_browser import (
        BATCH_CASES,
        BORDER_CASES,
        CASES,
        CHART_CASES,
        DATA_CASES,
        EMPHASIS_CASES,
        EVIDENCE_CASES,
        EXPORT_CASES,
        FORMAT_CASES,
        FORMULA_CASES,
        FUNCTION_CASES,
        GRID_CASES,
        GUIDE_GAP_CASES,
        IMPORT_CASES,
        JOINT_CASES,
        MERGE_CASES,
        PERF_CASES,
        PIVOT_CASES,
        REVIEW_CASES,
        RULES_CASES,
        SHEETS_CASES,
        TRAVEL_CASES,
    )
    from packages.tools.ci.native_spreadsheet_browser import REPORT as NATIVE_REPORT
    from tests.distribution_fixtures import native_guide_evidence

    native_dir = tmp_path / NATIVE_GUIDES.name
    native_receipt = native_guide_evidence(native_dir) | {
        "source": source,
        "scope": "isolated-synthetic-only",
        "feature_flag": "on-for-fixture",
        "cases": CASES,
        "gridCases": GRID_CASES,
        "borderCases": BORDER_CASES,
        "mergeCases": MERGE_CASES,
        "formatCases": FORMAT_CASES,
        "formulaCases": FORMULA_CASES,
        "functionCases": FUNCTION_CASES,
        "dataCases": DATA_CASES,
        "pivotCases": PIVOT_CASES,
        "chartCases": CHART_CASES,
        "batchCases": BATCH_CASES,
        "guideGapCases": GUIDE_GAP_CASES,
        "jointCases": JOINT_CASES,
        "reviewCases": REVIEW_CASES,
        "evidenceCases": EVIDENCE_CASES,
        "rulesCases": RULES_CASES,
        "sheetCases": SHEETS_CASES,
        "importCases": IMPORT_CASES,
        "exportCases": EXPORT_CASES,
        "emphasisCases": EMPHASIS_CASES,
        "perfCases": PERF_CASES,
        "journeyCases": TRAVEL_CASES,
    }
    (tmp_path / NATIVE_REPORT.name).write_text(json.dumps(native_receipt))
    check_isolated(native_receipt, source, native_dir)
    with expected_error(ValueError, match="隔離操作案内の版"):
        check_isolated(native_receipt, {"sha": "old"}, native_dir)
    from packages.tools.ci import guide_stage_ranges as ranges
    from tests.distribution_fixtures import guide_range_fixture

    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "1")
    monkeypatch.setattr(ranges, "source_guard", lambda *_: None)  # 合成sourceのみ
    raw_ranges = tmp_path / ranges.REPORT.name
    raw_ranges.write_text(json.dumps(guide_range_fixture(source, Path("."), path.read_bytes())))
    write(tmp_path, requirements, verify=True)
    report = (tmp_path / "guide-traceability.md").read_text(encoding="utf-8")
    assert "全ブラウザー工程成功" in report
    assert "画面の登録網羅：登録完了" in report
    assert "](screenshots/search.png)" in report
    assert "受入テスト結果：合格" in report
    assert "screenshots/guide-images/search-light-original.png" in report
    assert "screenshots/guide-images/search-dark-marked.png" in report
    assert "個別ブラウザー観測点未登録" in report
    assert "同一実行の条件別案内観測点" in report and "実行範囲に未確認を含む通常条件：0件" in report
    conditions["UI-084"]["cases"][0]["item"] = conditions["UI-085"]["cases"][0]["item"]
    results_path.write_text(json.dumps({"source": source, "conditions": conditions}))
    with expected_error(ValueError, match="対応"):
        condition_items(tmp_path, current, source)
    conditions["UI-084"]["status"] = "未実行"
    results_path.write_text(json.dumps({"source": source, "conditions": conditions}))
    with expected_error(ValueError, match="未実行"):
        condition_items(tmp_path, current, source)
    receipt["stages"][0]["result"] = "失敗"
    path.write_text(json.dumps(receipt))
    with expected_error(ValueError, match="完了していない"):
        verify_browser(tmp_path, screens, source)


def test_organization_move_guide_matches_preview():
    """管理者だけが移管の影響範囲と取り消しの案内を読み、対応する実画面の証拠を開ける。"""
    [(page, guide)] = [(page, guide) for page, key, guide in GUIDES["管理者"] if key == "org-transfer"]
    assert page == "組織"
    assert all(
        label in guide for label in ("移管先部署", "「影響範囲を確認」", "「変更を確定」", "「変更を取り消す」")
    )
    receipt = json.loads(Path("tests/e2e/guide_followups.json").read_text(encoding="utf-8"))
    assert receipt["org-transfer"] == ["管理者", "組織", "#/organization", "ACCESS-027"]
    script = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert 'capture("org-transfer",button("変更を取り消す"))' in script
    guide = Path("tests/e2e/guide_check.cjs").read_text(encoding="utf-8")
    assert 'assert.equal(await page.locator("[data-step=org-transfer]").count(),0)' in guide


def test_guide_assets_reject_missing_or_duplicate_images(tmp_path, expected_error):
    """手順ごとのテーマ・操作例の欠落、異種画像の重複、不正な形式を配布前に拒否する。"""
    from packages.tools.ci.guide_images import FILES, manifest
    from packages.tools.ci.provenance import files

    screenshots = tmp_path / "build/evidence/screenshots"
    directory = screenshots / "guide-images"
    directory.mkdir(parents=True)
    for key in json.loads(Path("tests/e2e/screens.json").read_text()):
        (screenshots / f"{key}.png").touch()
    from tests.distribution_fixtures import guide_image_evidence

    guide_image_evidence(directory)
    assert set(manifest(directory)) == FILES
    from packages.tools.build_frontend import inventory

    site = tmp_path / "build/verified-site"
    site.mkdir()
    (site / "release.json").write_text(json.dumps({"sha": "a" * 40}))
    (tmp_path / "build/frontend.json").write_text(json.dumps({"sha": "a" * 40, "files": inventory(site)}))
    import subprocess

    from tests.distribution_fixtures import _png, demo_review_evidence, tablet_journey_evidence

    # 実Nodeの配布画像検査はヘッダーだけでなく、実PNGの全チャンクCRC・寸法・終端を照合する。
    valid_png = tmp_path / "actual.png"
    valid_png.write_bytes(_png(1280, 900))
    subprocess.run(
        [
            "node",
            "-e",
            """
const assert=require("node:assert/strict"),fs=require("node:fs");
const {pngInfo}=require("./tests/e2e/guide_check.cjs");
const image=fs.readFileSync(process.argv[1]);
assert.deepEqual(pngInfo(image,"valid"),{width:1280,height:900});
assert.throws(()=>pngInfo(Buffer.alloc(8),"header"),/PNG署名/);
assert.throws(()=>pngInfo(image.subarray(0,-5),"truncated"),/PNG画像データ欠落/);
const damaged=Buffer.from(image);damaged[40]^=1;
assert.throws(()=>pngInfo(damaged,"corrupt"),/PNG CRC/);
assert.throws(()=>pngInfo(Buffer.concat([image,Buffer.from("extra")]),"extra"));
""",
            str(valid_png),
        ],
        check=True,
    )

    # 原画の直後に遅延描画が完了した場合は、同じ実画面を再撮影する。
    # 変化し続ける場合は、上限まで失敗した組の画像を採用しない。
    stable_marked = tmp_path / "marked.png"
    stable_marked.write_bytes(_png(1280, 900, 1))
    taller_original = tmp_path / "taller-original.png"
    taller_original.write_bytes(_png(1280, 901, 0))
    taller_marked = tmp_path / "taller-marked.png"
    taller_marked.write_bytes(_png(1280, 901, 1))
    subprocess.run(
        [
            "node",
            "-e",
            """
const assert=require("node:assert/strict"),fs=require("node:fs");
const {capturePair}=require("./tests/e2e/guide_capture.cjs");
const images=process.argv.slice(1).map(p=>fs.readFileSync(p));
async function run(continuous,movement="none"){
  let height=900,calls=0,frames=0,pixelChecks=0,outline="1px solid blue",priority="important";
  const element={isConnected:true,matches:()=>false,getBoundingClientRect:()=>({x:1-global.scrollX,y:2-global.scrollY,width:10,height:15}),style:{
    getPropertyValue:()=>outline,getPropertyPriority:()=>priority,
    setProperty:(_,value,next="")=>{outline=value;priority=next;}
  }};
  const geometry={scrollWidth:1280,get scrollHeight(){return height;}};
  global.document={fonts:{ready:Promise.resolve()},documentElement:geometry,body:geometry};
  global.getComputedStyle=()=>({outlineColor:"rgb(180, 35, 24)",outlineWidth:"3px",outlineStyle:"solid",outlineOffset:"0px",opacity:"1"});
  Object.assign(global,{scrollX:0,scrollY:0,innerWidth:1280,innerHeight:720,requestAnimationFrame:f=>{
    frames++;
    if(movement==="never"||(movement==="settles"&&frames<=8))global.scrollY++;
    f();
  },window:{scrollTo:position=>{
    assert.equal(position.behavior,"instant");
    if(movement!=="no-restore"){global.scrollX=position.left;global.scrollY=position.top;}
  }}});
  let current=element;
  let handles=0,disposed=0;
  const target={waitFor:async()=>{},evaluate:async(fn,...args)=>fn(current,...args),elementHandle:async()=>{
    const anchor=current;handles++;
    // The mock represents the same element as the handle used in the browser argument.
    return Object.assign(anchor,{evaluate:async(fn,...args)=>fn(anchor,...args),dispose:async()=>{disposed++;}});
  }};
  const page={evaluate:async(_fn,pair)=>{
    // この合成試験は位置と寸法の再撮影に限定。画素の検査式はQA-368で独立検証する。
    assert.deepEqual([pair.box.x,pair.box.y,pair.box.width,pair.box.height,pair.offset],[1,2,10,15,0]);
    assert.notEqual(pair.original,pair.marked);
    pixelChecks++;
    return {red:movement==="no-red"||(movement==="late-red"&&pixelChecks===1)?0:1};
  },screenshot:async options=>{
    assert.deepEqual(options,{fullPage:true,animations:"disabled"});
    const marked=outline==="3px solid #b42318";
    assert.equal(marked,calls%2===1);
    if(movement==="settles")assert.equal(global.scrollY,8,"移動中の画面を撮影してはいけない");
    if(movement==="capture-scroll")assert.equal(global.scrollY,0,"同じ実座標で開始する");
    const result=images[(height===900?0:2)+Number(marked)];
    calls++;
    if(continuous||(movement==="none"&&calls===1))height=height===900?901:900;
    if(movement==="replacement"&&calls===2)current={...element};
    if(movement==="capture-scroll"||movement==="no-restore")global.scrollY+=40;
    return result;
  }};
  if(movement==="never"){
    await assert.rejects(()=>capturePair(page,target,"moving","dark"),/moving.*dark.*frames.*120/);
    assert.equal(calls,0);assert.equal(pixelChecks,0);
  } else if(movement==="no-red"){
    await assert.rejects(()=>capturePair(page,target,"no-red","light"),/対象の位置/);
    assert.equal(calls,6);assert.equal(pixelChecks,3);
  } else if(movement==="late-red"){
    assert.deepEqual(await capturePair(page,target,"late-red","light"),images.slice(0,2));
    assert.equal(calls,4);assert.equal(pixelChecks,2);
  } else if(movement==="replacement"){
    assert.deepEqual(await capturePair(page,target,"replacement","light"),images.slice(0,2));
    assert.equal(calls,4);assert.equal(pixelChecks,1);
  } else if(movement==="settles"||movement==="capture-scroll"){
    assert.deepEqual(await capturePair(page,target,"settled","light"),images.slice(0,2));
    assert.equal(calls,2);assert.equal(pixelChecks,1);
  } else if(continuous||movement==="no-restore"){
    await assert.rejects(()=>capturePair(page,target,"unstable","dark"),/unstable.*dark.*attempt.*3/);
    assert.equal(calls,6);assert.equal(pixelChecks,0);
  } else {
    assert.deepEqual(await capturePair(page,target,"delayed","light"),images.slice(2));
    assert.equal(calls,4);assert.equal(pixelChecks,1);
  }
  assert.equal(outline,"1px solid blue"); assert.equal(priority,"important");assert.equal(handles,disposed);
}
(async()=>{await run(false);await run(true);await run(false,"settles");await run(false,"never");
  await run(false,"capture-scroll");await run(false,"no-restore");await run(false,"no-red");
  await run(false,"late-red");await run(false,"replacement")})()
  .catch(e=>{console.error(e);process.exitCode=1});
""",
            str(valid_png),
            str(stable_marked),
            str(taller_original),
            str(taller_marked),
        ],
        check=True,
    )

    # 分離する案内工程は新規合成DBだけを使う。実HTTPの入口と応答分類を単独で検査する。
    subprocess.run(
        [
            "node",
            "-e",
            """
const assert=require("node:assert/strict");
const {seedGuideRoles}=require("./tests/e2e/guide_check.cjs");
const origin="http://127.0.0.1:8042/",id="a".repeat(32);
const identities={
  "browser-fixture":{subject:"browser-user",admin:true,auditor:true},
  "editor-fixture":{subject:"writer",admin:false,auditor:false},
  "review-fixture":{subject:"reviewer",admin:true,auditor:false},
  "reader-fixture":{subject:"reader",admin:false,auditor:false},
  "reader-fixture-auditor":{subject:"usage-auditor",admin:false,auditor:true}
};
function fixture(fault=""){
  let group=null,requests=[];
  const request=async(url,options)=>{
    assert.equal(url.origin,new URL(origin).origin);
    assert.equal(options.redirect,"error");
    assert.equal(options.headers["X-Test-Screen"],"fixture");
    const token=options.headers.Authorization.slice(7),method=options.method,path=url.pathname;
    requests.push([token,method,path]);
    const response=(status,value)=>({status,json:async()=>value});
    if(path==="/api/me")return response(200,{...identities[token],
      ...(fault==="identity" && token==="editor-fixture"?{admin:true}:{})});
    if(method==="POST"){
      assert.equal(token,"browser-fixture");
      assert.equal(path,"/api/groups");
      assert.equal(group,null);
      const body=JSON.parse(options.body);
      assert.deepEqual(body.leaders,["browser-user","reviewer"]);
      assert.deepEqual(body.members,["writer"]);
      group={...body,id,generation:1,is_member:true};
      return response(201,group);
    }
    if(method==="PUT"){
      assert.equal(path,"/api/groups/"+id);
      assert.deepEqual(JSON.parse(options.body).members,["writer","reader"]);
      if(fault==="write")return response(200,group);
      if(fault==="mutation")group={...group,members:["writer","reader"]};
      return response(403,{});
    }
    assert.equal(method,"GET");
    assert.equal(path,"/api/groups");
    if(fault==="existing")return response(200,[{id}]);
    if(group===null)return response(200,[]);
    if(token==="reader-fixture"||token==="reader-fixture-auditor")
      return response(200,fault==="extra-member"?[group]:[]);
    return response(200,[group]);
  };
  return {request,requests};
}
(async()=>{
  const accepted=fixture();
  assert.equal(await seedGuideRoles(origin,accepted.request),id);
  assert.equal(accepted.requests.length,17);
  assert.deepEqual(accepted.requests.filter(([,method])=>method==="PUT").map(([actor])=>actor),
    ["editor-fixture","reader-fixture","reader-fixture-auditor"]);
  for(const [fault,message] of [["identity",/Expected values/],["existing",/新規/],
    ["extra-member",/非所属/],["write",/PUT/],["mutation",/拒否後/]]){
    await assert.rejects(()=>seedGuideRoles(origin,fixture(fault).request),message);
  }
  const external=fixture();
  await assert.rejects(()=>seedGuideRoles("https://example.invalid/",external.request));
  assert.deepEqual(external.requests,[]);
})().catch(e=>{console.error(e);process.exitCode=1});
""",
        ],
        check=True,
    )

    # 本物のCLIを別Nodeプロセスから起動。合成PlaywrightはChromeを起動せず、起動依存・
    # コンテキスト作成・実資材コピー・意図した失敗時のブラウザー解放だけを検査する。
    smoke = tmp_path / "guide-cli-smoke"
    guide = smoke / "build/evidence/screenshots/guide-images"
    guide.mkdir(parents=True)
    (guide / "fixture.png").write_bytes(valid_png.read_bytes())
    (smoke / "packages/frontend/dist").mkdir(parents=True)
    preload = smoke / "playwright-fixture.cjs"
    preload.write_text(
        """
const Module=require("node:module"),assert=require("node:assert/strict");
const load=Module._load;
Module._load=function(name,...args){
  if(name!=="playwright")return load.call(this,name,...args);
  return {chromium:{launch:async options=>{
    assert.deepEqual(options,{headless:true});console.log("guide CLI launched");
    return {
      newContext:async options=>{
        assert.deepEqual(options,{locale:"ja-JP"});console.log("guide CLI context");return {};
      },
      newPage:async()=>{throw Error("guide CLI synthetic stop")},
      close:async()=>console.log("guide CLI closed")
    };
  }}};
};
""",
        encoding="utf-8",
    )
    main = Path("tests/e2e/guide_check.cjs").resolve()

    def cli(entry):
        return subprocess.run(
            ["node", "--require", str(preload), str(entry)], cwd=smoke, capture_output=True, text=True
        )

    actual = cli(main)
    assert actual.returncode == 1 and "guide CLI synthetic stop" in actual.stderr
    assert actual.stdout.splitlines() == ["guide CLI launched", "guide CLI context", "guide CLI closed"]
    assert (smoke / "packages/frontend/dist/guide-images/fixture.png").read_bytes() == valid_png.read_bytes()
    broken = smoke / "missing-import.cjs"
    original = main.read_text(encoding="utf-8")
    statement = 'const {chromium}=require("playwright");'
    assert original.count(statement) == 1
    broken.write_text(original.replace(statement, ""), encoding="utf-8")
    denied = cli(broken)
    assert denied.returncode == 1 and "ReferenceError: chromium is not defined" in denied.stderr
    assert "guide CLI launched" not in denied.stdout

    review = demo_review_evidence(tmp_path / "build/evidence/demo-review", "a" * 40)
    reader_panel = review / "reader-panel"
    intake = tmp_path / "build/evidence/demo-intake"
    intake.mkdir()
    for scene in ("desktop", "tablet", "mobile", "missing-attachment", "before-save-preview"):
        (intake / f"145-import-{scene}.png").touch()
    tablet = tablet_journey_evidence(intake / "tablet-journey")
    from packages.tools.ci.provenance import TABLET_JOURNEY_IMAGES, tablet_journey_images

    # JSONでNodeの撮影固定集合と公開証跡の固定集合を相互照合する。撮影実物は別E2Eで検査。
    assert len(TABLET_JOURNEY_IMAGES) == 10
    subprocess.run(
        [
            "node",
            "-e",
            """
const assert=require("node:assert/strict"),fs=require("node:fs/promises");
const {TABLET_JOURNEY_SCENES,screenshot}=require("./tests/e2e/flows/same_document145.cjs");
(async()=>{
  const expected=JSON.parse(process.argv[1]);
  assert.deepEqual(TABLET_JOURNEY_SCENES.map(name=>"same-document-tablet-"+name+".png").sort(),expected);
  const folder=process.argv[2];
  let calls=0;
  // 独立した画像保存先の合成fixtureで、同じ画像名の既存原本を二重保存しないことを検査。
  const page={screenshot:async({path})=>{calls++;await fs.writeFile(path,"original",{flag:"wx"})}};
  await screenshot(page,"unique",folder);
  await assert.rejects(screenshot(page,"unique",folder),/画面証跡が既に存在/);
  assert.equal(calls,1);
  assert.equal(await fs.readFile(folder+"/unique.png","utf8"),"original");
})().catch(error=>{console.error(error);process.exitCode=1});
""",
            json.dumps(sorted(TABLET_JOURNEY_IMAGES)),
            str(tmp_path / "screenshot-duplicate"),
        ],
        check=True,
    )
    assert tablet_journey_images(tablet) == TABLET_JOURNEY_IMAGES
    extra_tablet = tablet / "unregistered.png"
    extra_tablet.write_bytes(_png(820, 1180))
    with expected_error(ValueError, match="欠落・余剰"):
        tablet_journey_images(tablet)
    extra_tablet.unlink()
    from packages.tools.ci.native_guide_index import DIRECTORY as NATIVE_GUIDES
    from packages.tools.ci.native_print_evidence import DIRECTORY as PRINT_DIRECTORY
    from packages.tools.ci.native_print_evidence import hashes as print_hashes
    from tests.distribution_fixtures import native_guide_evidence, native_print_fixture

    native_guide_evidence(tmp_path / NATIVE_GUIDES)
    print_dir = tmp_path / PRINT_DIRECTORY
    accepted_prints = native_print_fixture(print_dir)["print_artifacts"]
    # このテストは合成原本の構造検査であり、実PDFの生成には別Chrome工程が必須。
    assert print_hashes(print_dir) == accepted_prints
    sample = print_dir / "export-1280.pdf"
    original = sample.read_bytes()
    sample.unlink()
    with expected_error(ValueError, match="不足"):
        print_hashes(print_dir)
    sample.symlink_to(print_dir / "export-320.pdf")
    with expected_error(ValueError, match="通常ファイル"):
        print_hashes(print_dir)
    sample.unlink()
    for corrupt in (b"wrong bytes", b"%PDF-1.4\nmissing end"):
        sample.write_bytes(corrupt)
        with expected_error(ValueError, match="PDF形式"):
            print_hashes(print_dir)
    sample.write_bytes(original)
    report_text = print_dir / "export-1280.txt"
    original_text = report_text.read_bytes()
    for corrupt_text in (
        "見出し 秘密行",
        "見出し 結合の原文\f最後まで印刷されます",
        "見出し 結合の原文\f見出し",
        "見出し\f見出し 最後まで印刷されます",
        original_text.decode() + "秘密行",
        original_text.decode() + "秘密列",
    ):
        report_text.write_text(corrupt_text, encoding="utf-8")
        with expected_error(ValueError, match="抽出証跡"):
            print_hashes(print_dir)
    report_text.write_bytes(original_text)
    emphasis_text = print_dir / "emphasis-print-320.txt"
    emphasis_original = emphasis_text.read_bytes()
    for corrupt in (
        "前重要後 12.5 先確認後 同時",  # missing literal and formula
        emphasis_original.decode() + "==確認==",  # raw highlight should print visually
        emphasis_original.decode() + "秘密列",
    ):
        emphasis_text.write_text(corrupt, encoding="utf-8")
        with expected_error(ValueError, match="抽出証跡"):
            print_hashes(print_dir)
    emphasis_text.write_bytes(emphasis_original)
    chart_text = print_dir / "export-chart-320.txt"
    chart_original = chart_text.read_bytes()
    for corrupt_chart in ("売上 総計", "売上 3500", "総計 3500"):
        chart_text.write_text(corrupt_chart, encoding="utf-8")
        with expected_error(ValueError, match="グラフと集計"):
            print_hashes(print_dir)
    chart_text.write_bytes(chart_original)
    assert print_hashes(print_dir) == accepted_prints
    link = tmp_path / "linked-print"
    link.symlink_to(print_dir, target_is_directory=True)
    with expected_error(ValueError, match="不足"):
        print_hashes(link)
    extra = print_dir / "unknown.pdf"
    extra.touch()
    with expected_error(ValueError, match="不足"):
        print_hashes(print_dir)
    extra.unlink()
    from packages.tools.build_frontend import DIST

    # 別のnative producerも合成時の配布資材を持つ。空の配布元は許さない。
    (tmp_path / DIST).mkdir(parents=True)
    (tmp_path / DIST / "release.json").write_bytes((site / "release.json").read_bytes())
    listed = files(tmp_path, "distribution")
    assert {str(path.relative_to(tmp_path)) for path in (tmp_path / NATIVE_GUIDES).iterdir()} <= set(listed)
    captures = sorted(tablet.iterdir())
    assert {str(path.relative_to(tmp_path)) for path in captures} <= set(listed)
    for path in captures:
        original = path.read_bytes()
        path.unlink()
        with expected_error(ValueError, match="タブレット通し検証の証跡に欠落"):
            files(tmp_path, "distribution")
        path.write_bytes(original)
    first = captures[0]
    original = first.read_bytes()
    for invalid in (_png(390, 1180), _png(820, 844), captures[1].read_bytes()):
        first.write_bytes(invalid)
        with expected_error(ValueError, match="タブレット通し検証の画像が不正または重複"):
            files(tmp_path, "distribution")
    first.write_bytes(original)
    assert {str((directory / name).relative_to(tmp_path)) for name in FILES} <= set(listed)
    assert {str(path.relative_to(tmp_path)) for path in reader_panel.iterdir()} <= set(listed)
    for capture in sorted(intake.glob("*.png")):
        assert str(capture.relative_to(tmp_path)) in listed
        capture.unlink()
        with expected_error(ValueError, match="取り込み画面の証跡が不足"):
            files(tmp_path, "distribution")
        capture.touch()
    extra = intake / "unregistered.png"
    extra.touch()
    with expected_error(ValueError, match="取り込み画面の証跡が不足"):
        files(tmp_path, "distribution")
    extra.unlink()
    first, second = sorted(directory.iterdir())[:2]
    first.write_bytes(second.read_bytes())
    with expected_error(ValueError, match="重複"):
        manifest(directory)
    first.write_bytes(b"invalid")
    with expected_error(ValueError, match="PNG形式"):
        manifest(directory)
    first.unlink()
    with expected_error(ValueError, match="不足"):
        manifest(directory)
    with expected_error(ValueError, match="欠落"):
        files(tmp_path, "distribution")


def test_header_search_uses_committed_text():
    """日本語確定前のキーで画面遷移せず、確定した語だけで横断検索してから通常のEnterで選ぶ。"""
    source = ast.parse((FRONT / "components/shell.py").read_text(encoding="utf-8"))
    (combobox,) = [
        call
        for call in ast.walk(source)
        if isinstance(call, ast.Call)
        and any(
            keyword.arg == "id"
            and isinstance(keyword.value, ast.Constant)
            and keyword.value.value == "screen-search"
            for keyword in call.keywords
        )
    ]
    handlers = {keyword.arg for keyword in combobox.keywords}
    assert {"on_input", "on_keydown", "on_compositionstart", "on_compositionend"} <= handlers
    portal = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert 'await require("./flows/header_search_ime145.cjs")(page,' in portal
    screenshots = json.loads(Path("tests/e2e/screens.json").read_text(encoding="utf-8"))
    assert screenshots["145-header-search-ime"].startswith("UI-056：")
    assert 'capture("145-header-search-ime", field)' in portal


def test_attachment_failure_then_retry_uses_same_revision(expected_error):
    """本文と添付欄で結果を共有する。一時障害は同じ版で再試行し、権限失効や古い版では一覧を開き直す。"""
    import asyncio
    import base64
    from types import SimpleNamespace

    from packages.frontend.src.web_app.actions.attachment_download import attachment_saver, transfer_attachment

    portal = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert 'await require("./flows/attachment_feedback145.cjs")(browser, portal, undefined,' in portal
    assert 'await require("./flows/inline_attachment145.cjs")(browser, portal)' in portal

    events = []
    name = "旅費 精算書.xlsx"
    document, revision = "a" * 32, "1" * 32
    requests = []

    async def request(path, *, binary):
        requests.append((path, binary))
        events.append("request")
        if len(requests) == 1:
            raise ValueError("一時的に取得できません。")
        return b"PK\x03\x04\x00\xff"

    def create_element(tag):
        assert tag == "a"
        anchor = SimpleNamespace()

        def click():
            prefix, data = anchor.href.split(",", 1)
            assert prefix == "data:application/octet-stream;base64"
            events.append((anchor.download, base64.b64decode(data, validate=True)))

        anchor.click = click
        return anchor

    save_attachment = attachment_saver(SimpleNamespace(createElement=create_element))

    async def attempt():
        await transfer_attachment(request, events.append, save_attachment, document, name, False, revision)

    with expected_error(ValueError, match="同じ添付ファイルのボタンから再試行できます"):
        asyncio.run(attempt())
    progress = f"「{name}」を取得しています…"
    assert events == [progress, "request"]
    asyncio.run(attempt())
    url = (
        f"documents/{document}/attachments/%E6%97%85%E8%B2%BB%20%E7%B2%BE%E7%AE%97%E6%9B%B8.xlsx"
        f"?workspace=false&revision={revision}"
    )
    assert requests == [(url, True), (url, True)]
    assert events[2:] == [
        progress,
        "request",
        (name, b"PK\x03\x04\x00\xff"),
        f"「{name}」を取得し、ブラウザーでダウンロードを開始しました。",
    ]

    class Unavailable(ValueError):
        pass

    async def unavailable(path, *, binary):
        assert (path, binary) == (url, True)
        raise Unavailable("文書を取得できません。")

    async def try_unavailable():
        await transfer_attachment(
            unavailable, events.append, save_attachment, document, name, False, revision, unavailable=Unavailable
        )

    before = len(events)
    with expected_error(Unavailable, match="文書を取得できません"):
        asyncio.run(try_unavailable())
    assert events[before:] == [progress], "再試行や取得成功を通知しない"


def test_purpose_menu_matches_permissions_and_addresses():
    """プロフィールは氏名欄から入力でき、未編集ならすぐに、編集後は破棄確認を経て保存せずに中止し、起点に戻る。狭幅の目的別ナビは Escape で画面を変えずに閉じてメニューボタンに戻る。許可された画面だけを表示し、一覧の先頭・近傍・節目・最後に移動できる。一覧に戻ると検索条件・ページ・位置・焦点を復元し、共有URLを維持する。検索解除で表示範囲を変えない。最後のページが消えたら条件を保って戻る。閲覧失効後に棚を再取得すると古い題名や件数を残さない。"""
    from packages.frontend.src.web_app.routing.navigation import PATHS, address, decode, menu

    script = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert 'await require("./flows/profile_cancel116.cjs")(page)' in script
    assert 'await require("./flows/navigation116.cjs")(page,capture)' in script
    screens = json.loads(Path("tests/e2e/screens.json").read_text(encoding="utf-8"))
    for mode in ("light", "dark"):
        for state in ("open", "closed"):
            assert screens[f"116-nav-{state}-{mode}"].startswith("UI-003：")
            for role in ("reader", "writer", "reviewer", "leader", "admin", "auditor"):
                assert screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：")
    for flow in ("accountRoles", "accountWorkRoles"):
        assert f'await require("./flows/navigation116.cjs").{flow}(browser,portal,captureOn)' in script
    assert 'await require("./flows/shared_palette116.cjs")(loginPage)' in script
    assert 'await require("./flows/background_layers116.cjs")(loginPage)' in script
    assert 'await require("./flows/list_return112.cjs")(browser, portal,captureOn)' in script
    lifecycle = Path("tests/e2e/lifecycle.cjs").read_text(encoding="utf-8")
    assert 'await localLifecycle(browser,"http://127.0.0.1:"' in lifecycle
    assert (
        'return await lifecycle(...users,name,native?null:require("./flows/revocation145.cjs"),checkpoint,guideCapture,native)'
        in lifecycle
    )
    assert 'require("./lifecycle.cjs").localLifecycle(browser,origin,{native:true})' in script
    assert 'require("./native_travel_runner.cjs")' in script
    assert "const latest=native && await reviseTravel(owner,approver,viewer,path,name,published)" in lifecycle
    assert "const saved=await checkTravel(viewer,path,first)" in lifecycle
    assert "assert.deepEqual(pending.spreadsheet,saved)" in lifecycle
    assert "await checkTravel(viewer,path,current.published,true)" in lifecycle
    assert "assert.deepEqual(old.spreadsheet,saved)" in lifecycle
    assert 'for(const id of [published.published,latest])await api(viewer,path+"?revision="+id,404)' in lifecycle

    reader = {"admin": False, "auditor": False}
    choices = menu(reader, [], [], [])
    assert set(choices) == {"文書を探す", "タスク", "組織・管理"}
    assert choices["組織・管理"] == ["組織"]
    assert menu(reader, [], [{}], [])["編集・公開"] == ["編集・承認"]
    assert menu(reader, [{}], [], [])["編集・公開"] == ["編集・承認", "レビュー"]
    assert "閲覧状況" in menu(reader, [], [], [{"can_view_metrics": True}])["組織・管理"]
    admin = menu({"admin": True, "auditor": True}, [{}], [], [])
    assert {page for section in admin.values() for page in section} == set(PATHS)
    for page in PATHS:
        assert decode(address(page)) == (page, "", {})
    params = {"q": "申請 & 部署", "tag": "abc", "p": "2"}
    assert decode(address("文書", **params)) == ("文書", "", params)
    key = "a" * 32
    assert address("文書", key) == "#document/" + key
    assert decode(address("文書", key)) == ("文書", key, {})


def test_task_share_routes(expected_error):
    """公開版・作業版・承認の旧新URLと件名を復元し、種類・長さが不正な識別子を拒否する。"""
    from packages.frontend.src.web_app.routing.navigation import address, decode, share_text, valid_detail

    doc, revision, grant = "a" * 32, "b" * 32, "c" * 64
    for page, key, params, subject in (
        ("文書", doc, {}, "題名"),
        ("編集・承認", doc, {"revision": revision}, "公開承認：題名"),
        ("閲覧申請", grant, {}, "閲覧承認：題名"),
    ):
        href = address(page, key, **params)
        assert decode(href) == (page, key, params) and valid_detail(*decode(href))
        assert (
            share_text("https://example.invalid/", " 題名 ", page, key, **params)
            == subject + "\nhttps://example.invalid/" + href
        )
    assert decode("#document/" + doc) == decode("#/documents/" + doc)
    for page, key, params in (("閲覧申請", doc, {}), ("組織", doc, {}), ("編集・承認", doc, {"revision": "bad"})):
        assert not valid_detail(page, key, params)
        with expected_error(ValueError, match="共有先"):
            share_text("https://example.invalid", "題", page, key, **params)


def test_space_navigation_preserves_visible_scope(expected_error):
    """閲覧可能な一覧の文書だけをスペースで絞り込み、同名の所属や非表示の上位組織と混同しない。"""
    from packages.frontend.src.web_app.routing.navigation import address, catalog_support, decode, space_index

    identity = {"subject": "reader", "admin": False, "auditor": False}
    assert catalog_support(identity | {"catalog_paging": True})
    assert catalog_support(identity | {"catalog_paging": True, "display_name": "表示名"})
    assert not catalog_support(identity)
    assert not catalog_support(identity | {"display_name": "表示名"})
    assert not catalog_support(identity | {"approval_graph_enabled": True})
    assert not catalog_support(identity | {"approval_graph_enabled": True, "native_spreadsheets": True})
    for malformed in (
        identity | {"catalog_paging": False},
        identity | {"catalog_paging": "1"},
        identity | {"subject": ""},
        identity | {"display_name": True},
        identity | {"display_name": "表示名", "unexpected": 1},
        identity | {"approval_graph_enabled": 1},
        identity | {"unexpected": 1},
    ):
        with expected_error(ValueError, match="互換性"):
            catalog_support(malformed)

    groups = [
        {"id": "department", "kind": "部署", "name": "公開部署"},
        {"id": "first", "kind": "プロジェクト", "name": "同名", "parent": "department"},
        {"id": "second", "kind": "プロジェクト", "name": "同名", "parent": "secret"},
        {"id": "empty", "kind": "部署", "name": "文書なし"},
    ]
    documents = [
        {"id": "a", "project": "first"},
        {"id": "b", "project": "second"},
        {"id": "c", "project": "secret"},
        {"id": "d"},
    ]
    assert space_index(groups, documents) == {
        "department": ("公開部署", {"a"}),
        "first": ("同名", {"a"}),
        "second": ("同名", {"b"}),
    }
    params = {"space": "second", "p": "2", "q": "申請", "shelf": "最近"}
    assert decode(address("文書", **params)) == ("文書", "", params)


def test_editor_preview_contract(expected_error):
    """保存用の節と表示要素を分離し、見出し・タイトルの入力エラーとプレビューの無害な表示を確かめる。"""
    from packages.frontend.src.web_app.editor import blocks, sections, validate_title
    from packages.tools.build_frontend import editor_contract

    limit = editor_contract()["TITLE_MAX"]
    assert validate_title(" 題名 ", limit) == "題名"
    for invalid in ("   ", "あ" * (limit + 1)):
        with expected_error(ValueError, match="文書名"):
            validate_title(invalid, limit)
    with expected_error(ValueError, match="見出しと本文"):
        sections("## 見出し")
    [old, new] = sections("## 既存\n本文\n## 手順\n- **確認**と`実行`\n<img src=x>")
    assert blocks(old["text"]) == [("p", [("span", "本文")])]
    assert blocks(new["text"]) == [
        ("ul", [[("strong", "確認"), ("span", "と"), ("code", "実行")]]),
        ("p", [("span", "<img src=x>")]),
    ]


def test_editor_table_contract():
    """表のセルと原文を保ち、不正な区切りや列数のずれ、HTMLは文字として表示する。"""
    from packages.frontend.src.web_app.editor import blocks, sections

    source = "## 案内\n|項目|値|\n|:---|---:|\n|**確認**|A\\|B|\n|<b>|記録|\n|余分|な|列|"
    section = sections(source)[0]
    assert "## " + section["heading"] + "\n" + section["text"] == source
    table, other = blocks(section["text"])
    assert table[0] == "table" and len(table[1]) == 3
    assert table[1][1] == [[("strong", "確認")], [("span", "A|B")]]
    assert table[1][2][0] == [("span", "<b>")]
    assert other == ("p", [("span", "|余分|な|列|")])
    assert all(tag == "p" for tag, _ in blocks("|列|\n|--|\n|値|"))


def test_task_board():
    """兼務者のタスク件数と最終ページが一致し、失効した閲覧承認に操作画面を出さない。"""
    from datetime import datetime

    from packages.frontend.src.web_app.routing.navigation import access_detail_available, board_page, elapsed

    assert (
        elapsed("2026-01-01T00:00:00Z", datetime.fromisoformat("2026-01-02T10:02:00+09:00"))
        == "経過 1日 1時間 2分"
    )
    threads = [{"id": str(i), "reporter": "本人"} for i in range(52)]
    work = [dict(progress={"status": "承認待ち"}, applicant="申請者")]
    page, counts, current, last = board_page(threads, work, [{}], "問い合わせ", 99)
    assert counts == {"すべて": 54, "問い合わせ": 52, "閲覧承認": 1, "公開承認": 1}
    assert current == last > 1 and page[-1][1]["id"] == "51"
    assert board_page([], [], [], "公開承認", 1)[0] == []
    assert not access_detail_available("取消済み")
    assert not access_detail_available("再申請が必要")
    assert access_detail_available("承認待ち")
    assert access_detail_available("承認済み")


def test_rich_editor_roundtrip_contract():
    """空の節から書き始めても、見出し・リスト・表・強調・対応外の記法と相対リンクを原文に残す。"""
    from packages.frontend.src.web_app.editor import (
        blocks,
        inline,
        inline_link,
        sections,
        visual_blocks,
        visual_inline,
    )

    source = (
        "## 精算期限\n帰着後==**3営業日以内**==に提出する。\n"
        "### 持ち物\n1. 領収書\n2. 精算票\n\n|項目|内容|\n|:---|---:|\n|旅費|実費|\n"
        "```text\n## 設定の見出し\n-- 保持 --\n```\n> 原文の注記\n[精算票](<./旅費 精算書.xlsx>)"
    )
    blank = list(visual_blocks("## 概要\n"))
    assert blank == [("h2", "## 概要", "概要"), ("blank", "", None)]
    assert blocks("## 概要\n") == [("h3", [("span", "概要")])]
    entries = list(visual_blocks(source))
    assert "\n".join(raw for _, raw, _ in entries) == source
    assert [tag for tag, _, _ in entries] == ["h2", "p", "h3", "list", "list", "blank", "table", "raw", "raw", "p"]
    assert inline("**==重要==**、==目印==") == [("strong_mark", "重要"), ("span", "、"), ("mark", "目印")]
    assert [kind for kind, _ in blocks(source)] == ["h3", "p", "h4", "ol", "table", "pre", "p", "p"]
    link = inline_link("精算票", "./旅費 精算書.xlsx")
    assert link == "[精算票](<./旅費 精算書.xlsx>)"
    assert list(visual_inline(link)) == [("link", "精算票", "./旅費 精算書.xlsx")]
    for label, url in (
        ("精算票", "../別の文書"),
        ("不正]ラベル", "./書類"),
        ("", "./書類"),
        ("確認", "urn:other"),
    ):
        assert inline_link(label, url) is None
    assert list(visual_inline("[別の文書](../ファイル)")) == [("span", "[別の文書](../ファイル)", None)]

    for fence in (
        "```settings\n## 設定用見出し\nvalue = [1,2]\n```",
        "~~~~md\n## 内部の見出し\n~~~\n## 閉じていない内部見出し\n~~~~",
        "````md\n## 内部の見出し\n```\n~~~\n## 別の内部見出し\n`````",
    ):
        document = f"## 最初\n本文\n{fence}\n## 次の節\n次の本文"
        assert sections(document) == [
            {"heading": "最初", "text": "本文\n" + fence},
            {"heading": "次の節", "text": "次の本文"},
        ]
        assert blocks(sections(document)[0]["text"])[1] == ("pre", [("span", fence)])
    for unclosed in (
        "```md\n## 未閉鎖\n本文",
        "~~~~md\n~~~\n## 未閉鎖\n本文",
        "````md\n~~~\n```\n## 未閉鎖\n本文",
    ):
        body = "本文\n" + unclosed
        assert sections("## 節\n" + body) == [{"heading": "節", "text": body}]
        assert blocks(body)[1] == ("pre", [("span", unclosed)])


def test_notice_feed_is_visible_on_entry():
    """通知画面を開くと未読と要対応が別に見え、取得できない場合は件数を出さず再試行できる。"""
    source = (FRONT / "components/ui.py").read_text(encoding="utf-8")
    assert 'next_page["feed"] = await request("messages")' in source
    assert 'next_page["feed_load_failed"] = True' in source
    page = (FRONT / "app.py").read_text(encoding="utf-8")
    assert 'id="notice-count", role="status"' in page
    assert 'feed=await request("messages"), feed_load_failed=False' in page
    script = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert script.count("[notice-unavailable-count]") == 1
    assert script.count("[notice-count-status]") == 1


def test_notice_tabs_share_receipts_only_for_same_reader():
    """同じ本人の別タブに既読を反映し、要対応と別利用者の未読・閲覧範囲を変えない。"""
    driver = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert driver.count('require("./flows/notice_tabs109.cjs")') == 1
    case = Path("tests/e2e/flows/notice_tabs109.cjs").read_text(encoding="utf-8")
    assert case.count("[notice-tab-hides-stale]") == 1
    assert case.count("[notice-tab-refetch]") == 1
    assert case.count("[notice-tab-same-user]") == 1
    assert case.count("[notice-tab-pending-retained]") == 1
    assert case.count("[notice-tab-other-user]") == 1
    scenes = json.loads(Path("tests/e2e/screens.json").read_text(encoding="utf-8"))
    assert scenes["109-notice-tab-read"].startswith("UI-062：")


def test_publication_control_explains_each_effect():
    """受付停止と掲載停止、受付再開と再公開で、承認済みの閲覧に及ぶ違いを確定前に確認できる。掲載停止中は承認結果と公開履歴で停止対象の版を旧版と区別できる。通常の改訂では閲覧を続けられ、閲覧範囲の変更後は再承認で同じ版を読める。"""
    source = (FRONT / "pages/workspace.py").read_text(encoding="utf-8")
    assignments = [
        node.value
        for node in ast.parse(source).body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name) and target.id == "PUBLICATION_CONFIRMATIONS" for target in node.targets
        )
    ]
    assert len(assignments) == 1
    messages = ast.literal_eval(assignments[0])
    assert set(messages) == {"受付停止", "掲載停止", "受付再開", "再公開"}
    assert len(set(messages.values())) == 4
    assert 'window.confirm(action + "を確定しますか？\\n" + PUBLICATION_CONFIRMATIONS[action])' in source
    script = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    assert script.count('require("./flows/publication_control110.cjs")') == 1
    browser = Path("tests/e2e/flows/publication_control110.cjs").read_text(encoding="utf-8")
    assert browser.count("[publication-intent]") == 1
    assert browser.count("[publication-cancel]") == 1
    assert browser.count("[intake-close-keeps-access]") == 1
    assert browser.count("[publication-paused-badge]") == 1
    assert browser.count("[publication-history-state]") == 1
    assert browser.count("[revision-keeps-grant]") == 1
    assert browser.count("[scope-needs-approval]") == 1
    scenes = json.loads(Path("tests/e2e/screens.json").read_text(encoding="utf-8"))
    assert scenes["110-publication-paused"].startswith("PUB-048：")
    assert scenes["110-revision-grant"].startswith("PUB-048：")


def test_document_create_recovery_contract(expected_error):
    """作成確定後の取得失敗で新たな作成要求を出さず、同条件だけで作成済み文書を開く。"""
    import asyncio
    from copy import deepcopy

    class ServiceUnavailable(ValueError):
        pass

    source = ast.parse((FRONT / "pages/workspace.py").read_text(encoding="utf-8"))
    names = {"created_document", "open_created_document", "create_doc", "prepare_import"}
    functions = [item for item in source.body if isinstance(item, ast.AsyncFunctionDef) and item.name in names]
    assert len(functions) == len(names)
    from types import SimpleNamespace

    proposed = {"steps": ["admin"], "access_steps": []}
    sent, opened = [], []
    confirmations = [False, True]
    project = ["project"]
    pending, state = {}, {}
    obj = {"id": "created"}
    faults = {"create": True, "open": True}

    async def request(path, method, payload):
        assert path == "documents" and method == "POST"
        sent.append(deepcopy(payload))
        if faults["create"]:
            raise ServiceUnavailable("作成不能")
        return obj

    async def open_doc(data, workspace, *, recover_created):
        assert workspace and recover_created
        opened.append(data["id"])
        if faults["open"]:
            raise ServiceUnavailable("取得不能")
        state.update(view={"settings": {"id": data["id"]}}, denied=False)

    namespace = {
        "request": request,
        "open_doc": open_doc,
        "conditions": lambda: deepcopy(proposed),
        "value": lambda key: project[0] if key == "project" else None,
        "state": state,
        "ServiceUnavailable": ServiceUnavailable,
        "window": SimpleNamespace(confirm=lambda _: confirmations.pop(0)),
    }
    load_screen(
        compile(ast.Module(body=functions, type_ignores=[]), str(FRONT / "pages/workspace.py"), "exec"), namespace
    )

    with asyncio.Runner() as runner:
        with expected_error(ValueError, match="作成の結果を確認できません"):
            runner.run(namespace["create_doc"](pending))
        assert pending == {"uncertain": True} and len(sent) == 1
        faults["create"] = False
        with expected_error(ValueError, match="再実行を中止"):
            runner.run(namespace["create_doc"](pending))
        assert len(sent) == 1
        with expected_error(ValueError, match="文書は作成済み"):
            runner.run(namespace["create_doc"](pending))
        assert pending["document"] == obj and len(sent) == 2
        project[0] = "another"
        with expected_error(ValueError, match="元の条件"):
            runner.run(namespace["create_doc"](pending))
        assert len(sent) == 2 and opened == ["created"]
        project[0] = "project"
        proposed["steps"] = []
        with expected_error(ValueError, match="元の条件"):
            runner.run(namespace["prepare_import"]("project", {}, pending))
        assert len(sent) == 2
        proposed["steps"] = ["admin"]
        faults["open"] = False
        runner.run(namespace["prepare_import"]("project", {"title": "合成"}, pending))
        assert len(sent) == 2 and opened == ["created", "created"]
        assert state["view"]["intake"] == {"title": "合成"}
        fresh = {}
        runner.run(namespace["create_doc"](fresh))
        assert len(sent) == 3


def test_editor_structure_contract():
    """編集の見出し・リスト・表の追加行と未対応原文を損なわず、PCと狭幅のIME取消・再保存をブラウザーで実行する。"""
    from packages.frontend.src.web_app.editor import blocks, sections, visual_blocks

    original = (
        "## 概要\n精算票を確認します。\n\n```settings\n## 設定用見出し\nvalue = [1,2]\n```\n> 変更しない注記"
    )
    paragraph = "精算票を確認します。"
    for marker, tag in (("### ", "h3"), ("- ", "list"), ("1. ", "list"), ("## ", "h2"), ("", "p")):
        source = original.replace(paragraph, marker + paragraph)
        nodes = list(visual_blocks(source))
        assert nodes[1][0] == tag
        assert "\n".join(raw for _, raw, _ in nodes) == source
        assert nodes[-2:] == [
            ("raw", "```settings\n## 設定用見出し\nvalue = [1,2]\n```", None),
            ("raw", "> 変更しない注記", None),
        ]
    for row in ("|||", "|交通費|領収書|"):
        source = original.replace(paragraph, paragraph + "\n|項目|内容|\n|---|---|\n|入力|入力|\n" + row)
        items = list(visual_blocks(source))
        table = items[2]
        assert table[0] == "table"
        assert table[2][1][-1] == (["", ""] if row == "|||" else ["交通費", "領収書"])
        assert "\n".join(raw for _, raw, _ in items) == source
        section = sections(source)[0]
        assert section["heading"] == "概要"
        assert [kind for kind, _ in blocks(section["text"])] == ["p", "table", "pre", "p"]
    entry = Path("tests/e2e/rich_editor.cjs").read_text()
    scenario = Path("tests/e2e/flows/editor_structure145.cjs").read_text()
    assert entry.count('require("./flows/editor_structure145.cjs")') == 1
    assert 'Input.imeSetComposition",{text:"",selectionStart:0,selectionEnd:0}' in scenario
    assert "変換を取り消して選択前の原文を保持する" in scenario
    assert "[1280,390]" in scenario


def test_recent_product_guide_guard(expected_error):
    """作業版・閲覧状況のページ、作成復帰、整形原文の各業務案内と実追試の同時欠落や誤リンクを拒む。"""
    from copy import deepcopy

    from packages.tools.ci.guide_traceability import (
        MAP,
        RECENT_PRODUCT_STEPS,
        browser_sources,
        load,
        validate_recent_guides,
    )

    manifest = load(MAP)
    followups = load(Path("tests/e2e/guide_followups.json"))
    guides = {shot: (role, page, instruction) for role, rows in GUIDES.items() for page, shot, instruction in rows}
    sources = browser_sources()
    assert len(RECENT_PRODUCT_STEPS) == 29
    assert {row[1] for row in RECENT_PRODUCT_STEPS} == {
        "ACCESS-035",
        "QA-133",
        "QA-134",
        "QA-141",
        "UI-053",
        "UI-054",
        "UI-055",
    }
    validate_recent_guides(manifest, guides, followups, sources)
    for shot, cid, role, slug, file, marker, cues in RECENT_PRODUCT_STEPS:
        bad, steps, registered = deepcopy(manifest), guides.copy(), followups.copy()
        # 正本・索引・表示案内を同時に削除しても、この機能の登録自体を必須にする。
        for key in ("screens", "guide"):
            bad["user"][cid][key].remove(shot)
        bad["manual_steps"].pop(shot)
        steps.pop(shot)
        registered.pop(shot)
        with expected_error(ValueError, match=shot):
            validate_recent_guides(bad, steps, registered, sources)
        bad = deepcopy(manifest)
        bad["user"][cid]["followups"].remove(["portal", "tests/e2e/flows/" + file, marker])
        with expected_error(ValueError, match=shot):
            validate_recent_guides(bad, guides, followups, sources)
        # 案内と索引が別の条件を指したり、注意事項の意味を同時に失ったりしてはいけない。
        broken = deepcopy(followups)
        broken[shot][-1] = "UI-001"
        with expected_error(ValueError, match=shot):
            validate_recent_guides(manifest, guides, broken, sources)
        bad, steps = deepcopy(manifest), guides.copy()
        instruction = guides[shot][2].replace(cues[0], "別の操作")
        bad["manual_steps"][shot] = instruction
        steps[shot] = (*guides[shot][:2], instruction)
        with expected_error(ValueError, match=shot):
            validate_recent_guides(bad, steps, followups, sources)
        broken_sources = deepcopy(sources)
        path = Path("tests/e2e/flows") / file
        broken_sources["portal"][path] = broken_sources["portal"][path].replace(marker, "別の観測")
        with expected_error(ValueError, match=shot):
            validate_recent_guides(manifest, guides, followups, broken_sources)
        broken_sources = deepcopy(sources)
        broken_sources["portal"][path] = broken_sources["portal"][path].replace(f'"{shot}"', '"別の撮影"')
        with expected_error(ValueError, match=shot):
            validate_recent_guides(manifest, guides, followups, broken_sources)


def test_structured_quote_projection():
    """引用原文を見出し・箇条書き・表・コード・添付の表示位置へ一意に対応させ、曖昧な引用は節だけを示す。"""
    from packages.frontend.src.web_app.actions.markdown_import import reader_ranges
    from packages.frontend.src.web_app.editor import (
        blocks,
        source_blocks,
        structured_quote,
        table_quotes,
        unique_quote,
    )

    def visible(pieces, bounds):
        text = "".join(value for _, value in pieces)
        return text[slice(*bounds)] if bounds is not None else ""

    for raw, excerpt, expected in (
        ("- **印刷の提出は4営業日以内。** 続き", "- **印刷の提出は4営業日以内。", "印刷の提出は4営業日以内。"),
        ("1. 確認書を提出する。 次", "1. 確認書を提出する。", "確認書を提出する。"),
        ("## 提出期限です。", "## 提出期限です。", "提出期限です。"),
        ("期限 **期限**", "**期限**", "期限"),
        ("==**先頭 原文 後尾**==", "原文", "原文"),
        ("> 監査票の提出は毎月10日です。", "> 監査票の提出は毎月10日です。", "> 監査票の提出は毎月10日です。"),
        (
            "\x60\x60\x60settings\n**コードの確認値は42です。**\n\x60\x60\x60",
            "**コードの確認値は42です。",
            "**コードの確認値は42です。",
        ),
    ):
        [(tag, entries, source)] = source_blocks(raw)
        assert blocks(raw) == [(tag, entries)]
        if tag in ("ol", "ul"):
            [entries], [source] = entries, source
        bounds = structured_quote(source, excerpt, tag)
        assert visible(entries, bounds) == expected
    assert structured_quote("期限 **期限**", "**期限**", "p") == (3, 5), "同じ表示文字の手前側を誤って強調しない"
    assert unique_quote("確認です。\n確認です。", "確認です。") is None
    assert unique_quote("aaa", "aa") is None
    assert unique_quote("他の節の原文です。", "この節の引用") is None
    assert unique_quote("本文", "") is None
    table = "|項目|条件|\n|---|---|\n|点検|**点検証明は7営業日以内。**|\n|確認|A\\|B|"
    [(tag, rows, raw_rows)] = source_blocks(table)
    assert tag == "table" and blocks(table) == [(tag, rows)]
    assert raw_rows == ["|項目|条件|", "|点検|**点検証明は7営業日以内。**|", "|確認|A\\|B|"]
    excerpt = "|点検|**点検証明は7営業日以内。"
    assert [
        visible(cell, bounds) for cell, bounds in zip(rows[1], table_quotes(raw_rows[1], excerpt), strict=True)
    ] == [
        "点検",
        "点検証明は7営業日以内。",
    ]
    assert table_quotes(raw_rows[0], excerpt) == [None, None]
    assert table_quotes(raw_rows[2], excerpt) == [None, None]
    assert [
        visible(cell, bounds) for cell, bounds in zip(rows[2], table_quotes(raw_rows[2], r"A\|B"), strict=True)
    ] == ["", "A|B"]
    assert table_quotes(raw_rows[2], "|B") == [None, None], "エスケープ途中を表示上の根拠にしない"
    text = "添付資料は[照合票](./照合票.txt)です。"
    labels = list(reader_ranges(text, ["照合票.txt"]))
    assert labels == [
        ("添付資料は", None, None, (0, 5)),
        ("照合票", "attachment", "照合票.txt", (6, 9)),
        ("です。", None, None, (21, 24)),
    ]
    assert [text[start:end] for _, _, _, (start, end) in labels] == [label for label, _, _, _ in labels]
    # 通常文字・既存の強調文字・強調なしのDOMと引用属性を独立に確かめる。
    from contextlib import contextmanager
    from types import SimpleNamespace

    source = ast.parse((FRONT / "actions/reader_ai.py").read_text())
    function = next(
        node for node in source.body if isinstance(node, ast.FunctionDef) and node.name == "draw_evidence"
    )
    calls = []

    def tag(name):
        @contextmanager
        def wrapper():
            calls.append(("open", name))
            yield
            calls.append(("close", name))

        def add(*args, **attributes):
            if not args:
                return wrapper()
            calls.append((name, args[0], attributes))
            return None

        return add

    ns = {
        "ExitStack": ExitStack,
        "t": SimpleNamespace(**{name: tag(name) for name in ("span", "strong", "mark", "em", "u", "code")}),
    }
    load_screen(
        compile(ast.Module(body=[function], type_ignores=[]), str(FRONT / "actions/reader_ai.py"), "exec"), ns
    )
    draw = ns["draw_evidence"]
    quote = {"data_reader_quote": True, "tabindex": "-1"}
    for kind, outer, inner in (
        ("span", "span", "span"),
        ("strong", "strong", "span"),
        ("strong_mark", "strong", "mark"),
        ("mark", "mark", "span"),
        ("code", "code", "span"),
    ):
        calls.clear()
        draw([(kind, "前根拠後")], (1, 3))
        assert calls == [
            ("open", outer),
            (inner, "前", {}),
            ("mark", "根拠", quote),
            (inner, "後", {}),
            ("close", outer),
        ]
    calls.clear()
    draw([("span", "前"), ("strong_mark", "根拠"), ("span", "後")], (1, 3))
    assert calls == [
        ("span", "前", {}),
        ("open", "strong"),
        ("mark", "根拠", quote),
        ("close", "strong"),
        ("span", "後", {}),
    ]
    calls.clear()
    draw([("strong_mark", "既存の強調"), ("span", "通常")], None)
    assert calls == [("open", "strong"), ("mark", "既存の強調", {}), ("close", "strong"), ("span", "通常", {})]
    calls.clear()
    handled = []
    draw([("span", "添付")], (0, 2), lambda kind, text, selection: handled.append((kind, text, selection)) or True)
    assert handled == [("span", "添付", (0, 2))] and calls == []

    flow = Path("tests/e2e/flows/reader_structured_quote157.cjs").read_text()
    entry = Path("tests/e2e/portal.cjs").read_text()
    assert entry.count('require("./flows/reader_structured_quote157.cjs")') == 1
    assert "[structured-quote-exact]" in flow and "[structured-quote-ambiguous]" in flow
    assert "[structured-quote-attachment]" in flow and "[1280,390]" in flow

    # POSTの到着後も前回答DOMが残る競合・再確認失敗・別版/別節の遷移を決定的な局所モデルで検査する。
    # 実Browser試験とは別であり、実通信・実DOMの合格をこのモデルだけで代替しない。
    import subprocess

    subprocess.run(
        [
            "node",
            "-e",
            """
const assert=require("node:assert/strict");
const {openCurrentQuote}=require("./tests/e2e/flows/reader_structured_quote157.cjs");
const doc={id:"doc",revision:"new"};
const previous="#/documents/doc?revision=new&section=3";
const current="#/documents/doc?revision=new&section=4";
const test={query:"コードの確認値",text:"原文",answer:"引用"};
const hit={document:doc.id,revision:doc.revision,section:4,text:test.text,title:"合成",number:2,heading:"コード確認値"};
function model({status=200,rows=[{id:doc.id,revision:doc.revision,requires_request:false}],
  query=test.query,target=current,post={query:test.query,document:doc.id},
  revisionStatus=200,revisionBody={id:doc.revision,sections:[{},{},{},{text:test.text}]},
  revisionPath="/api/documents/doc?revision=new"}={}){
  let url=new URL(previous,"http://127.0.0.1/").href,busy=true,rendered=false,clicks=0;
  const response=(path,method,code,body,data)=>({
    url:()=>new URL(path,url).href,request:()=>({method:()=>method,postDataJSON:()=>data}),
    status:()=>code,json:async()=>body
  });
  const answer=response("/api/answers","POST",200,{status:"引用",citations:[hit],answer:test.answer},post);
  const permission=response("/api/catalog?references=doc","GET",status,{permitted:rows});
  const ref=response("/api/catalog?references=other","GET",200,{permitted:[]});
  const revision=response(revisionPath,"GET",revisionStatus,revisionBody);
  const stage=(value)=>({waitFor:async()=>{assert.equal(value,true);}});
  const turn={
    locator:selector=>{
      assert.equal(selector,".reader-question");
      return {getByText:(expected,opts)=>({waitFor:async()=>{
        assert.equal(opts.exact,true);assert.equal(query,expected);
        // 前回答のDOMが残ったままPOST/GETが到着した後に描画が完了する。
        busy=false;rendered=true;
      }})};
    },
    getByText:(expected,opts)=>{
      assert.equal(expected,"参照元：合成 · 第2版 · §4 コード確認値");
      assert.equal(opts.exact,true);return stage(rendered);
    },
    getByRole:(role,opts)=>{
      assert.equal(role,"button");assert.deepEqual(opts,{name:"引用した版と節を開く",exact:true});
      return {kind:"citation",waitFor:async()=>{}}; // 前回答ボタンは処理中にも表示される。
    }
  };
  const page={
    url:()=>url,bringToFront:async()=>{},waitForFunction:async()=>{},
    waitForResponse:async predicate=>{
      assert.equal(predicate(ref),false);
      const matches=[answer,permission,revision].filter(predicate);
      if(!matches.length){ await Promise.resolve(); throw Error("期待した固定版の通信ではない"); }
      assert.equal(matches.length,1);
      if(matches[0]===revision){ await Promise.resolve(); assert.equal(clicks,1); }
      return matches[0];
    },
    waitForURL:async(predicate,options)=>{
      assert.equal(options.waitUntil,"commit");assert.ok(predicate(new URL(url)),"期待した引用先ではない");
    }
  };
  const panel={
    locator:selector=>{
      if(selector===".reader-turn")return {last:()=>turn};
      assert.equal(selector,".reader-ask:not([aria-busy='true']):enabled");return stage(!busy);
    },
    getByRole:(role,opts)=>{
      assert.equal(opts.exact,true);
      if(role==="textbox"){assert.equal(opts.name,"質問を入力");return {fill:async value=>assert.equal(value,test.query)};}
      assert.equal(role,"button");assert.equal(opts.name,"質問する");return {kind:"ask"};
    }
  };
  const activate=async button=>{
    if(button.kind==="ask")return;
    assert.equal(button.kind,"citation");clicks++;
    if(!busy&&rendered)url=new URL(target,url).href;
  };
  return {page,panel,turn,activate,clicks:()=>clicks};
}
(async()=>{
  // 旧同期: POSTだけで既存末尾の引用ボタンを押すと処理中のため移動しない。
  const old=model();
  const button=old.turn.getByRole("button",{name:"引用した版と節を開く",exact:true});
  await button.waitFor();await old.activate(button);
  assert.equal(new URL(old.page.url()).hash,previous);
  assert.equal(old.clicks(),1);
  const good=model();
  await openCurrentQuote(good.page,good.panel,doc,test,4,good.activate);
  assert.equal(new URL(good.page.url()).hash,current);assert.equal(good.clicks(),1);
  for(const setup of [
    {status:503},{rows:[]},{rows:[{id:doc.id,revision:"old",requires_request:false}]},
    {rows:[{id:doc.id,revision:doc.revision,requires_request:true}]},
    {query:"前回質問"},{post:{query:"前回質問",document:doc.id}}
  ]){
    const bad=model(setup);
    await assert.rejects(openCurrentQuote(bad.page,bad.panel,doc,test,4,bad.activate));
    assert.equal(bad.clicks(),0);
  }
  for(const target of ["#/documents/doc?revision=old&section=4",previous,"#/documents/other?revision=new&section=4"]){
    const bad=model({target});
    await assert.rejects(openCurrentQuote(bad.page,bad.panel,doc,test,4,bad.activate),/期待した引用先ではない/);
    assert.equal(bad.clicks(),1);
  }
  for(const setup of [
    {revisionStatus:404},
    {revisionBody:{id:"old",sections:[{},{},{},{text:test.text}]}},
    {revisionBody:{id:doc.revision,sections:[{},{},{},{text:"別節"}]}},
    {revisionPath:"/api/documents/doc?revision=old"}
  ]){
    const bad=model(setup);
    await assert.rejects(openCurrentQuote(bad.page,bad.panel,doc,test,4,bad.activate));
    assert.equal(bad.clicks(),1);
  }
  console.log("旧競合モデル1/1、修復候補1/1、負例13/13");
})().catch(error=>{console.error(error);process.exitCode=1;});
""",
        ],
        check=True,
    )


def test_reader_external_link_contract():
    """編集時の安全なHTTPリンクだけを原文と対応づけて表示し、認証情報・危険形式・コード・画像は文字として保つ。"""
    from packages.frontend.src.web_app.actions.markdown_import import reader_ranges
    from packages.frontend.src.web_app.editor import external_href, inline_link

    allowed = ("https://example.test/guide?mode=read", "http://example.test:8443/path", "https://例.example/a")
    for href in allowed:
        assert external_href(href) == href
        assert inline_link("参照", href) == f"[参照]({href})"
    invalid = (
        "javascript:alert",
        "ftp://example.test/x",
        "data:text/html,x",
        "//example.test",
        "https://name@example.test/x",
        "https://user:password@example.test/x",
        "https://example.test:99999/x",
        "https://[broken/x",
        "https://example.test/\n",
        "https://example.test\\other",
        "https://example.test/<tag>",
        "https://example.test/\x00",
    )
    for href in invalid:
        assert external_href(href) is None
        assert inline_link("参照", href) is None
    source = "前[参照](https://example.test/guide?mode=read)後[添付](./資料.xlsx)"
    ranges = list(reader_ranges(source, ["資料.xlsx"], external_href))
    assert [(label, kind, href) for label, kind, href, _ in ranges] == [
        ("前", None, None),
        ("参照", "external", allowed[0]),
        ("後", None, None),
        ("添付", "attachment", "資料.xlsx"),
    ]
    for label, _, _, (start, end) in ranges:
        assert source[start:end] == label
    for source in (
        *[f"[参照]({href})" for href in invalid],
        "\x60[コード](https://example.test/code)\x60",
        "![画像](https://example.test/p.png)",
        r"\[エスケープ](https://example.test/x)",
        "[存在しない添付](./none.xlsx)",
    ):
        assert list(reader_ranges(source, ["資料.xlsx"], external_href)) == [
            (source, None, None, (0, len(source)))
        ]
    flow = Path("tests/e2e/flows/reader_external_link160.cjs").read_text()
    entry = Path("tests/e2e/portal.cjs").read_text()
    assert entry.count('require("./flows/reader_external_link160.cjs")') == 1
    assert all(
        marker in flow
        for marker in (
            "[external-link-safe-only]",
            "[external-link-no-embed]",
            "[external-link-no-automatic-fetch]",
            "[external-link-citation]",
            "[external-link-explicit-popup]",
        )
    )


def test_formatted_link196():
    """リンクのラベルに太字・マーカーを付けても原文・整形・引用・安全なリンク先の対応を失わない。"""
    from packages.frontend.src.web_app.actions.markdown_import import reader_ranges
    from packages.frontend.src.web_app.editor import (
        body_inline,
        combined_markup,
        display_offset,
        external_href,
        link_label_projection,
        source_blocks,
        structured_quote,
        visual_inline,
    )

    href = "https://example.test/format"
    for label, outer in (
        ("**参照先**", "span"),
        ("==参照先==", "span"),
        ("==**参照先**==", "span"),
        ("参照先", "strong"),
        ("参照先", "mark"),
        ("参照先", "strong_mark"),
    ):
        plain = f"[{label}]({href})"
        raw = {"span": plain, "strong": f"**{plain}**", "mark": f"=={plain}==", "strong_mark": f"**=={plain}==**"}[
            outer
        ]
        assert body_inline(raw) == [(outer, plain)]
        assert list(visual_inline(raw)) == [("link" if outer == "span" else f"link_{outer}", label, href)]
        assert source_blocks(raw) == [("p", [(outer, plain)], raw)]
        assert display_offset(raw, len(raw)) == len(plain)
        assert list(reader_ranges(plain, [], external_href)) == [(label, "external", href, (1, len(label) + 1))]
        assert "".join(text for _, text in link_label_projection(label)[0]) == "参照先"
    assert combined_markup("span", "span") == "span"
    assert combined_markup("strong", "span") == combined_markup("strong", "strong") == "strong"
    assert combined_markup("mark", "mark") == "mark"
    assert combined_markup("mark", "strong") == combined_markup("strong_mark", "strong") == "strong_mark"
    assert combined_markup("strong", "code") == "code"
    assert link_label_projection("**参照先**", (3, 4)) == ([("strong", "参照先")], (1, 2))
    assert link_label_projection("**参照先**", (0, 2))[1] is None
    assert link_label_projection("**参照先**", (2, 5))[1] == (0, 3)
    attach = "[==**資料**==](./資料.xlsx)"
    assert list(reader_ranges(attach, ["資料.xlsx"], external_href)) == [
        ("==**資料**==", "attachment", "資料.xlsx", (1, 11))
    ]
    assert list(reader_ranges(attach, [], external_href)) == [(attach, None, None, (0, len(attach)))]
    sentence = "前" + attach + "後"
    assert body_inline(sentence) == [("span", sentence)]
    span = structured_quote(sentence, "後", "p")
    assert span == (len(sentence) - 1, len(sentence))
    assert structured_quote(sentence, attach, "p") == (1, len(sentence) - 1)
    for raw in (f"`[参照先]({href})`", f"![画像]({href})", rf"\[参照先]({href})", "[危険](javascript:alert)"):
        assert all(not kind.startswith("link") for kind, _, _ in visual_inline(raw))
    assert list(visual_inline("前[参照先](" + href + ")後")) == [
        ("span", "前", None),
        ("link", "参照先", href),
        ("span", "後", None),
    ]
    assert list(visual_inline("前 **[参照先](" + href + ") 後**")) == [
        ("span", "前 ", None),
        ("link_strong", "参照先", href),
        ("strong", " 後", None),
    ]
    # 本物の描画関数を、ネスト・リンク先・引用属性を記録する合成DOM上で独立照合。
    from contextlib import contextmanager

    calls = []

    class Tags:
        def __getattr__(self, tag):
            def invoke(label=None, **attrs):
                if label is not None:
                    calls.append(("text", tag, label, attrs))
                    return None

                @contextmanager
                def scope():
                    calls.append(("open", tag, attrs))
                    try:
                        yield
                    finally:
                        calls.append(("close", tag))

                return scope()

            return invoke

    def evidence(pieces, selection):
        calls.append(("evidence", pieces, selection))

    def attachment_button(name, doc, *, inline_label, quoted, render_label):
        calls.append(("attachment", name, doc["id"], inline_label, quoted))
        render_label()

    def work_button(label, fn, *args, render_label, **kwargs):
        assert args == ("document", "資料.xlsx", True, "version")
        calls.append(("work", label))
        render_label()

    source = ast.parse((FRONT / "pages/workspace.py").read_text(encoding="utf-8"))
    draw = next(
        node for node in source.body if isinstance(node, ast.FunctionDef) and node.name == "draw_inline_links"
    )
    scope = {
        "t": Tags(),
        "ExitStack": ExitStack,
        "reader_ranges": reader_ranges,
        "external_href": external_href,
        "link_label_projection": link_label_projection,
        "draw_evidence": evidence,
        "reader_attachment_button": attachment_button,
        "button": work_button,
        "download": object(),
    }
    load_screen(
        compile(ast.Module(body=[draw], type_ignores=[]), str(FRONT / "pages/workspace.py"), "exec"), scope
    )
    renderer = scope["draw_inline_links"]
    doc = {"attachments": ["資料.xlsx"], "document": "document", "id": "version"}
    external = f"[**参照先**]({href})"
    assert renderer("span", external, doc, False, (1, len("**参照先**") + 1))
    assert (
        "open",
        "a",
        {"href": href, "target": "_blank", "rel": "noopener noreferrer", "data_reader_quote": True},
    ) in calls
    assert ("evidence", [("strong", "参照先")], None) in calls
    calls.clear()
    assert renderer("span", external, doc, False, (3, 4))
    assert ("evidence", [("strong", "参照先")], (0, 1)) in calls
    calls.clear()
    assert renderer("strong_mark", attach, doc, False)
    assert calls[0][0:2] == ("open", "strong")
    assert calls[1][0:2] == ("open", "mark")
    assert ("attachment", "資料.xlsx", "version", "資料", False) in calls
    assert ("evidence", [("strong_mark", "資料")], None) in calls
    calls.clear()
    assert renderer("span", attach, doc, True)
    assert ("work", "資料") in calls
    calls.clear()
    assert not renderer("code", external, doc, False)
    assert not renderer("span", "[危険](javascript:alert)", doc, False)
    assert not renderer("span", attach, doc | {"attachments": []}, False)
    assert calls == []
    flow = Path("tests/e2e/flows/formatted_link196.cjs").read_text()
    entry = Path("tests/e2e/portal.cjs").read_text()
    assert entry.count('require("./flows/formatted_link196.cjs")') == 1
    for marker in (
        "formatted-link-draft-roundtrip",
        "formatted-link-publication",
        "formatted-link-quote",
        "formatted-link-safety",
        "formatted-link-same-file",
        "formatted-link-revoked",
    ):
        assert f"[{marker}]" in flow


def test_writer_external_link_guide_contract(expected_error):
    """安全リンクを実際の執筆操作から同じ公開版へ保存し、案内の画面・役割・試験の欠落を拒否する。"""
    from copy import deepcopy

    from packages.frontend.src.web_app.runtime.guide import GUIDES
    from packages.tools.ci.guide_traceability import MAP, browser_sources, load, validate_recent_guides

    manifest = load(MAP)
    sources = browser_sources()
    followups = load(Path("tests/e2e/guide_followups.json"))
    guides = {key: (role, page, instruction) for role, steps in GUIDES.items() for page, key, instruction in steps}
    entry = Path("tests/e2e/portal.cjs").read_text()
    source = sources["portal"][Path("tests/e2e/flows/editor_external_link166.cjs")]
    assert entry.count('require("./flows/editor_external_link166.cjs")(browser,portal,captureOn)') == 1
    assert "assert.deepEqual(writerLinks,[1280,390])" in entry
    assert all(
        marker in source
        for marker in (
            "[writer-link-reject-preserves]",
            "[writer-link-rich-raw]",
            "[writer-link-reloaded]",
            "[writer-link-publication]",
            "[writer-link-no-automatic-fetch]",
            'page.waitForEvent("dialog")',
            'activate(button("リンク"))',
            "await page.reload()",
        )
    )
    for shot in ("166-writer-link-reloaded-pc", "166-writer-link-reloaded-mobile"):
        assert followups[shot] == ["執筆する人", "編集・承認", "#/workspace", "UI-053"]
        assert shot in manifest["user"]["UI-053"]["guide"]
        broken = deepcopy(sources)
        path = Path("tests/e2e/flows/editor_external_link166.cjs")
        broken["portal"][path] = source.replace(f'"{shot}"', '"missing-image"')
        with expected_error(ValueError, match=shot):
            validate_recent_guides(manifest, guides, followups, broken)


def test_existing_writer_link_edit_contract(expected_error):
    """既存リンクは入れ子にせず、変更・拒否・取消・履歴・保存と公開同一性を実際の編集導線で照合する。"""
    from copy import deepcopy

    from packages.frontend.src.web_app.runtime.guide import GUIDES
    from packages.tools.ci.guide_traceability import MAP, browser_sources, load, validate_workflow_checkpoints

    manifest = load(MAP)
    sources = browser_sources()
    guides = {key: (role, page, instruction) for role, steps in GUIDES.items() for page, key, instruction in steps}
    path = Path("tests/e2e/flows/editor_external_link166.cjs")
    source = sources["portal"][path]
    for marker in (
        "writer-existing-link-updated",
        "writer-existing-link-boundary",
        "writer-existing-link-two",
        "writer-existing-link-history",
        "writer-existing-link-no-write",
    ):
        anchor = f"[{marker}]"
        assert source.count(anchor) == 1
        assert ["portal", str(path), anchor] in manifest["user"]["UI-053"]["followups"]
        broken = deepcopy(sources)
        broken["portal"][path] = source.replace(anchor, "missing-observation")
        with expected_error(ValueError, match="UI-053"):
            validate_workflow_checkpoints(manifest, broken)
        removed = deepcopy(manifest)
        removed["user"]["UI-053"]["followups"].remove(["portal", str(path), anchor])
        with expected_error(ValueError, match="UI-053"):
            validate_workflow_checkpoints(removed, sources)
    assert source.count("[writer-existing-link-single]") == 1
    assert "await link(null)" in source and 'await link("javascript:alert")' in source
    assert 'await activate(button("元に戻す"))' in source and 'await activate(button("やり直す"))' in source
    assert "assert.equal(savedResponse.request().postDataJSON().text,revised)" in source
    assert 'assert.deepEqual(view.sections,expected,"[writer-link-publication]")' in source
    assert 'assert.equal(await linkView.getAttribute("href"),revisedHref)' in source
    assert "既存リンクの中で" in guides["166-writer-link-reloaded-pc"][2]
    assert "別のリンクや本文をまたぐ" in guides["166-writer-link-reloaded-mobile"][2]


def test_guide_report_image_and_role_entry_contract(tmp_path, expected_error):
    """条件固有の観測点と指定役割の入口を維持し、原画・赤枠・実画面の欠測や形式・寸法不一致を拒否する。"""
    from copy import deepcopy

    from packages.tools.ci.browser_runs import COMMANDS, RUN_RECEIPT
    from packages.tools.ci.guide_images import FILES
    from packages.tools.ci.guide_traceability import (
        MAP,
        WORKFLOW_CHECKPOINTS,
        browser_sources,
        load,
        validate_workflow_checkpoints,
        verify_browser,
    )
    from tests.distribution_fixtures import _png, guide_image_evidence

    source = {"sha": "fixture", "run": "1"}
    receipt = {
        "source": source,
        "workers": 1,
        "stages": [{"id": key, "result": "成功", "elapsed_ms": 1} for key in COMMANDS],
    }
    (tmp_path / RUN_RECEIPT.name).write_text(json.dumps(receipt))
    images = tmp_path / "screenshots"
    guide = guide_image_evidence(images / "guide-images")
    primary = images / "one.png"
    primary.write_bytes(_png(390, 80))
    screens = {"one": "fixture"}
    assert verify_browser(tmp_path, screens, source) == receipt
    primary.write_bytes(b"")
    with expected_error(ValueError, match="PNG形式"):
        verify_browser(tmp_path, screens, source)
    primary.write_bytes(_png(390, 80))
    extra = images / "unknown.png"
    extra.write_bytes(_png(391, 80))
    with expected_error(ValueError, match="欠落・余剰"):
        verify_browser(tmp_path, screens, source)
    extra.unlink()
    selected = next(name for name in sorted(FILES) if name.endswith("-marked.png"))
    path = guide / selected
    original = path.read_bytes()
    path.unlink()
    with expected_error(ValueError, match="不足"):
        verify_browser(tmp_path, screens, source)
    path.symlink_to(guide / selected.replace("-marked.png", "-original.png"))
    with expected_error(ValueError, match="画像がありません"):
        verify_browser(tmp_path, screens, source)
    path.unlink()
    path.write_bytes(_png(8000, 80))
    with expected_error(ValueError, match="画像寸法"):
        verify_browser(tmp_path, screens, source)
    path.write_bytes(original)
    assert verify_browser(tmp_path, screens, source) == receipt

    manifest = load(MAP)
    sources = browser_sources()
    validate_workflow_checkpoints(manifest, sources)
    for cid, refs in WORKFLOW_CHECKPOINTS.items():
        bad = deepcopy(manifest)
        bad["outside"][cid] = "誤分類"
        bad["user"].pop(cid)
        with expected_error(ValueError, match=cid):
            validate_workflow_checkpoints(bad, sources)
        bad = deepcopy(manifest)
        bad["user"][cid]["followups"].remove(list(refs[0]))
        with expected_error(ValueError, match=cid):
            validate_workflow_checkpoints(bad, sources)
        stage, file, marker = refs[0]
        broken = deepcopy(sources)
        broken[stage][Path(file)] = broken[stage][Path(file)].replace(marker, "missing")
        affected = next(key for key, definitions in WORKFLOW_CHECKPOINTS.items() if refs[0] in definitions)
        with expected_error(ValueError, match=affected):
            validate_workflow_checkpoints(manifest, broken)

    script = Path("tests/e2e/guide_check.cjs").read_text()
    role_flow = script[script.index("async function roleGuideLinks") :]
    assert 'await roleGuideLinks("管理者")' in role_flow
    assert "await checkImages(step,id)" in role_flow
    assert "await checkRoute(step,id,heading,route)" in role_flow
    assert "await destination.click()" in script
    assert "[guide-role-routes-all]" in script
    assert "assert.deepEqual([...checkedRoutes].sort(),[...guideIds].sort()" in script


def test_guide_target_red_pixels():
    """全明暗の案内原画・赤枠は対象の外周に新たな不透明赤画素がある場合だけ採用し、別部位の変化・既存赤色・透明色・寸法不一致を拒否する。管理数式結合の4操作も両幅の実画像定義に結ぶ。"""
    import subprocess

    subprocess.run(
        [
            "node",
            "-e",
            """
const assert=require("node:assert/strict");
const {verifyAnchorPixels}=require("./tests/e2e/guide_capture.cjs");
const photos=[];
const red=[180,35,24,255],faded=[180,35,24,127],other=[180,35,25,255];
const box={x:12,y:12,width:20,height:20},W=48,H=48;
const image=(spots=[],w=W,h=H)=>{
  const pixels=new Uint8ClampedArray(w*h*4);
  for(const [x,y,color] of spots)pixels.set(color,(y*w+x)*4);
  const id=photos.push({width:w,height:h,pixels,close(){}})-1;
  return Buffer.from([id]);
};
global.devicePixelRatio=1;
global.createImageBitmap=async blob=>photos[new Uint8Array(await blob.arrayBuffer())[0]];
global.document={createElement:tag=>{
  assert.equal(tag,"canvas");
  const canvas={};let sampled;
  canvas.getContext=()=>({
    clearRect(){},
    drawImage(bitmap,l,t,w,h,dx,dy,dw,dh){
      assert.deepEqual([dx,dy,dw,dh],[0,0,w,h]);
      sampled=new Uint8ClampedArray(w*h*4);
      for(let yy=0;yy<h;yy++)for(let xx=0;xx<w;xx++){
        const start=((t+yy)*bitmap.width+l+xx)*4;
        sampled.set(bitmap.pixels.subarray(start,start+4),(yy*w+xx)*4);
      }
    },
    getImageData(x,y,w,h){assert.deepEqual([x,y,w,h],[0,0,canvas.width,canvas.height]);return {data:sampled};}
  });
  return canvas;
}};
const page={evaluate:async(fn,args)=>fn(args)};
(async()=>{
  const original=image();
  await verifyAnchorPixels(page,original,image([[10,20,red]]),box,"correct");
  await verifyAnchorPixels(page,original,image([[16,16,red]]),box,"inside-offset",-3);
  await assert.rejects(()=>verifyAnchorPixels(page,original,image([[2,2,red]]),box,"far"),/対象の位置/);
  await assert.rejects(()=>verifyAnchorPixels(page,original,image([[22,22,red]]),box,"interior"),/対象の位置/);
  const existing=image([[10,20,red]]);
  await assert.rejects(()=>verifyAnchorPixels(page,existing,image([[10,20,red],[22,22,other]]),box,"existing"),/対象の位置/);
  await assert.rejects(()=>verifyAnchorPixels(page,original,image([[10,20,faded]]),box,"faded"),/対象の位置/);
  await assert.rejects(()=>verifyAnchorPixels(page,original,image([[10,20,other]]),box,"other"),/対象の位置/);
  await assert.rejects(()=>verifyAnchorPixels(page,original,image([],W,H+1),box,"dimension"),/dimensions/);
  await assert.rejects(()=>verifyAnchorPixels(page,original,image([[10,20,red]]),{...box,x:1000},"bounds"),/bounds/);
  global.devicePixelRatio=2;
  await verifyAnchorPixels(page,image([],96,96),image([[20,40,red]],96,96),box,"dpr");
})().catch(error=>{console.error(error);process.exitCode=1});
""",
        ],
        check=True,
    )
    from packages.tools.ci.native_guide_index import definitions, names

    rows, _ = definitions()
    row = rows["UI-197"]
    ids = {
        f"native-merge-formula-{action}{width}"
        for action in ("confirm", "cancel", "recalculated", "undo")
        for width in ("", "-320")
    }
    assert ids <= set(row["images"])
    assert {
        f"{image}-{mode}-{kind}.png"
        for image in ids
        for mode in ("light", "dark")
        for kind in ("original", "marked")
    } <= names()
