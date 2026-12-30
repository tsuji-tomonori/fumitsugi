"""メタデータの閲覧と、公開・閲覧申請の担当を判定する。"""

import hashlib

from packages.backend.src import approval_graph as graph
from packages.backend.src import native_evidence
from packages.backend.src.errors import Problem, now, require
from packages.backend.src.organization_changes import administrators

BUILTINS = {"部署": "全員", "プロジェクト": "所属者と上長"}
ROLES = {
    "admin": "管理者",
    "project_leader": "所有プロジェクトのリーダー",
    "provider": "所有プロジェクトのメンバー",
    "department": "上位部署のリーダー",
}


class Governance:
    me: str

    def publication_record(self, doc):
        revision = self.db.get("rev", doc["published"])
        require(native_evidence.fixed_publication(doc, revision), 404, "対象の公開版がありません。")
        return revision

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
            graph.require_activation(current, values)
            self.validate_routes(values)
        row = {k: v for k, v in values.items() if k != "expected"}
        return self.db.put(kind, {**row, "id": key, "generation": current["generation"] + 1})

    def groups(self, source=None):
        groups = self.db.rows("group") if source is None else source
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
        if fence:
            graph.require_activation(values)
        for route in ("steps", "access_steps"):
            if route in values:
                values[route] = graph.normalize(values[route])
        for key in values.get("auto_values", []):
            group = self.row("group", key)
            if fence:
                self.db.put("group", group)
        publication = [graph.assignee(value) for value in values["steps"]]
        for value in [*values["steps"], *values.get("access_steps", [])]:
            step = graph.assignee(value)
            for key in graph.configuration_groups(value):
                group = self.row("group", key)
                if fence:
                    self.db.put("group", group)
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
                    step not in publication and department["kind"] == "部署",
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
            audience = self.audience_for(settings, applicant)
            publication = self.steps(settings, applicant=applicant)
            access = self.steps(settings, "access_steps", applicant)
            plan = dict(
                publication=publication,
                access=access,
                audience=audience,
                editor=audience and self.belongs(settings["project"], applicant),
                requires_access=self.requires_access(settings),
            )
            if graph.graph_plan(publication) or graph.graph_plan(access):
                plan.update(
                    publication_graph=[
                        graph.plan_stage(step) for step in publication if step.startswith(graph.PLAN)
                    ],
                    access_graph=[graph.plan_stage(step) for step in access if step.startswith(graph.PLAN)],
                    publication_blocked=self.blocked_stages(settings, publication, applicant),
                    access_blocked=self.blocked_stages(settings, access, applicant),
                )
            return plan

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

    def audience_for(self, doc, subject):
        return all(
            not group_ids or any(self.belongs(group_id, subject) for group_id in group_ids)
            for group_ids in [*(g["viewers"] for g in self.scopes(doc)), doc["viewers"]]
        )

    def blocked_stages(self, doc, steps, applicant):
        if not graph.graph_plan(steps):
            return []
        disabled = set(administrators(self.db).get("disabled", []))
        project = self.row("group", doc["project"])
        scopes = self.scopes(doc)
        known = {subject for group in self.db.rows("group") for subject in group["leaders"] + group["members"]}
        blocked = []
        for step in steps:
            stage = graph.plan_stage(step)
            role = stage["assignee"]
            if role == "admin":
                # 管理者資格は認証時点の外部クレームを含み、DBだけでは全員を列挙できない。
                continue
            if role.startswith("person/"):
                candidates = {role[7:]} & known
            elif role == "department":
                candidates = {person for group in scopes if group["kind"] == "部署" for person in group["leaders"]}
            elif role in ("project_leader", "provider"):
                candidates = set(project["leaders"] + (project["members"] if role == "provider" else []))
            else:
                candidates = set(self.row("group", role)["leaders"])
            if not any(self.audience_for(doc, actor) for actor in candidates - disabled - {applicant}):
                blocked.append(stage["id"])
        return blocked

    def steps(self, doc, route="steps", applicant=None):
        layers = []
        for layer in [self.policy(), *self.scopes(doc), doc]:
            if (
                route == "access_steps"
                and applicant is not None
                and any(self.belongs(key, applicant) for key in layer.get("auto_values", []))
            ):
                continue
            layers.append((layer["id"], layer.get(route, [])))
        if any(graph.graph_config(values) for _, values in layers):
            return graph.resolve(layers, self.belongs, applicant)
        result = []
        for _, values in layers:
            for step in values:
                result.append(graph.delegated(step, self.belongs, applicant))
        return list(dict.fromkeys(result))

    def requires_access(self, doc):
        return doc.get("request_access", False) or bool(self.steps(doc, "access_steps"))

    def assignee_candidates(self, step, doc):
        if step == "admin":
            # Cognito 由来の管理者全員の名簿は保持していない。
            return None
        if step.startswith("person/"):
            return {step[7:]}
        if step == "department":
            return {
                subject for group in self.scopes(doc) if group["kind"] == "部署" for subject in group["leaders"]
            }
        if step in ("provider", "project_leader"):
            project = self.row("group", doc["project"])
            return set(project["leaders"]) | (set(project["members"]) if step == "provider" else set())
        return set(self.row("group", step)["leaders"])

    def assigned(self, step, doc, subject):
        if subject in administrators(self.db).get("disabled", []):
            return False
        candidates = self.assignee_candidates(step, doc)
        return subject == self.me and self.admin if candidates is None else subject in candidates

    def active_route(self, doc, steps, applicant=None):
        disabled = set(administrators(self.db).get("disabled", []))
        if not disabled:
            return True
        return all(
            not candidates.intersection(disabled)
            or any(self.audience_for(doc, actor) for actor in candidates - disabled - {applicant})
            for step in steps
            if (candidates := self.assignee_candidates(graph.assignee(step), doc)) is not None
        )

    def reviews_route(self, doc, item, route):
        current = set(self.steps(doc, route, item["author"]))
        return any(step in current and self.route_assigned(step, doc, self.me) for step in item["steps"])

    def prior_voter(self, step, doc, voter):
        if step == "admin":
            roles = administrators(self.db)
            return voter not in roles.get("disabled", []) and roles["roles"].get(voter, True)
        return self.assigned(step, doc, voter)

    def route_assigned(self, step, doc, subject):
        role = graph.assignee(step)
        if step.startswith(graph.PLAN) and role.startswith("person/"):
            if not any(subject in g["leaders"] + g["members"] for g in self.db.rows("group")):
                return False
        return self.assigned(role, doc, subject)

    def voted_by_current(self, doc, item):
        try:
            entries = graph.history(item)
        except Problem:
            return False
        for stage_id, role, voter in entries:
            if not self.prior_voter(role, doc, voter) or not self.audience_for(doc, voter):
                return False
            if stage_id is not None and voter in administrators(self.db).get("disabled", []):
                return False
            if (
                stage_id is not None
                and role.startswith("person/")
                and not any(voter in g["leaders"] + g["members"] for g in self.db.rows("group"))
            ):
                return False
        return True

    def pending_route_available(self, doc, item):
        steps = graph.unvoted(item)
        if graph.graph_plan(item["steps"]):
            return not self.blocked_stages(doc, steps, item["author"])
        disabled = set(administrators(self.db).get("disabled", []))
        return self.active_route(doc, steps, item["author"]) and all(
            not candidates or any(self.audience_for(doc, actor) for actor in candidates - disabled)
            for step in steps
            if (candidates := self.assignee_candidates(step, doc)) is not None
        )

    def valid_route(self, doc, item, route):
        return (
            self.steps(doc, route, item["author"]) == item["steps"]
            and self.voted_by_current(doc, item)
            and self.pending_route_available(doc, item)
        )

    def active_stage(self, item, stage_id, expected):
        if not graph.graph_plan(item["steps"]):
            require(stage_id is None, 422, "順次承認には段階IDを指定しません。")
            return item["steps"][len(item["votes"])]
        require(expected is not None and stage_id is not None, 422, "承認段階と現在の世代を指定してください。")
        voted = {key for key, _, _ in graph.history(item)}
        stages = [graph.plan_stage(step) for step in item["steps"]]
        ready_ids = {stage["id"] for stage in graph.ready(stages, voted)}
        available = {
            graph.plan_stage(step)["id"]: step
            for step in item["steps"]
            if graph.plan_stage(step)["id"] in ready_ids
        }
        require(stage_id in available, 409, "この段階の先行承認が完了していないか、処理済みです。")
        return available[stage_id]

    def record_vote(self, item, stage):
        item["votes"].append(self.me)
        if stage.startswith(graph.PLAN):
            item.setdefault("vote_stages", []).append(graph.plan_stage(stage)["id"])

    def record_rejection(self, item, stage):
        if stage.startswith(graph.PLAN):
            item["rejected_stage"] = graph.plan_stage(stage)["id"]

    def valid_access(self, doc, item):
        return item["epoch"] == doc.get("access_epoch", 0) and self.valid_route(doc, item, "access_steps")

    def graph_progress(self, doc, item, route, groups):
        status = item["status"]
        if status in ("承認待ち", "承認済み"):
            valid = self.valid_access(doc, item) if route == "access_steps" else self.valid_route(doc, item, route)
            if not valid:
                status = "再申請が必要"
        specs = [graph.plan_stage(step) for step in item["steps"]]
        try:
            votes = {key: actor for key, _, actor in graph.history(item)}
        except Problem:
            votes = {}
            status = "再申請が必要"
        next_ids = {stage["id"] for stage in graph.ready(specs, votes.keys())}
        stages = []
        for step, spec in zip(item["steps"], specs, strict=True):
            key, role = spec["id"], spec["assignee"]
            label = ROLES.get(role) or (
                role[7:] if role.startswith("person/") else groups.get(role, "指定組織のリーダー")
            )
            actor = votes.get(key)
            if key in votes:
                stage_status = "承認済み"
            elif item.get("rejected_stage") == key:
                stage_status, actor = "差戻し", item.get("rejected_by")
            elif key in next_ids and status in ("承認待ち", "再申請が必要"):
                stage_status = status
            else:
                stage_status = "未到達"
            can_vote = (
                stage_status == "承認待ち"
                and self.me != item["author"]
                and self.route_assigned(step, doc, self.me)
            )
            stages.append(
                dict(id=key, after=spec["after"], label=label, status=stage_status, actor=actor, can_vote=can_vote)
            )
        can_vote = any(stage["can_vote"] for stage in stages)
        waiting = [stage["label"] for stage in stages if stage["status"] == "承認待ち"]
        action = "承認または差戻し" if can_vote else "担当者の決定を待つ" if waiting else "処理結果を確認"
        return dict(
            status=status,
            stages=stages,
            can_vote=can_vote,
            task_kind="閲覧承認" if route == "access_steps" else "公開承認",
            assignee="、".join(waiting) if waiting else None,
            next_action=action,
        )

    def progress(self, doc, item, route, groups):
        if graph.graph_plan(item["steps"]):
            return self.graph_progress(doc, item, route, groups)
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
        require(
            not self.blocked_stages(doc, steps, self.me), 422, "承認できる担当者がいない段階を確認してください。"
        )
        require(self.active_route(doc, steps, self.me), 409, "利用停止した担当者の承認経路を確認してください。")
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
                rev = self.publication_record(doc)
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

    def decision(self, key, item, reason, event):
        self.db.put(
            "decision",
            {
                "id": key,
                "author": item["author"],
                "actor": self.me,
                "time": now(),
                "reason": reason or "理由の記入なし",
                "reason_recorded": bool(reason),
                "event": event["id"],
                "document": event["document"],
                "revision": event["revision"],
                "result": event["kind"],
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

    def access_vote(self, key, expected, accept, reason=None, stage_id=None):
        row = self.row("access", key)
        doc = self.row("doc", row["document"])
        require(self.requires_access(doc) and self.audience(doc))
        require(
            row["generation"] == expected and row["status"] == "承認待ち" and self.valid_access(doc, row),
            409,
            "申請状態または承認経路が変わりました。",
        )
        current = self.active_stage(row, stage_id, expected)
        require(self.me != row["author"] and self.route_assigned(current, doc, self.me))
        self.fence(doc)
        self.db.put("doc", doc)
        if accept:
            self.record_vote(row, current)
            if len(row["votes"]) == len(row["steps"]):
                row["status"] = "承認済み"
        else:
            row.update(status="差戻し", rejected_by=self.me)
            self.record_rejection(row, current)
        row["generation"] += 1
        decision_key = "access/" + key + "/" + str(row["generation"])
        recorded = not accept or bool(reason)
        event = self.event(
            "閲覧承認" if accept else "閲覧差戻し",
            doc,
            doc["published"],
            applicant=row["author"],
            reason_recorded=bool(reason),
            **({"decision_key": decision_key} if recorded else {}),
        )
        if recorded:
            self.decision(decision_key, row, reason, event)
        return self.db.put("access", row)

    def revision_metadata(self, previous_rev, values):
        existing = previous_rev.get("metadata", [])
        metadata = values.get("metadata")
        if metadata is None:
            metadata = existing
        else:
            allowed = {g["id"] for g in self.groups() if g["kind"] not in BUILTINS}
            require(set(metadata) <= allowed, 422, "表示できるメタデータの値を選択してください。")
            metadata = [*metadata, *(key for key in existing if key not in allowed)]
        return list(dict.fromkeys(metadata))

    def publication_plan(self, doc):
        names = {group["id"]: group["name"] for group in self.groups()}
        return [
            ROLES.get(step) or (step[7:] if step.startswith("person/") else names.get(step, "指定組織のリーダー"))
            for step in map(graph.assignee, self.steps(doc, applicant=self.me))
        ]
