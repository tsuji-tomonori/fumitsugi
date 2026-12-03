"""Gitに残す検証結果から認証値と標準出力を取り除く。"""

import re
from xml.etree import ElementTree

AUTH = re.compile(r"(?i)\b(Bearer|Basic)\s+[A-Za-z0-9._~+/=-]+")
SECRET = re.compile(
    r"""(?ix)(["']?(?:x-api-key|access_token|refresh_token|id_token|client_secret|password)["']?\s*[:=]\s*["']?)([^"'\s,}&]+)"""
)
JWT = re.compile(r"\beyJ[\w-]+\.[\w-]+\.[\w-]+\b")


EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")


def redact(value):
    value = EMAIL.sub("[非表示]", value)
    value = AUTH.sub(r"\1 [非表示]", value)
    return JWT.sub("[非表示]", SECRET.sub(r"\1[非表示]", value))


def sanitize(path):
    doc = ElementTree.parse(path)
    for case in doc.iter("testcase"):
        for tag in ("system-out", "system-err"):
            for raw in case.findall(tag):
                case.remove(raw)
        for tag in ("error", "failure", "skipped"):
            for detail in case.findall(tag):
                detail.clear()
        for prop in case.findall("./properties/property"):
            if prop.get("name") == "observation":
                prop.set("value", redact(prop.get("value", "")))
    doc.write(path, encoding="utf-8", xml_declaration=True)


if __name__ == "__main__":
    import sys

    sanitize(sys.argv[1])
