"""Gitの保存上限を超える検証原本を可逆な小片にし、既存rawと同じハッシュで読み戻す。"""

import argparse
import gzip
import hashlib
import io
import json
import re
import shutil
import zlib
from pathlib import Path

MANIFEST_BYTES = 48 * 1024 * 1024
PART_BYTES = MANIFEST_BYTES
BUFFER = 1024 * 1024
PARTS = "archive-parts"
FORMAT = "fumitsugi-evidence-parts-v1"
NOTICE = "このファイルは原本ではなく、検証原本を復元するための記録です。"
RESTORE = "python packages/tools/ci/archive_storage.py extract <証跡ディレクトリ> <logical_path> <出力先>"


def sha(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def bytes_sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def safe_key(name):
    return (
        isinstance(name, str)
        and not any(part in ("", ".", "..", ".git") for part in name.split("/"))
        and "\\" not in name
        and not any(ord(char) < 32 for char in name)
        and name.split("/")[0] not in (PARTS, "verification.json", "merge.json")
    )


def physical(root):
    if root.is_symlink() or not root.is_dir():
        raise ValueError("証跡の保存先が不正です。")
    entries = list(root.rglob("*"))
    if any(p.is_symlink() or not (p.is_file() or p.is_dir()) for p in entries):
        raise ValueError("証跡のリンク・特殊ファイルを保存しません。")
    return {p.relative_to(root).as_posix() for p in entries if p.is_file()}


def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("証跡の記録に重複項目があります。")
        result[key] = value
    return result


def read_manifest(root):
    raw = (root / "verification.json").read_bytes()
    manifest = json.loads(raw, object_pairs_hook=unique_pairs)
    files = manifest["files"]
    if (
        not isinstance(files, dict)
        or not files
        or any(
            not safe_key(k) or not isinstance(v, str) or not re.fullmatch("[0-9a-f]{64}", v)
            for k, v in files.items()
        )
    ):
        raise ValueError("検証原本の論理ファイル一覧が不正です。")
    return files, bytes_sha(raw)


def part_path(key, number):
    return f"{PARTS}/{bytes_sha(key.encode())}/{number:06d}.part"


def packed(raw):
    """片の上限は原本サイズ。gzipの効果がなければ元bytesをそのまま保存する。"""
    output = io.BytesIO()
    with gzip.GzipFile(fileobj=output, filename="", mode="wb", mtime=0, compresslevel=6) as encoded:
        encoded.write(raw)
    content = output.getvalue()
    return ("gzip", content) if len(content) < len(raw) else ("raw", raw)


def piece_records(path, key, limit):
    with path.open("rb") as source:
        number = 0
        while raw := source.read(limit):
            encoding, content = packed(raw)
            yield (
                {
                    "file": part_path(key, number),
                    "encoding": encoding,
                    "size": len(content),
                    "raw_size": len(raw),
                    "sha256": bytes_sha(content),
                },
                content,
            )
            number += 1


def pointer(key, raw_sha, raw_size, manifest_sha, limit, parts):
    return {
        "format": FORMAT,
        "notice": NOTICE,
        "restore": RESTORE,
        "logical_path": key,
        "raw_sha256": raw_sha,
        "raw_size": raw_size,
        "verification_sha256": manifest_sha,
        "chunk_bytes": limit,
        "parts": parts,
    }


def checked_pointer(root, key, expected, manifest_sha, limit):
    path = root / key
    # 巨大な未登録/破損原本をJSONとして読込まない。
    if path.stat().st_size > BUFFER:
        raise ValueError(f"証跡の原本が異なります: {key}")
    raw = path.read_bytes()
    try:
        data = json.loads(raw, object_pairs_hook=unique_pairs)
        size = data["raw_size"]
        parts = data["parts"]
        if type(size) is not int or size <= limit or not isinstance(parts, list):
            raise ValueError
        if len(parts) != (size + limit - 1) // limit:
            raise ValueError
        for number, part in enumerate(parts):
            remaining = min(limit, size - number * limit)
            if (
                set(part) != {"file", "encoding", "size", "raw_size", "sha256"}
                or part["file"] != part_path(key, number)
                or type(part["raw_size"]) is not int
                or part["raw_size"] != remaining
                or type(part["size"]) is not int
                or not 0 < part["size"] <= remaining
                or not isinstance(part["sha256"], str)
                or not re.fullmatch("[0-9a-f]{64}", part["sha256"])
                or part["encoding"] not in ("gzip", "raw")
                or (part["encoding"] == "raw") != (part["size"] == remaining)
            ):
                raise ValueError
        if data != pointer(key, expected, size, manifest_sha, limit, parts) or raw != canonical(data):
            raise ValueError
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f"証跡の分割記録が不正です: {key}") from error
    return data


def restore_bytes(root, data, output=None):
    whole, total = hashlib.sha256(), 0
    for part in data["parts"]:
        path = root / part["file"]
        if not path.is_file() or path.stat().st_size != part["size"] or sha(path) != part["sha256"]:
            raise ValueError(f"証跡の片に欠落・改変があります: {part['file']}")
        count = 0
        try:
            with gzip.open(path, "rb") if part["encoding"] == "gzip" else path.open("rb") as source:
                while chunk := source.read(min(BUFFER, part["raw_size"] - count + 1)):
                    count += len(chunk)
                    if count > part["raw_size"]:
                        raise ValueError("片の復元サイズ超過")
                    whole.update(chunk)
                    if output is not None:
                        output.write(chunk)
        except (OSError, EOFError, zlib.error) as error:
            raise ValueError(f"証跡の片を復元できません: {part['file']}") from error
        if count != part["raw_size"]:
            raise ValueError("片の復元サイズが不一致です。")
        total += count
    if total != data["raw_size"] or whole.hexdigest() != data["raw_sha256"]:
        raise ValueError("証跡の復元原本が不一致です。")


