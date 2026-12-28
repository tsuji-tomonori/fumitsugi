from __future__ import annotations

import time
from collections.abc import Callable
from datetime import date, datetime, timedelta, timezone
from mimetypes import guess_file_type

from packages.backend.src import approval_graph as graph
from packages.backend.src import cover_image, native_evidence, native_review, publication_review_data, spreadsheet
from packages.backend.src.activity import organizational
from packages.backend.src.errors import Problem, now, require
from packages.backend.src.event_log import Operation, active, emit
from packages.backend.src.governance import BUILTINS, ROLES, Governance
from packages.database.src.store import uid


class Wiki(Governance):
    def __init__(self, db, objects, subject, auditor=False, admin=False):
        self.admin, self.pending = admin, []
        self.refresh: Callable[[], None] | None = None
        self.db, self.objects, self.me, self.auditor = db, objects, subject, auditor

    def row(self, kind, key):
        result = self.db.get(kind, key)
        require(result is not None, 404, "対象が見つかりません。")
        return result

    def member(self, group):
        return self.me in group["members"] or self.me in group["leaders"]

    def validate_groups(self, ids):
        for key in ids:
            self.db.put("group", self.row("group", key))

    def group(self, values, key=None):
        kind = values["kind"]
        require(kind in self.fields(), 422, "登録済みの項目を選択してください。")
        require(kind in BUILTINS or self.admin)
        if key:
            group = self.row("group", key)
            require(self.admin or self.me in group["leaders"])
            graph.require_activation(group, values)
            require(
                group["kind"] == values["kind"] and group["parent"] == values["parent"],
                409,
                "所属部署と種別は作成時に確定します。",
            )
            require(values["expected"] == group["generation"], 409, "設定が更新されています。")
        else:
            group = {"id": uid(), "generation": 0}
            if values["parent"]:
                parent = self.row("group", values["parent"])
                require(
                    parent["kind"] == ("部署" if kind in BUILTINS else kind),
                    422,
                    "親の種別を確認してください。",
                )
                require(self.admin or self.me in parent["leaders"])
                self.db.put("group", parent)
        require(self.admin or self.me in values["leaders"], 422, "自分をリーダーに含めてください。")
        self.validate_routes(values)
        self.validate_groups(values["viewers"])
        if kind in BUILTINS:
            require(
                not any(values.get(k) for k in ("aliases", "keywords", "exclusions")),
                422,
                "辞書は分類値にだけ設定できます。",
            )
            roster = set(values["members"] + values["leaders"])
            if self.admin:
                group["verified"] = sorted(roster)
            elif values["leaders"] != group.get("leaders"):
                group["verified"] = []
            else:
                group["verified"] = sorted(roster.intersection(group.get("verified", [])))
        group.update({k: v for k, v in values.items() if k != "expected"})
        group["generation"] += 1
        return self.db.put("group", group)

    def scopes(self, doc):
        group = self.row("group", doc["project"])
        layers = [group]
        while group["parent"]:
            group = self.row("group", group["parent"])
            layers.append(group)
        return list(reversed(layers))

    def audience(self, doc):
        layers = [g["viewers"] for g in self.scopes(doc)] + [doc["viewers"]]
        return all(not layer or any(self.member(self.row("group", key)) for key in layer) for layer in layers)

    def visible(self, doc):
        if doc.get("paused") or not self.audience(doc):
            return False
        if not self.requires_access(doc) or self.member(self.row("group", doc["project"])):
            return True
        grant = self.db.get("access", self.access_id(doc))
        return bool(grant and grant["status"] == "承認済み" and self.valid_access(doc, grant))

    def editor(self, doc):
        return self.member(self.row("group", doc["project"])) and self.audience(doc)

    def fence(self, doc):
        self.db.put("policy", self.policy())
        keys = {doc["project"], *doc["viewers"]}
        graph_configured = False
        people = set()
        for layer in [self.policy(), *self.scopes(doc), doc]:
            keys.update(layer.get("auto_values", []))
            for value in [*layer.get("steps", []), *layer.get("access_steps", [])]:
                role = graph.assignee(value)
                if role not in ROLES and not role.startswith("person/"):
                    keys.add(role.removeprefix("delegate/"))
                if value.startswith(graph.STAGE):
                    graph_configured = True
                    keys.update(graph.configuration_groups(value))
                if role.startswith("person/"):
                    people.add(role[7:])
        if graph_configured:
            from packages.backend.src.organization_changes import administrators

            self.db.put("governance", administrators(self.db))
            keys.update(
                g["id"] for g in self.db.rows("group") if not people.isdisjoint(g["leaders"] + g["members"])
            )
        for group in self.scopes(doc):
            keys.update([group["id"], *group["viewers"]])
        for key in sorted(keys):
            self.db.put("group", self.row("group", key))

    def manages_document(self, doc):
        return self.editor(doc) and (
            self.me == doc["owner"] or self.me in self.row("group", doc["project"])["leaders"]
        )

    def document(self, values, key=None):
        project = self.row("group", values["project"])
        require(project["kind"] == "プロジェクト" and self.member(project))
        self.validate_routes(values)
        self.validate_groups(values["viewers"])
        if key:
            doc = self.row("doc", key)
            require(self.manages_document(doc))
            graph.require_activation(doc, values)
            require(
                project["id"] == doc["project"] and values["expected"] == doc["sequence"],
                409,
                "文書の設定が更新されています。",
            )
        else:
            doc = {
                "id": uid(),
                "project": project["id"],
                "owner": self.me,
                "published": None,
                "draft": None,
                "sequence": 0,
            }
        for name in ("request_access", "access_steps", "auto_values"):
            if name in values and values[name] != doc.get(name, False if name == "request_access" else []):
                doc["access_epoch"] = doc.get("access_epoch", 0) + 1
                doc[name] = values[name]
        if key and doc["viewers"] != values["viewers"]:
            doc["access_epoch"] = doc.get("access_epoch", 0) + 1
        doc.update(steps=values["steps"], viewers=values["viewers"])
        require(self.editor(doc))
        self.fence(doc)
        doc["sequence"] += 1
        return self.db.put("doc", doc)

    def publication_plan(self, doc):
        names = {group["id"]: group["name"] for group in self.groups()}
        return [
            ROLES.get(step) or (step[7:] if step.startswith("person/") else names.get(step, "指定組織のリーダー"))
            for step in map(graph.assignee, self.steps(doc, applicant=self.me))
        ]

    def event(self, kind, doc, rev, **data):
        from uuid import uuid4

        context = active.get()
        return self.db.record_audit(
            {
                "id": "y/" + doc["id"] + "/" + uid(),
                "actor": self.me,
                "time": now(),
                "kind": kind,
                "trace": str(context.trace if context else uuid4()),
                "document": doc["id"],
                "revision": rev,
                **data,
            },
        )

    def record_release(self, doc, action):
        event = self.event(action, doc, doc["published"])
        if not doc.get("paused"):
            local = datetime.fromisoformat(event["time"]).astimezone(timezone(timedelta(hours=9)))
            doc["current_release"] = {"revision": doc["published"], "day": local.date().isoformat()}

    def previous_edition(self, key, identifier):
        """直前版の表の有無を物理原本と版の所属から確認し、欠損を旧形式と見なさない。"""
        try:
            revision = self.row("rev", identifier)
        except Problem as exc:
            raise Problem(409, "直前版を復元できません。公開版を保持したまま再取得してください。") from exc
        require(
            revision.get("id") == identifier and revision.get("document") == key,
            409,
            "直前版の所属が一致しません。公開版を保持したまま再取得してください。",
        )
        body = spreadsheet.load_body(self.objects, identifier)
        native = spreadsheet.read_revision_data(body, key, revision.get("spreadsheet_digest"))
        try:
            native_review.verify_derivation(native, body, revision)
        except Problem as exc:
            raise Problem(409, str(exc) + " 公開版を保持したまま再取得してください。") from exc
        return revision, native

    def check_submission(self, doc, rev):
        require(rev.get("document") == doc["id"], 409, "申請版を再取得してください。")
        # 版行の表計算証跡が欠けていても、原本を読んで表なしの旧形式と区別する。
        body = spreadsheet.load_body(self.objects, rev["id"])
        native = spreadsheet.read_revision_data(body, doc["id"], rev.get("spreadsheet_digest"))
        if native is None:
            try:
                spreadsheet.validate_sections(body.get("sections"), None)
            except ValueError as exc:
                raise Problem(409, "申請版の本文と表計算参照を再取得してください。") from exc
        native_review.require_publishable(native)
        native_review.verify_derivation(native, body, rev, required=True)

    def publish(self, doc, rev):
        # check_submissionまたは同じ要求内での本文保存と公開前検証を終えた版だけを確定する。
        doc["published"], doc["draft"] = rev["id"], None
        trace = str(emit(Operation.PUBLICATION, 200).trace)
        self.db.put(
            "outbox", {"id": rev["id"], "document": doc["id"], "trace": trace, "retry_at": int(time.time()) + 300}
        )
        self.pending.append({"id": rev["id"], "trace": trace})
        self.record_release(doc, "公開")

    def control(self, key, command):
        doc = self.row("doc", key)
        require(self.manages_document(doc))
        require(doc["published"] and doc["sequence"] == command.expected, 409, "公開版を確認してください。")
        action = command.action
        flag = "paused" if action in ("掲載停止", "再公開") else "closed"
        target = action in ("掲載停止", "受付停止")
        require(doc.get(flag, False) != target, 409, "掲載または受付状態を確認してください。")
        self.fence(doc)
        doc[flag] = target
        if action == "掲載停止":
            doc["access_epoch"] = doc.get("access_epoch", 0) + 1
            doc.pop("current_release", None)
        doc["sequence"] += 1
        if action == "再公開":
            self.record_release(doc, action)
        else:
            self.event(action, doc, doc["published"])
        return self.db.put("doc", doc)

    def published_versions(self, key):
        doc = self.row("doc", key)
        require(self.editor(doc))
        events = [row for row in self.db.document_audit(key) if row["kind"] == "公開"]
        self.db.prefetch("rev", (row["revision"] for row in events))
        result = []
        for row in events:
            rev = self.row("rev", row["revision"])
            if rev["document"] == key:
                result.append(
                    dict(
                        id=rev["id"],
                        title=rev["title"],
                        time=row["time"],
                        number=rev["number"],
                        reason=rev.get("reason"),
                        current=doc["published"] == rev["id"] and not doc.get("paused"),
                    )
                )
        return sorted(result, key=lambda r: r["number"], reverse=True)

    def archive(self, key, revision):
        """公開履歴の編集権限を現在の所属・公開範囲で確認し、実際に公開した版だけ読取る。"""

        def allowed():
            doc = self.db.get("doc", key)
            require(doc is not None, 404, "文書が見つかりません。")
            require(self.editor(doc), 403, "公開履歴の閲覧権限がありません。")
            require(
                any(row["kind"] == "公開" and row["revision"] == revision for row in self.db.document_audit(key)),
                404,
                "公開した版が見つかりません。",
            )
            rev = self.db.get("rev", revision)
            require(rev is not None and rev["document"] == key, 404, "公開した版が見つかりません。")
            return doc, rev

        doc, rev = allowed()
        body = (
            spreadsheet.load_body(self.objects, revision)
            if rev.get("spreadsheet_digest")
            else self.objects.read(revision)
        )
        stored_digest = rev.get("spreadsheet_digest")
        native = spreadsheet.read_revision_data(body, key, stored_digest)
        native_review.verify_derivation(native, body, rev)
        derivation = rev.get("native_derivation")
        if self.refresh:
            self.refresh()
            doc, rev = allowed()
            require(
                rev.get("spreadsheet_digest") == stored_digest and rev.get("native_derivation") == derivation,
                409,
                "公開履歴の版を再取得してください。",
            )
        self.event("公開履歴閲覧", doc, revision)
        return {
            "id": revision,
            "document": key,
            "title": rev["title"],
            "author": rev["author"],
            "created": rev["created"],
            "number": rev["number"],
            "sections": body["sections"],
            **({"spreadsheet": native} if native is not None else {}),
        }

    def personal_draft(self, key, body=None):
        from packages.backend.src.activity import personal_key

        doc = self.row("doc", key)
        require(self.editor(doc))
        identity = personal_key(self, key)
        old = self.db.get("personal-draft", identity)
        slots = old.get("attachment_slots", []) if old else []
        previous_table = spreadsheet.read_data(old or {}, key, (old or {}).get("spreadsheet_digest"))
        previous_refs = False
        if old:
            try:
                previous_refs = spreadsheet.validate_draft_references(old["text"], previous_table)
            except ValueError as exc:
                raise Problem(
                    409, "表付き下書きを復元できません。公開版を保持したまま再取得してください。"
                ) from exc
        retry_digest = None
        if body and body.retry_id:
            import json
            from hashlib import sha256

            material = {"payload": body.model_dump(mode="json"), "fields": sorted(body.model_fields_set)}
            retry_digest = sha256(
                json.dumps(material, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest()
            if old and old.get("retry_id") == body.retry_id:
                # A response lost after commit may be replayed only with exactly the original request.
                # No fence, attachment rewrite or generation increment occurs on replay.
                require(
                    old.get("retry_digest") == retry_digest
                    and old["generation"] == body.generation + 1
                    and old["expected"] == body.expected == doc["sequence"],
                    409,
                    "同じ再試行IDで作業内容または版が変わりました。",
                )
                body = None
        if body:
            # 旧クライアントが現在の表計算付き文書の個人下書きを初めて保存する場合も、
            # 表を省略した作業内容で暗黙に上書きさせない。
            if previous_table is None:
                latest = doc["draft"] or doc.get("latest") or doc["published"]
                if latest:
                    _, previous_table = self.previous_edition(key, latest)
            require(
                doc["sequence"] == body.expected and body.generation == (old["generation"] if old else 0),
                409,
                "作業内容または公開版が変わりました。",
            )
            changes = body.model_dump(exclude={"attachments", "spreadsheet", "retry_id"})
            if body.retry_id:
                changes.update(retry_id=body.retry_id, retry_digest=retry_digest)
            native = spreadsheet.new_data(
                key, body.spreadsheet.model_dump() if body.spreadsheet is not None else None, previous_table
            )
            try:
                explicit = spreadsheet.validate_draft_references(body.text, native)
            except ValueError as exc:
                raise Problem(422, str(exc)) from exc
            require(
                not previous_refs
                or explicit
                or not ((native or {}).get("tables") or (native or {}).get("chart_views")),
                422,
                "下書きの表計算・グラフ参照がなくなりました。編集画面で再取得してください。",
            )
            if native is not None:
                changes.update(spreadsheet=native, spreadsheet_digest=spreadsheet.digest(native))
            self.fence(doc)
            self.db.put("doc", doc)
            if "cover_attachment" not in body.model_fields_set:
                changes["cover_attachment"] = (old or {}).get("cover_attachment")
            if changes["cover_attachment"]:
                files = (
                    [item.model_dump() for item in body.attachments]
                    if body.attachments is not None
                    else [self.row("personal-draft-file", slot) for slot in slots]
                )
                cover_image.revision_object(
                    {"sections": [], "attachments": files, "cover_attachment": changes["cover_attachment"]}
                )
            if body.attachments is not None:
                slots = self.store_personal_attachments(identity, slots, body.attachments)
            old = self.db.put(
                "personal-draft",
                {**changes, "id": identity, "generation": body.generation + 1, "attachment_slots": slots},
            )
        if not old:
            return None
        attachments = [self.row("personal-draft-file", slot) for slot in slots]
        return {
            **{k: old[k] for k in ("title", "text", "reason", "expected", "generation")},
            "attachments": [{k: item[k] for k in ("name", "data")} for item in attachments],
            "metadata": old.get("metadata"),
            "cover_attachment": old.get("cover_attachment"),
            **({"spreadsheet": old["spreadsheet"]} if "spreadsheet" in old else {}),
        }

    def store_personal_attachments(self, identity, previous, attachments):
        next_slots = [f"{identity}/{n}" for n in range(len(attachments))]
        for slot in dict.fromkeys([*previous, *next_slots]):
            self.db.get("personal-draft-file", slot)
        for slot, attachment in zip(next_slots, attachments, strict=True):
            self.db.put("personal-draft-file", {"id": slot, **attachment.model_dump()})
        for slot in set(previous) - set(next_slots):
            self.db.put("personal-draft-file", {"id": slot})
        return next_slots

    def revise(self, key, values):
        doc = self.row("doc", key)
        require(self.editor(doc))
        require(values["expected"] == doc["sequence"], 409, "別の変更を読み込み直してください。")
        route = self.steps(doc, applicant=self.me)
        require(
            not self.blocked_stages(doc, route, self.me), 422, "承認できる担当者がいない段階を確認してください。"
        )
        require(self.active_route(doc, route, self.me), 409, "利用停止した担当者の承認経路を確認してください。")
        require(
            values.get("expected_route") is None or values["expected_route"] == route,
            409,
            "承認経路が変わりました。最新の経路を確認してください。",
        )
        body = cover_image.revision_object(values)
        previous = doc["draft"] or doc.get("latest") or doc["published"]
        previous_rev, previous_table = self.previous_edition(key, previous) if previous else ({}, None)
        native = spreadsheet.new_data(key, values.get("spreadsheet"), previous_table, sections=body["sections"])
        native_review.require_publishable(native)
        if native is not None:
            body["spreadsheet"] = native
            body["native_derivation"] = native_review.derivation_receipt(native)
        self.fence(doc)
        doc["sequence"] += 1
        revision = {
            "id": uid(),
            "document": key,
            "author": self.me,
            "title": values["title"],
            "created": now(),
            "steps": route,
            "votes": [],
            "number": doc["sequence"],
            "comparison_base": doc["published"],
        }
        if native is not None:
            revision["spreadsheet_digest"] = spreadsheet.digest(native)
            revision["native_derivation"] = body["native_derivation"]
        if values.get("reason"):
            revision["reason"] = values["reason"]
        existing = previous_rev.get("metadata", [])
        metadata = values.get("metadata")
        if metadata is None:
            metadata = existing
        else:
            allowed = {g["id"] for g in self.groups() if g["kind"] not in BUILTINS}
            require(set(metadata) <= allowed, 422, "表示できるメタデータの値を選択してください。")
            metadata = [*metadata, *(key for key in existing if key not in allowed)]
        revision["metadata"] = list(dict.fromkeys(metadata))
        revision["status"] = "承認待ち" if revision["steps"] else "公開済み"
        self.objects.save(revision["id"], body)
        self.db.put("rev", revision)
        doc["draft"] = doc["latest"] = revision["id"]
        self.event("保存", doc, revision["id"])
        if not revision["steps"]:
            if native is not None:
                self.check_submission(doc, revision)
            self.publish(doc, revision)
        return self.db.put("doc", doc)

    def withdraw_publication(self, key, expected):
        doc = self.row("doc", key)
        require(self.editor(doc))
        require(expected == doc["sequence"] and doc["draft"], 409, "承認状態が変わりました。")
        rev = self.row("rev", doc["draft"])
        require(rev["author"] == self.me)
        require(rev["status"] == "承認待ち", 409, "承認状態が変わりました。")
        self.fence(doc)
        rev["status"] = "取下げ"
        self.db.put("rev", rev)
        self.event("公開取下げ", doc, rev["id"])
        doc.update(draft=None, sequence=expected + 1)
        return self.db.put("doc", doc)

    def vote(self, key, revision, accept, expected=None, reason=None, stage_id=None):
        doc = self.row("doc", key)
        require(self.audience(doc))
        require(expected is None or expected == doc["sequence"], 409, "承認状態が変わりました。")
        require(doc["draft"] == revision, 409, "承認対象の版が更新されています。")
        self.fence(doc)
        rev = self.row("rev", revision)
        steps = self.steps(doc, applicant=rev["author"])
        require(steps == rev["steps"] and steps, 409, "承認経路が変わりました。新版を提出してください。")
        require(self.voted_by_current(doc, rev), 409, "承認者が変更されました。再提出してください。")
        require(self.pending_route_available(doc, rev), 409, "利用停止した担当者の承認経路を確認してください。")
        require(
            expected is not None or self.me not in rev["votes"], 409, "同じ担当者の次の段階は再読込してください。"
        )
        current = self.active_stage(rev, stage_id, expected)
        require(self.me != rev["author"] and self.route_assigned(current, doc, self.me))
        if accept:
            self.check_submission(doc, rev)
        decision_key = "publication/" + revision + ("/" + str(doc["sequence"] + 1) if accept else "")
        recorded = not accept or bool(reason)
        event = self.event(
            "承認" if accept else "差戻し",
            doc,
            revision,
            step=graph.assignee(current),
            reason_recorded=bool(reason),
            **({"decision_key": decision_key} if recorded else {}),
        )
        if recorded:
            self.decision(decision_key, rev, reason, event)
        if accept:
            self.record_vote(rev, current)
            if len(rev["votes"]) == len(steps):
                rev["status"] = "公開済み"
                self.publish(doc, rev)
        else:
            rev.update(status="差戻し", rejected_by=self.me)
            self.record_rejection(rev, current)
            doc["draft"] = None
        self.db.put("rev", rev)
        doc["sequence"] += 1
        return self.db.put("doc", doc)

    def work_revision(self, doc):
        latest = doc.get("latest") or doc["draft"] or doc["published"]
        if latest:
            rev = self.row("rev", latest)
            require(
                rev.get("id") == latest and rev.get("document") == doc["id"], 404, "対象の作業版がありません。"
            )
            rev.setdefault("status", "承認待ち" if doc["draft"] else "公開済み")
            if self.editor(doc) or (doc["draft"] and self.reviews_route(doc, rev, "steps")):
                return rev
        return None

    def page(self, limit, after="", workspace=False, metadata=None, notices=False):
        displayed = self.groups()
        groups = {g["id"]: g["name"] for g in displayed}
        memberships = sorted(g["id"] for g in displayed if g["is_member"])
        result = []
        batch = max(20, limit or 100)
        while True:
            docs = self.db.window("doc", after, batch, memberships=memberships)
            if not docs:
                break
            after = docs[-1]["id"]
            candidates = docs
            if notices:
                candidates = [d for d in docs if d["published"] and not d.get("paused") and self.audience(d)]
                self.db.prefetch("notice", (d["published"] for d in candidates))
                candidates = [d for d in candidates if self.db.get("notice", d["published"])]
            rows = self.listing(
                workspace,
                metadata,
                candidates,
                labels=groups,
                limit=limit - len(result) if limit else None,
                notices=notices,
            )
            if notices:
                originals = {d["id"]: d for d in candidates}
                for row in rows:
                    if row["revision"]:
                        scopes = self.scopes(originals[row["id"]])
                        row["organizations"] = [groups[g["id"]] for g in scopes if g["id"] in groups]
                        result.append(row)
            else:
                result.extend(rows)
            if len(docs) < batch or (limit and len(result) >= limit):
                break
        return result[:limit]

    def listing(self, workspace=False, metadata=None, source=None, *, labels=None, limit=None, notices=False):
        groups = labels if labels is not None else {g["id"]: g["name"] for g in self.groups()}
        rows = []
        documents = [doc for doc in (self.db.rows("doc") if source is None else source) if self.audience(doc)]
        if limit is not None and not workspace and not metadata:
            documents = [doc for doc in documents if doc["published"] and not doc.get("paused")]
            if not notices:
                documents = documents[:limit]
        self.db.prefetch("access", (self.access_id(doc) for doc in documents if self.requires_access(doc)))
        if notices:
            documents = [doc for doc in documents if self.visible(doc)]
            if limit is not None:
                documents = documents[:limit]
        self.db.prefetch(
            "rev",
            (
                (doc.get("latest") or doc["draft"] or doc["published"]) if workspace else doc["published"]
                for doc in documents
            ),
        )
        for doc in documents:
            if not workspace and (not doc["published"] or doc.get("paused")):
                continue
            if workspace:
                rev = self.work_revision(doc)
                if not rev and not self.editor(doc):
                    continue
            else:
                rev = self.publication_record(doc)
            rev = rev or {}
            labels = {key: groups[key] for key in rev.get("metadata", []) if key in groups}
            locked = not workspace and not self.visible(doc)
            if metadata and (locked or metadata not in labels):
                continue
            row = {
                "id": doc["id"],
                "title": rev.get("title", "未執筆の文書"),
                "revision": None if locked else rev.get("id"),
                "metadata": {} if locked else labels,
                "requires_request": locked,
                "can_view_metrics": organizational(self, doc) or self.me == doc["owner"],
                "pending": bool(workspace and doc["draft"]),
                "sequence": doc["sequence"] if workspace else rev["number"],
            }
            if doc["project"] in groups:
                row["project"] = doc["project"]
            if workspace:
                row["settings"] = doc
                if not rev:
                    row["publication_plan"] = self.publication_plan(doc)
                    row["publication_route"] = self.steps(doc, applicant=self.me)
                    row["can_configure"] = self.manages_document(doc)
                if rev:
                    row["progress"] = self.progress(doc, rev, "steps", groups)
                    row["applicant"] = rev["author"]
                    row["time"] = rev["created"]
            rows.append(row)
        return rows

    def readable_revision(self, key, workspace):
        doc = self.db.get("doc", key)
        require(doc is not None, 404, "文書が見つかりません。")
        if workspace:
            require(self.audience(doc))
            rev = self.work_revision(doc)
            require(rev is not None)
        else:
            require(self.visible(doc), 404, "文書が見つかりません。")
            require(doc["published"], 404, "対象の版がありません。")
            rev = self.publication_record(doc)
        return doc, rev

    def read(self, key, workspace=False, attachment=None, *, revision=None, source=None, purpose="download"):
        doc, rev = self.readable_revision(key, workspace)
        rev_id = rev["id"]
        require(revision is None or rev_id == revision, 404, "この版を参照できません。")
        body = (
            spreadsheet.load_body(self.objects, rev_id)
            if rev.get("spreadsheet_digest")
            else self.objects.read(rev_id)
        )
        native = spreadsheet.read_revision_data(body, key, rev.get("spreadsheet_digest"))
        native_review.verify_derivation(native, body, rev)
        native_stamp = (rev.get("spreadsheet_digest"), rev.get("native_derivation"))
        review = (
            publication_review_data.comparison(self, doc, rev, body) if workspace and attachment is None else None
        )
        if self.refresh:
            self.refresh()
            doc, rev = self.readable_revision(key, workspace)
            require(rev["id"] == rev_id, 404, "対象の版がありません。")
            require(
                (rev.get("spreadsheet_digest"), rev.get("native_derivation")) == native_stamp,
                409,
                "対象版の表計算を再取得してください。",
            )
            if (
                review
                and review["base_number"] is not None
                and not publication_review_data.still_visible(self, doc, review)
            ):
                review = None
        if attachment is not None:
            cover = purpose == "cover"
            if cover:
                require(
                    revision and (body.get("cover") or {}).get("name") == attachment,
                    404,
                    "カバーが見つかりません。",
                )
            for item in body.get("attachments", []):
                if item["name"] == attachment:
                    self.event("カバー表示" if cover else "添付取得", doc, rev_id)
                    return item
            raise Problem(404, "添付が見つかりません。")
        self.event(
            "作業版閲覧" if workspace else "閲覧",
            doc,
            rev_id,
            **({"source": "検索"} if source == "検索" and not workspace else {}),
        )
        public = ("id", "document", "title", "author", "created", "number", "status")
        result = {
            **(rev if workspace else {name: rev[name] for name in public if name in rev}),
            "sections": body["sections"],
            "cover": body.get("cover"),
            "attachments": [i["name"] for i in body.get("attachments", [])],
            "attachment_details": [
                {
                    "name": item["name"],
                    "media_type": guess_file_type(item["name"])[0] or "application/octet-stream",
                    "size": len(item["data"]) * 3 // 4 - (len(item["data"]) - len(item["data"].rstrip("="))),
                }
                for item in body.get("attachments", [])
            ],
        }
        result.pop("comparison_base", None)
        result.pop("spreadsheet_digest", None)
        result.pop("native_derivation", None)
        if native is not None:
            result["spreadsheet"] = native
        groups = {g["id"]: g["name"] for g in self.groups()}
        result["metadata"] = {key: groups[key] for key in rev.get("metadata", []) if key in groups}
        if workspace:
            if review:
                result["publication_comparison"] = review
            if rev["author"] == self.me and rev["status"] == "差戻し":
                result["decision"] = self.db.get("decision", "publication/" + rev_id)
            result.update(
                settings=doc,
                progress=self.progress(doc, rev, "steps", groups),
                editable=self.editor(doc),
                can_configure=self.manages_document(doc),
                publication_plan=self.publication_plan(doc) if self.editor(doc) else None,
                publication_route=self.steps(doc, applicant=self.me) if self.editor(doc) else None,
            )
        else:
            match doc.get("current_release"):
                case {"revision": ref, "day": str(day)} if ref == rev_id:
                    result["published_on"] = day
        return result

    def search_documents(self):
        memberships = sorted(g["id"] for g in self.db.rows("group") if self.member(g))
        after = ""
        batch = 400
        while docs := self.db.window("doc", after, batch, memberships=memberships):
            yield from docs
            if len(docs) < batch:
                break
            after = docs[-1]["id"]

    def evidence_sections(self, scores=None, document=None):
        candidates = (self.db.get("doc", document),) if document is not None else self.search_documents()
        published = [doc for doc in candidates if doc and doc["published"] and self.audience(doc)]
        self.db.prefetch("access", (self.access_id(doc) for doc in published if self.requires_access(doc)))
        visible = [doc for doc in published if self.visible(doc)]
        for kind in ("rev", "index"):
            self.db.prefetch(kind, (doc["published"] for doc in visible))
        for doc in visible:
            rev = self.db.get("rev", doc["published"])
            if not native_evidence.fixed_publication(doc, rev):
                continue
            index = self.db.get("index", rev["id"])
            if index and index.get("id") != rev["id"]:
                index = None
            native = None
            indexed_text = False
            indexed_native = index and ("native_source" in index or "native_projection" in index)
            if rev.get("spreadsheet_digest") or rev.get("native_derivation") or indexed_native:
                body, native = native_evidence.available(self.objects, rev)
                if body is None:
                    continue
                sections = native_evidence.public_text(body["sections"])
                # 旧索引のベクトルに内部markerが混ざる可能性があるため、現方式と一致したものだけを使用。
                if index and index.get("native_source") != rev.get("native_derivation"):
                    index = None
            else:
                if index:
                    indexed_text = True
                    raw = index["sections"]
                else:
                    body, _ = native_evidence.available(self.objects, rev)
                    if body is None:
                        continue
                    raw = body["sections"]
                sections = native_evidence.public_text(raw)
                if sections != raw:
                    index = None
            if (
                scores is not None
                and index
                and index.get("encoder")
                and isinstance(index.get("model_embeddings"), list)
                and len(index["model_embeddings"]) == len(sections)
                and (not rev.get("spreadsheet_digest") or rev.get("native_derivation"))
            ):
                scores.update(
                    {
                        (rev["id"], i): {"model": index["encoder"], "values": v}
                        for i, v in enumerate(index.get("model_embeddings", []), 1)
                    }
                )
            base = {"document": doc["id"], "revision": rev["id"], "number": rev["number"], "title": rev["title"]}
            if indexed_text:
                base["_indexed_text"] = True
            if rev.get("spreadsheet_digest"):
                base["_native_stamp"] = (rev["spreadsheet_digest"], rev.get("native_derivation"))
            for i, section in enumerate(sections, 1):
                yield {**base, "section": i, **section}
            projected = list(native_evidence.projections(native))
            if (
                index
                and "native_projection" in index
                and index["native_projection"] != native_evidence.index_receipt(projected)
            ):
                # 同じ公開版の索引指紋が壊れた場合、別版や推測値に置き換えない。
                continue
            for item in projected:
                yield {**base, "heading": sections[item["section"] - 1]["heading"], **item}

    def metrics(self, key, detail=False, *, start: date | None = None, end: date | None = None, by_group=False):
        doc = self.row("doc", key)
        require(organizational(self, doc) if detail else organizational(self, doc) or self.me == doc["owner"])
        rows = self.db.document_audit(key)
        require(not (start and end and start > end), 422, "開始日は終了日以前にしてください。")
        if start or end:
            local = timezone(timedelta(hours=9))

            def in_period(row):
                day = datetime.fromisoformat(row["time"]).astimezone(local).date()
                return (start is None or start <= day) and (end is None or day <= end)

            rows = [r for r in rows if in_period(r)]
        if detail:
            return sorted(rows, key=lambda r: (r["time"], r["id"]), reverse=True)
        rows = list(rows)
        views = [r for r in rows if r["kind"] == "閲覧"]
        result = {
            "views": len(views),
            "readers": len({r["actor"] for r in views}),
            "citations": sum(r["kind"] == "回答参照" for r in rows),
        }
        if by_group:
            counts = {}
            for row in views:
                actor = row["actor"]
                counts[actor] = counts.get(actor, 0) + 1
            result["by_group"] = []
            for group in self.groups():
                if group["kind"] in BUILTINS and "members" in group:
                    readers = counts.keys() & set(group["members"] + group["leaders"])
                    result["by_group"].append(
                        {
                            "name": group["name"],
                            "kind": group["kind"],
                            "readers": len(readers),
                            "views": sum(counts[r] for r in readers),
                        }
                    )
        return result
