"""画面案内と入力部品の実装を検証する。"""

import ast
import json
from pathlib import Path

import pytest

from packages.backend.src.schemas import Group, Revision, Rule
from packages.frontend.src.web_app.guide import GUIDES

FRONT = Path("packages/frontend/src/web_app")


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
    for path in FRONT.glob("*.py"):
        for call in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if (
                isinstance(call, ast.Call)
                and isinstance(call.func, ast.Name)
                and call.func.id in {"choices", "field"}
            ):
                if call.args and isinstance(call.args[0], ast.Constant):
                    inputs[call.args[0].value] = any(
                        k.arg == "required"
                        and (
                            (isinstance(k.value, ast.Constant) and k.value.value is True)
                            or (isinstance(k.value, ast.Name) and contract.get(k.value.id) is True)
                        )
                        for k in call.keywords
                    )
    for model, keys in bindings.items():
        for key, attr in keys.items():
            definition = contract["FORM_FIELDS"][key]
            assert inputs[key] == model.model_fields[attr].is_required() == definition["required"], key
            property_schema = model.model_json_schema()["properties"][attr]
            assert definition["maximum"] == property_schema.get("maxLength")
            assert definition["pattern"] == property_schema.get("pattern")
            assert definition["maximum_items"] == property_schema.get("maxItems")
    assert contract["FORM_FIELDS"]["invite-email"]["maximum"] == 254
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
    module = ast.parse((FRONT / "workspace.py").read_text(encoding="utf-8"))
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
    assert 'line_unit="段"' in (FRONT / "ui.py").read_text(encoding="utf-8")
    assert 'save_policy, style="primary", cancel=True, validate=True' in (FRONT / "governance_ui.py").read_text(
        encoding="utf-8"
    )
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
    source = (FRONT / "governance_ui.py").read_text(encoding="utf-8")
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
    assert path["pattern"] == CUSTOM_METADATA_KEY and path["maximum"] == CUSTOM_METADATA_KEY_MAX == 63
    assert MetadataField.model_fields.keys() == {"label", "visibility", "expected"}
    keys = app.openapi()["paths"]["/api/metadata/{key}"]["put"]["parameters"]
    key = next(item for item in keys if item["in"] == "path" and item["name"] == "key")
    assert key["required"] is path["required"] is True
    assert key["schema"]["pattern"] == "^(部署|プロジェクト|" + path["pattern"] + ")$"
    scope = fields["field-scope"]
    assert scope["model"] == MetadataField.__name__ and scope["attribute"] == "visibility"
    assert scope["required"] is MetadataField.model_fields["visibility"].is_required() is True
    assert scope["default"] is None
    module = ast.parse((FRONT / "governance_ui.py").read_text(encoding="utf-8"))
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
    source = (FRONT / "reader_ai.py").read_text(encoding="utf-8")
    assert 'id="validation-for-reader-question"' in source and 'validate_inline="reader-question"' in source
    flow = Path("tests/e2e/flows/reader_anchor145.cjs").read_text(encoding="utf-8")
    assert "[reader-question-keeps-original]" in flow and "[reader-question-before-request]" in flow


def test_group_cancel_preserves_saved_settings():
    """保存前の組織編集を破棄するか確認し、中止しても更新せず一覧から元の値を開ける。"""
    source = (FRONT / "workspace.py").read_text(encoding="utf-8")
    assert (
        '"保存", save_group, group, style="primary", validate=lambda: group_input_validation(group), cancel=True'
        in source
    )
    assert 'return validation(document.getElementById("group-settings"), errors)' in source
    flow = Path("tests/e2e/flows/group115.cjs").read_text(encoding="utf-8")
    for marker in ("keeps-draft", "keeps-saved", "avoids-writes"):
        assert f"[group-cancel-{marker}]" in flow


