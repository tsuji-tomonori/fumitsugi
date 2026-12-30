"""Office下書きの操作、再読取と承認範囲だけからの配布物作成。"""

from decimal import Decimal

from packages.model.src import (
    office_analysis,
    office_bibliography,
    office_chart,
    office_chartx,
    office_clipboard,
    office_comparison,
    office_drawing,
    office_equation,
    office_external,
    office_field_update,
    office_filter,
    office_footnotes,
    office_form,
    office_japanese,
    office_local,
    office_markdown,
    office_media,
    office_merge,
    office_notes,
    office_outline,
    office_pivot,
    office_print,
    office_proof,
    office_protection,
    office_references,
    office_rules,
    office_sections,
    office_shapes,
    office_sheet,
    office_styles,
    office_table_style,
    office_table_text,
    office_tables,
    office_template,
    office_tracking,
    office_typography,
    office_word,
    office_word_chart,
    office_word_paste,
    office_word_table,
)
from packages.model.src.office_book import Book, as_value
from packages.model.src.office_compatibility import inventory
from packages.model.src.office_create import address, coords, document, workbook
from packages.model.src.office_document import Document
from packages.model.src.office_package import LIMITS, MARKDOWN, Package, digest, guard, identify, local


def opened(raw, fmt):
    pkg = Package(raw, fmt)
    if pkg.locked:
        raise ValueError("危険な部品を除いてから取り込んでください。")
    model = Book(pkg) if pkg.xlsx else Document(pkg)
    if pkg.locked:
        raise ValueError("実行・外部参照を含む原本です。")
    guard(pkg.start)
    return model


def inspection(raw, name, sheet=None, area=None):
    result = identify(raw, name)
    if not result["original"]:
        return result, None
    pkg = Package(raw, result["format"])
    model: Book | Document | None = None
    if not pkg.locked:
        if pkg.xlsx:
            model = Book(pkg)
            model.evaluate()
        else:
            model = Document(pkg)
    result.update(model.report() if isinstance(model, Book) else pkg.report())
    result.update(inventory(pkg))
    result["fingerprint"] = digest(raw)
    if pkg.locked:
        result.update(
            mode="拒否", original=False, guidance="外部接続や実行部品を除いた別ファイルを選んでください。"
        )
        office_external.sample(pkg, result, sheet, area)
    elif pkg.format in {"xltx", "dotx"} and not pkg.unknown:
        result.update(
            mode="値・画像などに変換",
            guidance="ひな型の原本と保護を残し、通常の編集形式で別の下書きを作成します。",
        )
        if pkg.format == "dotx":
            office_template.inspection(model, result)
    elif pkg.unknown or pkg.protected:
        result.update(mode="変更せず保持", guidance="未検証の依存関係や保護された箇所は変更できません。")
    return result, model


def inspect(raw, name, sheet=None, area=None):
    return inspection(raw, name, sheet, area)[0]


def status(model, sheet, area, mode="after"):
    if isinstance(model, Book):
        base = model.root.find("{*}bookViews/{*}workbookView")
        index = int(base.get("activeTab", "0")) if base is not None else 0
        default = next(s for s in model.sheets if s not in model.hidden_sheets)
        if 0 <= index < len(model.sheets) and list(model.sheets)[index] not in model.hidden_sheets:
            default = list(model.sheets)[index]
        view = model.view(sheet or default, area or "A1:H20")
        view["illustrations"] = office_chart.illustrations(model, view["sheet"])
        view["notes"] = office_notes.notes_view(model, view["sheet"])
    else:
        view = model.view(area or "1:" + str(min(60, len(model.lines))), mode)
        view["template"] = office_template.properties(model.pkg)
    return {"view": view, "report": model.report() if isinstance(model, Book) else model.pkg.report()}


def recalculate(pkg, book=None, *, allow_warning=False, prior=None):
    if book is None:
        book = Book(pkg)
    office_rules.validate_inputs(book, allow_warning)
    book.update()
    if office_filter.apply_filters(book, book.filtered if prior is None else prior):
        book = Book(pkg)
        book.update()
    if book.root.find("{*}pivotCaches") is not None:
        office_pivot.refresh(book)
        book = Book(pkg)
        book.update()
    office_chart.refresh_charts(book)
    return book


