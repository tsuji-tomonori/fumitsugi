"""画面案内と入力部品の実装を検証する。"""

import ast
import json
from pathlib import Path

from packages.backend.src.schemas import Group, Revision, Rule
from packages.frontend.src.web_app.guide import GUIDES

FRONT = Path("packages/frontend/src/web_app")


def test_required_fields_match_models():
    """文書・組織・規程の必須入力は、新規作成と更新の共通部品で必須と表示する。"""
    bindings = {
        Revision: {"title": "title", "body": "sections"},
        Group: {"kind": "kind", "name": "name", "leaders": "leaders"},
        Rule: {"rule-project": "project", "rule-title": "title", "checks": "checks"},
    }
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
                        k.arg == "required" and isinstance(k.value, ast.Constant) and k.value.value is True
                        for k in call.keywords
                    )
    for model, keys in bindings.items():
        for key, attr in keys.items():
            assert inputs[key] == model.model_fields[attr].is_required(), key


def test_guide_steps_have_browser_evidence():
    """各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。"""
    screens = json.loads(Path("tests/e2e/screens.json").read_text(encoding="utf-8"))
    script = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    keys = [key for steps in GUIDES.values() for _, key, _ in steps]
    assert len(keys) == len(set(keys))
    for key in keys:
        assert key in screens and f'capture("{key}",' in script, key
