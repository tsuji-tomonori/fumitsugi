"""実画面で使う操作部品と設計上の例外を照合する。"""

import ast
from pathlib import Path

from packages.tools.ci import ui_controls as ui


def test_ui_control_contract(expected_error):
    """開発者は目的・名前のないボタン、危険操作の誤分類と、編集専用の例外を汎用画面に追加する変更を検出できる。"""
    trees = {p.relative_to(ui.WEB).as_posix(): ast.parse(p.read_text()) for p in ui.WEB.rglob("*.py")}
    inventory = ui.report()
    sites = inventory["sites"]
    names = ui.register(trees[ui.FACTORY])
    assert set(names) == {name for _, _, _, name in sites if name not in {*ui.OPERATIONS, "DOM", "link"}}
    assert {path for path in inventory["editors"]} == {
        p
        for p, tree in trees.items()
        if p != ui.FACTORY
        and any(
            isinstance(node, ast.Call)
            and ast.unparse(node.func) in ("t.button", "document.createElement")
            and (ast.unparse(node.func) == "t.button" or ast.unparse(node.args[0]) == "'button'")
            for node in ast.walk(tree)
        )
    }
    assert sum(inventory["editors"].values()) == 99
    assert {name for _, _, intent, name in sites if intent == "danger"} == {
        "revoke",
        "withdraw_access",
        "withdraw_submission",
        "remove_button",
        "DOM",
    }
    for expr, message in (
        ('t.button("閉じる")', "直接生成"),
        ("b = t.button", "直接生成"),
        ('document.createElement("button")', "直接生成"),
        ('document.createElement("BUTTON")', "直接生成"),
        ('getattr(t, "button")("削除")', "直接生成"),
        ("from puepy import button as raw", "直接生成"),
        ('from puepy import button\nbutton("一覧", visit)', "直接生成"),
        ('from components.controls import view_button as action\naction("削除", t)', "直接生成"),
        ('from components.ui import button\nact = button\nact("停止", save_group)', "直接生成"),
        ('controls.view_button("失効", t)', "直接生成"),
        ('dom_button("edit", document)', "未登録"),
        ('button("表示")', "未登録"),
        ('button("   ", save_group)', "空"),
        ("view_button()", "空"),
        ('edit_button("変更", aria_label="")', "空"),
        ('view_button("文書", role="menu")', "上書き"),
        ('button("変更",unknown)', "未登録"),
        ('view_button("利用停止")', "危険操作"),
        ('view_button("表示", t, classes="danger")', "危険操作"),
        ('button("保存",save_group,style="danger")', "危険操作"),
    ):
        with expected_error(ValueError, match=message):
            ui.inspect(trees | {"a.py": ast.parse(expr)})
    with expected_error(ValueError, match="未使用"):
        ui.inspect(trees | {"app.py": ast.parse("")})
    with expected_error(ValueError, match="グリッド"):
        ui.inspect(trees | {"native_grid_ui.py": ast.parse('t.button("新規")')})
    with expected_error(ValueError, match="直接生成"):
        ui.inspect(trees | {"rich_editor.py": ast.parse('t.button("新規")')})
    source = (ui.WEB / ui.FACTORY).read_text()
    for key, replace, msg in (
        ('"revoke"', '"save_group"', "重複"),
        ('"withdraw_access"', '"another"', "危険操作"),
        ("VIEW =", "OTHER =", "不足"),
    ):
        with expected_error(ValueError, match=msg):
            ui.register(ast.parse(source.replace(key, replace)))
    assert names["shelf_change"] == "conditional" and names["show_archived_version"] == "view"


def test_ui_control_styles(expected_error):
    """開発者は共通の一覧、余白、フォーカス、危険操作の適用漏れと、重ね順や色を直接指定した画面を拒否できる。"""
    css = Path("packages/frontend/public/ui.css").read_text()
    ui.stylesheet(css)
    for fault, message in (
        (".entry{gap:6px}", "余白"),
        ("@media screen{.row{z-index:300}}", "重ね順"),
        ("button{color:#abc}", "固定色"),
        ("button{color:RED}", "固定色"),
        ("a{border-bottom:1px solid salmon}", "固定色"),
        ("button{background:lab(60% 40 0)}", "固定色"),
        ("button{background-image:linear-gradient(var(--page),blue)}", "固定色"),
        ("button{color:var(--error,red)}", "固定色"),
        ("button{background:var(--no-such-color)}", "未定義"),
        (".row{gap:var(--gap-missing)}", "未定義"),
        (".entry{z-index:var(--layer-missing)}", "未定義"),
        (".entry{--layer-sticky:200}", "上書き"),
        (".row{--error:salmon}", "上書き"),
        (".row{--tone:red;color:var(--tone)}", "色変数"),
        ("button.danger{color:inherit}", "不足"),
        (":focus-visible{outline:none}", "不足"),
        ("@keyframes paint { to { background: rgb(2 3 5); }}", "固定色"),
        ("button{column-gap:var(--gap,3px)}", "余白"),
    ):
        with expected_error(ValueError, match=message):
            ui.stylesheet(css + fault)
    ui.stylesheet(css + ".chip{border:2px solid currentColor;color:var(--ink);z-index:var(--layer-sticky)}")
    ui.stylesheet(css + ".banner{background:linear-gradient(90deg, var(--ink), var(--surface))}")
    for declaration in ("var(--action-padding)", "outline: 3px solid var(--focus)", "button.danger:", ".entry {"):
        with expected_error(ValueError, match="不足"):
            ui.stylesheet(css.replace(declaration, "unused"))
    portal = Path("tests/e2e/portal.cjs").read_text()
    assert portal.count('await require("./flows/controls431.cjs")(loginPage)') == 1
    assert 'await button("取消を確定").getAttribute("data-intent"),"danger"' in portal
    check = Path("tests/e2e/flows/controls431.cjs").read_text()
    for observation in (
        "390,1280",
        '"light","dark"',
        'keyboard.press("Escape")',
        "document.activeElement===node",
        "page.screenshot()",
        '["purpose",true,"solid"]',
        'item.dataset.intent==="view"',
    ):
        assert observation in check
