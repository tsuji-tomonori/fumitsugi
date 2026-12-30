"""合成操作の撮影・検査から独立配布までを検証する。"""

import copy
import hashlib
import json
import sqlite3
from pathlib import Path
from unittest.mock import Mock

import yaml

from packages.tools.ci import video
from packages.tools.ci import video_codec as codec
from packages.tools.ci import video_manifest as media

SOURCE = dict(sha="a" * 40, repository="test/local", run="11", attempt=2, pr="17", event="pull_request")
PNG = bytes.fromhex("89504e470d0a1a0a0000000d4948445200000500000003c0")
DOC, OLD, NEW = "e" * 32, "d" * 32, "f" * 32


def setup(root, branch, source=SOURCE):
    accept = branch == "approve"
    session = ("1" if accept else "2") * 32
    (root / "plan.json").write_text(json.dumps(media.script(branch) | dict(source=source, session=session)))
    (root / "checks.json").write_text(json.dumps(media.CHECKS))
    public = NEW if accept else OLD
    with sqlite3.connect(root / "local.sqlite") as db:
        db.execute("CREATE TABLE entries(kind TEXT,payload TEXT)")

        def add(entry, **values):
            db.execute("INSERT INTO entries VALUES (?,?)", (entry, json.dumps(values)))

        add("doc", id=DOC, owner="writer", sequence=5, latest=NEW, draft=None, published=public)
        add("rev", id=OLD, author="writer", number=2, status="公開済み", document=DOC)
        add(
            "rev",
            id=NEW,
            author="writer",
            number=4,
            comparison_base=OLD,
            document=DOC,
            votes=["reviewer"] if accept else [],
            rejected_by=None if accept else "reviewer",
            status="公開済み" if accept else "差戻し",
        )
        events = [
            ("保存", OLD, "writer"),
            ("公開", OLD, "writer"),
            ("保存", NEW, "writer"),
            ("作業版閲覧", NEW, "reviewer"),
            ("承認" if accept else "差戻し", NEW, "reviewer"),
            ("閲覧", public, "reader"),
        ]
        if accept:
            events.append(("公開", NEW, "reviewer"))
        for kind, key, user in events:
            add("audit", kind=kind, document=DOC, actor=user, revision=key)

    def image(i):
        name = f"{i:02}.png"
        data = PNG + bytes([i])
        (root / name).write_bytes(data)
        return dict(
            file=name,
            digest=hashlib.sha256(data).hexdigest(),
            time=10 * i + 2,
            scroll=[0, i],
            viewport=[1280, 760],
            scale=1,
            target=None if i % 2 and i >= 5 else [100, 50, 150, 80],
        )

    def stamp(value):
        return hashlib.sha256((session + ":" + value).encode()).hexdigest()

    rows = []
    details = [
        (None, None, None),
        (None, None, None),
        (OLD, None, 2),
        (OLD, NEW, 4),
        (public, None, 5),
        (public, None, 4 if accept else 2),
    ]
    for i, (published, request, sequence) in enumerate(details):
        rows.append(
            dict(
                role=["editor", "editor", "editor", "editor", "review", "reader"][i],
                kind="click" if i else "fill",
                checked=True,
                step=i,
                session=session,
                source=source,
                document=stamp(DOC),
                sequence=sequence,
                published=stamp(published) if published else None,
                request=stamp(request) if request else None,
                before=image(2 * i),
                time=20 * i + 5,
                after=image(2 * i + 1),
            )
        )
    (root / "steps.json").write_text(json.dumps(rows))
    return media.capture(root, branch, source, session, 1, 130, 1800000000000000)


