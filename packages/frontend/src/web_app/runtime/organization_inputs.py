"""作成時の上位組織候補とリーダーの入力条件。サーバーの認可境界は変更しない。"""

_BUILTINS = ("部署", "プロジェクト")


def eligible_parents(groups, kind, me):
    expected = "部署" if kind in _BUILTINS else kind
    return [
        (group["id"], group["name"])
        for group in groups
        if group["kind"] == expected and (me["admin"] or me["subject"] in group.get("leaders", []))
    ]


def leader_error(leaders, me):
    if not me["admin"] and me["subject"] not in leaders:
        return "自分をリーダーに含めてください。"
    return ""
