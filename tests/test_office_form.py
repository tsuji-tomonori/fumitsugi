"""Wordのひな形を申請者ごとに独立させ、編集制限を検証する。"""

from base64 import b64decode
from io import BytesIO

from docx import Document
from lxml import etree as xml

from packages.model.src import office_form as form
from packages.model.src import office_protection as protection
from packages.model.src import office_template as templates
from packages.model.src import office_word as w
from packages.model.src.office_create import child, custom_property, document
from packages.model.src.office_package import q
from packages.model.src.office_workspace import inspect, opened, project
from tests.office_fixtures import Client, edit, files, modify, pack_document, png, roundtrip, workbook_variant
from tests.office_forms import agreement, application


def fresh(doc):
    return opened(doc.pkg.raw, "docx")


def test_office_481_1_template(client, expected_error):
    """文継の申請書やDOTXの表紙、定型文、ヘッダー、スタイル、文書情報と版番号を引き継ぎ、記入値・画像・作成者・履歴を残さず新規文書を別々に作れる。"""
    source = application(filled=True, history=True)
    original = source.pkg.raw
    template = workbook_variant(original, "dotx")
    info = inspect(template, "申請.dotx")
    assert "入力欄 7件" in info["template"] and "コメント 1件" in info["template"]
    assert "申請者甲" not in info["template"]
    d = opened(template, "dotx")
    a = opened(*templates.instantiate(d.pkg))
    b = opened(*templates.instantiate(d.pkg))
    assert a.pkg.raw == b.pkg.raw and d.pkg.raw == template
    assert not a.review.comments and templates.properties(a.pkg) == dict(title="", version="")
    assert a.pkg.files["word/header1.xml"] == source.pkg.files["word/header1.xml"]
    assert a.pkg.files["word/styles.xml"] == source.pkg.files["word/styles.xml"]
    assert a.pkg.files["word/settings.xml"] == source.pkg.files["word/settings.xml"]
    assert b"".join(source.pkg.files.values()).count(png()) == 1
    data = b"".join(a.pkg.files.values())
    assert all(
        v not in data
        for v in [png(), "申請者甲".encode(), "取引先を訪問".encode(), b"2026-12-23", "宿泊".encode()]
    )
    revised = edit(a, "control", 1, "新しい申請者")
    assert "新しい申請者" in revised.lines[3] and "新しい申請者" not in b.lines[3]
    imported = Document()
    imported.core_properties.author = "コピーしない著者"
    imported.core_properties.title = "書式の表題"
    imported.add_heading("表紙", level=1)
    imported.add_page_break()
    imported.add_paragraph("日付を記入してください。")
    d = opened(pack_document(imported), "docx")
    custom_property(d.pkg, "申請者", "サンプル甲")
    raw, details = templates.prepare(opened(d.pkg.save(), "docx"), "docx", title="出張", version="7")
    props = Document(BytesIO(raw)).core_properties
    assert props.title == "書式の表題" and not props.author and details["template"]["version"] == "7"
    assert "サンプル甲".encode() not in b"".join(files(raw).values())
    assert opened(raw, "docx").page_count == 2
    flow = Client(client)
    built = flow.run("create", format="docx", change=dict(kind="application", target="-"))["view"]
    assert built["pages"] == 2 and built["template"] == dict(title="出張申請書", version="1.0")
    flow.change("control", 1, "申請者甲")
    change = dict(kind="saveTemplate", target="*", value="新しい出張申請書", options=dict(version="7.2"))
    flow.actor("writer")
    flow.run("analyze", 403, change=change)
    flow.actor("owner")
    preview = flow.run("analyze", change=change)["analysis"]
    assert "入力欄 5件" in preview["source"] and "申請者甲" not in preview["source"]
    flow.run("analyze", 409, change=change, consent=True)
    change["options"]["confirm"] = preview["fingerprint"]
    download = flow.run("analyze", change=change, consent=True)["analysis"]["file"]
    assert download["name"].endswith(".dotx")
    saved = b64decode(download["data"])
    assert download["fingerprint"] == preview["fingerprint"]
    active = flow.run("open")["view"]
    assert active["controls"][0]["value"] == "申請者甲"
    view = flow.load(saved, "dotx")["view"]
    assert view["pages"] == 2 and view["template"] == dict(title="新しい出張申請書", version="7.2")
    assert len(view["controls"]) == 5 and view["controls"][0]["value"] == ""
    assert "総務".encode() in files(b64decode(flow.run("editable")["file"]["data"]))["word/header1.xml"]
    tracked = agreement("trackedChanges")
    unsafe = workbook_variant(tracked.pkg.raw, "dotx")
    assert not inspect(unsafe, "履歴あり.dotx")["original"]
    with expected_error(ValueError, match="履歴"):
        templates.instantiate(opened(unsafe, "dotx").pkg)
    basic = opened(document([(0, "規程")]), "docx")
    for unsafe_doc in [
        edit(fresh(basic), "reference", 1, "前回の表示", type="DATE"),
        edit(fresh(basic), "propose", 1, "変更後", old="規程"),
    ]:
        with expected_error(ValueError, match="参照結果|履歴"):
            templates.prepare(unsafe_doc, "dotx")
    hidden = Document()
    hidden.add_paragraph().add_run("前の記入値").font.hidden = True
    with expected_error(ValueError, match="履歴"):
        templates.prepare(opened(pack_document(hidden), "docx"), "dotx")
    dirty = fresh(basic)
    dirty.pkg.edit(dirty.pkg.main)
    with expected_error(ValueError, match="検査済み"):
        templates.validate(dirty, [])
    with expected_error(ValueError, match="識別子"):
        templates.validate(application(), [])
    with expected_error(ValueError, match="初期化"):
        templates.validate(application(), [{"kind": "外部"}] * 7)
    with expected_error(ValueError):
        templates.prepare(agreement("comments"), "dotx", title="過長" * 41)