def test_personal_draft_body_bytes_before_request():
    """個人下書きの本文が上限を超えたら入力を保って通信せず、修正後は一度だけ保存する。"""
    from pydantic import ValidationError

    from packages.backend.src.schemas import PersonalDraft
    from packages.tools.build_frontend import editor_contract

    limit = editor_contract()["PERSONAL_DRAFT_BODY_MAX_BYTES"]
    assert limit == PersonalDraft.model_json_schema()["properties"]["text"]["maxLength"] == 50_000
    boundary = "字" * (limit // 3) + "a" * (limit % 3)
    values = {"title": "合成の下書き", "expected": 1, "generation": 1}
    assert len(PersonalDraft(text=boundary, **values).text.encode()) == limit
    with pytest.raises(ValidationError, match="本文は50 KB"):
        PersonalDraft(text=boundary + "a", **values)
    flow = Path("tests/e2e/flows/publication_control110.cjs").read_text(encoding="utf-8")
    assert "[personal-draft-byte-limit]" in flow and "[personal-draft-before-request]" in flow


def test_rule_checks_follow_list_size_contract():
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
    with pytest.raises(ValidationError) as failure:
        Rule(project="project-1", title="規程", checks=[str(i) for i in range(maximum + 1)])
    assert failure.value.errors()[0]["loc"] == ("checks",)
    for invalid in (["字" * 201], ["復旧", "　復旧　"]):
        with pytest.raises(ValidationError):
            Rule(project="project-1", title="規程", checks=invalid)
    review = (FRONT / "review_ui.py").read_text(encoding="utf-8")
    assert 'multiline=True, required=True, line_unit="件"' in review
    evidence = Path("tests/e2e/flows/rule_review.cjs").read_text(encoding="utf-8")
    assert "[rule-limit-focus]" in evidence and "[rule-limit-no-mutation]" in evidence
    assert "[rule-item-length-no-mutation]" in evidence and "[rule-duplicate-no-mutation]" in evidence
    screens = json.loads(Path("tests/e2e/screens.json").read_text(encoding="utf-8"))
    assert screens["115-rule-checks-duplicate"].startswith("UI-075：")


def test_rule_proposal_can_discard_without_submitting():
    """規程の提案では未保存の入力を確認し、破棄するまでは入力を保ち、破棄しても送信しない。"""
    review = ast.parse((FRONT / "review_ui.py").read_text(encoding="utf-8"))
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
    workspace = (FRONT / "workspace.py").read_text(encoding="utf-8")
    assert 'choices("project", "プロジェクト", ' in workspace
    assert '[(g["id"], g["name"]) for g in state["projects"]], required=True)' in workspace
    assert 'button("執筆を始める", create_doc, style="primary", validate=True, cancel=True)' in workspace
    ui = (FRONT / "ui.py").read_text(encoding="utf-8")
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
    assert (
        'button("差し戻す", vote, False, validate_inline="vote-reason", preserve_on_error=True)'
        in (FRONT / "workspace.py").read_text()
    )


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

    workspace = (FRONT / "workspace.py").read_text(encoding="utf-8")
    assert 'field("revision-reason", "改訂理由", saved.get("reason") or "", count_characters=True)' in workspace


def test_invitation_input_contract():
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
        with pytest.raises(ValidationError):
            Invitation(**(boundary | {key: boundary[key] + ("x" if key == "email" else "𠮷")}))
    assert "data_input_pattern" in (FRONT / "ui.py").read_text(encoding="utf-8")
    assert 'input_mode="email"' in (FRONT / "workspace.py").read_text(encoding="utf-8")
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


def test_field_validation_accessible_description():
    """共通の入力検査は、未入力欄と修正案内を結び、正しい値に戻ると既存のガイドを残して解除する。"""
    sources = (FRONT / "ui.py").read_text(encoding="utf-8")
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
    source = (FRONT / "workspace.py").read_text(encoding="utf-8")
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
            "[usage-audit-export-snapshot]",
            "[usage-audit-export-all-pages]",
            "[usage-audit-export-file]",
        )
    )


