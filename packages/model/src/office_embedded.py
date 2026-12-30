"""Wordグラフが参照する内部XLSXだけを、外側の展開予算の内側で検査する。"""

import re

from packages.model.src.office_opc import LIMITS, STRICT, C, R, guard, local, q

MIME = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
SVG = "image/svg+xml"
VECTOR = "http://www.w3.org/2000/svg"
ELEMENTS = set(
    "svg g path circle rect line ellipse polygon polyline title desc defs clipPath linearGradient radialGradient stop".split()
)
ATTRS = set(
    "id viewBox width height x y x1 y1 x2 y2 fill fill-rule fill-opacity stroke stroke-width stroke-linecap stroke-linejoin stroke-opacity opacity d points transform cx cy r rx ry offset stop-color gradientUnits version preserveAspectRatio".split()
)


def candidate(pkg, path, mime):
    return not pkg.xlsx and mime == MIME and bool(re.fullmatch(r"word/embeddings/[^/.\\]+\.xlsx", path, re.I))


def internal_chart(pkg, tree, n):
    return (
        not pkg.xlsx
        and tree.tag in {q(C, "chartSpace"), q(STRICT + "drawingml/chart", "chartSpace")}
        and n.getparent() == tree
    )


def references(pkg, name, tree):
    links = pkg.links.get(name, {})
    targets = set()
    for entry in tree.iter("{*}externalData"):
        rid = entry.get(q(pkg.namespaces["r"], "id"))
        kind, path = links.get(rid, ("", ""))
        if (
            not internal_chart(pkg, tree, entry)
            or kind != "package"
            or path not in pkg.embedded
            or path in targets
        ):
            pkg.warn(name, "外部データまたは重複した参照", "拒否")
            continue
        update = entry.find("{*}autoUpdate")
        if update is not None and update.get("val") not in {"0", "false"}:
            pkg.warn(name, "グラフの自動更新", "拒否", "自動更新を解除してください。")
        targets.add(path)
    return targets


def verify(pkg, package_type):
    seen = set()
    for name, tree in pkg.trees.items():
        for drawing in tree.iter("{*}relIds"):
            scope = pkg.links.get(name, {})
            for attribute, suffix in (("dm", "Data"), ("lo", "Layout"), ("qs", "QuickStyle"), ("cs", "Colors")):
                relation, path = scope.get(drawing.get(q(pkg.namespaces["r"], attribute)), ("", ""))
                if relation != "diagram" + suffix:
                    raise ValueError("SmartArtの関連部品を確認してください。")
                if attribute == "dm":
                    for ref in pkg.trees[path].iter("{*}dataModelExt"):
                        if scope.get(ref.get("relId"), ("",))[0] != "diagramDrawing":
                            raise ValueError("SmartArtの描画部品を確認してください。")
        if local(tree) == "chartSpace":
            seen.update(references(pkg, name, tree))
    size = sum(len(v) for v in pkg.files.values())
    parts = len(pkg.files)
    nodes = sum(pkg.elements.values())
    for path in pkg.embedded:
        owners = [
            (name, rid)
            for name, values in pkg.links.items()
            for rid, (kind, part) in values.items()
            if part == path
        ]
        if path not in seen or len(owners) != 1:
            pkg.warn(path, "グラフ以外の埋め込みファイル", "拒否")
            continue
        nested = package_type(pkg.files[path], "xlsx")
        guard(pkg.start)
        size += sum(len(v) for v in nested.files.values())
        parts += len(nested.files)
        nodes += sum(nested.elements.values())
        if size > LIMITS["expanded"] or parts > LIMITS["parts"] or nodes > LIMITS["nodes"]:
            raise ValueError("埋め込みデータを含む件数・展開量が上限を超えます。")
        if nested.locked or nested.unknown or nested.protected or nested.strict != pkg.strict:
            pkg.warn(path, "保護・外部接続または未確認の埋め込みブック", "拒否")
        else:
            pkg.warn(
                path,
                "グラフの内部XLSX",
                "変更せず保持",
                "権限を確認して元データを編集できます。配布時は除外します。",
            )
    pkg.expanded = size


def vet_vector(pkg, path, tree):
    for n in tree.iter("*"):
        if (
            n.tag != q(VECTOR, local(n))
            or local(n) not in ELEMENTS
            or any(
                (k not in ATTRS and (k, v) != ("overflow", "hidden")) or re.search(r"(?i)url|:|@|[\\;]", v)
                for k, v in n.attrib.items()
            )
        ):
            pkg.warn(path, "外部参照・実行要素または未検証のSVG", "拒否")
            return
    pkg.warn(path, "静的SVG", "変更せず保持", "埋め込み済みの代替画像を表示し、元のベクトル図は変更しません。")


def relation(pkg, source, uri, part):
    return (
        not pkg.xlsx
        and source in pkg.trees
        and local(pkg.trees[source]) == "chartSpace"
        and uri in {R + "/package", STRICT + "officeDocument/relationships/package"}
        and part in pkg.embedded
    )
