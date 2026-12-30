"""Office の各部品で共有する順序、選択肢、単位の検査。"""

import re
from decimal import Decimal, InvalidOperation

from lxml import etree as xml

from packages.model.src.office_package import local, q

WORKBOOK = """
    fileVersion fileSharing workbookPr workbookProtection bookViews sheets functionGroups
    externalReferences definedNames calcPr oleSize customWorkbookViews pivotCaches smartTagPr
    smartTagTypes webPublishing fileRecoveryPr webPublishObjects extLst
""".split()
WORKSHEET = """
    sheetPr dimension sheetViews sheetFormatPr cols sheetData sheetCalcPr sheetProtection
    protectedRanges scenarios autoFilter sortState dataConsolidate customSheetViews mergeCells
    phoneticPr conditionalFormatting dataValidations hyperlinks printOptions pageMargins pageSetup
    headerFooter rowBreaks colBreaks customProperties cellWatches ignoredErrors smartTags drawing
    legacyDrawing legacyDrawingHF picture oleObjects controls webPublishItems tableParts extLst
""".split()


def ordered(parent, tag, order, *, multiple=False, ns=None):
    name = q(ns or xml.QName(parent).namespace, tag)
    if not multiple and (existing := parent.find(name)) is not None:
        return existing
    position = order.index(tag)
    node = xml.Element(name)
    for index, other in enumerate(parent):
        if isinstance(other.tag, str) and local(other) in order and order.index(local(other)) > position:
            parent.insert(index, node)
            return node
    parent.append(node)
    return node


def discard(parent, tag):
    for item in parent.findall("{*}" + tag):
        parent.remove(item)


def choice(value, possibilities):
    if value not in possibilities:
        raise ValueError("候補から選択してください。")
    return value


def integer(value, low, high):
    result = int(value)
    if not low <= result <= high:
        raise ValueError(f"{low}〜{high}の整数を入力してください。")
    return result


def dimension(value, low, high):
    message = f"{low}〜{high}の数値を入力してください。"
    try:
        decimal = Decimal(value)
        exponent = decimal.as_tuple().exponent
        if (
            isinstance(exponent, int)
            and -20 <= exponent <= 20
            and Decimal(str(low)) <= decimal <= Decimal(str(high))
        ):
            return format(decimal, "f")
    except InvalidOperation as exc:
        raise ValueError(message) from exc
    raise ValueError(message)


def color(text):
    code = text.removeprefix("#").upper()
    if not re.fullmatch("[A-F0-9]{6}", code):
        raise ValueError("色は6桁のRGBで指定してください。")
    return code


def limited(text, maximum=255):
    if not 1 <= len(text) <= maximum or not text.strip():
        raise ValueError(f"1〜{maximum}文字で入力してください。")
    return text


def part_name(pkg, folder, stem, suffix="xml"):
    root = pkg.main.rpartition("/")[0] + "/"
    i = 1
    while True:
        name = f"{root}{folder}{stem}{i}.{suffix}"
        if name not in pkg.types:
            return name
        i += 1
