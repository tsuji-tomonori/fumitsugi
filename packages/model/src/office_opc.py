"""Office文書の部品名、名前空間と読取予算。"""

import posixpath
import time

from lxml import etree as xml

CT = "http://schemas.openxmlformats.org/package/2006/content-types"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
X = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
C = "http://schemas.openxmlformats.org/drawingml/2006/chart"
CX = "http://schemas.microsoft.com/office/drawing/2014/chartex"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
STRICT = "http://purl.oclc.org/ooxml/"
PREFIX = "application/vnd.openxmlformats-officedocument."
SHEET = PREFIX + "spreadsheetml."
WORD = PREFIX + "wordprocessingml."
FORMATS = {
    "xlsx": SHEET + "sheet.main+xml",
    "xltx": SHEET + "template.main+xml",
    "docx": WORD + "document.main+xml",
    "dotx": WORD + "template.main+xml",
    "xlsm": "application/vnd.ms-excel.sheet.macroEnabled.main+xml",
    "xltm": "application/vnd.ms-excel.template.macroEnabled.main+xml",
    "xlsb": "application/vnd.ms-excel.sheet.binary.macroEnabled.main",
    "docm": "application/vnd.ms-word.document.macroEnabled.main+xml",
    "dotm": "application/vnd.ms-word.template.macroEnabledTemplate.main+xml",
}
MARKDOWN = {"section_chars": 8000, "sections": 50, "bytes": 50000}
LIMITS = {
    "bytes": 3_000_000,
    "expanded": 24_000_000,
    "parts": 768,
    "ratio": 250,
    "depth": 80,
    "nodes": 800_000,
    "seconds": 12,
    "sheets": 50,
    "cells": 250_000,
    "formulas": 12_000,
    "paragraphs": 25_000,
    "output": MARKDOWN["bytes"],
}


def q(ns, tag):
    return "{" + ns + "}" + tag


def local(node):
    return xml.QName(node).localname


def guard(start):
    if time.monotonic() - start > LIMITS["seconds"]:
        raise ValueError("Officeの処理時間を超えました。原本を分割して再試行してください。")


def relation_file(source):
    if not source:
        return "_rels/.rels"
    folder, file = posixpath.split(source)
    return posixpath.join(folder, "_rels", file + ".rels")
