"""配布証跡の照合に渡す固定の最小データ。"""

import hashlib
import json
import struct
from pathlib import Path
from zlib import compress, crc32


def _png(width, height, fill=0):
    def chunk(kind, data):
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", crc32(kind + data))

    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 1, 0, 0, 0, 0))
        + chunk(b"IDAT", compress((b"\0" + bytes([fill]) * ((width + 7) // 8)) * height))
        + chunk(b"IEND", b"")
    )


def tablet_journey_evidence(directory: Path):
    from packages.tools.ci.provenance import TABLET_JOURNEY_IMAGES

    directory.mkdir()
    for i, name in enumerate(sorted(TABLET_JOURNEY_IMAGES)):
        (directory / name).write_bytes(_png(820, 1180 + i))
    return directory


def reader_panel_evidence(review: Path, source: str):
    directory = review / "reader-panel"
    directory.mkdir()
    rows = []
    for scene, width, height in (
        ("two-questions", 1440, 900),
        ("exact-second-section", 1440, 900),
        ("no-evidence", 1440, 900),
        ("deadline-keeps-question", 1440, 600),
        ("drawer-deadline-390", 390, 560),
        ("drawer-deadline-820", 820, 600),
        ("unavailable-other-document", 1440, 900),
        ("revoked-current-revision", 390, 844),
    ):
        image = _png(width, height)
        name = scene + ".png"
        (directory / name).write_bytes(image)
        rows.append(
            dict(
                name=scene,
                image=name,
                viewport=dict(width=width, height=height),
                sha256=hashlib.sha256(image).hexdigest(),
            )
        )
    path = directory / "manifest.json"
    path.write_text(
        json.dumps(
            dict(
                base=source,
                overlaySha256=hashlib.sha256(b"").hexdigest(),
                browser="Chromium 141.0.7390.37",
                evidence=rows,
            )
        ),
        encoding="utf-8",
    )
    return directory


def demo_review_evidence(directory: Path, source: str):
    from packages.tools.ci.provenance import DEMO_SHA, demo_inventory, demo_viewport

    directory.mkdir(parents=True, exist_ok=True)
    refs, captures, _ = demo_inventory()

    def image(file, width, height, capture):
        data = _png(width, height + 12 if capture == "full-page" else height)
        (directory / file).write_bytes(data)
        return dict(
            file=file,
            viewport=dict(width=width, height=height),
            capture=capture,
            sha256=hashlib.sha256(data).hexdigest(),
        )

    scenes = {key: dict(second=n, **image(file, 1920, 1080, "video-frame")) for key, (n, file) in refs.items()}
    rows = [
        dict(
            scene=scene,
            device=device,
            condition=condition,
            **image(file, *demo_viewport(scene, device), "full-page" if scene == "editor" else "viewport"),
        )
        for scene, device, file, condition in sorted(captures)
    ]
    (directory / "index.html").write_text("<!doctype html>画面比較", encoding="utf-8")
    (directory / "manifest.json").write_text(
        json.dumps(dict(source=source, demo=dict(sha=DEMO_SHA, scenes=scenes), captured=rows)),
        encoding="utf-8",
    )
    reader_panel_evidence(directory, source)
    return directory


def native_guide_evidence(directory, checkout=Path(".")):
    """構造検査の合成画像。実ブラウザー画像と混同しない。"""
    from hashlib import sha256

    from packages.tools.ci.native_guide_index import CAPTURE, MAP, hashes, names

    directory.mkdir(parents=True)
    originals = sorted(name for name in names(checkout) if name.endswith("-original.png"))
    for index, filename in enumerate(originals):
        width, height = 390 + index, 100
        (directory / filename).write_bytes(_png(width, height, 0))
        (directory / filename.replace("-original.png", "-marked.png")).write_bytes(_png(width, height, 1))
    return {
        "guide_map": sha256((checkout / MAP).read_bytes()).hexdigest(),
        "guide_capture": sha256((checkout / CAPTURE).read_bytes()).hexdigest(),
        "guide_images": hashes(directory, checkout),
    }
