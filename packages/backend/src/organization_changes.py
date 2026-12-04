"""管理者が確認した影響範囲と世代を照合して組織変更を確定する。"""

import hashlib
import json

from packages.backend.src.errors import now, require


def administrators(db):
    return db.get("governance", "administrators") or {"id": "administrators", "generation": 0, "roles": {}}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def impact(wiki, command):
    require(wiki.admin)
    if command.action in ("付与", "剥奪"):
        require(command.target != wiki.me, 422, "自分の管理権限は変更できません。")
        require(wiki.db.get("profile", command.target) is not None, 404, "利用者が見つかりません。")
        roles = administrators(wiki.db)
        return {"generation": roles["generation"], "documents": [], "groups": [], "references": 0}
    group = wiki.row("group", command.target)
    require(group["kind"] in ("部署", "プロジェクト"), 422, "部署またはプロジェクトを選択してください。")
    groups = wiki.db.rows("group")
    children = {group["id"]}
    for _ in range(len(groups)):
        nested = children | {g["id"] for g in groups if g["parent"] in children}
        if nested == children:
            break
        children = nested
    if command.action == "移管":
        target = wiki.row("group", command.parent)
        require(target["kind"] == "部署" and target["id"] not in children, 422, "移管先の部署を確認してください。")
        require(group["parent"] != target["id"], 422, "現在と異なる移管先を指定してください。")
    docs = wiki.db.rows("doc")

    def references(row):
        return any(
            command.target in (v.removeprefix("delegate/") for v in row.get(k, []))
            for k in ("steps", "access_steps", "viewers", "auto_values", "metadata")
        )

    refs = sum(references(row) for row in [wiki.policy(), *groups, *docs])
    refs += sum(rule["project"] in children for rule in wiki.db.rows("rule"))
    return {
        "generation": group["generation"],
        "groups": sorted(children - {command.target}),
        "documents": sorted(d["id"] for d in docs if d["project"] in children),
        "references": refs,
    }


def preview(wiki, command):
    data = impact(wiki, command)
    return {"receipt": digest([wiki.me, command.model_dump(), data]), **data}


def apply(wiki, command, receipt):
    require(wiki.admin)
    previous = wiki.db.get("org-audit", receipt)
    if previous:
        require(
            previous["actor"] == wiki.me and previous["command"] == command.model_dump(),
            409,
            "確認内容が異なります。",
        )
        return previous
    wiki.db.put("governance", administrators(wiki.db))
    current = preview(wiki, command)
    require(current["receipt"] == receipt, 409, "影響範囲が変わりました。再確認してください。")
    if command.action in ("付与", "剥奪"):
        roles = administrators(wiki.db)
        roles["roles"][command.target] = command.action == "付与"
        roles["generation"] += 1
        wiki.db.put("governance", roles)
    else:
        group = wiki.row("group", command.target)
        if command.action == "削除":
            require(
                not any(current[k] for k in ("groups", "documents", "references")),
                409,
                "使用中の組織は削除できません。",
            )
            wiki.db.remove("group", command.target)
        else:
            # 移管先の同時変更と循環する移管を検出する。
            for ancestor in wiki.scopes({"project": command.parent}):
                wiki.db.put("group", ancestor)
            group.update(parent=command.parent, generation=group["generation"] + 1)
            wiki.db.put("group", group)
            for key in current["documents"]:
                doc = wiki.row("doc", key)
                doc.update(access_epoch=doc.get("access_epoch", 0) + 1, sequence=doc["sequence"] + 1)
                wiki.db.put("doc", doc)
    return wiki.db.put(
        "org-audit",
        {"id": receipt, "actor": wiki.me, "time": now(), "command": command.model_dump(), "impact": current},
    )
