"""メタデータの閲覧と、公開・閲覧申請の担当を判定する。"""

import hashlib

from packages.backend.src.errors import now, require
from packages.backend.src.organization_changes import administrators

BUILTINS = {"部署": "全員", "プロジェクト": "所属者と上長"}
ROLES = {
    "admin": "管理者",
    "project_leader": "所有プロジェクトのリーダー",
    "provider": "所有プロジェクトのメンバー",
    "department": "上位部署のリーダー",
}


class Governance:
    def fields(self):
        fields = {k: {"id": k, "label": k, "visibility": v, "generation": 0} for k, v in BUILTINS.items()}
        fields.update({row["id"]: row for row in self.db.rows("field")})
        return fields

    def policy(self):
        return self.db.get("policy", "workflow") or {
            "id": "workflow",
            "steps": [],
            "access_steps": [],
            "generation": 0,
        }

    def configure(self, kind, key, values):
        require(self.admin)
        current = self.db.get(kind, key) or {"generation": 0}
        require(current["generation"] == values["expected"], 409, "設定が更新されています。")
        if kind == "policy":
            self.validate_routes(values)
        row = {k: v for k, v in values.items() if k != "expected"}
        return self.db.put(kind, {**row, "id": key, "generation": current["generation"] + 1})

    def groups(self):
        groups = self.db.rows("group")
        fields = self.fields()
        by_id = {g["id"]: g for g in groups}
        leads = {g["id"] for g in groups if self.me in g["leaders"]}
        supervisors = {g["id"] for g in groups if g["id"] in leads and self.me in g.get("verified", [])}

        def lineage(group):
            while group:
                yield group["id"]
                group = by_id.get(group["parent"])

        reports = {
            person
            for g in groups
            if g["kind"] == "部署" and not supervisors.isdisjoint(lineage(g))
            for person in g.get("verified", [])
        }
        result = []
        for g in groups:
            membership = {
                "is_member": self.member(g),
                "can_list_members": g["kind"] in BUILTINS
                and (self.admin or self.member(g) or not supervisors.isdisjoint(lineage(g))),
            }
            manages_values = g["kind"] not in BUILTINS and not leads.isdisjoint(lineage(g))
            if self.admin or g["id"] in leads or manages_values:
                result.append({**{k: v for k, v in g.items() if k != "verified"}, **membership})
                continue
            scope = fields[g["kind"]]["visibility"]
            manager = scope == "所属者と上長" and reports.intersection(g["members"] + g["leaders"])
            if self.member(g) or scope == "全員" or manager or membership["can_list_members"]:
                result.append(
                    {
                        **{k: g[k] for k in ("id", "kind", "name", "aliases", "keywords", "exclusions") if k in g},
                        **membership,
                    }
                )
        return result

    def validate_routes(self, values, *, fence=True):
        for key in values.get("auto_values", []):
            group = self.row("group", key)
            if fence:
                self.db.put("group", group)
        for step in [*values["steps"], *values.get("access_steps", [])]:
            if step in ROLES:
                continue
            if step.startswith("person/"):
                known = any(step[7:] in g["members"] + g["leaders"] for g in self.db.rows("group"))
                require(known, 422, "所属先に登録されている利用者を選択してください。")
            elif step.startswith("delegate/"):
                department = self.row("group", step[9:])
                if fence:
                    self.db.put("group", department)
                require(
                    step not in values["steps"] and department["kind"] == "部署",
                    422,
                    "閲覧承認を委任する部署を選択してください。",
                )
            else:
                target = self.row("group", step)
                require(
                    target["kind"] in BUILTINS,
                    422,
                    "承認先に部署かプロジェクトを指定してください。",
                )
                if fence:
                    self.db.put("group", target)

    def approval_preview(self, key, applicant, values):
        doc = self.row("doc", key)
        require(self.manages_document(doc))
        require(applicant == self.me or self.admin)
        if applicant != self.me:
            known = self.db.get("profile", applicant) or any(
                applicant in g["leaders"] + g["members"] for g in self.db.rows("group")
            )
            require(known, 422, "登録済みの申請者を指定してください。")
        require(
            applicant not in administrators(self.db).get("disabled", []), 422, "利用中の申請者を指定してください。"
        )
        require(
            values["project"] == doc["project"] and values["expected"] == doc["sequence"],
            409,
            "文書の設定が更新されています。",
        )
        self.validate_routes(values, fence=False)
        for viewer in values["viewers"]:
            self.row("group", viewer)
        candidate = {**doc, **{k: v for k, v in values.items() if k != "expected"}}
        require(self.editor(candidate))

        def planned(settings):
            audience = all(
                not group_ids or any(self.belongs(group_id, applicant) for group_id in group_ids)
                for group_ids in [*(g["viewers"] for g in self.scopes(settings)), settings["viewers"]]
            )
            return dict(
                publication=self.steps(settings),
                access=self.steps(settings, "access_steps", applicant),
                audience=audience,
                editor=audience and self.belongs(settings["project"], applicant),
                requires_access=self.requires_access(settings),
            )

        def pending(item, route):
            if not item or item["author"] != applicant or item["status"] != "承認待ち":
                return None
            valid = self.valid_access(doc, item) if route == "access_steps" else self.valid_route(doc, item, route)
            return {"steps": item["steps"], "status": "承認待ち" if valid else "再申請が必要"}

        revision = self.row("rev", doc["draft"]) if doc["draft"] else None
        access = self.db.get("access", hashlib.sha256((key + "/" + applicant).encode()).hexdigest())
        return dict(
            document=key,
            applicant=applicant,
            sequence=doc["sequence"],
            saved=planned(doc),
            candidate=planned(candidate),
            pending_publication=pending(revision, "steps"),
            pending_access=pending(access, "access_steps"),
        )

    def belongs(self, key, subject):
        group = self.row("group", key)
        return subject in group["members"] or subject in group["leaders"]

    def steps(self, doc, route="steps", applicant=None):
        result = []
        for layer in [self.policy(), *self.scopes(doc), doc]:
            if (
                route == "access_steps"
                and applicant
                and any(self.belongs(key, applicant) for key in layer.get("auto_values", []))
            ):
                continue
            for step in layer.get(route, []):
                if applicant and step.startswith("delegate/"):
                    key = step[9:]
                    step = key if self.belongs(key, applicant) else "project_leader"
                result.append(step)
        return list(dict.fromkeys(result))

    def requires_access(self, doc):
        return doc.get("request_access", False) or bool(self.steps(doc, "access_steps"))

    def assigned(self, step, doc, subject):
        if subject in administrators(self.db).get("disabled", []):
            return False
        if step == "admin":
            return subject == self.me and self.admin
        if step.startswith("person/"):
            return subject == step[7:]
        if step == "department":
            return any(subject in g["leaders"] for g in self.scopes(doc) if g["kind"] == "部署")
        if step in ("provider", "project_leader"):
            project = self.row("group", doc["project"])
            return subject in project["leaders"] or (step == "provider" and subject in project["members"])
        return subject in self.row("group", step)["leaders"]

    def reviews_route(self, doc, item, route):
        current = set(self.steps(doc, route, item["author"]))
        return any(step in current and self.assigned(step, doc, self.me) for step in item["steps"])

    def prior_voter(self, step, doc, voter):
        if step == "admin":
            return administrators(self.db)["roles"].get(voter, True)
        return self.assigned(step, doc, voter)

    def valid_route(self, doc, item, route):
        return self.steps(doc, route, item["author"]) == item["steps"] and all(
            self.prior_voter(step, doc, voter) for step, voter in zip(item["steps"], item["votes"], strict=False)
        )

    def valid_access(self, doc, item):
        return item["epoch"] == doc.get("access_epoch", 0) and self.valid_route(doc, item, "access_steps")

    def progress(self, doc, item, route, groups):
        status = item["status"]
        current = len(item["votes"])
        if status in ("承認待ち", "承認済み"):
            valid = self.valid_access(doc, item) if route == "access_steps" else self.valid_route(doc, item, route)
            if not valid:
                status = "再申請が必要"
        stages = []
        for i, step in enumerate(item["steps"]):
            label = ROLES.get(step) or (
                step[7:] if step.startswith("person/") else groups.get(step, "指定組織のリーダー")
            )
            stage = "承認済み" if i < current else status if i == current else "未到達"
            actor = item["votes"][i] if i < current else item.get("rejected_by") if i == current else None
            stages.append({"label": label, "status": stage, "actor": actor})
        can_vote = (
            status == "承認待ち"
            and self.me != item["author"]
            and self.assigned(item["steps"][current], doc, self.me)
        )
        waiting = status == "承認待ち" and current < len(stages)
        action = "承認または差戻し" if can_vote else "担当者の決定を待つ" if waiting else "処理結果を確認"
        return {
            "status": status,
            "stages": stages,
            "can_vote": can_vote,
            "task_kind": "閲覧承認" if route == "access_steps" else "公開承認",
            "assignee": stages[current]["label"] if waiting else None,
            "next_action": action,
        }

    def access_id(self, doc):
        return hashlib.sha256((doc["id"] + "/" + self.me).encode()).hexdigest()

    def request_access(self, key):
        doc = self.row("doc", key)
        require(
            self.requires_access(doc) and doc["published"] and not doc.get("paused") and self.audience(doc),
            404,
            "申請できる文書がありません。",
        )
        self.fence(doc)
        self.db.put("doc", doc)
        key = self.access_id(doc)
        old = self.db.get("access", key)
        if old and old["status"] in ("承認待ち", "承認済み") and self.valid_access(doc, old):
            return old
        require(not doc.get("closed"), 409, "現在は新規の閲覧申請を受け付けていません。")
        steps = self.steps(doc, "access_steps", self.me)
        row = {
            "id": key,
            "document": doc["id"],
            "author": self.me,
            "time": now(),
            "steps": steps,
            "votes": [],
            "epoch": doc.get("access_epoch", 0),
            "status": "承認待ち" if steps else "承認済み",
            "generation": (old or {}).get("generation", 0) + 1,
        }
        if old:
            self.db.put("access-history", {**old, "id": old["id"] + "/" + str(old["generation"])})
        self.event("閲覧申請", doc, doc["published"], status=row["status"])
        return self.db.put("access", row)

    def manages_grant(self, doc):
        return (
            self.admin
            or (doc["owner"] == self.me and self.editor(doc))
            or any(self.me in group["leaders"] for group in self.scopes(doc))
        )

    def revoke_access(self, key, expected):
        row = self.row("access", key)
        doc = self.row("doc", row["document"])
        require(self.audience(doc) and self.manages_grant(doc))
        require(row["generation"] == expected and row["status"] == "承認済み", 409, "申請状態が変わりました。")
        self.fence(doc)
        self.db.put("doc", doc)
        row.update(status="取消済み", generation=expected + 1)
        self.event("閲覧承認取消", doc, doc["published"], applicant=row["author"])
        return self.db.put("access", row)

    def access_requests(self):
        groups = {g["id"]: g["name"] for g in self.groups()}
        result = []
        for row in self.db.rows("access"):
            doc = self.row("doc", row["document"])
            if doc.get("paused") or not self.requires_access(doc) or not self.audience(doc):
                continue
            can_revoke = row["status"] == "承認済み" and self.manages_grant(doc)
            if can_revoke or self.me == row["author"] or self.reviews_route(doc, row, "access_steps"):
                rev = self.row("rev", doc["published"])
                if row["author"] == self.me and row["status"] == "差戻し":
                    row = {
                        **row,
                        "decision": self.db.get("decision", "access/" + row["id"] + "/" + str(row["generation"])),
                    }
                result.append(
                    {
                        **row,
                        "title": rev["title"],
                        "can_revoke": can_revoke,
                        **self.progress(doc, row, "access_steps", groups),
                    }
                )
        return result

    def decision(self, key, item, reason):
        self.db.put(
            "decision",
            {
                "id": key,
                "author": item["author"],
                "actor": self.me,
                "time": now(),
                "reason": reason or "理由の記入なし",
            },
        )

    def withdraw_access(self, key, expected):
        row = self.row("access", key)
        doc = self.row("doc", row["document"])
        require(self.me == row["author"] and self.audience(doc))
        require(
            row["generation"] == expected and row["status"] == "承認待ち" and self.valid_access(doc, row),
            409,
            "申請状態が変わりました。",
        )
        self.fence(doc)
        self.db.put("doc", doc)
        row.update(status="取下げ", generation=expected + 1)
        self.event("閲覧申請取下げ", doc, doc["published"], applicant=self.me)
        return self.db.put("access", row)

    def access_vote(self, key, expected, accept, reason=None):
        row = self.row("access", key)
        doc = self.row("doc", row["document"])
        require(self.requires_access(doc) and self.audience(doc))
        require(
            row["generation"] == expected and row["status"] == "承認待ち" and self.valid_access(doc, row),
            409,
            "申請状態または承認経路が変わりました。",
        )
        require(self.me != row["author"] and self.assigned(row["steps"][len(row["votes"])], doc, self.me))
        self.fence(doc)
        self.db.put("doc", doc)
        if accept:
            row["votes"].append(self.me)
            if len(row["votes"]) == len(row["steps"]):
                row["status"] = "承認済み"
        else:
            self.decision("access/" + key + "/" + str(expected + 1), row, reason)
            row.update(status="差戻し", rejected_by=self.me)
        row["generation"] += 1
        self.event("閲覧承認" if accept else "閲覧差戻し", doc, doc["published"], applicant=row["author"])
        return self.db.put("access", row)
