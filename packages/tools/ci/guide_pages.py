"""実画面の配置と配布元にある定型ラベルだけで、閲覧専用の操作例を組み立てる。"""

import argparse
import ast
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

from packages.tools.ci.guide_images import IDS, manifest, png_dimensions

ROOT = Path(__file__).resolve().parents[3] / "packages/frontend"
MODES = ("light", "dark")
PAGES = {f"{key}-{mode}" for key in IDS for mode in MODES}
SCENES = Path("build/guide-scenes")
CSP = "default-src 'none'; base-uri 'none'; form-action 'none'; style-src 'unsafe-inline'"


def vocabulary():
    """画面の静的な日本語と配色を番号にし、任意のDOM文字列を受け付けない。"""
    words = {
        node.value
        for path in (ROOT / "src/web_app").rglob("*.py")
        for node in ast.walk(ast.parse(path.read_text()))
        if isinstance(node, ast.Constant)
        and isinstance(node.value, str)
        and re.fullmatch(r"[ぁ-んァ-ヶ一-龠々ー、。・「」　（）]{1,40}", node.value)
    }
    css = (ROOT / "public/ui.css").read_text()
    colors = re.findall(r"--([a-z-]+): light-dark\((#[0-9a-f]{3,6}), (#[0-9a-f]{3,6})\);", css)
    if not words or not {"page", "surface", "ink", "brand-fill", "line"} <= {row[0] for row in colors}:
        raise ValueError("操作例に必要な配色・定型文がありません。")
    return {"labels": ["", *sorted(words)], "colors": colors}


def check_row(row, width, height, palette):
    if type(row) is not list or len(row) != 13 or any(type(n) is not int or n < 0 for n in row):
        raise ValueError("操作例の部品に未許可の属性があります。")
    active, kind, x, y, w, h, fill, line, radius, ink, size, weight, label = row
    if (
        not w
        or not h
        or x + w > width
        or y + h > height
        or kind > 2
        or active > 1
        or (kind == 2 and active)
        or weight > 1
        or radius > 128
        or not 1 <= size <= 128
        or max(fill, line, ink) > len(palette["colors"])
        or label >= len(palette["labels"])
        or (kind != 2 and label)
    ):
        raise ValueError("操作例の部品が画面外か許可範囲外です。")


def component(row, palette):
    active, kind, x, y, w, h, fill, line, radius, ink, size, weight, label = row
    classes = ("panel", "control", "text")[kind]
    if active:
        classes += " active"
    text = palette["labels"][label]
    if kind == 2 and not text:
        classes += " mask"
    style = f"left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{radius}px"
    if fill:
        style += f";background:var(--c{fill})"
    if line:
        style += f";border:1px solid var(--c{line})"
    if kind == 2:
        style += f";font-size:{size}px;font-weight:{700 if weight else 400};line-height:{h}px"
        if ink:
            style += f";color:var(--c{ink})"
    return f'<div class="{classes}" style="{style}">{text}</div>'


def render(scene, palette):
    rows = scene["rows"]
    width, height = scene["width"], scene["height"]
    if type(rows) is not list or not 2 <= len(rows) <= 60000:
        raise ValueError("操作例の部品数が不正です。")
    for row in rows:
        check_row(row, width, height, palette)
    targets = [row for row in rows if row[0]]
    if len(targets) != 1 or not any(not row[0] and row[1] for row in rows):
        raise ValueError("操作対象または周辺部品の欠落・重複があります。")
    x, y, w, h = targets[0][2:6]
    mode = scene["mode"]
    colors = "".join(
        f"--{key}:{light if mode == 'light' else dark};--c{i}:var(--{key});"
        for i, (key, light, dark) in enumerate(palette["colors"], 1)
    )
    style = f"""
:root{{{colors}color-scheme:{mode};background:var(--page);color:var(--ink);font-family:system-ui,sans-serif}}
body{{margin:0}}
main{{position:relative;width:{width}px;height:{height}px;overflow:hidden;pointer-events:none;user-select:none}}
div{{position:absolute;overflow:hidden;white-space:nowrap;box-sizing:border-box}}
.mask::after{{content:"";display:block;height:45%;margin-top:0;position:relative;top:28%;background:currentColor;opacity:.18;border-radius:.2em}}
.control{{box-shadow:inset 0 0 0 1px var(--line)}}
.active::after{{content:"";position:absolute;inset:0;border:3px solid #b42318;border-radius:inherit}}
.active{{outline:3px solid #b42318;outline-offset:-3px}}
main::after{{content:"";position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;box-sizing:border-box;border:3px solid #b42318}}
body:has(:target){{overflow:hidden}}
main:target{{position:absolute;top:50%;left:50%;transform-origin:0 0;
transform:scale(min(1,calc(100vw / {w + 64}px),calc(100vh / {h + 64}px))) translate(-{x + w / 2}px,-{y + h / 2}px)}}
"""
    pieces = "".join(component(row, palette) for row in rows)
    return (
        f'<!doctype html><html lang="ja"><head><meta charset="utf-8">'
        f'<meta http-equiv="Content-Security-Policy" content="{CSP}">'
        f'<meta name="referrer" content="no-referrer"><title>操作例（閲覧専用）</title>'
        f'<style>{style}</style></head><body><main id="preview" inert data-mode="{mode}" '
        f'data-sha="{scene["sha"]}" data-source="{scene["original"]}" data-marked="{scene["marked"]}">'
        f"{pieces}</main></body></html>\n"
    ).encode()


