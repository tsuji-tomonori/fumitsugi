"""管理者が確認した影響範囲と世代を照合して組織変更を確定する。"""

import hashlib
import json

from packages.backend.src import approval_graph as graph
from packages.backend.src.errors import now, require


def administrators(db):
    return db.get("governance", "administrators") or {"id": "administrators", "generation": 0, "roles": {}}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def impact(wiki, command):
    require(wiki.admin)
    if command.action == "利用停止":
        user = command.target
        require(user != wiki.me, 422, "操作中の管理者を停止できません。")
        profile = wiki.row("profile", user)
        require(not profile.get("disabled"), 409, "利用停止済みです。")
        roles = administrators(wiki.db)
        groups = wiki.db.rows("group")
        related = [g for g in groups if user in g["members"] + g["leaders"]]
        sole = [
            g["id"]
            for g in related
            if user in g["leaders"] and not (set(g["leaders"]) - {user} - set(roles.get("disabled", [])))
        ]
        documents = wiki.db.rows("doc")
        work = [
            d["id"]
            for d in documents
            if d["owner"] == user or (d["draft"] and d["project"] in {g["id"] for g in related})
        ]
        tickets = [
            r["id"] for r in wiki.db.rows("inquiry") if r.get("assignee") == user and r["status"] == "対応中"
        ]
        pending = [
            r["id"]
            for r in wiki.db.rows("access")
            if r["status"] == "承認待ち"
            and (r["author"] == user or "person/" + user in map(graph.assignee, r["steps"]))
        ]
        return dict(
            generation=roles["generation"],
            documents=sorted(work),
            groups=sorted(g["id"] for g in related),
            references=len(pending) + len(tickets),
            sole=sorted(sole),
            tickets=sorted(tickets),
            pending=sorted(pending),
            profile_generation=profile.get("generation", 0),
        )
    if command.action in ("付与", "剥奪"):
        require(command.target not in administrators(wiki.db).get("disabled", []), 409, "利用停止済みです。")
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
        for route in ("steps", "access_steps"):
            for value in row.get(route, []):
                if command.target == graph.assignee(value).removeprefix(
                    "delegate/"
                ) or command.target in graph.configuration_groups(value):
                    return True
        return any(command.target in row.get(key, []) for key in ("viewers", "auto_values", "metadata"))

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
    if command.action == "利用停止":
        roles = administrators(wiki.db)
        roles.setdefault("disabled", []).append(command.target)
        roles["roles"][command.target] = False
        roles["generation"] += 1
        wiki.db.put("governance", roles)
        profile = wiki.row("profile", command.target)
        profile.update(disabled=True, generation=profile.get("generation", 0) + 1)
        wiki.db.put("profile", profile)
    elif command.action in ("付与", "剥奪"):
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