def require_limit(limit):
    if type(limit) is not int or not 0 < limit <= PART_BYTES:
        raise ValueError("証跡の分割上限が不正です。")


def verify(root, *, limit=PART_BYTES):
    require_limit(limit)
    actual = physical(root)
    files, manifest_sha = read_manifest(root)
    allowed = set(files) | {"verification.json", "merge.json"}
    pointers = {}
    for key, expected in files.items():
        path = root / key
        if key not in actual:
            raise ValueError(f"証跡がありません: {key}")
        if sha(path) == expected:
            continue  # 旧版を含む原本はそのまま照合する。
        data = checked_pointer(root, key, expected, manifest_sha, limit)
        restore_bytes(root, data)
        pointers[key] = data
        allowed.update(part["file"] for part in data["parts"])
    if actual - allowed:
        raise ValueError("証跡の余剰・二重表現があります。")
    return pointers


def copy_raw(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    with source.open("rb") as src, target.open("xb") as dst:
        shutil.copyfileobj(src, dst, BUFFER)


def store(artifact, dest, *, limit=PART_BYTES):
    """元artifactの論理ファイルを検証後、既存の正しい物理表現を上書きせず欠落だけ保存する。"""
    require_limit(limit)
    source_files = physical(artifact)
    files, manifest_sha = read_manifest(artifact)
    original = dict(files, **{"verification.json": manifest_sha})
    if source_files - original.keys() - {"merge.json"} or any(
        key not in source_files or sha(artifact / key) != expected for key, expected in original.items()
    ):
        raise ValueError("保存する検証原本が不一致です。")
    dest.mkdir(parents=True, exist_ok=True)
    existing = physical(dest)
    expected_physical = {}
    pointers = {}
    for key, expected in original.items():
        path = artifact / key
        # 過去の正常raw（巨大でも既に保存済み）は形式変更しない。
        if (
            path.stat().st_size <= limit
            or key == "verification.json"
            or key in existing
            and sha(dest / key) == expected
        ):
            if key == "verification.json" and path.stat().st_size > MANIFEST_BYTES:
                raise ValueError("検証manifestが保存上限を超えています。")
            expected_physical[key] = expected
            continue
        parts = [record for record, _ in piece_records(path, key, limit)]
        data = pointer(key, expected, path.stat().st_size, manifest_sha, limit, parts)
        pointers[key] = data
        expected_physical[key] = bytes_sha(canonical(data))
        expected_physical.update((part["file"], part["sha256"]) for part in parts)
    if existing - expected_physical.keys() - {"merge.json"} or any(
        sha(dest / key) != expected_physical[key] for key in existing & expected_physical.keys()
    ):
        raise ValueError("既存証跡の内容が異なります。")
    missing = set(expected_physical) - existing
    changed = []
    for key in sorted(original):
        if key in pointers:
            data = pointers[key]
            changed_here = key in missing
            if any(part["file"] in missing for part in data["parts"]):
                for part, content in piece_records(artifact / key, key, limit):
                    if part["file"] in missing:
                        target = dest / part["file"]
                        target.parent.mkdir(parents=True, exist_ok=True)
                        with target.open("xb") as out:
                            out.write(content)
                        changed_here = True
            if key in missing:
                target = dest / key
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as out:
                    out.write(canonical(data))
            if changed_here:
                changed.append(key)
        elif key in missing:
            copy_raw(artifact / key, dest / key)
            changed.append(key)
    verify(dest, limit=limit)
    return changed


def extract(root, key, target, *, limit=PART_BYTES):
    pointers = verify(root, limit=limit)
    files, _ = read_manifest(root)
    if key not in files or target.resolve().is_relative_to(root.resolve()):
        raise ValueError("証跡の復元対象または出力先が不正です。")
    with target.open("xb") as out:
        try:
            if key in pointers:
                restore_bytes(root, pointers[key], out)
            else:
                with (root / key).open("rb") as src:
                    shutil.copyfileobj(src, out, BUFFER)
        except Exception:
            # この実行で作った不完全な出力だけを消す。既存ファイルは上書きしない。
            out.close()
            target.unlink()
            raise


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("verify", "first-part", "store", "extract"):
        command = commands.add_parser(action)
        command.add_argument("directory", type=Path)
        if action == "store":
            command.add_argument("destination", type=Path)
        if action == "extract":
            command.add_argument("key")
            command.add_argument("destination", type=Path)
    args = parser.parse_args()
    if args.action == "store":
        store(args.directory, args.destination)
    elif args.action == "extract":
        extract(args.directory, args.key, args.destination)
    else:
        pointers = verify(args.directory)
        if args.action == "first-part" and pointers:
            print(next(iter(pointers.values()))["parts"][0]["file"])


if __name__ == "__main__":
    main()
