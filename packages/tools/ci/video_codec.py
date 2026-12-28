"""許可済みの静止画だけを連結し、復号した全フレームと字幕を再照合する。"""

import hashlib
import json
import math
import subprocess

from packages.tools.ci import screen_privacy
from packages.tools.ci.video_manifest import require, script, validate


def subtitles(branch):
    def clock(t):
        return f"00:00:{t:02},000"

    return "".join(
        f"{i + 1}\n{clock(5 * i)} --> {clock(5 * i + 5)}\n{scene['heading']}　{scene['caption']}\n\n"
        for i, scene in enumerate(script(branch)["scenes"])
    )


def command(root, *args):
    proc = subprocess.run(args, cwd=root, text=True, capture_output=True, timeout=180)
    if proc.returncode:
        raise ValueError("動画の処理に失敗しました。")
    return proc.stdout


def ffmpeg(root, *args):
    return command(root, "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-threads", "2", *args)


def decode(root, branch):
    body = json.loads(
        command(root, "ffprobe", "-loglevel", "error", "-of", "json", "-show_streams", "-show_format", "film.mp4")
    )
    video, sub = body["streams"]
    require(body["format"]["duration"] == "30.000000")
    require(
        [video[k] for k in ("codec_name", "pix_fmt", "width", "height", "avg_frame_rate", "nb_frames", "duration")]
        == ["h264", "yuv420p", 1280, 960, "25/1", "750", "30.000000"]
    )
    require(sub["codec_name"] == "mov_text" and sub["tags"]["language"] == "jpn")
    require(ffmpeg(root, "-i", "film.mp4", "-map", "0:s:0", "-f", "srt", "-").strip() == subtitles(branch).strip())
    ffmpeg(
        root,
        "-i",
        "film.mp4",
        "-f",
        "concat",
        "-safe",
        "1",
        "-i",
        "scenes.txt",
        "-filter_complex_threads",
        "2",
        "-filter_complex",
        "[1:v]fps=25,format=yuv420p[ref];[0:v][ref]psnr=stats_file=quality.txt:shortest=1",
        "-an",
        "-sn",
        "-f",
        "null",
        "-",
    )
    scores = []
    for number, line in enumerate((root / "quality.txt").read_text().splitlines(), 1):
        row = dict(item.split(":", 1) for item in line.split())
        require(int(row["n"]) == number)
        scores.append(float(row["psnr_avg"]))
    require(len(scores) == 750 and all(math.isfinite(n) and n >= 35 for n in scores))
    return round(min(scores), 2)


def target_pixels(root, row):
    picture = subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-i",
            row["file"],
            "-threads",
            "1",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ],
        cwd=root,
        capture_output=True,
        timeout=30,
        check=True,
    ).stdout
    require(len(picture) == 1280 * 960 * 3)
    x, y, w, h = row["target"]
    for cx, cy in [(x - 3, y + h // 2), (x + w + 2, y + h // 2), (x + w // 2, y - 3), (x + w // 2, y + h + 2)]:
        pos = ((cy + 72) * 1280 + cx) * 3
        require(picture[pos : pos + 3] == bytes((244, 49, 75)))


def encode(root, record, source):
    branch = record["branch"]
    validate(record, branch, source, root)
    for step in record["steps"]:
        target_pixels(root, step["before"])
    for i in range(12):
        require(not screen_privacy.inspect(root / f"{i:02}.png"))
    parts = "".join(f"file '{i:02}.png'\nduration {2 + i % 2}\n" for i in range(12))
    (root / "scenes.txt").write_text(parts + "file '11.png'\n")
    captions = subtitles(branch)
    (root / "guide.srt").write_text(captions)
    ffmpeg(
        root,
        "-f",
        "concat",
        "-safe",
        "1",
        "-i",
        "scenes.txt",
        "-i",
        "guide.srt",
        "-map",
        "0:v:0",
        "-map",
        "1:s:0",
        "-map_metadata",
        "-1",
        "-c:v",
        "libx264",
        "-threads",
        "2",
        "-preset",
        "veryfast",
        "-crf",
        "13",
        "-pix_fmt",
        "yuv420p",
        "-vf",
        "fps=25",
        "-t",
        "30",
        "-c:s",
        "mov_text",
        "-metadata:s:s:0",
        "language=jpn",
        "-movflags",
        "+faststart",
        "film.mp4",
    )
    minimum = decode(root, branch)
    validate(record, branch, source, root)
    return dict(
        sha256=hashlib.sha256((root / "film.mp4").read_bytes()).hexdigest(),
        caption=hashlib.sha256(captions.encode()).hexdigest(),
        frames=750,
        min_psnr=minimum,
    )