def book_change(book, sheet, change):
    kind, target, value, opts = (change[k] for k in ("kind", "target", "value", "options"))
    if sheet not in book.sheets:
        raise ValueError("編集するシートを選んでください。")
    if book.manual and kind != "recalculate" and opts.get("recalculate") != "yes":
        raise ValueError("手動計算のブックです。再計算の実行を確認してください。")
    prior = book.filtered
    if kind == "cell":
        key = (sheet, address(*coords(target)))
        book = book.change_value(key, value, opts["type"])
        return recalculate(book.pkg, book, allow_warning=opts.get("warning") == "yes", prior=prior)
    elif kind == "pivot":
        book.evaluate(explicit=True)
        office_pivot.configure(book, sheet, target, opts)
    elif kind in office_analysis.ACTIONS:
        office_analysis.ACTIONS[kind](book, sheet, target, value, opts)
    elif kind == "watch":
        office_analysis.watch(book, sheet, target, opts)
    elif kind == "newChart":
        office_chart.create(book, sheet, target, value, opts)
    elif kind == "chart":
        office_chart.modify(book, sheet, target, value, opts)
    elif kind == "spark":
        office_chartx.sparkline(book, sheet, target, value, opts)
    elif kind == "shape":
        office_drawing.add_shape(book, sheet, target, value, opts)
    elif kind == "drawing":
        office_drawing.move(book, sheet, target, value, opts)
    elif kind == "pivotFilter":
        from packages.model.src import office_slicer

        book.evaluate(explicit=True)
        office_slicer.configure(book, sheet, target, value, opts)
    elif kind == "newPivot":
        book.evaluate(explicit=True)
        office_pivot.create(book, sheet, target, opts)
    elif kind == "sheet":
        office_sheet.sheet_operation(book, target, opts["action"], value)
    elif kind == "define":
        office_sheet.define(book, sheet, target, value, opts["scope"])
    elif kind == "format":
        office_styles.format_cells(book, sheet, target, value, opts)
    elif kind == "merge":
        office_styles.merge(book, sheet, target, opts["action"])
    elif kind == "validation":
        office_rules.edit_validation(book, sheet, target, value, opts)
    elif kind == "conditional":
        office_rules.conditional(book, sheet, target, value, opts)
    elif kind == "newTable":
        office_tables.create(book, sheet, target, value, opts)
    elif kind in {"query", "replaceTable"}:
        office_local.prepare(book, sheet, change, preview=False)
    elif kind == "table":
        office_tables.change(book, sheet, target, value, opts)
    elif kind == "sort":
        mapping = office_tables.reorder(book, sheet, target, value, opts)
        office_notes.relocate(book, sheet, mapping)
    elif kind == "note":
        office_notes.change(book, sheet, target, value, opts)
    elif kind == "link":
        office_notes.hyperlink(book, sheet, target, value, opts)
    elif kind == "moveRange":
        office_notes.move(book, sheet, target, value)
    elif kind == "print":
        office_print.configure(book, sheet, target, opts)
    elif kind == "filter":
        office_filter.configure(book, sheet, target, value, opts)
    elif kind == "paste":
        office_clipboard.paste(book, sheet, target, value, opts)
    elif kind == "series":
        office_clipboard.series(book, sheet, target, value, opts)
    elif kind == "split":
        office_clipboard.delimited(book, sheet, target, opts, preview=False)
    elif kind != "recalculate":
        raise ValueError("このブックの操作は未対応です。")
    return recalculate(book.pkg, prior=prior)


def book_analysis(book, sheet, change):
    if change["kind"] == "diagnose":
        return office_analysis.diagnose(book, sheet, change["target"])
    if change["kind"] in {"query", "replaceTable"}:
        return office_local.prepare(book, sheet, change, preview=True)
    if change["kind"] == "annotationImpact":
        return office_notes.impact(book, sheet, change["target"])
    if change["kind"] == "pivotInfo":
        return office_pivot.information(book, sheet, change["target"], change["options"])
    if change["kind"] == "sheetImpact":
        return office_sheet.impact(book, change["target"])
    if change["kind"] == "split":
        return office_clipboard.delimited(book, sheet, change["target"], change["options"], preview=True)
    if change["kind"] == "suggest":
        return office_clipboard.suggestions(book, sheet, change["target"], change["value"])
    raise ValueError("確認する操作を選んでください。")


def print_preview(model, sheet, target):
    if isinstance(model, Book):
        return office_print.preview(model, sheet or next(iter(model.sheets)), target)
    return model.paper(target)