def make_page(stem, folder, images, hashes, sha, palette):
    path = folder / (stem + ".json")
    if path.is_symlink() or not path.is_file():
        raise ValueError("操作例の撮影記録がありません。")
    scene = json.loads(path.read_text())
    key, mode = stem.rsplit("-", 1)
    image = stem + "-original.png"
    width, height = png_dimensions(images / image)
    expected = {
        "id": key,
        "mode": mode,
        "width": width,
        "height": height,
        "sha": sha,
        "run": os.environ["GITHUB_RUN_ID"],
        "attempt": int(os.environ["GITHUB_RUN_ATTEMPT"]),
        "original": hashes[image],
        "marked": hashes[stem + "-marked.png"],
    }
    if (
        type(scene) is not dict
        or json.dumps({k: v for k, v in scene.items() if k != "rows"}, sort_keys=True)
        != json.dumps(expected, sort_keys=True)
        or "rows" not in scene
    ):
        raise ValueError(f"操作例と画像の撮影元・版・明暗・属性が異なります。{stem}")
    return render(scene, palette)


def install(site, images, sha, scenes=SCENES):
    from packages.tools.ci.release import marker

    marker(sha)
    hashes = manifest(images)
    if scenes.is_symlink() or {p.name for p in scenes.iterdir()} != {stem + ".json" for stem in PAGES}:
        raise ValueError("操作例の撮影記録に過不足があります。")
    palette = vocabulary()
    target = site / "guide-pages"
    target.mkdir()
    for stem in sorted(PAGES):
        content = make_page(stem, scenes, images, hashes, sha, palette)
        (target / (stem + ".html")).write_bytes(content)


def public(site, portal, sha):
    from packages.tools.ci.release import marker

    marker(sha)
    folder = site / "guide-pages"
    if folder.is_symlink() or {p.name for p in folder.iterdir()} != {stem + ".html" for stem in PAGES}:
        raise ValueError("操作例の配布資材に過不足があります。")

    def check(stem):
        path = folder / (stem + ".html")
        content = path.read_bytes()
        if (
            path.is_symlink()
            or f'data-sha="{sha}"'.encode() not in content
            or f'data-mode="{stem.rsplit("-", 1)[1]}"'.encode() not in content
        ):
            raise ValueError("操作例の版・明暗が一致しません。")
        with urlopen(f"{portal.rstrip('/')}/guide-pages/{path.name}?sha={sha}", timeout=25) as response:
            if response.headers.get_content_type() != "text/html" or response.read() != content:
                raise ValueError(f"配備した操作例が検証済みのHTMLと異なります。{stem}")
        return sha256(content).hexdigest()

    with ThreadPoolExecutor(max_workers=6) as pool:
        return dict(zip(sorted(PAGES), pool.map(check, sorted(PAGES)), strict=True))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("site", type=Path)
    parser.add_argument("--sha", required=True)
    parser.add_argument("--portal")
    args = parser.parse_args(argv)
    if args.portal:
        print(json.dumps(public(args.site, args.portal, args.sha), sort_keys=True))
    else:
        install(args.site, args.site / "guide-images", args.sha)


if __name__ == "__main__":
    main()
