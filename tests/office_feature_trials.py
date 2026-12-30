"""Word・Excelの合成検体を通常モードで開き、操作と数値を記録する。"""

from packages.model.src import office_template
from packages.model.src.office_workspace import opened
from tests import office_desktop as native
from tests import office_fixtures as fixtures
from tests import office_forms, office_oracle, office_rendering
from tests.office_feature_checks import check_word, word_returned


def write(folder, files):
    for name, content in files.items():
        (folder / name).write_bytes(content)


def word_samples(folder):
    native.blank(folder)
    original = native.desktop(
        folder, "office_word.ps1", ["", "New-PolicyArt"], ["blank.docx"], ["art-returned.docx"]
    )
    doc = opened((folder / "art-returned.docx").read_bytes(), "docx")
    article = fixtures.edit(doc, "append", len(doc.lines), "追記")
    docs = dict(
        art=article,
        fonts=fixtures.type_policy(),
        outline=fixtures.outline_policy(),
        form=fixtures.form_policy(),
        images=fixtures.images_policy(),
        drawings=fixtures.shapes_policy(),
        graph=fixtures.graph_policy(),
        track=fixtures.tracking_policy(),
        choice=fixtures.tracking_policy(decide=True),
        note=fixtures.note_policy(),
        cite=fixtures.citation_policy(),
        equations=fixtures.equation_policy(),
        text=fixtures.text_policy(),
        controls=office_forms.application(),
        filled=office_forms.application(filled=True),
        readonly=office_forms.agreement("readOnly"),
        comments=office_forms.agreement("comments"),
        tracked=office_forms.agreement("trackedChanges"),
        japanese=fixtures.japanese_policy(),
        section=fixtures.section_policy(),
    )
    docs.update(
        {
            "images-after": fixtures.images_policy(after=True),
            "note-before": fixtures.note_policy(after=False),
            "cite-index": fixtures.citation_policy(numbered=True),
        }
    )
    template, _ = office_template.prepare(docs["filled"], "dotx", title="出張申請書", version="7.2")
    docs["instance"] = opened(*office_template.instantiate(opened(template, "dotx").pkg))
    inputs = {"template.dotx": template}
    for layout in ("letter", "envelope", "label"):
        form, batch = office_forms.letters(layout)
        inputs["mail-" + layout + ".docx"] = batch.export(batch.preview["fingerprint"])[1]
        if layout == "letter":
            docs["mail-template"] = form
    inputs.update({name + ".docx": value.pkg.raw for name, value in docs.items()})
    write(folder, inputs)
    return original, docs, inputs


def word(folder):
    original, docs, inputs = word_samples(folder)
    outputs = "fonts outline form images drawings graph artcheck track choice note cite cite-index equations text controls filled instance readonly mail-template mail-letter mail-label mail-envelope accepted japanese section".split()
    saved = [n + "-returned.docx" for n in outputs]
    desktop = native.desktop(
        folder, "office_word.ps1", ["", "Test-WordFeatures"], list(inputs), [*saved, "template.dotx"]
    )
    desktop["templateUnchanged"] = (folder / "template.dotx").read_bytes() == inputs["template.dotx"]
    names = [*inputs, "art-returned.docx", *saved]
    rendered = office_rendering.compare(folder, docs, desktop)
    sdk = native.desktop(folder, "office_validate.ps1", [], names, [])
    record = dict(
        desktop=desktop,
        art=original,
        printComparison=rendered,
        sdk=sdk,
        returned=word_returned(folder, outputs),
        files=identifiers(folder, names),
    )
    record["checks"] = list(check_word(record))
    return record


def identifiers(folder, names):
    return {name: office_oracle.fingerprint((folder / name).read_bytes()) for name in names}


def run_feature(folder, suite):
    if suite == "word":
        return word(folder)
    if suite == "excel":
        from tests.office_excel_trials import excel

        return excel(folder)
    if suite == "arguments":
        from tests.office_arguments import arguments

        return arguments(folder)

    if suite == "round":
        from tests.office_round_trials import rounds

        return rounds(folder)
    if suite == "release":
        from tests.office_release_trials import release

        return release(folder)
    raise ValueError("実機検査の種類を確認してください。")
