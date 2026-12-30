"""外部へ送信せず可視範囲の文章とアクセシビリティを点検する。"""

import re

import regex

from packages.model.src import office_media as media
from packages.model.src import office_search as search
from packages.model.src import office_word as w
from packages.model.src.office_create import custom_property
from packages.model.src.office_document import paragraph_range
from packages.model.src.office_package import digest, guard

IGNORED = "FumitsugiProofIgnored"
TYPO = {
    "おねがします": "お願いします",
    "くだいさい": "ください",
    "ありましす": "あります",
    "よろししく": "よろしく",
    "シュミレーション": "シミュレーション",
    "コミニュケーション": "コミュニケーション",
}
VARIANTS = {
    "申し込み": "申込み",
    "申込書": "申し込み書",
    "手続き": "手続",
    "取り扱い": "取扱い",
    "および": "及び",
    "ください": "下さい",
    "サーバー": "サーバ",
}
REPEAT = regex.compile(r"(?P<word>[をはにがでへと、。]|[\p{Han}]{2,8})\g<word>")
WORDS = regex.compile(r"[\p{Han}\p{Hiragana}\p{Katakana}ー]|[\p{Latin}\p{N}]+(?:[.'’_-][\p{Latin}\p{N}]+)*")
CHOICES = {"apply": "この箇所を修正", "ignore": "この候補を無視", "reset": "無視をすべて解除"}


def dictionary(text):
    result = {}
    for row in text.splitlines():
        if not row.strip():
            continue
        words = row.split("\t")
        if (
            len(words) != 2
            or not all(0 < len(v) <= 100 for v in words)
            or words[0] == words[1]
            or words[0] in result
        ):
            raise ValueError("置換前と後の用語をタブで区切り、同じ用語は1度だけ登録してください。")
        result[words[0]] = words[1]
    if len(result) > 100:
        raise ValueError("用語辞書は100組までです。")
    return result


def issues(text, variants, terms):
    for match in REPEAT.finditer(text):
        yield "重複", match.start(), match[0], match["word"]
    for kind, items in [("用語辞書", terms), ("表記ゆれ", variants), ("誤字候補", TYPO)]:
        for old, new in items.items():
            if old not in text:
                continue
            for hit in re.finditer(re.escape(old), text):
                if kind == "表記ゆれ" and text.startswith(new, hit.start()):
                    continue
                yield kind, hit.start(), old, new


def ignored(doc):
    saved = custom_property(doc.pkg, IGNORED)
    return [s for s in (saved or "").split() if re.fullmatch("[0-9a-f]{20}", s)]


def candidates(doc, indices, terms, seen):
    text = "\n".join(doc.lines[i] for i in indices)
    variants = {other: preferred for preferred, other in VARIANTS.items() if preferred in text}
    count = 0
    for i in indices:
        guard(doc.pkg.start)
        line = doc.lines[i]
        if not search.eligible(doc, i):
            continue
        for kind, at, old, new in issues(line, variants, terms):
            key = digest(repr([i, line, at, old, new]).encode())[:20]
            if key in seen:
                continue
            count += 1
            if count > 500:
                raise ValueError("校正候補の多い文書は範囲を絞ってください。")
            yield dict(
                target=str(i),
                key=key,
                at=at,
                old=old,
                new=new,
                kind=kind,
                context=line[max(0, at - 10) : at] + f"【{old}】" + line[at + len(old) : at + len(old) + 10],
            )


def check(doc, target, text):
    indices = paragraph_range("1:" if target == "*" else target, len(doc.lines))
    plain = "\n".join(doc.lines[i] for i in indices)
    chars = sum(1 for _ in w.GRAPHEME.finditer(plain.replace("\n", "")))
    words = sum(1 for _ in WORDS.finditer(plain))
    seen = ignored(doc)
    rows = list(candidates(doc, indices, dictionary(text), seen))
    pages = doc.page_count
    label = "明示の区切り"
    try:
        pages = len(doc.paper("-")["pages"])
        label = "印刷プレビュー"
    except ValueError:
        label = "明示の区切り（自動組版は未確認）"
    source = (
        f"本文 {chars:,}文字・{words:,}語（和文1文字・英数字のまとまりを各1語）　全体 {pages}ページ・{label}\n"
    )
    source += f"候補 {len(rows)}件　無視した候補 {len(seen)}件。辞書・文字列の規則で調べます。構造のある段落は個別に確認してください。"
    return {
        "source": source,
        "characters": chars,
        "words": words,
        "pageCount": pages,
        "suggestions": rows,
        "ignored": len(seen),
    }


def apply(doc, target, text, opts):
    action = opts["action"]
    if action == "reset":
        custom_property(doc.pkg, IGNORED, "")
        return
    seen = ignored(doc)
    terms = dictionary(text)
    scope = opts.get("scope", "*")
    rows = candidates(doc, paragraph_range("1:" if scope == "*" else scope, len(doc.lines)), terms, seen)
    item = next((s for s in rows if s["key"] == opts["key"] and s["target"] == target), None)
    if not item:
        raise ValueError("候補を再確認してください。")
    if action == "ignore":
        if len(seen) >= 500:
            raise ValueError("無視した項目をいったん解除してください。")
        custom_property(doc.pkg, IGNORED, " ".join([*seen, item["key"]]))
    elif action == "apply":
        i = int(target)
        old, new = item["old"], item["new"]
        a = int(item["at"])
        b = a + len(old)
        w.boundary(doc.lines[i], a)
        w.boundary(doc.lines[i], b)
        parts = list(search.ranges(doc, [i], {}))
        doc.pkg.edit(doc.pkg.main)
        search.rewrite(doc, [i], parts, [r[1] for r in parts], [(a, b)], new)
    else:
        raise ValueError("修正する候補を選択してください。")


def accessibility(doc):
    lines = []
    last = 0
    for i, p in enumerate(doc.paragraphs, 1):
        level = doc.heading(p)
        if level:
            if level > last + 1:
                lines.append(f"段落{i}　見出し階層が{last}から{level}へ飛びます。")
            last = level
    for i, fig in enumerate(media.figures(doc), 1):
        props = media.get(fig, "docPr")
        if not props.get("descr", "").strip():
            lines.append(f"図{i}　代替テキストを入力してください。")
    for i, table in enumerate(doc.tables, 1):
        first = table.find("{*}tr")
        if first is None or not w.on(first.find("{*}trPr/{*}tblHeader")):
            lines.append(f"表{i}　先頭行に繰り返し見出しを設定してください。")
    return {
        "source": f"見出し順、図の代替テキスト、表見出しの確認 {len(lines)}件\n" + "\n".join(lines[:300]),
        "issues": len(lines),
    }
