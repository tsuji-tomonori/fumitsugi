"""同一の障害標本で、失敗理由と実行証跡を確認する手順の効果を測る。"""

from collections import Counter
from xml.etree import ElementTree as ET


def results(root):
    states = {}
    for case in root.iter("testcase"):
        nodes = [p.get("value") for p in case.findall("./properties/property") if p.get("name") == "nodeid"]
        if (
            len(nodes) != 1
            or not nodes[0]
            or nodes[0] in states
            or case.findall("error") + case.findall("skipped")
        ):
            raise ValueError("試験結果が不完全です。")
        failures = case.findall("failure")
        if len(failures) > 1:
            raise ValueError("失敗原因を特定できません。")
        states[nodes[0]] = None if not failures else failures[0].get("message", "").partition("\n")[0]
    return states


def fixed(issue, node, reason, before, after):
    old, new = results(before), results(after)
    if not isinstance(issue, int) or issue <= 0 or not reason or old.get(node) != "AssertionError: " + reason:
        raise ValueError("障害の再現を確認できません。")
    if old.keys() != new.keys() or any(v is not None for v in new.values()):
        raise ValueError("再現項目か既存の正常項目が未達です。")
    return dict(issue=issue, case=node, observation=reason, preserved=sum(v is None for v in old.values()))


def benchmark():
    def sample(reason):
        root = ET.Element("testsuite")
        for node in ("published", "unchanged"):
            case = ET.SubElement(root, "testcase")
            ET.SubElement(ET.SubElement(case, "properties"), "property", name="nodeid", value=node)
            if reason and node == "published":
                ET.SubElement(case, "failure", message="AssertionError: " + reason)
        return root

    scores = {}
    for guided in (False, True):
        score = Counter()
        for before, after, expected in [
            ("公開", "", True),
            ("別の式", "", False),
            ("公開", "公開", False),
            ("", "", False),
        ]:
            a, b = sample(before), sample(after)
            if guided:
                try:
                    result = fixed(87, "published", "公開", a, b)
                    accepted = True
                    score["evidence"] += int(result["preserved"] == 1 and result["case"] == "published")
                except ValueError:
                    accepted = False
            else:
                accepted = not b.findall(".//failure")
            score["correct"] += int(accepted == expected)
            score["false_accept"] += int(accepted and not expected)
            score["false_reject"] += int(not accepted and expected)
        scores["観測点照合" if guided else "修正後のみ"] = dict(score)
    return scores