def test_tutorial_privacy(tmp_path, expected_error, monkeypatch, capsys):
    """撮影担当者は隔離した新規合成環境でのみ素材を作成でき、禁止入力や異常の後に素材が残らない。"""
    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text())["jobs"]
    assert "tutorial" in jobs["reports"]["needs"]
    steps = jobs["tutorial"]["steps"]
    [run] = [s["run"] for s in steps if "netns exec" in s.get("run", "")]
    assert 'ip -n "$network" link set lo up' in run and "env -i" in run and "RECORD_BROWSER" not in run
    assert "WIKI_DB" not in run and "DSQL" not in run and "AWS_" not in run
    [artifact] = [s["with"] for s in steps if s.get("id") == "films"]
    assert artifact["path"] == "${{ runner.temp }}/tutorials/" and "VERIFIED_COMMIT" in artifact["name"]
    [proof] = [s["with"] for s in steps if s.get("id") == "upload"]
    assert proof["path"] == "build/evidence/tutorial-proof.json"
    assert "tutorial" not in str(jobs["distribution-capture"])
    from packages.tools.ci.artifact_source import report_sources

    assert any(s.get("env", {}).get("TUTORIAL_PRODUCER_REQUIRED") == "1" for s in jobs["reports"]["steps"])
    outputs = {
        name: {"result": "success", "outputs": {"artifact": str(i), "digest": f"{i:064x}", "attempt": "1"}}
        for i, name in enumerate(
            ("architecture", "references", "scale", "acceptance", "distribution", "replay", "tutorial"), 1
        )
    }
    origin = report_sources(outputs, 1, require_tutorial=True)
    assert set(origin["jobs"]) == {"acceptance", "distribution", "scale"}
    assert origin["tutorial"] == outputs["tutorial"]["outputs"]
    with expected_error(ValueError, match="動画の過去試行"):
        report_sources(outputs, 2, require_tutorial=True)
    outputs["tutorial"]["outputs"]["artifact"] = "1"
    with expected_error(ValueError, match="重複"):
        report_sources(outputs, 1, require_tutorial=True)
    del outputs["tutorial"]
    with expected_error(ValueError, match="動画の生成元"):
        report_sources(outputs, 1, require_tutorial=True)
    monkeypatch.setenv("AWS_SESSION_TOKEN", "boundary-canary")
    monkeypatch.setenv("WIKI_DB", "outside")
    monkeypatch.setenv("PLAYWRIGHT_BROWSERS_PATH", "/local")
    monkeypatch.setenv("NODE_PATH", "/local")
    monkeypatch.setattr(video.shutil, "which", lambda name: "/bin/node")

    def forbidden(cmd, **options):
        assert set(options["env"]) == {"HOME", "TMPDIR", "LANG", "PATH"}
        assert Path(cmd[3]) == Path(options["env"]["HOME"])
        assert options["capture_output"]
        (Path(cmd[3]) / "leak.png").write_text("boundary-canary")
        return Mock(returncode=1, stderr=b"boundary-canary")

    monkeypatch.setattr(video.subprocess, "run", forbidden)
    dest = tmp_path / "fail"
    with expected_error(ValueError, match="照合"):
        video.generate(dest, SOURCE)
    assert list(tmp_path.iterdir()) == []
    assert "boundary-canary" not in str(capsys.readouterr())
    dest.mkdir()
    with expected_error(ValueError, match="照合"):
        video.generate(dest, SOURCE)
    assert dest.is_dir()
    with expected_error(ValueError, match="照合"):
        video.generate(Path("build/evidence/tutorial"), SOURCE)
    with expected_error(ValueError, match="分岐"):
        media.script("https://forbidden.invalid/")
    with monkeypatch.context() as patch:
        patch.setattr(media, "GUIDES", {"QA": [("x", "title", "account@example.invalid。")]})
        with expected_error(ValueError, match="字幕"):
            media.script("approve")
    private = tmp_path / "only"
    private.mkdir()
    record = setup(private, "approve")
    assert record["checks"] == [
        "external",
        "production",
        "session",
        "role",
        "unknown",
        "secret",
        "qr",
        "mfa",
        "link",
        "value",
        "office-input",
        "office-pending",
        "offline",
    ]
    monkeypatch.setattr(video.secrets, "token_hex", lambda size: "1" * 32)
    monkeypatch.setattr(video, "clock", Mock(side_effect=[1, 130]))
    monkeypatch.setattr(video.subprocess, "run", Mock(return_value=Mock(returncode=0, stdout=b"")))
    actual = video.operate(private, "approve", SOURCE)
    assert actual["identity"] == record["identity"]
    monkeypatch.setattr(codec, "target_pixels", lambda root, step: None)
    monkeypatch.setattr(codec.screen_privacy, "inspect", lambda p: p.name == "11.png")
    with expected_error(ValueError, match="照合"):
        codec.encode(private, record, SOURCE)
    assert not (private / "film.mp4").exists()


