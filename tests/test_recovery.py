"""隔離復元点の転送中断と再試行を確認する。"""

import shutil

from packages.database.src.objects import Objects
from packages.database.src.store import transaction
from packages.tools.testing import recovery


def test_recovery_copy_retry(tmp_path, monkeypatch, expected_error):
    """転送の中断・転送後の不一致・復元点自身への上書きを拒否し、同じ復元点から実DBと原本を再復元できる。"""
    for key in ("DSQL_HOST", "BODY_BUCKET", "QUEUE_URL"):
        monkeypatch.delenv(key, raising=False)
    source = tmp_path / "checkpoint"
    source.mkdir()
    payload = {
        "sections": [{"heading": "復旧", "text": "承認済み"}],
        "attachments": [{"name": "a", "data": "YWJj"}],
    }
    grant = {"id": "grant", "document": "doc", "generation": 4, "status": "取消済み"}

    with monkeypatch.context() as env:
        env.setenv("WIKI_DB", str(source / "db"))
        env.setenv("WIKI_OBJECTS", str(source / "objects"))
        with transaction(True) as db:
            db.put("access", grant)
            Objects().save("r1", payload)
    manifest = recovery.inventory(source)
    assert set(manifest) == {"db", "objects/r1"} and all(len(value) == 64 for value in manifest.values())
    destination = tmp_path / "retry"
    copytree = shutil.copytree

    def interrupted(src, dst, **_):
        shutil.copyfile(src / "db", dst / "db")
        raise OSError("転送途中")

    with monkeypatch.context() as env:
        env.setattr(recovery.shutil, "copytree", interrupted)
        with expected_error(OSError, match="転送途中"):
            recovery.restore_point(source, destination, manifest)
    assert not destination.exists(), "[recovery-copy-cleanup] 中断した隔離先を残さない"
    assert recovery.inventory(source) == manifest

    def corrupted(src, dst, *args, **kwargs):
        result = copytree(src, dst, *args, **kwargs)
        if dst == destination:
            (dst / "objects/r1").write_bytes(b"corrupted")
        return result

    with monkeypatch.context() as env:
        env.setattr(recovery.shutil, "copytree", corrupted)
        with expected_error(ValueError, match="ハッシュ"):
            recovery.restore_point(source, destination, manifest)
    assert not destination.exists() and recovery.inventory(source) == manifest
    with expected_error(ValueError, match="復元点の内部"):
        recovery.restore_point(source, source / "nested", manifest)
    assert recovery.inventory(source) == manifest
    occupied = tmp_path / "existing"
    occupied.mkdir()
    with expected_error(ValueError, match="既に"):
        recovery.restore_point(source, occupied, manifest)
    assert occupied.is_dir() and not list(occupied.iterdir())
    external = tmp_path / "external"
    external.write_bytes(b"must not be touched")
    link = source / "link"
    link.symlink_to(external)
    with expected_error(ValueError, match="実体"):
        recovery.restore_point(source, destination, manifest)
    assert not destination.exists() and external.read_bytes() == b"must not be touched"
    link.unlink()

    recovery.restore_point(source, destination, manifest)
    again = tmp_path / "another"
    recovery.restore_point(source, again, manifest)
    assert recovery.inventory(destination) == recovery.inventory(again) == manifest
    with monkeypatch.context() as env:
        env.setenv("WIKI_DB", str(destination / "db"))
        env.setenv("WIKI_OBJECTS", str(destination / "objects"))
        with transaction(True) as db:
            assert db.get("access", grant["id"]) == grant and Objects().read("r1") == payload
            db.put("access", grant | {"generation": 5})
    assert recovery.inventory(source) == recovery.inventory(again) == manifest
    with monkeypatch.context() as env:
        env.setenv("WIKI_DB", str(again / "db"))
        env.setenv("WIKI_OBJECTS", str(again / "objects"))
        with transaction() as db:
            assert db.get("access", grant["id"]) == grant and Objects().read("r1") == payload
