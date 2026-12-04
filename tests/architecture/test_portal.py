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
            assert inputs[key] == model.model_fields[attr].is_required(), key


def test_guide_steps_have_browser_evidence():
    """各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。"""
    screens = json.loads(Path("tests/e2e/screens.json").read_text(encoding="utf-8"))
    script = Path("tests/e2e/portal.cjs").read_text(encoding="utf-8")
    keys = [key for steps in GUIDES.values() for _, key, _ in steps]
    assert len(keys) == len(set(keys))
    for key in keys:
        assert key in screens and f'capture("{key}",' in script, key


def test_purpose_menu_matches_permissions_and_addresses():
    """利用できる画面だけが目的別メニューに並び、一覧の検索条件と既存の共有URLを復元できる。"""
    from packages.frontend.src.web_app.navigation import PATHS, address, decode, menu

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
