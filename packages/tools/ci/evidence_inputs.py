"""公開証跡のraw入力を独立したCIの成果物契約から照合する。"""

import hashlib
import json
import re
from pathlib import Path, PurePosixPath

# これらは他の正本や配布のための資材であり、build/evidenceへコピーされない。
# 上記以外の宣言を黙って除外することはしない。
OUTSIDE_EVIDENCE = {
    "acceptance": {"build/coverage.json", "build/unit-coverage.json", "build/acceptance.json"},
    "distribution": {
        "distribution.json",
        "build/verified-site",
        "build/frontend.json",
        "cdk.out/Fumitsugi.template.json",
    },
    "distribution-core": {
        "distribution-core.json",
        "distribution-capture-proof.json",
        "build/verified-site",
        "build/frontend.json",
        "cdk.out/Fumitsugi.template.json",
    },
    "native-browser": {"native-browser.json", "packages/frontend/dist"},
}
# これらのproducerはbuildに出力し、reportsの検証後にbasenameをevidenceへ置く。
REPORT_COPIED = {"architecture", "replay"}
REQUIRED_JOBS = {
    "acceptance",
    "distribution",
    "scale",
    "architecture",
    "replay",
    "references",
    "tutorial",
    "quality",
}
INDEPENDENT_JOBS = {"native-coverage", "native-pyodide-unit"}
NATIVE_PART_JOBS = {"native-coverage-a", "native-coverage-b", "native-coverage-c"}
ROOT = "build/evidence/"


def artifact_paths(jobs, name, output_name="artifact"):
    """reportsが読むIDの生成元を辿る。補助的な診断archiveは含めない。"""
    job = jobs[name]
    output = job.get("outputs", {}).get(output_name, "")
    step_id = re.fullmatch(r"\$\{\{\s*steps\.([a-zA-Z0-9_-]+)\.outputs\.artifact-id\s*\}\}", output)
    if not step_id:
        raise ValueError(f"証跡生成元の成果物IDが不足: {name}")
    selected = [step for step in job["steps"] if step.get("id") == step_id[1]]
    if len(selected) != 1 or not selected[0].get("uses", "").startswith("actions/upload-artifact@"):
        raise ValueError(f"証跡生成元のuploadが不足または重複: {name}")
    options = selected[0].get("with", {})
    if options.get("if-no-files-found") != "error":
        raise ValueError(f"証跡生成元の欠測拒否が不足: {name}")
    paths = [line.strip() for line in options.get("path", "").splitlines() if line.strip()]
    if not paths or len(paths) != len(set(paths)):
        raise ValueError(f"証跡生成元のpathが空または重複: {name}")
    return paths


def check_native_parts(jobs):
    """中間sealだけを結合し、一部の欠測を公開rawの合格に置き換えない。"""
    from packages.tools.ci.native_spreadsheet_coverage import REPORT as NATIVE_COVERAGE

    aggregate = jobs["native-coverage"]
    if aggregate.get("needs") != [
        "distribution-core",
        "native-coverage-a",
        "native-coverage-b",
        "native-coverage-c",
    ] or artifact_paths(jobs, "native-coverage") != [NATIVE_COVERAGE.as_posix()]:
        raise ValueError("表計算分割の中間成果物を結合する契約が不正です。")
    expected_metadata = '{"a":${{ toJSON(needs.native-coverage-a.outputs) }},"b":${{ toJSON(needs.native-coverage-b.outputs) }},"c":${{ toJSON(needs.native-coverage-c.outputs) }}}'
    for name in sorted(NATIVE_PART_JOBS):
        part = name.rsplit("-", 1)[-1]
        job = jobs[name]
        expected = f"{ROOT}native-spreadsheet-coverage-part-{part}.json"
        if (
            job.get("needs") != ["distribution-capture"]
            or not any(
                step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-capture.outputs.artifact }}"
                and step["with"].get("digest-mismatch") == "error"
                for step in job["steps"]
            )
            or not any(
                "core_capture native-input" in step.get("run", "")
                and step.get("env", {}).get("CAPTURE_PRODUCER")
                == "${{ toJSON(needs.distribution-capture.outputs) }}"
                for step in job["steps"]
            )
            or artifact_paths(jobs, name) != [expected]
            or not any(f"--collect-part {part}" in step.get("run", "") for step in job["steps"])
        ):
            raise ValueError(f"表計算分割の生成元契約が不正です: {name}")
        matching = [
            step
            for step in aggregate["steps"]
            if step.get("with", {}).get("artifact-ids") == "${{ needs." + name + ".outputs.artifact }}"
        ]
        if (
            len(matching) != 1
            or not matching[0].get("uses", "").startswith("actions/download-artifact@")
            or matching[0]["with"].get("digest-mismatch") != "error"
            or "if" in matching[0]
        ):
            raise ValueError(f"表計算分割の取得契約が不正です: {name}")
    if not any(
        step.get("env", {}).get("PART_PRODUCERS") == expected_metadata
        and "--merge-part-a " in step.get("run", "")
        and "--merge-part-b " in step.get("run", "")
        and "--merge-part-c " in step.get("run", "")
        for step in aggregate["steps"]
    ):
        raise ValueError("表計算分割の結合検査が不足しています。")
    if not any(
        step.get("env", {}).get("PART_PRODUCERS") == expected_metadata
        and "--check-attempt " in step.get("run", "")
        and "--final-output " in step.get("run", "")
        for step in jobs["reports"]["steps"]
    ):
        raise ValueError("表計算分割の公開前照合が不足しています。")