def test_guide_followups_match_registered_steps_and_conditions(tmp_path, monkeypatch):
    """役割ごとの案内を対応する画面・受入条件と照合し、案内を削除しても検査対象から外さない。"""
    from packages.frontend.src.web_app.navigation import address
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
    unfinished = any(
        not row["screens"] or not (row["guide"] or row.get("public_guide")) for row in manifest["user"].values()
    )
    assert ("画面の登録網羅：未完了" if unfinished else "画面の登録網羅：登録完了") in report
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
        (lambda bad: bad["guide_aliases"].update({"org-transfer": ["UI-084"]}), "共通の操作案内"),
        (lambda bad: bad["user"]["UI-084"]["followups"][0].__setitem__(2, "存在しない観測点"), "観測点"),
        (lambda bad: bad["legacy_screens"].update({"余剰": ["PUB-001"]}), "実画面"),
        (lambda bad: bad["user"]["UI-084"]["followups"].append(bad["user"]["UI-084"]["followups"][0]), "重複"),
    ]
    for change, error in cases:
        bad = deepcopy(manifest)
        change(bad)
        with pytest.raises(ValueError, match=error):
            validate(requirements, bad)
    wrong = deepcopy(followups)
    wrong["access-vote"][-1] = "ACCESS-009"
    with pytest.raises(ValueError):
        validate(requirements, manifest, followups=wrong)
    duplicate = tmp_path / "duplicate.json"
    duplicate.write_text('{"UI-084": {}, "UI-084": {}}')
    with pytest.raises(ValueError, match="重複"):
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
    with pytest.raises(ValueError, match="実行元"):
        verify_browser(tmp_path, screens, {"sha": "old"})
    with pytest.raises(ValueError, match="実画面"):
        verify_browser(tmp_path, screens, source)
    (tmp_path / "screenshots").mkdir()
    for shot in screens:
        (tmp_path / "screenshots" / f"{shot}.png").touch()
    assert verify_browser(tmp_path, screens, source) == receipt
    from packages.tools.ci import provenance

    monkeypatch.setattr(provenance, "identity", lambda: source)
    from packages.tools.testing.evidence import item_name

    (tmp_path / "items").mkdir()
    conditions = {}
    for cid, (node, _) in current.items():
        item = "items/" + item_name(node)
        (tmp_path / item).touch()
        conditions[cid] = {
            "status": "合格",
            "test": node.split("::")[-1],
            "cases": [{"node": node, "result": "合格", "item": item}],
        }
    results_path = tmp_path / "condition-results.json"
    results_path.write_text(json.dumps({"source": source, "conditions": conditions}))
    assert len(condition_items(tmp_path, current, source)) == len(current)
    with pytest.raises(ValueError, match="版"):
        condition_items(tmp_path, current, {"sha": "old"})
    from packages.tools.ci.native_guide_index import DIRECTORY as NATIVE_GUIDES
    from packages.tools.ci.native_guide_index import check as check_isolated
    from packages.tools.ci.native_spreadsheet_browser import CASES, GRID_CASES
    from packages.tools.ci.native_spreadsheet_browser import REPORT as NATIVE_REPORT
    from tests.distribution_fixtures import native_guide_evidence

    native_dir = tmp_path / NATIVE_GUIDES.name
    native_receipt = native_guide_evidence(native_dir) | {
        "source": source,
        "scope": "isolated-synthetic-only",
        "feature_flag": "on-for-fixture",
        "cases": CASES,
        "gridCases": GRID_CASES,
    }
    (tmp_path / NATIVE_REPORT.name).write_text(json.dumps(native_receipt))
    check_isolated(native_receipt, source, native_dir)
    with pytest.raises(ValueError, match="隔離操作案内の版"):
        check_isolated(native_receipt, {"sha": "old"}, native_dir)
    write(tmp_path, requirements, verify=True)
    report = (tmp_path / "guide-traceability.md").read_text(encoding="utf-8")
    assert "全ブラウザー工程成功" in report
    assert ("画面の登録網羅：未完了" if unfinished else "画面の登録網羅：登録完了") in report
    assert "](screenshots/search.png)" in report
    assert "受入テスト結果：合格" in report
    conditions["UI-084"]["cases"][0]["item"] = conditions["UI-085"]["cases"][0]["item"]
    results_path.write_text(json.dumps({"source": source, "conditions": conditions}))
    with pytest.raises(ValueError, match="対応"):
        condition_items(tmp_path, current, source)
    conditions["UI-084"]["status"] = "未実行"
    results_path.write_text(json.dumps({"source": source, "conditions": conditions}))
    with pytest.raises(ValueError, match="未実行"):
        condition_items(tmp_path, current, source)
    receipt["stages"][0]["result"] = "失敗"
    path.write_text(json.dumps(receipt))
    with pytest.raises(ValueError, match="完了していない"):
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


