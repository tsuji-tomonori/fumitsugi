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
