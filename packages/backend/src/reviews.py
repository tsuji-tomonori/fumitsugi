from packages.backend.src.wiki import now, require
from packages.database.src.store import uid
from packages.model.src.decision import decide


class Reviews:
    def __init__(self, wiki):
        self.wiki = wiki
        self.db = wiki.db

    def rule(self, values):
        project = self.wiki.row("group", values["project"])
        require(project["kind"] == "プロジェクト" and self.wiki.member(project))
        self.db.put("group", project)
        return self.db.put("rule", {"id": uid(), **values, "author": self.wiki.me, "approved_by": None})

    def approve(self, key):
        rule = self.wiki.row("rule", key)
        project = self.wiki.row("group", rule["project"])
        require(self.wiki.me in project["leaders"] and self.wiki.me != rule["author"])
        require(not rule["approved_by"], 409, "この規程は承認済みです。")
        self.db.put("group", project)
        rule["approved_by"] = self.wiki.me
        return self.db.put("rule", rule)

    def rules(self):
        return [rule for rule in self.db.rows("rule") if self.wiki.member(self.wiki.row("group", rule["project"]))]

    def evaluate(self, key, facts):
        rule = self.wiki.row("rule", key)
        group = self.wiki.row("group", rule["project"])
        require(self.wiki.me in group["leaders"] and rule["approved_by"])
        self.db.put("group", group)
        by_check = {}
        for fact in facts:
            check = fact["check"]
            require(
                check in rule["checks"] and check not in by_check,
                422,
                "観点が重複しているか規程に含まれていません。",
            )
            doc = self.wiki.row("doc", fact["document"])
            require(
                self.wiki.visible(doc) and doc["published"] == fact["revision"],
                404,
                "閲覧可能な公開版を指定してください。",
            )
            sections = self.wiki.objects.read(doc["published"])["sections"]
            require(1 <= fact["section"] <= len(sections), 422, "指定の節が存在しません。")
            section = sections[fact["section"] - 1]
            require(
                fact["quote"].strip() and fact["quote"] in section["text"], 422, "引用が指定の節と一致しません。"
            )
            self.wiki.fence(doc)
            self.db.put("doc", doc)
            by_check[check] = {**fact, "heading": section["heading"]}
        trace = [
            {"criterion_id": f"{key}/{i}", "check": check, "evidence": by_check.get(check)}
            for i, check in enumerate(rule["checks"], 1)
        ]
        return self.db.put(
            "review",
            {
                "id": uid(),
                "rule": key,
                "reviewer": self.wiki.me,
                "time": now(),
                "trace": trace,
                "project": rule["project"],
                "verdict": decide(rule["checks"], {k: v["holds"] for k, v in by_check.items()}),
            },
        )

    def replay(self, key):
        review = self.wiki.row("review", key)
        require(self.wiki.member(self.wiki.row("group", review["project"])))
        facts = {}
        for entry in review["trace"]:
            if evidence := entry["evidence"]:
                require(
                    self.wiki.visible(self.wiki.row("doc", evidence["document"])), 404, "根拠を閲覧できません。"
                )
                facts[entry["check"]] = evidence["holds"]
        rule = self.wiki.row("rule", review["rule"])
        return {**review, "verdict": decide(rule["checks"], facts)}