def document_change(doc, change):
    kind, target, value, opts = (change[k] for k in ("kind", "target", "value", "options"))
    review = doc.review
    if kind == "paragraph":
        doc.edit(target, value)
    elif kind == "mergeFields":
        office_merge.write(doc, target, value, opts)
    elif kind == "restrict":
        office_protection.restrict(doc, target, opts)
    elif kind == "addControl":
        office_form.add(doc, target, value, opts)
    elif kind in office_protection.FORM_INPUTS:
        office_form.change(doc, target, value, opts, image=kind == "controlImage")
    elif kind == "footnote":
        office_footnotes.add(doc, target, value, opts)
    elif kind == "bibliography":
        office_bibliography.save(doc, target, value, opts)
    elif kind == "cite":
        office_bibliography.cite(doc, target, value, opts)
    elif kind == "equation":
        office_equation.add(doc, target, value, opts)
    elif kind == "mathPart":
        office_equation.edit(doc, target, value, opts)
    elif kind == "mathPicture":
        office_equation.convert(doc, target, opts, preview=False)
    elif kind == "editFootnote":
        office_footnotes.change(doc, target, value, opts)
    elif kind == "noteLayout":
        office_footnotes.layout(doc, target, value, opts)
    elif kind == "wordChart":
        office_word_chart.create(doc, target, value, opts)
    elif kind == "wordSeries":
        office_word_chart.update(doc, target, value, opts, changed)
    elif kind == "wordShape":
        office_shapes.make(doc, target, value, opts)
    elif kind == "shapeText":
        office_shapes.adjust_text(doc, office_media.which(doc, target), value, opts)
    elif kind == "alignShapes":
        office_shapes.align(doc, target, opts)
    elif kind == "wordLayer":
        office_shapes.stack(doc, target, opts)
    elif kind == "picture":
        office_media.picture(doc, target, value, opts)
    elif kind == "placement":
        office_media.arrange(doc, office_media.which(doc, target), opts)
    elif kind == "wordTable":
        office_word_table.insert(doc, target, value, opts)
    elif kind == "tableStructure":
        office_word_table.change(doc, target, opts)
    elif kind == "tableStyle":
        office_table_style.change(doc, target, opts)
    elif kind == "tableText":
        office_table_text.update(doc, target, value, opts)
    elif kind == "convertTable":
        office_table_text.dry_run(doc, target, opts, preview=False)
    elif kind == "numbering":
        office_outline.change(doc, target, opts)
    elif kind == "chapter":
        office_outline.rearrange(doc, target, opts)
    elif kind == "bookmark":
        office_references.bookmark(doc, target, value, opts)
    elif kind == "hyperlink":
        office_references.hyperlink(doc, target, value, opts)
    elif kind in {"reference", "caption", "indexEntry", "contents"}:
        office_references.insert(doc, kind, target, value, opts)
    elif kind == "updateFields":
        office_field_update.reproduce(doc, target, opts, preview=False)
    elif kind == "lockField":
        office_references.lock(doc, target, opts)
    elif kind == "pageSetup":
        office_sections.page(doc, target, opts)
    elif kind == "sectionBreak":
        office_sections.split(doc, target, opts["break"])
    elif kind == "header":
        office_sections.header(doc, target, value, opts)
    elif kind == "ruby":
        office_japanese.ruby(doc, target, value, opts)
    elif kind == "eastAsian":
        office_japanese.east_asian(doc, target, opts)
    elif kind == "pageGrid":
        office_japanese.grid(doc, target, opts)
    elif kind == "japanese":
        office_typography.update(doc, target, opts, runs=False)
    elif kind in {"font", "paragraphFormat"}:
        office_typography.update(doc, target, opts, runs=kind == "font")
    elif kind == "style":
        office_typography.apply_style(doc, target, value, opts)
    elif kind == "append":
        doc.append(target, value, int(opts.get("level", "0")))
    elif kind == "comment":
        paragraph = doc.paragraph(target)
        runs = (
            office_word.selected(doc, paragraph, int(target), opts["span"], allow=("block", "commentReference"))
            if opts.get("span")
            else None
        )
        review.add_comment(value, paragraph=paragraph, runs=runs)
    elif kind == "reply":
        review.add_comment(value, reply=target)
    elif kind in {"resolve", "reopen"}:
        review.resolve(target, kind == "resolve")
    elif kind in {"accept", "reject"}:
        office_tracking.decide(doc, target, opts, kind == "accept")
    elif kind == "trackFormat":
        office_tracking.track_format(doc, target, opts)
    elif kind == "compare":
        office_comparison.compare(doc, change.get("incoming"), target, opts, preview=False)
    elif kind == "trackMove":
        office_tracking.track_move(doc, target, opts)
    elif kind == "trackRow":
        office_tracking.track_row(doc, target, value, opts)
    elif kind == "propose":
        if set(doc.blocks.get(int(target), ())) - {"commentReference", "block", "bookmarkStart"}:
            raise ValueError("通常の文字列の変更を提案してください。")
        review.propose(doc.paragraph(target), opts.get("old", ""), value)
    elif kind == "wordPaste":
        office_word_paste.import_text(doc, target, value, opts)
    elif kind == "proofChange":
        office_proof.apply(doc, target, value, opts)
    elif kind == "replace":
        doc.replace(target, opts["old"], value, opts)
    elif kind == "markdown":
        office_markdown.change(doc, target, value)
    else:
        raise ValueError("この文書の操作は未対応です。")


