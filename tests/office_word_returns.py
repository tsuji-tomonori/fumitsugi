"""Wordで編集・保存した文書を文継の操作と表示から確認する。"""

from packages.model.src import (
    office_bibliography,
    office_merge,
    office_outline,
    office_protection,
    office_references,
    office_typography,
    office_word_table,
)
from packages.model.src.office_workspace import opened
from tests.office_fixtures import edit
from tests.office_forms import SELECTED, mail_rows


def layout(doc):
    pages = doc.paper("-")["pages"]
    body = pages[2]
    return dict(
        pages=len(pages),
        sizes=[[round(p["width"]), round(p["height"])] for p in pages],
        top=body["anchors"][0][2],
        body=[line[3] for line in body["lines"]],
        ending=[line[3] for line in pages[-1]["lines"]],
        kept=doc.view("3")["rows"][0]["layout"].get("keepLines"),
        watermark=body["watermark"],
    )


def japanese(doc):
    rows = doc.view("1:")["rows"]
    company = rows[2]["segments"][0]
    return dict(
        pages=len(doc.paper("-")["pages"]),
        spacing=rows[1]["layout"].get("autoSpaceDE"),
        vertical=rows[2]["vertical"],
        ruby=[company["text"], company["ruby"]],
        marks=[p["style"].get("em") for p in rows[4]["segments"][:2]],
    )


def numbering(doc):
    labels = office_outline.labels(doc)
    destinations = [r["target"] for r in office_references.links(doc, doc.lines) if r.get("name") == "Travel"]
    return dict(
        titles=[v["label"] for v in labels.values()],
        targets=[doc.lines[i] for i in destinations],
        contents=[doc.lines[i] for i in range(2, 7)],
        references=[doc.lines[i] for i in (15, 17, 18)],
    )


def table(doc):
    grid = office_word_table.Grid(doc, doc.tables[0])
    original = [office_word_table.cell_text(doc, cell) for cell in grid.cells[22][3:]]
    edited = edit(opened(doc.pkg.raw, "docx"), "tableText", "1/E23", "校正済")
    revised = office_word_table.Grid(edited, edited.tables[0])
    return dict(
        rows=len(grid.rows),
        pages=len(doc.paper("-")["pages"]),
        widths=grid.widths,
        merged=[grid.rect[grid.pick(x)] for x in ("A1", "B1")],
        heading=grid.rows[0].find("{*}trPr/{*}tblHeader") is not None,
        nested=len(doc.tables),
        split=original,
        changed=office_word_table.cell_text(edited, revised.cells[22][4]),
        sumField=[f.text.strip() for f in doc.root.iter("{*}instrText")],
    )


def revision(doc):
    review = doc.review.summary()
    return dict(
        pending=review["pending"],
        comments=[[v["text"], v["anchored"], v["resolved"]] for v in review["comments"]],
        lines=[doc.lines[i] for i in (2, 3, 12, 13)],
    )


def pasted_style(doc):
    def run(i):
        return office_typography.inspect(doc, "7", {"span": f"{i}:{i}"})["format"]

    return [
        run(1).get("b"),
        run(3).get("i"),
        run(5).get("strike"),
        run(7).get("u"),
        run(1).get("size"),
        run(1).get("jc"),
    ]


def recipients(doc):
    pages = doc.paper("-")["pages"]
    return dict(
        sizes=[[round(p["width"]), round(p["height"])] for p in pages],
        addresses=[s for s in doc.lines.values() if s.startswith("〒")],
        names=[s for s in doc.lines.values() if s.endswith((" 様", " 先生"))],
        fields=sum(
            1
            for tree in doc.pkg.trees.values()
            for _ in tree.iter("{*}instrText", "{*}fldSimple", "{*}mailMerge", "{*}dataSource")
        ),
        external=any(
            r.get("TargetMode") == "External"
            for tree in doc.pkg.trees.values()
            for r in tree.iter("{*}Relationship")
        ),
        leak=any(
            word.encode() in data for data in doc.pkg.files.values() for word in ("秘密", "除外", "MERGEFIELD")
        ),
    )


def remerge(doc):
    options = dict(layout="letter", output="docx", bundle="batch", **SELECTED)
    batch = office_merge.prepare(doc, "*", mail_rows(), "合成", office_merge.EXAMPLE, options)
    result = opened(batch.export(batch.preview["fingerprint"])[1], "docx")
    return [result.lines[i] for i in (2, 4, 7, 9, 11, 14, 16, 18, 21)]


def inspect(documents):
    def citations(key):
        return [c["display"] for c in office_bibliography.describe(documents[key])["citations"]]

    return dict(
        format=office_typography.inspect(documents["fonts"], "2", {"span": "1:1"})["format"],
        outlineInfo=numbering(documents["outline"]),
        layout=layout(documents["section"]),
        japanese=japanese(documents["japanese"]),
        cells=table(documents["form"]),
        accepted=revision(documents["accepted"]),
        citations=[citations(k) for k in ("cite", "cite-index")],
        pastedStyle=pasted_style(documents["text"]),
        restricted=[office_protection.mode(documents[k]) for k in ("readonly", "filled", "instance")],
        exceptions=office_protection.exceptions(documents["readonly"]),
        mail={k: recipients(documents[k]) for k in ("mail-letter", "mail-envelope", "mail-label")},
        regenerated=remerge(documents["mail-template"]),
    )