def test_guide_assets_reject_missing_or_duplicate_images(tmp_path):
    """手順ごとのテーマ・操作例の欠落、異種画像の重複、不正な形式を配布前に拒否する。"""
    from packages.tools.ci.guide_images import FILES, manifest
    from packages.tools.ci.provenance import files

    screenshots = tmp_path / "build/evidence/screenshots"
    directory = screenshots / "guide-images"
    directory.mkdir(parents=True)
    for key in json.loads(Path("tests/e2e/screens.json").read_text()):
        (screenshots / f"{key}.png").touch()
    header = bytes.fromhex("89504e470d0a1a0a")
    for name in FILES:
        (directory / name).write_bytes(header + bytes(32) + name.encode())
    assert set(manifest(directory)) == FILES
    from packages.tools.build_frontend import inventory

    site = tmp_path / "build/verified-site"
    site.mkdir()
    (site / "release.json").write_text(json.dumps({"sha": "a" * 40}))
    (tmp_path / "build/frontend.json").write_text(json.dumps({"sha": "a" * 40, "files": inventory(site)}))
    # 実Nodeの配布画像検査はヘッダーだけでなく、実PNGの全チャンクCRC・寸法・終端を照合する。
    import subprocess

    from tests.distribution_fixtures import _png, demo_review_evidence, tablet_journey_evidence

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
  let height=900,calls=0,frames=0,outline="1px solid blue",priority="important";
  const element={getBoundingClientRect:()=>({x:1-global.scrollX,y:2-global.scrollY,width:10,height:15}),style:{
    getPropertyValue:()=>outline,getPropertyPriority:()=>priority,
    setProperty:(_,value,next="")=>{outline=value;priority=next;}
  }};
  const geometry={scrollWidth:1280,get scrollHeight(){return height;}};
  global.document={fonts:{ready:Promise.resolve()},documentElement:geometry,body:geometry};
  Object.assign(global,{scrollX:0,scrollY:0,innerWidth:1280,innerHeight:720,requestAnimationFrame:f=>{
    frames++;
    if(movement==="never"||(movement==="settles"&&frames<=8))global.scrollY++;
    f();
  },window:{scrollTo:position=>{
    assert.equal(position.behavior,"instant");
    if(movement!=="no-restore"){global.scrollX=position.left;global.scrollY=position.top;}
  }}});
  const target={waitFor:async()=>{},evaluate:async(fn,...args)=>fn(element,...args)};
  const page={screenshot:async options=>{
    assert.deepEqual(options,{fullPage:true,animations:"disabled"});
    const marked=outline==="3px solid #b42318";
    assert.equal(marked,calls%2===1);
    if(movement==="settles")assert.equal(global.scrollY,8,"移動中の画面を撮影してはいけない");
    if(movement==="capture-scroll")assert.equal(global.scrollY,0,"同じ実座標で開始する");
    const result=images[(height===900?0:2)+Number(marked)];
    calls++;
    if(continuous||(movement==="none"&&calls===1))height=height===900?901:900;
    if(movement==="capture-scroll"||movement==="no-restore")global.scrollY+=40;
    return result;
  }};
  if(movement==="never"){
    await assert.rejects(()=>capturePair(page,target,"moving","dark"),/moving.*dark.*frames.*120/);
    assert.equal(calls,0);
  } else if(movement==="settles"||movement==="capture-scroll"){
    assert.deepEqual(await capturePair(page,target,"settled","light"),images.slice(0,2));
    assert.equal(calls,2);
  } else if(continuous||movement==="no-restore"){
    await assert.rejects(()=>capturePair(page,target,"unstable","dark"),/unstable.*dark.*attempt.*3/);
    assert.equal(calls,6);
  } else {
    assert.deepEqual(await capturePair(page,target,"delayed","light"),images.slice(2));
    assert.equal(calls,4);
  }
  assert.equal(outline,"1px solid blue"); assert.equal(priority,"important");
}
(async()=>{await run(false);await run(true);await run(false,"settles");await run(false,"never");
  await run(false,"capture-scroll");await run(false,"no-restore")})()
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
    from packages.tools.ci.native_guide_index import DIRECTORY as NATIVE_GUIDES
    from tests.distribution_fixtures import native_guide_evidence

    native_guide_evidence(tmp_path / NATIVE_GUIDES)
    from packages.tools.build_frontend import DIST

    (tmp_path / DIST).mkdir(parents=True)
    (tmp_path / DIST / "app.py").write_text("synthetic=1")
    listed = files(tmp_path, "distribution")
    assert {str(path.relative_to(tmp_path)) for path in (tmp_path / NATIVE_GUIDES).iterdir()} <= set(listed)
    captures = sorted(tablet.iterdir())
    assert {str(path.relative_to(tmp_path)) for path in captures} <= set(listed)
    for path in captures:
        original = path.read_bytes()
        path.unlink()
        with pytest.raises(ValueError, match="タブレット通し検証の証跡に欠落"):
            files(tmp_path, "distribution")
        path.write_bytes(original)
    first = captures[0]
    original = first.read_bytes()
    for invalid in (_png(390, 1180), _png(820, 844), captures[1].read_bytes()):
        first.write_bytes(invalid)
        with pytest.raises(ValueError, match="タブレット通し検証の画像が不正または重複"):
            files(tmp_path, "distribution")
    first.write_bytes(original)
    assert {str((directory / name).relative_to(tmp_path)) for name in FILES} <= set(listed)
    assert {str(path.relative_to(tmp_path)) for path in reader_panel.iterdir()} <= set(listed)
    for capture in sorted(intake.glob("*.png")):
        assert str(capture.relative_to(tmp_path)) in listed
        capture.unlink()
        with pytest.raises(ValueError, match="取り込み画面の証跡が不足"):
            files(tmp_path, "distribution")
        capture.touch()
    extra = intake / "unregistered.png"
    extra.touch()
    with pytest.raises(ValueError, match="取り込み画面の証跡が不足"):
        files(tmp_path, "distribution")
    extra.unlink()
    first, second = sorted(directory.iterdir())[:2]
    first.write_bytes(second.read_bytes())
    with pytest.raises(ValueError, match="重複"):
        manifest(directory)
    first.write_bytes(b"invalid")
    with pytest.raises(ValueError, match="PNG形式"):
        manifest(directory)
    first.unlink()
    with pytest.raises(ValueError, match="不足"):
        manifest(directory)
    with pytest.raises(ValueError, match="欠落"):
        files(tmp_path, "distribution")


