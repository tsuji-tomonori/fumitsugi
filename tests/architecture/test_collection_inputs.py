"""画面の複数選択・複数行入力の上限をAPI定義と照合する。"""

import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from packages.backend.src.schemas import Document, Group, PersonalDraft, Revision, RouteSettings, Rule
from packages.tools.build_frontend import editor_contract


def test_collection_input_limits():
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
            assert entry["maximum_item_length"] == prop["items"]["maxLength"] == 200
            assert entry["required"] is model.model_fields[attr].is_required()
    values = [f"key-{n}" for n in range(33)]
    valid = Document(project="project", auto_values=values[:32], viewers=values[:32])
    assert valid.auto_values == valid.viewers == values[:32]
    with pytest.raises(ValidationError):
        Document(project="project", viewers=values)
    with pytest.raises(ValidationError):
        Document(project="project", auto_values=values)
    with pytest.raises(ValidationError):
        PersonalDraft(title="文書", text="本文", expected=1, generation=0, metadata=values)
    with pytest.raises(ValidationError):
        Rule(project="project", title="規程", checks=["字" * 201])

    flow = Path("tests/e2e/flows/collection_limits115.cjs").read_text()
    for key in ("no-write", "create-once", "draft-once", "edit-once"):
        assert f"[selection-count-{key}]" in flow
    portal = Path("tests/e2e/portal.cjs").read_text()
    assert 'await require("./flows/collection_limits115.cjs")(browser, portal, captureOn);' in portal
    screens = json.loads(Path("tests/e2e/screens.json").read_text())
    for key in ("viewers", "auto-values", "metadata"):
        assert screens[f"115-selection-{key}"].startswith("UI-086：")
        assert f'"115-selection-{key}"' in flow
