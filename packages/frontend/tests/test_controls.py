"""操作の目的と配布される属性の照合。"""

from contextlib import nullcontext
from types import SimpleNamespace

from packages.frontend.src.web_app.components import controls as buttons


def test_control_attributes(expected_error):
    """閲覧・実行・危険な変更は名前と役割を失わず、許可された選択肢だけを本来のボタンとして描画する。"""
    observed = []

    def draw(*args, **attrs):
        observed.append((args, attrs))
        return nullcontext()

    def create(tag):
        return SimpleNamespace(tag=tag, dataset=SimpleNamespace())

    t = SimpleNamespace(button=draw)
    document = SimpleNamespace(createElement=create)
    for handler, label, style, expected in (
        ("filter_documents", "検索条件を解除", "", "view"),
        ("apply", "取り込んで編集", "primary", "execute"),
        ("revoke", "取消を確定", "danger", "danger"),
        ("withdraw_access", "取り下げる", "", "danger"),
        ("change_publication", "掲載停止", "danger", "danger"),
        ("change_publication", "再公開", "", "execute"),
        ("commit_admin_change", "変更を確定", "danger", "danger"),
        ("commit_admin_change", "変更を確定", "", "execute"),
        ("shelf_change", "履歴から削除", "", "danger"),
        ("shelf_change", "お気に入りに追加", "", "execute"),
    ):
        buttons.operation(t, label, SimpleNamespace(__name__=handler), draw, style, "id", None)
        args, attrs = observed.pop()
        assert args == (label,) and attrs["type"] == "button" and attrs["on_click"] is draw
        assert attrs["data_intent"] == expected and attrs["id"] == "id"
        assert ("danger" in attrs["classes"].split()) == (expected == "danger")
    buttons.view_button("閉じる", t, on_click=draw)
    buttons.remove_button("この段階を削除", t, disabled=True)
    results = []
    buttons.edit_button("添付", t, render_label=lambda: results.append("添付"))
    assert results == ["添付"] and observed[-1][0] == ()
    assert [attrs["data_intent"] for _, attrs in observed] == ["view", "danger", "execute"]
    assert observed[1][1]["disabled"] is True
    for mode in ("view", "danger"):
        node = buttons.dom_button(mode, document)
        assert node.tag == node.type == "button" and node.dataset.intent == mode
        assert getattr(node, "className", "") == ("danger" if mode == "danger" else "")
    with expected_error(ValueError, match="操作名"):
        buttons.purpose("apply", " ", "")
    with expected_error(ValueError, match="未登録"):
        buttons.purpose("new", "新規", "")
    with expected_error(ValueError, match="名前"):
        buttons.view_button("", t)
    with expected_error(ValueError, match="動的"):
        buttons.dom_button("execute", document)