def test_header_search_uses_committed_text():
    """日本語確定前のキーで画面遷移せず、確定した語だけで横断検索してから通常のEnterで選ぶ。"""
    source = ast.parse((FRONT / "shell.py").read_text(encoding="utf-8"))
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


def test_attachment_failure_then_retry_uses_same_revision():
    """本文と添付欄で結果を共有する。一時障害は同じ版で再試行し、権限失効や古い版では一覧を開き直す。"""
    import asyncio

    from packages.frontend.src.web_app.attachment_download import transfer_attachment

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
        return b"original attachment"

    def save(filename, data):
        events.append((filename, data))

    async def attempt():
        await transfer_attachment(request, events.append, save, document, name, False, revision)

    with pytest.raises(ValueError, match="同じ添付ファイルのボタンから再試行できます"):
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
        (name, b"original attachment"),
        f"「{name}」を取得し、ブラウザーでダウンロードを開始しました。",
    ]

    class Unavailable(ValueError):
        pass

    async def unavailable(path, *, binary):
        assert (path, binary) == (url, True)
        raise Unavailable("文書を取得できません。")

    async def try_unavailable():
        await transfer_attachment(
            unavailable, events.append, save, document, name, False, revision, unavailable=Unavailable
        )

    before = len(events)
    with pytest.raises(Unavailable, match="文書を取得できません"):
        asyncio.run(try_unavailable())
    assert events[before:] == [progress], "再試行や取得成功を通知しない"


def test_purpose_menu_matches_permissions_and_addresses():
    """プロフィールは氏名欄から入力でき、未編集ならすぐに、編集後は破棄確認を経て保存せずに中止し、起点に戻る。狭幅の目的別ナビは Escape で画面を変えずに閉じてメニューボタンに戻る。許可された画面だけを表示し、一覧の先頭・近傍・節目・最後に移動できる。一覧に戻ると検索条件・ページ・位置・焦点を復元し、共有URLを維持する。検索解除で表示範囲を変えない。最後のページが消えたら条件を保って戻る。閲覧失効後に棚を再取得すると古い題名や件数を残さない。"""
    from packages.frontend.src.web_app.navigation import PATHS, address, decode, menu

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
        'return await lifecycle(...users,name,require("./flows/revocation145.cjs"),checkpoint,guideCapture)'
        in lifecycle
    )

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
    from packages.frontend.src.web_app.navigation import address, decode, share_text, valid_detail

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
    from packages.frontend.src.web_app.navigation import address, catalog_support, decode, space_index

    identity = {"subject": "reader", "admin": False, "auditor": False}
    assert catalog_support(identity | {"catalog_paging": True})
    assert not catalog_support(identity)
    assert not catalog_support(identity | {"approval_graph_enabled": True})
    assert not catalog_support(identity | {"approval_graph_enabled": True, "native_spreadsheets": True})
    for malformed in (
        identity | {"catalog_paging": False},
        identity | {"catalog_paging": "1"},
        identity | {"subject": ""},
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

    from packages.frontend.src.web_app.navigation import access_detail_available, board_page, elapsed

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
    source = (FRONT / "ui.py").read_text(encoding="utf-8")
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
    source = (FRONT / "workspace.py").read_text(encoding="utf-8")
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
