"""規程提案のUnicode入力と属性定義編集時の異常復元を照合する。"""

import ast
import json
from pathlib import Path

from packages.backend.src.schemas import Rule
from packages.tools.build_frontend import editor_contract


def test_form_retry_preserves_input():
    """規程名201文字は送信せず、規程提案・属性更新の失敗後も入力を保持する。"""
    title = editor_contract()["FORM_FIELDS"]["rule-title"]
    assert title["maximum"] == Rule.model_json_schema()["properties"]["title"]["maxLength"] == 200
    for source, handler in (("pages/review_ui.py", "propose"), ("pages/governance_ui.py", "save_field")):
        tree = ast.parse(Path("packages/frontend/src/web_app", source).read_text())
        (call,) = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "button"
            and len(node.args) >= 2
            and ast.unparse(node.args[1]) == handler
        ]
        attributes = {kw.arg: ast.literal_eval(kw.value) for kw in call.keywords}
        assert attributes["validate"] and attributes["preserve_on_error"] and attributes["cancel"]
    flow = Path("tests/e2e/flows/form_retry115.cjs").read_text()
    for marker in (
        "rule-title-codepoint-retention",
        "rule-title-before-request",
        "rule-proposal-keep-input",
        "rule-proposal-retry-once",
        "metadata-error-input-retained",
        "metadata-cancel-keep-input",
        "metadata-cancel-no-write",
        "metadata-corrected-once",
        "metadata-conflict-denied",
        "metadata-conflict-retained",
        "metadata-conflict-current",
    ):
        assert f"[{marker}]" in flow
    assert (
        'await require("./flows/form_retry115.cjs")(browser, portal, captureOn);'
        in Path("tests/e2e/portal.cjs").read_text()
    )
    screens = json.loads(Path("tests/e2e/screens.json").read_text())
    for key in ("115-rule-title-invalid", "115-metadata-retry"):
        assert screens[key].startswith("UI-092：")
