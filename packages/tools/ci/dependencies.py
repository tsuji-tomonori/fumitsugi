"""固定依存の監査結果を失敗時も保存し、ブラウザー取得の一時障害だけを再試行する。"""

import hashlib
import json
import os
import re
import subprocess
import sys
import time
import tomllib
from pathlib import Path
from tempfile import TemporaryDirectory


def transient(message):
    return bool(
        re.search(
            r"(?i)\b(?:ECONNRESET|ETIMEDOUT|EAI_AGAIN|502 Bad Gateway|503 Service Unavailable|504 Gateway Timeout)\b",
            message,
        )
    )


def browser(command, run=subprocess.run, wait=time.sleep):
    for attempt in range(3):
        result = run(command, capture_output=True, text=True)
        output = result.stdout + result.stderr
        print(output)
        if result.returncode == 0:
            return
        if attempt == 2 or not transient(output):
            raise RuntimeError("ブラウザー取得に失敗しました。")
        wait(2**attempt)


PROJECTS = (
    ("requirements", Path("."), ("--all-groups",)),
    ("encoder", Path("packages/model/encoder"), ()),
)
AUDITOR = "pip-audit==2.10.0"


class AuditInputError(ValueError):
    pass


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def record(commit, project):
    return {
        "status": "取得失敗",
        "stage": "固定ロック",
        "source": (project / "uv.lock").as_posix(),
        "commit": commit,
        "lock": None,
        "requirements": None,
    }


def git(root, *args):
    return subprocess.check_output(["git", *args], cwd=root, stderr=subprocess.DEVNULL, timeout=30)


def scope(lock, requirements):
    from packaging.requirements import Requirement
    from packaging.utils import canonicalize_name
    from packaging.version import Version

    locked = {
        (canonicalize_name(row["name"]), str(Version(row["version"]))) for row in tomllib.loads(lock)["package"]
    }
    selected = {}
    for line in requirements.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        req = Requirement(line)
        spec = list(req.specifier)
        name = canonicalize_name(req.name)
        if req.url or len(spec) != 1 or spec[0].operator != "==":
            raise AuditInputError("監査対象は固定版でなければなりません。")
        version = str(Version(spec[0].version))
        if (name, version) not in locked:
            raise AuditInputError("固定ロックにない監査対象です。")
        if req.marker and not req.marker.evaluate():
            continue
        if name in selected:
            raise AuditInputError("監査対象の重複です。")
        selected[name] = version
    if not selected:
        raise AuditInputError("監査対象が空です。")
    return dict(sorted(selected.items()))


def export(root, project, options, path, receipt):
    lock_path = root / project / "uv.lock"
    lock = lock_path.read_bytes()
    receipt["lock"] = hashlib.sha256(lock).hexdigest()
    receipt["stage"] = "固定一覧出力"
    if sys.version_info[:2] != (3, 14):
        raise AuditInputError("監査は固定のPython 3.14で実行してください。")
    command = [
        "uv",
        "export",
        "--locked",
        *options,
        "--no-emit-project",
        "--no-hashes",
        "--no-header",
        "--project",
        str(project),
        "-o",
        str(path),
    ]
    subprocess.run(command, cwd=root, check=True, capture_output=True, timeout=120)
    if lock_path.read_bytes() != lock:
        raise AuditInputError("固定ロックを変更してはなりません。")
    exported = path.read_bytes()
    receipt["requirements"] = hashlib.sha256(exported).hexdigest()
    receipt["stage"] = "監査対象照合"
    receipt["packages"] = scope(lock.decode(), exported.decode())


def findings(data, packages):
    from packaging.utils import canonicalize_name
    from packaging.version import Version

    deps = data.get("dependencies") if isinstance(data, dict) else None
    if not isinstance(deps, list):
        raise AuditInputError("監査結果の形式が一致しません。")
    observed = {}
    for row in deps:
        if not isinstance(row, dict) or "skip_reason" in row:
            raise AuditInputError("未監査の依存が含まれます。")
        raw_name, version, vulnerabilities = row.get("name"), row.get("version"), row.get("vulns")
        if not isinstance(raw_name, str) or not isinstance(version, str) or not isinstance(vulnerabilities, list):
            raise AuditInputError("監査結果の依存・該当版・脆弱性一覧の形式が一致しません。")
        name = canonicalize_name(raw_name)
        version = str(Version(version))
        if packages.get(name) != version or name in observed:
            raise AuditInputError("監査対象と実行結果の依存・該当版が一致しません。")
        vetted = []
        for issue in vulnerabilities:
            identifier = issue.get("id") if isinstance(issue, dict) else None
            fixes = issue.get("fix_versions") if isinstance(issue, dict) else None
            if (
                not isinstance(identifier, str)
                or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", identifier)
                or not isinstance(fixes, list)
                or not all(
                    isinstance(v, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.!+_-]{0,127}", v) for v in fixes
                )
            ):
                raise AuditInputError("脆弱性IDか修正版の形式が一致しません。")
            vetted.append({"id": identifier, "fix_versions": [str(Version(v)) for v in fixes]})
        observed[name] = {"name": name, "version": version, "vulns": vetted}
    if observed.keys() != packages.keys():
        raise AuditInputError("監査対象の実行結果が不足しています。")
    return [row for _, row in sorted(observed.items())]