def test_office_481_2_controls(client, expected_error):
    """テキスト、リッチテキスト、チェック、日付、選択、画像、繰り返しの入力欄を作成して、識別子、初期表示、候補、ロック、必須とエラーを確認できる。"""
    before = application()
    controls = form.rows(before)
    assert [item["kind"] for item in controls] == list(form.KINDS)
    assert [item["target"] for item in controls] == list("1234567")
    assert [item["target"] for item in controls if item["error"]] == ["1", "4"]
    assert controls[0]["prompt"] == "記入してください" and controls[4]["choices"] == ["国内", "海外"]
    assert all(v["lock"] == "欄の削除を禁止" and v["editable"] for v in controls)
    with expected_error(ValueError, match="必須"):
        project(before, None, "1:2")
    for index, text in [
        (1, "長" * 4001),
        (1, "氏\n名"),
        (3, "true"),
        (4, "2026-02-29"),
        (4, "0100-01-01"),
        (5, "その他"),
        (6, "画像以外"),
        (7, "1\n\n3"),
        (7, "\n".join(["明細"] * 51)),
        (80, "不在"),
    ]:
        with expected_error(ValueError):
            edit(fresh(before), "control", index, text)
    filled = application(filled=True)
    assert "control" in roundtrip(client, filled)["commands"]
    form.check(filled)
    assert filled.lines[10] == "旅費" and filled.lines[11] == "宿泊"
    rows = form.rows(filled)
    assert [r["value"] for r in rows] == [
        "申請者甲",
        "取引先を訪問",
        "1",
        "2026-12-23",
        "国内",
        "画像あり",
        "旅費\n宿泊",
    ]
    assert rows[0]["target"] == controls[0]["target"]
    assert filled.view("4")["rows"][0]["segments"][-1]["style"]["b"]
    assert all(not row["error"] for row in rows)
    assert "申請者甲" in project(filled, None, "1:")[1]["sections"][0]["text"]
    shortened = edit(filled, "control", 7, "交通費")
    assert len(shortened.lines) == 11 and shortened.lines[10] == "交通費"
    rich = edit(shortened, "control", 2, "A\nB", i=1)
    assert form.rows(rich)[1]["value"] == "A\nB"
    assert form.rows(edit(rich, "control", 2, ""))[1]["value"] == ""
    raw = before.pkg.raw
    fmt = modify(raw, "word/document.xml", b"yyyy-MM-dd", b"yyyy/MM/dd")
    d = edit(opened(fmt, "docx"), "control", 4, "2028-02-29")
    assert d.lines[6].endswith("2028/02/29")
    assert form.rows(d)[3]["value"] == "2028-02-29"
    for token, text in [(b"yyyy-MM-dd", b"d-M-yyyy"), (b"sdtLocked", b"unknownLock")]:
        with expected_error(ValueError):
            edit(opened(modify(raw, "word/document.xml", token, text), "docx"), "control", 4, "2026-12-20")
    d = opened(document([(0, "申請書")]), "docx")
    for opts in [
        dict(type="text", required=1, lock="contentLocked"),
        dict(type="dropDownList", list="重複\n重複"),
        dict(type="unknown"),
    ]:
        with expected_error(ValueError):
            edit(fresh(d), "addControl", 1, "項目", **opts)
    locked = edit(d, "addControl", 1, "記入不要", type="text", lock="sdtContentLocked")
    assert not form.rows(locked)[0]["editable"]
    with expected_error(ValueError, match="ロック"):
        edit(locked, "control", 1, "差し替え")
    with expected_error(ValueError):
        edit(locked, "paragraph", 1, "削除")
    with expected_error(ValueError):
        edit(fresh(before), "controlImage", 6, "")
    item = form.control(before, "2")
    props = item.find("{*}sdtPr")
    props.remove(props.find("{*}richText"))
    assert form.kind_of(props) == "richText"
    content = item.find("{*}sdtContent")
    child(content, "hyperlink")
    with expected_error(ValueError, match="構造"):
        form.structure(item, "richText")
    child(props, "comboBox")
    assert form.kind_of(props) == "unknown"
    w.put(props.find("{*}id"), val="1")
    with expected_error(ValueError, match="重複"):
        form.fields(before)
    assert "候補" in form.validate("dropDownList", "不在", False, ["国内"])
    assert "日付" in form.validate("date", "2026-02-29", True, [])


