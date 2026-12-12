"""公開承認に使う版を固定し、閲覧できる公開版との差分だけを返す。"""

from difflib import SequenceMatcher


def comparison(wiki, doc, revision, body):
    if doc["draft"] != revision["id"] or revision["status"] != "承認待ち":
        return None
    old_id = revision.get("comparison_base", doc["published"])
    result = dict(base=old_id, base_number=None, proposed=revision["id"], reason=None, changes=[])
    if old_id:
        if not still_visible(wiki, doc, result):
            return result | {"base": None, "reason": "現行公開版を閲覧できないため、比較できません。"}
        old = wiki.row("rev", old_id)
        result["base_number"] = old["number"]
        before = lines(old["title"], wiki.objects.read(old_id)["sections"])
    else:
        before = []
    after = lines(revision["title"], body["sections"])
    for kind, old_start, old_end, new_start, new_end in SequenceMatcher(a=before, b=after).get_opcodes():
        if kind != "equal":
            result["changes"].append({"removed": before[old_start:old_end], "added": after[new_start:new_end]})
    return result


def still_visible(wiki, doc, comparison):
    return comparison["base"] == doc["published"] and wiki.visible(doc) and not doc.get("paused")


def lines(title, sections):
    result = ["文書名：" + title]
    for section in sections:
        result.extend(["節：" + section["heading"], *section["text"].splitlines()])
    return result