def test_tutorial_manifest(tmp_path, expected_error, monkeypatch):
    """検証者は全手順の時刻、位置、原本、役割と同じ文書・申請世代・公開結果を独立して照合できる。"""
    record = setup(tmp_path, "return")
    assert [r["role"] for r in record["steps"]] == ["editor"] * 4 + ["review", "reader"]
    assert record["steps"][3]["request"] == record["identity"][2]
    assert record["steps"][5]["published"] == record["identity"][1]
    assert [r["guide"] for r in record["scenes"]] == [
        "title",
        "preview",
        "100-publish-confirm",
        "preview",
        "approval",
        "notices",
    ]
    assert [r["sequence"] for r in record["steps"]] == [None, None, 2, 4, 5, 2]
    assert media.validate(record, "return", SOURCE, tmp_path) == record
    for mutation in (
        lambda d: d["steps"].reverse(),
        lambda d: d["steps"].pop(),
        lambda d: d["steps"].append(d["steps"][1]),
        lambda d: d["steps"][4].update(checked=False),
        lambda d: d["checks"].pop(),
        lambda d: d.update(skip=True),
        lambda d: d["steps"][0].update(checked="skipped"),
        lambda d: d["steps"][1].update(time=10),
        lambda d: d["steps"][2]["before"].update(target=None),
        lambda d: d["steps"][0]["before"].update(target=[1200, 50, 90, 20]),
        lambda d: d["steps"][4]["before"].update(scale=2),
        lambda d: d["steps"][4]["after"].update(scroll=[0, -2]),
        lambda d: d["steps"][1]["after"].update(digest="d" * 64),
        lambda d: d["steps"][0]["before"].update(file="../00.png"),
        lambda d: d["steps"][3].update(request=d["identity"][1]),
        lambda d: d["steps"][5].update(published=d["identity"][2]),
        lambda d: d["steps"][5].update(document=d["identity"][2]),
        lambda d: d["steps"][4].update(sequence=3),
        lambda d: d["steps"][4].update(role="editor"),
        lambda d: d["scenes"][1].update(caption="誤った字幕"),
        lambda d: d["steps"][0].update(source=SOURCE | {"attempt": 1}),
        lambda d: d.update(finished=30),
    ):
        broken = copy.deepcopy(record)
        mutation(broken)
        with expected_error(ValueError, match="照合"):
            media.validate(broken, "return", SOURCE, tmp_path)
    for name in ("run", "attempt", "sha", "pr"):
        with expected_error(ValueError, match="照合"):
            media.validate(record, "return", SOURCE | {name: "old"})
    with sqlite3.connect(tmp_path / "local.sqlite") as db:
        db.execute("DELETE FROM entries WHERE kind='audit' AND json_extract(payload,'$.kind')='閲覧'")
        with expected_error(ValueError, match="照合"):
            media.business(db, "return", record["session"])
    (tmp_path / "00.png").write_bytes(PNG + b"modified")
    with expected_error(ValueError, match="照合"):
        media.validate(record, "return", SOURCE, tmp_path)
    monkeypatch.setattr(video, "identity", lambda: {"sha": SOURCE["sha"]})
    monkeypatch.setattr(video, "attempt", lambda: 2)
    assert len(video.stamp()["programs"]) == len(video.PROGRAMS)