def test_office_481_3_restrictions(client, expected_error, monkeypatch):
    """記入・校閲・読み取りの制限と例外範囲を維持し、不明な制限の解除を拒み、記入後の差し戻しと再提出でも原本と旧公開版を再現できる。"""
    monkeypatch.delenv("ENCODER", raising=False)
    monkeypatch.delenv("QUEUE_URL", raising=False)
    readonly = agreement("readOnly")
    comment = agreement("comments")
    tracked = agreement("trackedChanges")
    assert protection.exceptions(readonly) == [2]
    assert edit(readonly, "paragraph", 2, "新規程").lines == {1: "定型文", 2: "新規程"}
    assert len(tracked.review.changes) == 2 and len(comment.review.comments) == 1
    reply = edit(comment, "reply", next(iter(comment.review.comments)), "確認済み")
    assert len(reply.review.comments) == 2
    for d, kind, where in [
        (readonly, "paragraph", 1),
        (tracked, "accept", "*"),
        (tracked, "paragraph", 2),
        (comment, "resolve", 1),
    ]:
        with expected_error(ValueError, match="編集制限"):
            edit(fresh(d), kind, where, "変更")
    for bad in [b"formatting", b"none"]:
        locked = opened(modify(readonly.pkg.raw, "word/settings.xml", b"readOnly", bad), "docx")
        assert protection.mode(locked) == "unsupported"
        with expected_error(ValueError, match="編集制限"):
            edit(locked, "paragraph", 2, "変更禁止")
    p = fresh(readonly)
    p.paragraph(2).find("{*}permStart").set(q(p.ns, "edGrp"), "administrators")
    assert protection.exceptions(p) == []
    p = fresh(readonly)
    p.paragraph(2).find("{*}permEnd").set(q(p.ns, "id"), "10")
    assert protection.exceptions(p) == []
    p = fresh(readonly)
    p.paragraph(2).append(xml.Element(q(p.ns, "r")))
    assert protection.exceptions(p) == []
    with expected_error(ValueError, match="入力欄"):
        edit(opened(document([(0, "標題")]), "docx"), "restrict", "-", type="forms")
    source = application(filled=True, history=True)
    raw = workbook_variant(source.pkg.raw, "dotx")
    flow = Client(client, approval=True)
    view = flow.load(raw, "dotx")["view"]
    assert view["restriction"] == "入力欄のみ" and view["controls"][0]["error"]
    flow.change("paragraph", 2, "禁止", code=422)
    flow.run("preview", 422, area="1:2")
    first = flow.run("editable")["file"]
    flow.change("control", 1, "firstpolicy")
    flow.change("control", 4, "2026-11-03")
    flow.load(b64decode(first["data"]), "docx", 409)
    flow.submit(flow.prepare(None, "1:"))
    initial = flow.vote()["published"]
    initial_raw = flow.run("editable", revision=initial)["file"]
    assert b64decode(flow.run("original", revision=initial)["file"]["data"]) == raw

    def verify(revision, term, other):
        flow.actor("reader")
        detail = client.get(flow.path).json()
        assert detail["id"] == revision
        assert term in detail["sections"][-1]["text"] and other not in detail["sections"][-1]["text"]
        result = flow.run("distribution", revision=revision)["file"]
        public = opened(b64decode(result["data"]), "docx")
        assert term in str(public.lines) and not form.rows(public) and other not in str(public.lines)
        for text in (term, other, "申請者甲"):
            answer = flow.post("/api/answers", {"document": flow.doc["id"], "query": text})
            hits = flow.post("/api/search", {"query": text})
            assert hits == answer["citations"]
            assert [r["revision"] for r in hits] == ([revision] if text == term else [])
        flow.actor("owner")
        return result["fingerprint"]

    old = verify(initial, "firstpolicy", "newpolicy")
    flow.change("control", 1, "newpolicy")
    flow.submit(flow.prepare(None, "1:"))
    assert verify(initial, "firstpolicy", "newpolicy") == old
    flow.vote(False)
    assert verify(initial, "firstpolicy", "newpolicy") == old
    flow.change("control", 4, "2026-12-26")
    flow.submit(flow.prepare(None, "1:"))
    updated = flow.vote()["published"]
    assert verify(updated, "newpolicy", "firstpolicy") != old
    assert flow.run("editable", revision=initial)["file"] == initial_raw
    assert b64decode(flow.run("original")["file"]["data"]) == raw
    restored = flow.run("restore", revision=initial, consent=True)
    assert restored["view"]["controls"][0]["value"] == "firstpolicy"
    flow.submit(flow.prepare(None, "1:"))
    restored_id = flow.vote()["published"]
    assert verify(restored_id, "firstpolicy", "newpolicy") == old
    target = flow.settings | {"expected": flow.doc["sequence"], "viewers": [flow.group["id"]]}
    assert client.put(flow.path + "/settings", json=target).status_code == 200
    flow.actor("reader")
    assert client.get(flow.path).status_code == 404
    flow.run("distribution", 404, revision=restored_id)
