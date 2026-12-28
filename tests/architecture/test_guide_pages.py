"""実画面に由来する部品と閲覧専用HTMLの境界を確認する。"""

import json
from email.message import Message
from hashlib import sha256
from io import BytesIO
from pathlib import Path

from packages.tools.ci import guide_images
from packages.tools.ci import guide_pages as pages

SHA = "d" * 40
TARGET = [1, 1, 30, 30, 120, 40, 1, 2, 5, 3, 16, 1, 0]
CAPTION = [0, 2, 32, 33, 90, 24, 0, 0, 0, 3, 16, 1, 1]
NEAR = [0, 2, 10, 120, 180, 30, 0, 0, 0, 0, 12, 0, 0]


def fixture(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("GITHUB_RUN_ID", "102")
    monkeypatch.setenv("GITHUB_RUN_ATTEMPT", "2")
    pairs = {"search-light", "search-dark"}
    monkeypatch.setattr(pages, "PAGES", pairs)
    files = {f"{key}-{kind}.png" for key in pairs for kind in ("marked", "original")}
    monkeypatch.setattr(guide_images, "FILES", files)
    images = Path("site/guide-images")
    images.mkdir(parents=True)
    pages.SCENES.mkdir(parents=True)
    for name in files:
        (images / name).write_bytes(
            b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"
            + (320).to_bytes(4)
            + (192).to_bytes(4)
            + name.encode()
            + b"\x00\x00\x00\x00IEND\xaeB\x60\x82"
        )
    hashes = guide_images.manifest(images)
    for stem in pairs:
        scene = dict(
            id="search",
            mode=stem.split("-")[1],
            sha=SHA,
            run="102",
            attempt=2,
            width=320,
            height=192,
            original=hashes[stem + "-original.png"],
            marked=hashes[stem + "-marked.png"],
            rows=[TARGET, CAPTION, NEAR],
        )
        (pages.SCENES / (stem + ".json")).write_text(json.dumps(scene))
    return images, hashes


def test_guide_components(expected_error, tmp_path, monkeypatch):
    """実部品の座標・文言番号だけを許可し、操作不能な明暗の例に対象と隣を残して、危険属性や不可視の部品を拒否する。"""
    assert pages.PAGES == {f"{key}-{mode}" for key in guide_images.IDS for mode in ("light", "dark")}
    palette = pages.vocabulary()
    assert "検索" in palette["labels"] and "data:" not in palette["labels"]
    assert "brand-fill" in {color[0] for color in palette["colors"]}
    images, hashes = fixture(tmp_path, monkeypatch)
    content = {}
    for stem in pages.PAGES:
        html = pages.make_page(stem, pages.SCENES, images, hashes, SHA, palette).decode()
        content[stem] = html
        assert html.count(" id=") == html.count(" active") == 1
        assert '<main id="preview" inert' in html and 'class="text mask"' in html
        assert "pointer-events:none" in html and "3px solid #b42318" in html
        assert "default-src 'none'; base-uri 'none'; form-action 'none'" in html
        assert all(
            s not in html
            for s in ("<script", "<input", "<form", "<a ", "href=", "src=", "url(", "onclick", "tabindex")
        )
        assert hashes[stem + "-original.png"] in html and hashes[stem + "-marked.png"] in html
        assert f"color-scheme:{stem.split('-')[1]}" in html and palette["labels"][1] in html
    assert "--surface:#fff;" in content["search-light"] and "--surface:#182424;" in content["search-dark"]
    clean = json.loads((pages.SCENES / "search-dark.json").read_text())
    for rows in (None, [], [TARGET], [CAPTION, NEAR], [TARGET, TARGET, NEAR], [TARGET, [0, 0, *NEAR[2:]]]):
        with expected_error(ValueError, match="部品"):
            pages.render(clean | {"rows": rows}, palette)
    for broken in (
        {"onclick": "run()"},
        TARGET + ["sensitive"],
        [1, 0],
        [True, *TARGET[1:]],
        ["src", *TARGET[1:]],
        [0, -1, *TARGET[2:]],
    ):
        with expected_error(ValueError, match="未許可"):
            pages.render(clean | {"rows": [broken, NEAR]}, palette)
    for index, value in enumerate([2, 3, 300, 200, 0, 0, 999, 999, 999, 999, 0, 2, 99999]):
        invalid = TARGET.copy()
        invalid[index] = value
        with expected_error(ValueError, match="許可範囲"):
            pages.render(clean | {"rows": [invalid, NEAR]}, palette)
    for index, value in ((1, 2), (12, 1)):
        invalid = TARGET.copy()
        invalid[index] = value
        with expected_error(ValueError, match="許可範囲"):
            pages.render(clean | {"rows": [invalid, NEAR]}, palette)
    monkeypatch.setattr(pages, "ROOT", tmp_path)
    Path("public").mkdir()
    Path("public/ui.css").write_text("body {}")
    with expected_error(ValueError, match="配色"):
        pages.vocabulary()


def test_guide_page_sources(expected_error, tmp_path, monkeypatch):
    """通常ガイドの撮影元、テーマ、SHA、試行、原画・赤枠の対を拘束し、旧画面や欠測、秘密値の持ち込みを拒否する。"""
    images, hashes = fixture(tmp_path, monkeypatch)
    palette = pages.vocabulary()
    source = pages.SCENES / "search-dark.json"
    data = json.loads(source.read_text())
    for patch in (
        {"id": "login"},
        {"mode": "light"},
        {"sha": "0" * 40},
        {"run": "101"},
        {"attempt": 1},
        {"attempt": 2.0},
        {"width": 300},
        {"marked": hashes["search-light-marked.png"]},
        {"original": "a" * 64},
        {"onerror": "secret"},
        {"value": "private"},
    ):
        source.write_text(json.dumps(data | patch))
        with expected_error(ValueError, match="撮影元"):
            pages.make_page("search-dark", pages.SCENES, images, hashes, SHA, palette)
    source.write_text("{}")
    with expected_error(ValueError, match="撮影元"):
        pages.make_page("search-dark", pages.SCENES, images, hashes, SHA, palette)
    source.unlink()
    with expected_error(ValueError, match="撮影記録"):
        pages.make_page("search-dark", pages.SCENES, images, hashes, SHA, palette)
    with expected_error(ValueError, match="過不足"):
        pages.install(Path("site"), images, SHA)
    source.write_text(json.dumps(data))
    (images / "search-light-marked.png").unlink()
    with expected_error(ValueError, match="画像"):
        pages.install(Path("site"), images, SHA)
    assert (
        "packages.tools.ci.guide_pages packages/frontend/dist"
        in (pages.ROOT.parents[1] / ".github/workflows/check.yml").read_text()
    )


def test_guide_page_release(tmp_path, monkeypatch, capsys, expected_error):
    """配布したHTMLを全件読み戻し、旧SHA、別の画像、危険な要素の追記、異なる形式と余分なページを拒否する。"""
    fixture(tmp_path, monkeypatch)
    pages.main(["site", "--sha", SHA])
    folder = Path("site/guide-pages")
    actual = {p.stem: p.read_bytes() for p in folder.iterdir()}
    assert actual.keys() == pages.PAGES
    calls = []
    extra = b""
    media = "text/html"

    def get(url, timeout):
        calls.append((url, timeout))
        stem = url.rsplit("/", 1)[1].split(".")[0]
        result = BytesIO(actual[stem] + extra)
        result.headers = Message()
        result.headers["Content-Type"] = media
        return result

    monkeypatch.setattr(pages, "urlopen", get)
    portal = "https://example.invalid"
    pages.main(["site", "--portal", portal + "/", "--sha", SHA])
    assert json.loads(capsys.readouterr().out) == {k: sha256(v).hexdigest() for k, v in actual.items()}
    assert sorted(calls) == sorted((f"{portal}/guide-pages/{key}.html?sha={SHA}", 25) for key in actual)
    for payload, kind in ((b"<script>run()</script>", "text/html"), (b"", "text/plain")):
        extra, media = payload, kind
        with expected_error(ValueError, match="検証済み"):
            pages.public(Path("site"), portal, SHA)
    media = "text/html"
    with expected_error(ValueError, match="明暗"):
        pages.public(Path("site"), portal, "a" * 40)
    (folder / "search-light.html").write_bytes(actual["search-dark"])
    with expected_error(ValueError, match="明暗"):
        pages.public(Path("site"), portal, SHA)
    (folder / "extra.html").touch()
    with expected_error(ValueError, match="過不足"):
        pages.public(Path("site"), portal, SHA)
    assert (
        'packages.tools.ci.guide_pages packages/frontend/dist --portal "$portal" --sha "$GITHUB_SHA"'
        in (pages.ROOT.parents[1] / ".github/workflows/deploy.yml").read_text()
    )