FAILURES = (ImportError, KeyError, OSError, ValueError, subprocess.SubprocessError)


def diagnose(receipt, error):
    receipt["error"] = type(error).__name__
    if isinstance(error, AuditInputError):
        receipt["reason"] = str(error)
    if isinstance(error, subprocess.CalledProcessError):
        receipt["exit"] = error.returncode


def audit(root, commit, name, project, options, dest, valid, enabled):
    receipt = record(commit, project)
    published = dest / f"{name}.json"
    try:
        published.unlink(missing_ok=True)
        if not valid:
            raise AuditInputError("検証するチェックアウトが一致しません。")
        receipt["stage"] = "チェックアウト照合"
        for filename in ("uv.lock", "pyproject.toml"):
            relative = project / filename
            content = (root / relative).read_bytes()
            if filename == "uv.lock":
                receipt["lock"] = hashlib.sha256(content).hexdigest()
            if content != git(root, "show", f"{commit}:{relative.as_posix()}"):
                raise AuditInputError("作業木の固定依存入力が指定コミットと一致しません。")
        if not enabled:
            receipt["stage"] = "前提条件"
            raise AuditInputError("前提検査が失敗したため依存の取得と監査を実行していません。")
        with TemporaryDirectory() as folder:
            requirements, raw = Path(folder) / "requirements.txt", Path(folder) / "audit.json"
            export(root, project, options, requirements, receipt)
            receipt["stage"] = "監査実行"
            result = subprocess.run(
                [
                    "uvx",
                    "--python",
                    sys.executable,
                    AUDITOR,
                    "--disable-pip",
                    "--no-deps",
                    "-r",
                    str(requirements),
                    "-f",
                    "json",
                    "-o",
                    str(raw),
                ],
                cwd=root,
                capture_output=True,
                timeout=300,
            )
            receipt["exit"] = result.returncode
            receipt["stage"] = "監査結果照合"
            rows = findings(json.loads(raw.read_text(encoding="utf-8")), receipt["packages"])
            write(published, {"dependencies": rows})
            receipt["count"] = len(rows)
            if any(row["vulns"] for row in rows):
                receipt["status"] = "脆弱性"
            elif result.returncode == 0:
                receipt["status"] = "合格"
    except FAILURES as error:
        diagnose(receipt, error)
    finally:
        write(dest / (name + "-result.json"), receipt)
    return receipt["status"] == "合格"


def comparison(root, base, required, dest, enabled):
    summary = {"status": "取得失敗", "commit": None, "projects": {}}
    try:
        if not base and not required:
            summary.update(status="対象外", reason="比較元が指定されない実行")
        else:
            if not base or not re.fullmatch(r"[0-9a-f]{40}", base):
                raise AuditInputError("比較元の固定コミットがありません。")
            summary["commit"] = base
            if git(root, "rev-parse", base + "^{commit}").decode().strip() != base:
                raise AuditInputError("比較元の固定コミットが一致しません。")
            with TemporaryDirectory() as folder:
                restored = Path(folder)
                for name, project, options in PROJECTS:
                    receipt = record(base, project)
                    summary["projects"][name] = receipt
                    try:
                        for filename in ("uv.lock", "pyproject.toml"):
                            path = project / filename
                            (restored / path).parent.mkdir(parents=True, exist_ok=True)
                            content = git(root, "show", f"{base}:{path.as_posix()}")
                            (restored / path).write_bytes(content)
                            if filename == "uv.lock":
                                receipt["lock"] = hashlib.sha256(content).hexdigest()
                        if not enabled:
                            receipt["stage"] = "前提条件"
                            raise AuditInputError("前提検査が失敗したため比較元の固定一覧を出力していません。")
                        export(restored, project, options, restored / f"{name}.txt", receipt)
                        receipt["status"] = "復元"
                    except FAILURES as error:
                        diagnose(receipt, error)
            if all(row["status"] == "復元" for row in summary["projects"].values()):
                summary["status"] = "復元"
    except FAILURES as error:
        diagnose(summary, error)
    finally:
        write(dest / "comparison-result.json", summary)
    return summary["status"] != "取得失敗"


def audit_checkout(root):
    dest = root / "build/dependencies"
    dest.mkdir(parents=True, exist_ok=True)
    head = None
    try:
        head = git(root, "rev-parse", "HEAD").decode().strip()
    except FAILURES:
        pass
    valid = bool(head and os.getenv("VERIFIED_COMMIT", head) == head)
    enabled = os.getenv("AUDIT_PREREQUISITES", "true") == "true"
    results = [
        audit(root, head, name, project, options, dest, valid, enabled) for name, project, options in PROJECTS
    ]
    base = comparison(
        root, os.getenv("AUDIT_BASE"), os.getenv("GITHUB_EVENT_NAME") == "pull_request", dest, enabled
    )
    return all(results) and base


if __name__ == "__main__":
    if len(sys.argv) > 1:
        browser(sys.argv[1:])
    elif not audit_checkout(Path.cwd()):
        raise SystemExit("固定依存の監査結果を確認してください。")
