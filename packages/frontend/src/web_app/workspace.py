import base64
from urllib.parse import quote

from js import Uint8Array, document
from puepy import t
from pyodide.http import pyfetch
from session import request, store
from ui import button, choices, field, group_options, navigate, open_doc, selected, state, value, words


async def create_doc():
    obj = await request(
        "documents",
        "POST",
        {"project": value("project"), "viewers": selected("viewers"), "steps": words("step-order")},
    )
    await navigate("編集・承認")
    state["view"] = {"id": None, "title": "", "sections": [], "attachments": [], "settings": obj}


async def settings():
    doc = state["view"]["settings"]
    await request(
        "documents/" + doc["id"] + "/settings",
        "PUT",
        {
            "project": doc["project"],
            "expected": doc["sequence"],
            "viewers": selected("viewers"),
            "steps": words("step-order"),
        },
    )
    await navigate("編集・承認")


async def save():
    doc = state["view"]["settings"]
    sections = []
    for block in value("body").split("\n## "):
        heading, _, text = block.removeprefix("## ").partition("\n")
        if not text.strip():
            raise ValueError("各見出しの次の行に本文を入力してください。")
        sections.append({"heading": heading.strip(), "text": text.strip()})
    files = document.getElementById("files").files
    attachments = []
    for name in selected("keep-files"):
        data = await fetch_file(doc["id"], name, True)
        attachments.append({"name": name, "data": base64.b64encode(data).decode()})
    for i in range(files.length):
        file = files.item(i)
        data = Uint8Array.new(await file.arrayBuffer()).to_py().tobytes()
        attachments.append({"name": str(file.name), "data": base64.b64encode(data).decode()})
    await request(
        "documents/" + doc["id"] + "/revisions",
        "POST",
        {"expected": doc["sequence"], "title": value("title"), "sections": sections, "attachments": attachments},
    )
    await navigate("編集・承認")
    state["message"] = "文書を保存しました。"


async def vote(accept):
    doc = state["view"]
    await request("documents/" + doc["document"] + "/votes", "POST", {"revision": doc["id"], "accept": accept})
    await navigate("編集・承認")


async def fetch_file(key, name, work):
    response = await pyfetch(
        "".join(("/api/documents/", key, "/attachments/", quote(name, safe=""), "?workspace=", str(work).lower())),
        headers={"Authorization": "Bearer " + str(store.getItem("access"))},
    )
    if not response.ok:
        raise ValueError("添付ファイルを取得できませんでした。")
    return await response.bytes()


async def download(key, name, work):
    data = await fetch_file(key, name, work)
    anchor = document.createElement("a")
    anchor.download = name
    anchor.href = "data:application/octet-stream;base64," + base64.b64encode(data).decode()
    anchor.click()


def content(doc, work=False):
    t.h2(doc["title"])
    if doc.get("id"):
        t.small(f"第{doc['number']}版 · {doc['created'][:10]}")
    for i, section in enumerate(doc["sections"], 1):
        t.h3(f"§{i} {section['heading']}")
        t.p(section["text"])
    for name in doc["attachments"]:
        button("添付 · " + name, download, doc["document"], name, work)


def restrictions(doc):
    choices(
        "viewers",
        "閲覧できる部署・プロジェクト（未選択は上位設定を継承）",
        group_options(),
        doc.get("viewers", []),
        multi=True,
    )
    field("step-order", "承認順（グループIDを1行に1件）", "\n".join(doc.get("steps", [])), True)


def edit_page():
    doc = state["view"]
    if doc:
        settings_doc = doc["settings"]
        with t.div(classes="panel"):
            content(doc, True)
            if settings_doc.get("draft"):
                with t.div(classes="row"):
                    button("この版を承認", vote, True)
                    button("差し戻す", vote, False)
        with t.div(classes="panel"):
            field("title", "文書名", doc["title"])
            field(
                "body",
                "本文（各節を「## 見出し」で開始）",
                "\n".join("## " + s["heading"] + "\n" + s["text"] for s in doc["sections"]) or "## 概要\n",
                True,
            )
            choices(
                "keep-files", "引き継ぐ添付", [(n, n) for n in doc["attachments"]], doc["attachments"], multi=True
            )
            t.label("追加する添付", for_="files")
            t.input(type="file", id="files", multiple=True)
            button("新版を保存", save, style="primary")
        with t.details():
            t.summary("文書の公開条件・閲覧範囲")
            restrictions(settings_doc)
            button("条件を更新", settings)
        return
    with t.details(classes="panel"):
        t.summary("文書を作成")
        choices("project", "プロジェクト", group_options("プロジェクト"))
        restrictions({})
        button("執筆を始める", create_doc, style="primary")
    for row in state["docs"]:
        with t.div(classes="entry"):
            button(row["title"], open_doc, row, True, style="actionlink")
            t.small("承認待ち" if row["pending"] else "編集可能")


async def save_group(existing):
    key = existing.get("id", "")
    payload = {
        "kind": value("kind"),
        "name": value("name"),
        "parent": value("parent") or None,
        "leaders": words("leaders"),
        "members": words("members"),
        "viewers": selected("viewers"),
        "steps": words("step-order"),
        "expected": existing.get("generation", 0),
    }
    await request("groups" + ("/" + key if key else ""), "PUT" if key else "POST", payload)
    await navigate("組織")
    state["message"] = "組織の設定を保存しました。"


async def choose_group(group):
    state["view"] = group


def organizations():
    group = state["view"]
    if group is None:
        button("部署・プロジェクトを作成", choose_group, {}, style="primary")
        for g in state["groups"]:
            with t.div(classes="entry"):
                with t.div():
                    t.strong(g["name"])
                    t.p(g["kind"] + " · " + g["id"], classes="muted")
                if state["me"]["subject"] in g.get("leaders", []):
                    button("設定", choose_group, g)
        return
    with t.div(classes="panel"):
        choices("kind", "組織の種別", [(n, n) for n in ("部署", "プロジェクト")], group.get("kind"))
        field("name", "名称", group.get("name", ""))
        choices("parent", "上位の部署", group_options("部署"), group.get("parent"), optional=True)
        field(
            "leaders",
            "リーダーの利用者ID（1行に1人）",
            "\n".join(group.get("leaders", [state["me"]["subject"]])),
            True,
        )
        field("members", "メンバーの利用者ID（1行に1人）", "\n".join(group.get("members", [])), True)
        restrictions(group)
        button("保存", save_group, group, style="primary")
