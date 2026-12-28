"""操作部品。

入出力：目的、表示名、処理からキーボードで利用できるボタンを作る。
副作用：現在の画面に部品を描画する。
"""

from js import document
from puepy import t

VIEW = (
    "audit_search",
    "choose_field",
    "choose_group",
    "contact_operations",
    "filter_documents",
    "load_personal",
    "load_profile",
    "load_profile_contact",
    "navigate",
    "open_messages",
    "preview_admin_change",
    "preview_message",
    "select_citation",
    "show_archived_version",
    "show_event",
    "show_inquiries",
    "show_roster",
    "show_versions",
    "stats",
    "summarize",
    "visit",
)
EXECUTE = (
    "apply",
    "apply_access",
    "approve",
    "ask",
    "ask_reader",
    "audit_download",
    "authenticate",
    "confirm_submission",
    "copy_link",
    "create_doc",
    "download",
    "evaluate",
    "example_question",
    "invite_person",
    "keep_personal",
    "prepare",
    "propose",
    "publish_message",
    "read_notice",
    "refresh_candidates",
    "replay",
    "save_field",
    "save_group",
    "save_policy",
    "save_profile",
    "settings",
    "signout",
    "update_ticket",
    "vote",
    "vote_access",
)
DANGER = ("revoke", "withdraw_access", "withdraw_submission")
CONDITIONAL = ("change_publication", "commit_admin_change", "shelf_change")


def purpose(name, label, style):
    if not label or not label.strip():
        raise ValueError("操作名がありません。")
    if name in VIEW:
        return "view"
    if name in EXECUTE:
        return "execute"
    if name in DANGER:
        return "danger"
    if name in CONDITIONAL:
        if name == "commit_admin_change":
            risky = style == "danger"
        else:
            risky = label.endswith(("停止", "削除", "解除"))
        return "danger" if risky else "execute"
    raise ValueError(f"操作が未登録です。{name}")


def control(label, intent, *, render_label=None, **attrs):
    if not label or not label.strip() or intent not in ("view", "execute", "danger"):
        raise ValueError("操作の名前と目的が必要です。")
    attrs.update(type="button", data_intent=intent)
    if intent == "danger":
        classes = attrs.get("classes", "").split()
        if "danger" not in classes:
            attrs["classes"] = " ".join([*classes, "danger"])
    if render_label:
        with t.button(**attrs):
            render_label()
    else:
        t.button(label, **attrs)


def operation(label, fn, click, style, element_id, render_label):
    attrs = {"id": element_id} if element_id else {}
    control(
        label,
        purpose(fn.__name__, label, style),
        classes=style,
        on_click=click,
        render_label=render_label,
        **attrs,
    )


def view_button(label, **attrs):
    control(label, "view", **attrs)


def edit_button(label, **attrs):
    control(label, "execute", **attrs)


def remove_button(label, **attrs):
    control(label, "danger", **attrs)


def dom_button(intent):
    if intent not in ("view", "danger"):
        raise ValueError("動的な選択と除去だけが対象です。")
    node = document.createElement("button")
    node.type = "button"
    node.dataset.intent = intent
    if intent == "danger":
        node.className = "danger"
    return node
