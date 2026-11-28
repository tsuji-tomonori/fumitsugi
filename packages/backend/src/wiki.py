from __future__ import annotations

import os
from datetime import UTC, datetime

from packages.database.src.store import uid


class Problem(Exception):
    def __init__(self, code, message):
        self.code = code
        super().__init__(message)


def require(condition, code=403, message="この操作を行う権限がありません。"):
    if not condition:
        raise Problem(code, message)


def now():
    return datetime.now(UTC).isoformat()


class Wiki:
    def __init__(self, db, objects, subject, auditor=False):
        self.db, self.objects, self.me, self.auditor = db, objects, subject, auditor

    def row(self, kind, key):
        result = self.db.get(kind, key)
        require(result is not None, 404, "対象が見つかりません。")
        return result

    def member(self, group):
        return self.me in group["members"] or self.me in group["leaders"]

    def groups(self):
        return [
            {k: v for k, v in g.items() if k not in {"members", "leaders"} or self.member(g)}
            for g in self.db.rows("group")
        ]

    def validate_groups(self, ids):
        for key in ids:
            self.row("group", key)

    def group(self, values, key=None):
        if key:
            group = self.row("group", key)
            require(self.me in group["leaders"])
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
                    parent["kind"] == "部署" and values["kind"] == "プロジェクト",
                    422,
                    "部署配下のプロジェクトを指定してください。",
                )
                require(self.me in parent["leaders"])
        require(self.me in values["leaders"], 422, "自分をリーダーに含めてください。")
        self.validate_groups(values["steps"] + values["viewers"])
        group.update({k: v for k, v in values.items() if k != "expected"})
        group["generation"] += 1
        return self.db.put("group", group)

    def scopes(self, doc):
        group = self.row("group", doc["project"])
        return ([self.row("group", group["parent"])] if group["parent"] else []) + [group]

    def visible(self, doc):
        layers = [g["viewers"] for g in self.scopes(doc)] + [doc["viewers"]]
        return all(not layer or any(self.member(self.row("group", key)) for key in layer) for layer in layers)

    def editor(self, doc):
        return self.member(self.row("group", doc["project"])) and self.visible(doc)

    def steps(self, doc):
        return list(dict.fromkeys(step for layer in [*self.scopes(doc), doc] for step in layer["steps"]))

    def fence(self, doc):
        keys = {doc["project"], *doc["viewers"], *self.steps(doc)}
        for group in self.scopes(doc):
            keys.update([group["id"], *group["viewers"]])
        for key in sorted(keys):
            self.db.put("group", self.row("group", key))

    def document(self, values, key=None):
        project = self.row("group", values["project"])
        require(project["kind"] == "プロジェクト" and self.member(project))
        self.validate_groups(values["steps"] + values["viewers"])
        if key:
            doc = self.row("doc", key)
            require(self.editor(doc) and (self.me == doc["owner"] or self.me in project["leaders"]))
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
        doc.update(steps=values["steps"], viewers=values["viewers"])
        require(self.visible(doc))
        self.fence(doc)
        doc["sequence"] += 1
        return self.db.put("doc", doc)

    def event(self, kind, doc, rev, **data):
        return self.db.put(
            "audit",
            {
                "id": uid(),
                "actor": self.me,
                "time": now(),
                "kind": kind,
                "document": doc["id"],
                "revision": rev,
                **data,
            },
        )

    def publish(self, doc, rev):
        doc["published"], doc["draft"] = rev["id"], None
        self.db.put("outbox", {"id": rev["id"], "document": doc["id"]})
        if url := os.environ.get("QUEUE_URL"):
            import boto3

            boto3.client("sqs").send_message(QueueUrl=url, MessageBody=rev["id"], DelaySeconds=60)
        self.event("公開", doc, rev["id"])

    def revise(self, key, values):
        doc = self.row("doc", key)
        require(self.editor(doc))
        require(values["expected"] == doc["sequence"], 409, "別の変更を読み込み直してください。")
        self.fence(doc)
        doc["sequence"] += 1
        revision = {
            "id": uid(),
            "document": key,
            "author": self.me,
            "title": values["title"],
            "created": now(),
            "steps": self.steps(doc),
            "votes": [],
            "number": doc["sequence"],
        }
        self.objects.save(revision["id"], {"sections": values["sections"], "attachments": values["attachments"]})
        self.db.put("rev", revision)
        doc["draft"] = revision["id"]
        self.event("保存", doc, revision["id"])
        if not revision["steps"]:
            self.publish(doc, revision)
        return self.db.put("doc", doc)

    def vote(self, key, revision, accept):
        doc = self.row("doc", key)
        require(self.visible(doc))
        require(doc["draft"] == revision, 409, "承認対象の版が更新されています。")
        self.fence(doc)
        rev = self.row("rev", revision)
        steps = self.steps(doc)
        require(steps == rev["steps"] and steps, 409, "承認経路が変わりました。新版を提出してください。")
        for group, voter in zip(steps, rev["votes"], strict=False):
            require(
                voter in self.row("group", group)["leaders"], 409, "承認者が変更されました。再提出してください。"
            )
        current = steps[len(rev["votes"])]
        require(self.me != rev["author"] and self.me in self.row("group", current)["leaders"])
        self.event("承認" if accept else "差戻し", doc, revision, step=current)
        if accept:
            rev["votes"].append(self.me)
            self.db.put("rev", rev)
            if len(rev["votes"]) == len(steps):
                self.publish(doc, rev)
        else:
            doc["draft"] = None
        doc["sequence"] += 1
        return self.db.put("doc", doc)

    def listing(self, workspace=False):
        rows = []
        for doc in self.db.rows("doc"):
            if not self.visible(doc):
                continue
            privileged = self.editor(doc)
            rev_id = doc["published"]
            if workspace and doc["draft"]:
                draft = self.row("rev", doc["draft"])
                if privileged or any(self.me in self.row("group", s)["leaders"] for s in self.steps(doc)):
                    rev_id = draft["id"]
                    privileged = True
            if workspace and not privileged:
                continue
            if rev_id or workspace:
                rev = self.row("rev", rev_id) if rev_id else {}
                rows.append(
                    {
                        "id": doc["id"],
                        "title": rev.get("title", "未執筆の文書"),
                        "revision": rev_id,
                        **({"settings": doc} if workspace else {}),
                        "project": doc["project"],
                        "pending": bool(workspace and doc["draft"]),
                        "sequence": doc["sequence"] if workspace else rev["number"],
                    }
                )
        return rows

    def read(self, key, workspace=False, attachment=None):
        doc = self.row("doc", key)
        require(self.visible(doc), 404, "文書が見つかりません。")
        rev_id = doc["published"]
        if workspace:
            require(
                self.editor(doc)
                or (doc["draft"] and any(self.me in self.row("group", s)["leaders"] for s in self.steps(doc)))
            )
            rev_id = doc["draft"] or rev_id
        require(rev_id, 404, "対象の版がありません。")
        rev = self.row("rev", rev_id)
        body = self.objects.read(rev_id)
        if attachment is not None:
            for item in body["attachments"]:
                if item["name"] == attachment:
                    self.event("添付取得", doc, rev_id)
                    return item
            raise Problem(404, "添付が見つかりません。")
        self.event("作業版閲覧" if workspace else "閲覧", doc, rev_id)
        result = {**rev, "sections": body["sections"], "attachments": [i["name"] for i in body["attachments"]]}
        if workspace:
            result["settings"] = doc
        return result

    def evidence_sections(self, scores=None):
        for doc in self.db.rows("doc"):
            if not doc["published"] or not self.visible(doc):
                continue
            rev = self.row("rev", doc["published"])
            index = self.db.get("index", rev["id"])
            sections = index["sections"] if index else self.objects.read(rev["id"])["sections"]
            if scores is not None and index:
                scores.update({(rev["id"], i): v for i, v in enumerate(index.get("embeddings", []), 1)})
            for i, section in enumerate(sections, 1):
                yield {
                    "document": doc["id"],
                    "revision": rev["id"],
                    "number": rev["number"],
                    "title": rev["title"],
                    "section": i,
                    **section,
                }

    def metrics(self, key, detail=False):
        doc = self.row("doc", key)
        require(self.auditor if detail else self.auditor or self.me == doc["owner"])
        rows = [r for r in self.db.rows("audit") if r["document"] == key]
        if detail:
            return sorted(rows, key=lambda r: (r["time"], r["id"]), reverse=True)
        views = [r for r in rows if r["kind"] == "閲覧"]
        return {
            "views": len(views),
            "readers": len({r["actor"] for r in views}),
            "citations": sum(r["kind"] == "回答参照" for r in rows),
        }
