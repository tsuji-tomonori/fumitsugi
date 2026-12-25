"""画面の複数選択・複数行入力の上限をAPI定義と照合する。"""

import json
from pathlib import Path

from pydantic import ValidationError

from packages.backend.src.schemas import (
    ApprovalStage,
    Document,
    Group,
    PersonalDraft,
    Revision,
    RouteSettings,
    Rule,
)
from packages.tools.build_frontend import editor_contract


def test_collection_input_limits(expected_error):
    """閲覧先・承認省略・文書メタデータの上限を選択前に保ち、新規・変更・下書きで訂正後だけ反映する。"""
    fields = editor_contract()["FORM_FIELDS"]
    for key, models, attr in (
        ("viewers", (Group, Document), "viewers"),
        ("auto-values", (Group, Document, RouteSettings), "auto_values"),
        ("doc-metadata", (Revision, PersonalDraft), "metadata"),
        ("checks", (Rule,), "checks"),
        ("step-order", (Document, Group, RouteSettings), "steps"),
        ("access-order", (Document, Group, RouteSettings), "access_steps"),
    ):
        for model in models:
            prop = model.model_json_schema()["properties"][attr]
            if "anyOf" in prop:
                (prop,) = (candidate for candidate in prop["anyOf"] if candidate["type"] == "array")
            entry = fields[key]
            assert entry["attribute"] == attr
            assert entry["maximum_items"] == prop["maxItems"] == (24 if key == "checks" else 32)
            items = prop["items"]
            if attr in {"steps", "access_steps"}:
                (legacy,) = (
                    candidate
                    for candidate in items["anyOf"]
                    if candidate.get("type") == "string" and candidate.get("x-strip-whitespace") is True
                )
                (stored,) = (
                    candidate
                    for candidate in items["anyOf"]
                    if candidate.get("type") == "string" and candidate.get("pattern") == "^stage:"
                )
                assert stored["maxLength"] == 16384
                assert {"$ref": "#/$defs/ApprovalStage"} in items["anyOf"]
                assert len(items["anyOf"]) == 3
                items = legacy
            assert entry["maximum_item_length"] == items["maxLength"] == 200
            assert entry["required"] is model.model_fields[attr].is_required()
    # 順次入力・構造化段階・正規化済み保存表現の上限を混同しない。
    stage_schema = ApprovalStage.model_json_schema()["properties"]
    assert stage_schema["id"]["pattern"] == r"^[A-Za-z0-9_-]{1,24}$"
    assert stage_schema["assignee"]["maxLength"] == 200
    assert stage_schema["after"]["maxItems"] == 32
    assert stage_schema["after"]["items"]["pattern"] == stage_schema["id"]["pattern"]
    for attr in ("when_any", "unless_any"):
        assert stage_schema[attr]["maxItems"] == 32
        assert stage_schema[attr]["items"]["maxLength"] == 200
    legacy = "字" * 200
    graph = {
        "id": "a" * 24,
        "assignee": "字" * 200,
        "after": ["b" * 24] * 32,
        "when_any": ["字" * 200] * 32,
        "unless_any": ["別" * 200] * 32,
    }
    for attr in ("steps", "access_steps"):
        assert getattr(RouteSettings(**{attr: [legacy] * 32}), attr) == [legacy] * 32
        assert getattr(RouteSettings(**{attr: [graph]}), attr)[0].model_dump() == graph
        with expected_error(ValidationError):
            RouteSettings(**{attr: [legacy + "字"]})
        with expected_error(ValidationError):
            RouteSettings(**{attr: [legacy] * 33})
        with expected_error(ValidationError):
            RouteSettings(**{attr: [graph] * 33})
        for invalid in (
            {"id": "a" * 25},
            {"id": "不正"},
            {"assignee": "字" * 201},
            {"after": ["b" * 25]},
            {"after": ["b"] * 33},
            {"when_any": ["字" * 201]},
            {"when_any": ["a"] * 33},
            {"unless_any": ["字" * 201]},
            {"unless_any": ["a"] * 33},
        ):
            with expected_error(ValidationError):
                RouteSettings(**{attr: [graph | invalid]})
    values = [f"key-{n}" for n in range(33)]
    valid = Document(project="project", auto_values=values[:32], viewers=values[:32])
    assert valid.auto_values == valid.viewers == values[:32]
    with expected_error(ValidationError):
        Document(project="project", viewers=values)
    with expected_error(ValidationError):
        Document(project="project", auto_values=values)
    with expected_error(ValidationError):
        PersonalDraft(title="文書", text="本文", expected=1, generation=0, metadata=values)
    with expected_error(ValidationError):
        Rule(project="project", title="規程", checks=["字" * 201])

    flow = Path("tests/e2e/flows/collection_limits115.cjs").read_text()
    for key in (
        "no-write",
        "create-once",
        "draft-once",
        "edit-once",
        "policy-once",
        "policy-cancel",
        "group-once",
        "group-cancel",
    ):
        assert f"[selection-count-{key}]" in flow
    portal = Path("tests/e2e/portal.cjs").read_text()
    assert 'await require("./flows/collection_limits115.cjs")(browser, portal, captureOn);' in portal
    screens = json.loads(Path("tests/e2e/screens.json").read_text())
    for key in ("viewers", "auto-values", "metadata", "policy", "group-viewers", "group-auto"):
        assert screens[f"115-selection-{key}"].startswith("UI-086：")
        assert f'"115-selection-{key}"' in flow
