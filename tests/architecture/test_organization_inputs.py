"""所属組織の親候補・変更できない項目とリーダーの契約。"""

import json
from pathlib import Path

from packages.frontend.src.web_app.runtime.organization_inputs import eligible_parents, leader_error


def test_organization_input_contract():
    """種別と管理権限に一致する候補だけを表示し、非管理者は自分をリーダーに含める。"""
    admin = {"subject": "a", "admin": True}
    leader = {"subject": "b", "admin": False}
    groups = [
        {"id": "d1", "name": "部署1", "kind": "部署", "leaders": ["a", "b"]},
        {"id": "d2", "name": "部署2", "kind": "部署"},
        {"id": "p1", "name": "プロジェクト1", "kind": "プロジェクト", "leaders": ["b"]},
        {"id": "x", "name": "属性1", "kind": "category", "leaders": ["a"]},
        {"id": "y", "name": "属性2", "kind": "genre", "leaders": ["a"]},
    ]
    for kind in ("部署", "プロジェクト"):
        assert eligible_parents(groups, kind, admin) == [("d1", "部署1"), ("d2", "部署2")]
        assert eligible_parents(groups, kind, leader) == [("d1", "部署1")]
    assert eligible_parents(groups, "category", admin) == [("x", "属性1")]
    assert eligible_parents(groups, "genre", admin) == [("y", "属性2")]
    assert eligible_parents(groups, "category", leader) == []
    assert leader_error(["a"], admin) == ""
    assert leader_error(["b"], leader) == ""
    assert leader_error(["a"], leader)
    flow = Path("tests/e2e/flows/organization_inputs115.cjs").read_text()
    for marker in (
        "org-parent-candidates",
        "org-parent-cleared",
        "org-parent-immutable",
        "org-self-leader-before-request",
        "org-self-leader-corrected",
        "org-existing-parent-retained",
        "org-existing-self-leader-before-request",
        "org-existing-self-leader-corrected",
    ):
        assert f"[{marker}]" in flow
    assert (
        'await require("./flows/organization_inputs115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    )
    screens = json.loads(Path("tests/e2e/screens.json").read_text())
    for key in ("parent", "immutable", "leader"):
        assert screens[f"115-org-{key}"].startswith("UI-089：")