def test_tutorial_decode(tmp_path, monkeypatch, expected_error):
    """閲覧者は同じ版で照合した二分岐の動画を取得でき、字幕のずれ・復号異常・別原本を検出できる。"""
    dest = tmp_path / "movies"
    monkeypatch.setattr(video, "stamp", lambda: SOURCE)
    monkeypatch.setattr(video, "operate", setup)
    monkeypatch.setattr(codec.screen_privacy, "inspect", lambda p: False)
    target = bytearray(1280 * 960 * 3)
    for x, y in [(97, 90), (252, 90), (175, 47), (175, 132)]:
        pos = ((y + 72) * 1280 + x) * 3
        target[pos : pos + 3] = bytes((244, 49, 75))
    mode = ["success"]

    def respond(cmd, *, cwd, **options):
        if "rawvideo" in cmd:
            return Mock(stdout=target if mode[0] != "target" else bytes(len(target)))
        body = ""
        if cmd[0] == "ffprobe":
            body = json.dumps(
                dict(
                    format=dict(duration="30.000000"),
                    streams=[
                        dict(
                            codec_name="h264",
                            pix_fmt="yuv420p",
                            width=1280,
                            height=960,
                            avg_frame_rate="25/1",
                            nb_frames="750",
                            duration="30.000000",
                        ),
                        dict(codec_name="mov_text", tags=dict(language="jpn")),
                    ],
                )
            )
        elif "srt" in cmd:
            body = (cwd / "guide.srt").read_text()
            if mode[0] == "shift":
                body = body.replace("00:00:05", "00:00:06")
        elif "-filter_complex" in cmd:
            rows = [f"n:{i + 1} psnr_avg:48.1" for i in range(750)]
            if mode[0] == "decode":
                rows.pop()
            (cwd / "quality.txt").write_text("\n".join(rows))
        else:
            (cwd / "film.mp4").write_bytes(cwd.name.encode())
        return Mock(stdout=body, returncode=int(mode[0] == "reject"))

    monkeypatch.setattr(codec.subprocess, "run", respond)
    for why in ("target", "shift", "decode", "reject"):
        mode[0] = why
        with expected_error(ValueError):
            video.generate(dest, SOURCE)
        assert list(tmp_path.iterdir()) == []
    mode[0] = "success"
    video.generate(dest, SOURCE)
    assert {p.name for p in dest.iterdir()} == {"approve.mp4", "return.mp4", "manifest.json"}
    assert "00:00:25,000 --> 00:00:30,000" in codec.subtitles("approve")
    assert codec.subtitles("approve") != codec.subtitles("return")
    parent = tmp_path / "work"
    parent.mkdir()
    monkeypatch.chdir(parent)
    video.main([str(dest), "--readback"])
    out = Path("build/evidence")
    path = out / video.REPORT
    assert "caption" not in path.read_text().replace('"caption":', "")
    assert not any(out.rglob("*.mp4")) and not any(out.rglob("*.png"))
    video.main([str(path), "--check-attempt", "2"])
    checked = video.check(path, 2)
    assert [r["film"]["frames"] for r in checked.values()] == [750, 750]
    with expected_error(ValueError, match="照合"):
        video.check(path, 1)
    graph = dict(
        source=SOURCE,
        observations={
            f"tests/architecture/test_tutorial.py::test_tutorial_{n}": {}
            for n in ("privacy", "manifest", "decode")
        },
    )
    video.write(out, graph)
    assert "48.1" in (out / "tutorial.md").read_text()
    (dest / "return.mp4").write_bytes(b"altered")
    with expected_error(ValueError, match="照合"):
        video.readback(dest, out, SOURCE)
    with expected_error(ValueError, match="照合"):
        video.main([str(dest)])
    broken = copy.deepcopy(checked)
    broken["approve"]["film"]["sha256"] = "c" * 64
    with expected_error(ValueError, match="照合"):
        video.validate(broken, SOURCE)
    assert codec.subtitles("return").count("-->") == 6