def projection(jobs):
    """CIの公開artifact契約から、再生成前に存在するraw名と型を独立導出する。"""
    needs = jobs["reports"].get("needs", [])
    if not isinstance(needs, list) or len(needs) != len(set(needs)):
        raise ValueError("reportsの生成元が不足または重複")
    split = bool(NATIVE_PART_JOBS & jobs.keys())
    required = REQUIRED_JOBS | (INDEPENDENT_JOBS & jobs.keys())
    if split:
        required |= NATIVE_PART_JOBS | {"native-coverage"}
    if not required <= set(needs):
        raise ValueError(f"reportsの生成元が不足: {sorted(required - set(needs))}")
    if split:
        if not (NATIVE_PART_JOBS | {"native-coverage"}) <= jobs.keys():
            raise ValueError("表計算分割の生成元が不足しています。")
        check_native_parts(jobs)
    result = {}
    owners = {}

    def add(path, origin):
        # ここはtop-level位置に限定する。ディレクトリは配下の全バイトを再生成側に渡す。
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", path) or path in result:
            raise ValueError(f"証跡raw入力の名前が不正または重複: {path} ({origin})")
        result[path] = "file" if PurePosixPath(path).suffix else "directory"
        owners[path] = origin

    def project(name):
        for path in artifact_paths(jobs, name):
            if path.startswith(ROOT):
                add(path.removeprefix(ROOT), name)
            elif path in OUTSIDE_EVIDENCE.get(name, ()):
                continue
            elif name in REPORT_COPIED and path.startswith("build/"):
                add(path.removeprefix("build/"), name)
            else:
                raise ValueError(f"証跡生成元に未分類のpath: {name} {path}")

    for name in needs:
        if name not in jobs:
            raise ValueError(f"証跡生成元のjobが不足: {name}")
        if name in NATIVE_PART_JOBS:
            # 2つの生sealは結合済みの単一rawの内部に保持する。再生成領域に別ファイルとして混ぜない。
            continue
        if name == "distribution" and jobs[name].get("needs"):
            dependencies = jobs[name]["needs"]
            if (
                len(dependencies) != 2
                or set(dependencies) != {"distribution-core", "native-browser"}
                or artifact_paths(jobs, name) != ["${{ runner.temp }}/combined-distribution/"]
                or not any(
                    "packages.tools.ci.native_distribution " in step.get("run", "") for step in jobs[name]["steps"]
                )
            ):
                raise ValueError("配布証跡の独立生成元が不足または不正")
            for child in dependencies:
                project(child)
            # fan-inが生成した証跡の名前は、その実装で使う正本から導出する。
            from packages.tools.ci.native_distribution import PRODUCERS

            add(PRODUCERS.relative_to(ROOT).as_posix(), name)
        else:
            project(name)
            if name == "references":
                if artifact_paths(jobs, name, "impact_artifact") != [ROOT + "pr-impact.json"]:
                    raise ValueError("PR影響証跡の独立生成元契約が不正です。")
                outputs = jobs[name]["outputs"]
                if (
                    outputs.get("impact_artifact") != "${{ steps.impact_upload.outputs.artifact-id }}"
                    or outputs.get("impact_digest") != "${{ steps.impact_upload.outputs.artifact-digest }}"
                ):
                    raise ValueError("PR影響証跡の生成元ハッシュが不足しています。")
                download = [
                    step
                    for step in jobs["reports"]["steps"]
                    if step.get("with", {}).get("artifact-ids")
                    == "${{ needs.references.outputs.impact_artifact }}"
                ]
                if (
                    len(download) != 1
                    or not download[0].get("uses", "").startswith("actions/download-artifact@")
                    or download[0]["with"].get("digest-mismatch") != "error"
                    or download[0]["with"].get("path") != "${{ runner.temp }}/verified-pr-impact"
                    or "if" in download[0]
                ):
                    raise ValueError("PR影響証跡の取得契約が不正です。")
                checks = [
                    step
                    for step in jobs["reports"]["steps"]
                    if "packages.tools.ci.gates impact-readback" in step.get("run", "")
                ]
                if (
                    len(checks) != 1
                    or "if" in checks[0]
                    or checks[0].get("env")
                    != {
                        "PR_BASE": "${{ github.event.pull_request.base.sha }}",
                        "PRODUCER_ATTEMPT": "${{ needs.references.outputs.attempt }}",
                    }
                    or "--check-attempt" not in checks[0]["run"]
                    or "cp --" not in checks[0]["run"]
                    or checks[0]["run"].index("--check-attempt") >= checks[0]["run"].index("cp --")
                ):
                    raise ValueError("PR影響証跡の公開前照合が不足しています。")
                add("pr-impact.json", name)
    return result, owners