def changed(model, sheet, change):
    value_only = False
    if isinstance(model, Book):
        result = book_change(model, sheet, change)
        value_only = change["kind"] == "cell" and result is model and not model.pkg.protected
        if len(result.cells) > LIMITS["cells"]:
            raise ValueError("ブックのセル数が上限を超えました。")
    else:
        with office_protection.operation(model, change):
            document_change(model, change)
    raw = model.pkg.save()
    if value_only:
        model.pkg.saved_values(raw)
        return model
    result = opened(raw, model.pkg.format)
    if isinstance(result, Book):
        result.evaluate(explicit=True)
    if result.pkg.unknown:
        raise ValueError("編集後の整合性を確認できません。元の版を保持しました。")
    return result


def literal(item):
    if item is None:
        return ""
    if isinstance(item, bool):
        return "TRUE" if item else "FALSE"
    if isinstance(item, Decimal):
        return str(as_value(("number", item)))
    return str(item)


def excerpts(lines, heading):
    rows = []
    text = ""
    for line in lines:
        if len(line) > MARKDOWN["section_chars"]:
            raise ValueError("1行が8,000文字を超えます。公開範囲を絞ってください。")
        if text and len(text) + len(line) + 1 > MARKDOWN["section_chars"]:
            rows.append({"heading": heading, "text": text})
            text = ""
        text = text + "\n" + line if text else line
    if text:
        rows.append({"heading": heading, "text": text})
    if (
        not rows
        or len(rows) > MARKDOWN["sections"]
        or sum(len(row["text"].encode()) for row in rows) > LIMITS["output"]
    ):
        raise ValueError("配布範囲と本文を合わせて50節・50 KB以内にしてください。")
    return rows


def project(model, sheet, area):
    if model.pkg.locked or model.pkg.unknown:
        raise ValueError("公開できない部品があります。原本を確認してください。")
    if not area:
        raise ValueError("公開する範囲を明示してください。")
    if isinstance(model, Book):
        office_pivot.verify_values(model)
        values = model.projection(sheet, area)
        sections = excerpts(["\t".join(map(literal, row)) for row in values], "Excel 公開範囲")
        raw = workbook({"公開範囲": values})
        loss = "選択した可視セルの値だけを公開します。数式、参照、書式、コメント、図やキャッシュは除外します。"
        selected = sum(len(row) for row in values)
        count = len(model.cells)
    else:
        office_form.check(model)
        paragraphs = model.projection(area)
        sections = excerpts([text for _, text in paragraphs], "Word 公開範囲")
        raw = document(paragraphs)
        loss = "選択した可視本文と見出しだけを公開します。履歴、フィールド、注、出典、画像、数式、表の構造や書式は除外します。"
        selected = len(paragraphs)
        count = len(model.lines)
    opened(raw, model.pkg.format)
    return raw, {
        "sections": sections,
        "loss": loss,
        **(
            {"review": {"pending": len(model.review.changes), "unresolved": model.review.open_threads()}}
            if isinstance(model, Document)
            else {}
        ),
        "selected": selected,
        "total": count,
        "excluded_parts": [
            name
            for name, tree in model.pkg.trees.items()
            if local(tree)
            in {
                "comments",
                "pivotCacheDefinition",
                "pivotTableDefinition",
                "chartSpace",
                "hdr",
                "ftr",
                "footnotes",
                "endnotes",
                "coreProperties",
                "Properties",
                "drawing",
                "wsDr",
                "threadedComments",
            }
        ],
    }
