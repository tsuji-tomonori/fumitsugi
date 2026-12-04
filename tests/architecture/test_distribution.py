"""配布用ソースの収録範囲と日本語モデルの固定を検証する。"""

import re
import shutil
from pathlib import Path

from packages.tools import build_encoder, build_lambda

ROOT = Path(__file__).resolve().parents[2]


def test_lambda_sources(tmp_path, monkeypatch):
    """業務Lambdaは実行する4パッケージの全モジュールを同じ階層で配布する。"""
    packages = ("agent", "backend", "database", "model")
    monkeypatch.chdir(tmp_path)
    for package in packages:
        source = Path("packages") / package / "src"
        shutil.copytree(ROOT / source, source)
    monkeypatch.setattr(build_lambda.subprocess, "run", lambda *args, **kwargs: None)
    build_lambda.build()
    expected = {p for p in Path("packages").rglob("*.py")}
    staged = Path("build/lambda")
    assert {p.relative_to(staged) for p in (staged / "packages").rglob("*.py")} == expected
    assert (staged / "packages/agent/src/candidates.py").is_file()
    assert not list(staged.rglob("*.onnx")) and not (staged / "packages/model/encoder").exists()
    for path in expected:
        assert (staged / path).read_bytes() == path.read_bytes(), path


def test_encoder_assets():
    """エンコーダーは固定したリビジョンのモデルと語彙を配布し、重みのハッシュを照合できる。"""
    assets = build_encoder.ASSETS
    assert len({target for _, _, _, target, _ in assets}) == len(assets)
    assert {"model.onnx", "tokenizer.json"} <= {target for _, _, _, target, _ in assets}
    for repo, revision, filename, target, digest in assets:
        assert re.fullmatch(r"[0-9a-f]{7,40}", revision), (repo, filename)
        if target.endswith(".onnx"):
            assert re.fullmatch(r"[0-9a-f]{64}", digest or ""), target