def names_for(jobs):
    return projection(jobs)[0]


def check_declared(inputs, jobs):
    """再生成入力台帳の欠落・過剰登録・重複をCI契約との差分で拒否する。"""
    expected = names_for(jobs)
    actual = set(inputs)
    if len(actual) != len(inputs):
        raise ValueError("再生成raw入力台帳が重複しています。")
    if actual != expected.keys():
        raise ValueError(
            f"再生成raw入力台帳が不一致: 欠落={sorted(expected.keys() - actual)} "
            f"余分={sorted(actual - expected.keys())}"
        )
    return expected


def check_actual(root: Path, expected):
    """全raw配置の後、生成前の実ファイル集合・型・特殊資材を照合する。"""
    if not root.is_dir() or root.is_symlink():
        raise ValueError("証跡raw入力の配置先が不正")
    actual = {path.name: path for path in root.iterdir()}
    if actual.keys() != expected.keys():
        raise ValueError(
            f"証跡raw入力の配置が不一致: 欠落={sorted(expected.keys() - actual.keys())} "
            f"余分={sorted(actual.keys() - expected.keys())}"
        )
    for name, path in actual.items():
        if (
            path.is_symlink()
            or expected[name] == "directory"
            and not path.is_dir()
            or expected[name] == "file"
            and not path.is_file()
            or expected[name] == "directory"
            and any(item.is_symlink() or not (item.is_file() or item.is_dir()) for item in path.rglob("*"))
        ):
            raise ValueError(f"証跡raw入力の型またはリンクが不正: {name}")


def check_distribution(root, artifact, jobs):
    """検証済み配布manifestのraw範囲を、実配置された全ファイルのbyteと照合する。"""
    _, owners = projection(jobs)
    projected = {
        name for name, owner in owners.items() if owner in {"distribution", "distribution-core", "native-browser"}
    }
    manifest_path = artifact / "distribution.json"
    if not manifest_path.is_file() or manifest_path.is_symlink():
        raise ValueError("配布rawのmanifestがありません。")
    manifest = json.loads(manifest_path.read_text())
    entries = {
        path.removeprefix(ROOT): digest for path, digest in manifest["files"].items() if path.startswith(ROOT)
    }
    if {name.split("/")[0] for name in entries} != projected:
        raise ValueError("配布rawのmanifestと生成元契約が不一致です。")
    for name, digest in entries.items():
        path = PurePosixPath(name)
        if (
            path.is_absolute()
            or any(part in ("..", ".") for part in path.parts)
            or not re.fullmatch(r"[0-9a-f]{64}", digest)
        ):
            raise ValueError(f"配布rawのmanifest名またはハッシュが不正: {name}")
    actual = {}
    for name in projected:
        path = root / name
        if path.is_file():
            files = [path]
        else:
            files = [item for item in path.rglob("*") if item.is_file()]
        for file in files:
            actual[file.relative_to(root).as_posix()] = hashlib.sha256(file.read_bytes()).hexdigest()
    changed = sorted(name for name in actual.keys() | entries.keys() if actual.get(name) != entries.get(name))
    if changed:
        raise ValueError(f"配布rawの実ファイルがmanifestと不一致: {changed}")
