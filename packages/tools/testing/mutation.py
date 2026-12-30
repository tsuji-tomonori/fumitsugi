"""変更前の成功と、変異が壊した受入条件の検査式を照合する。"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.etree import ElementTree

from packages.tools.testing import sql_mutations

CASES = [
    *sql_mutations.INJECTIONS,
    (
        "PUB-455",
        "model/src/office_compatibility.py",
        'row.get("source") == "実機"',
        'row.get("source") in {"実機", "代替ソフト"}',
        "office_package",
        "[office-desktop] 代替ソフトだけで編集可能にしない",
    ),
    (
        "PUB-461",
        "backend/src/office_versions.py",
        'wiki.editor(doc) and (wiki.manages_document(doc) or version.get("owner") == wiki.me)',
        "wiki.editor(doc)",
        "office_versions",
        "[office-original] 他の編集者へ全体を取得させない",
    ),
    (
        "PUB-461",
        "backend/src/office_versions.py",
        'rev["id"] == revision, 404, "現在の公開版を選んでください。"',
        'True, 404, "現在の公開版を選んでください。"',
        "office_versions",
        "[office-version] 指定した公開版以外は配布しない",
    ),
    (
        "QA-151",
        "tools/ci/capacity.py",
        "if len(expected) > LAMBDA_LAYER_LIMIT:",
        "if False:",
        "capacity",
        "[capacity-layer-limit] 一関数への六個の付属レイヤーを拒否する",
    ),
    (
        "QA-149",
        "tools/testing/recovery.py",
        "        shutil.rmtree(destination)\n        raise",
        "        pass\n        raise",
        "recovery",
        "[recovery-copy-cleanup] 中断した隔離先を残さない",
    ),
    (
        "QA-216",
        "backend/src/wiki.py",
        "explicit = spreadsheet.validate_draft_references(body.text, native)",
        "explicit = True",
        "native_spreadsheets",
        "[native-draft-reference-binding] 明示された別文書の表を下書きに保存しない",
    ),
    (
        "QA-216",
        "backend/src/wiki.py",
        'previous_refs = spreadsheet.validate_draft_references(old["text"], previous_table)',
        "previous_refs = True",
        "native_spreadsheets",
        "[native-draft-corrupt-reference] 保存済みの異なる参照を空表として読まない",
    ),
    (
        "QA-210",
        "backend/src/approval_graph.py",
        'parents = sorted({id for parent in stage["after"] for id in resolved[parent]})',
        'parents = sorted({id for parent in stage["after"] for id in resolved[parent]})[:1]',
        "approval_graph",
        "[graph-skipped-parents] 条件外の合流段階の両先行を保つ",
    ),
    (
        "QA-210",
        "backend/src/approval_graph.py",
        "parents = terminals",
        "parents = terminals[:1]",
        "approval_graph",
        "[graph-empty-layer-barrier] 全段階省略の中間層でも上位の全終端を保つ",
    ),
    (
        "PUB-051",
        "backend/src/governance.py",
        'ready_ids = {stage["id"] for stage in graph.ready(stages, voted)}',
        'ready_ids = {stage["id"] for stage in stages}',
        "approval_graph",
        "[graph-before-root] 上位承認より先に投票できない",
    ),
    (
        "PUB-051",
        "backend/src/governance.py",
        "or not self.audience_for(doc, voter)",
        "or False",
        "approval_graph",
        "[graph-prior-audience]",
    ),
    (
        "ACCESS-045",
        "backend/src/governance.py",
        'and not any(voter in g["leaders"] + g["members"] for g in self.db.rows("group"))',
        "and False",
        "approval_graph",
        "[graph-prior-eligibility] 承認済み担当者の資格喪失後は合流できない",
    ),
    (
        "ACCESS-048",
        "backend/src/spreadsheet.py",
        "require(proposed is not None, 409,",
        "require(True, 409,",
        "approval_graph",
        "[joint-old-client-native] 旧クライアントは表を消せない",
    ),
    (
        "KNOW-041",
        "agent/src/embeddings.py",
        'model_used.get() and candidate["model"] == model_used.get()',
        "True",
        "embeddings",
        "[encoder-stale-index] 異なる版の密検索を拒む",
    ),
    (
        "OPS-061",
        "backend/src/operations.py",
        "events[row_id] = event, None",
        "events[row_id] = event, stamp",
        "operations",
        "[incident-same-trace] 異なる相関IDを混ぜない",
    ),
    (
        "OPS-061",
        "backend/src/operations.py",
        "if typed.operation != Operation.INDEX and str(execution) != trace:",
        "if False:",
        "operations",
        "[incident-first-trace] 不正相関の先着で正規ログを失わない",
    ),
    (
        "OPS-063",
        "backend/src/activity.py",
        'if (event["actor"] == wiki.me if scope == "self" else event["document"] in allowed)',
        'if (event["actor"] == wiki.me if scope == "self" else True)',
        "governance",
        "[activity-scope] 同じ要求の範囲外履歴を返さない",
    ),
    (
        "QA-148",
        "backend/src/authentication.py",
        'handoff = handoff or (request.method == "GET" and pattern == "/api/documents/{key}/versions/{revision}")',
        "handoff = handoff",
        "storage",
        "[archive-refresh] 読み取った版の権限を再確認する",
    ),
    (
        "QA-114",
        "backend/src/wiki.py",
        'self.fence(doc)\n        doc["sequence"] += 1\n        return self.db.put("doc", doc)',
        'self.fence(doc)\n        doc["sequence"] += 1\n        return self.db.put("doc", next(row for row in self.db.rows("doc") if row["id"] != doc["id"]) if key else doc)',
        "storage",
        "[crud-target] 対象の文書だけを更新する",
    ),
    (
        "ACCESS-053",
        "backend/src/directory.py",
        'actual.get("email_verified") == "true"',
        "True",
        "governance",
        "[contact-verified-only] 確認されていない連絡先は返さない",
    ),
    (
        "ACCESS-054",
        "backend/src/apis/profiles.py",
        "    w.refresh()\n    return catalog.stable_read(w, lambda: directory.own_profile(w)) | {",
        "    return directory.own_profile(w) | {",
        "governance",
        "[contact-stop-recheck] 連絡先照合中に確定した停止を再評価",
    ),
    (
        "ACCESS-044",
        "backend/src/governance.py",
        "self.validate_routes(values, fence=False)",
        "self.validate_routes(values, fence=True)",
        "approval_preview",
        "[approval-preview-no-write] 試行は物理行と版を変えない",
    ),
    (
        "OPS-018",
        "backend/src/event_log.py",
        "identifier(trace) or request_id",
        "request_id",
        "operations",
        "索引まで相関を維持",
    ),
    (
        "PUB-006",
        "backend/src/wiki.py",
        'len(rev["votes"]) == len(steps)',
        "True",
        "publication",
        "公開前の草稿保持",
    ),
    ("PUB-036", "backend/src/wiki.py", 'doc["draft"] == revision', "True", "publication", "投票拒否-409"),
    ("KNOW-004", "model/src/decision.py", "value is False", "value is True", "publication", "不足時の判定"),
    ("PUB-036", "backend/src/wiki.py", 'self.me != rev["author"]', "True", "publication", "投票拒否-403"),
    (
        "ACCESS-040",
        "backend/src/wiki.py",
        'grant["status"] == "承認済み"',
        "True",
        "model_authorization",
        "取消後の添付拒否",
    ),
    ("PUB-035", "backend/src/worker.py", 'db.put("notice",', 'db.put("missed",', "storage", "確定版の通知"),
    (
        "OPS-055",
        "backend/src/operations.py",
        'if exc.response["Error"]["Code"] != "ExecutionAlreadyExists":',
        'if exc.response["Error"]["Code"] not in {"ExecutionAlreadyExists", "ThrottlingException"}:',
        "operations",
        "[incident-resume] 一時障害を配送成功にしない",
    ),
    (
        "OPS-051",
        "backend/src/insights.py",
        'd["published"] and w.visible(d)',
        'd["published"] and w.visible(d | {"paused": False})',
        "governance",
        "[usage-no-paused] 掲載停止中の文書を集計候補に残さない",
    ),
    (
        "QA-095",
        "backend/src/wiki.py",
        'require(doc is not None, 404, "文書が見つかりません。")\n        if workspace:',
        'require(doc is not None, 404, "対象が見つかりません。")\n        if workspace:',
        "http_contracts",
        "[private-document-existence] 非公開文書と不存在の区別を公開しない",
    ),
    (
        "OPS-053",
        "backend/src/insights.py",
        'if row["actor"] not in eligible:',
        'if row["actor"] not in actors:',
        "governance",
        "[usage-current-membership] 異動後は対象外の閲覧・検索・引用を表示しない",
    ),
]


def validate(root, node, code, reason):
    cases = list(root.iter("testcase"))
    if len(cases) != 1:
        raise ValueError("実行件数")
    case = cases[0]
    ids = [p.get("value") for p in case.findall("./properties/property") if p.get("name") == "nodeid"]
    if ids != [node] or case.findall("error") + case.findall("skipped"):
        raise ValueError("受入テストの不一致または未完了")
    failures = case.findall("failure")
    if not reason:
        if code != 0 or failures:
            raise ValueError("変更前の検査に失敗")
    elif (
        code != 1
        or len(failures) != 1
        or failures[0].get("message", "").split("\n")[0] != "AssertionError: " + reason
    ):
        raise ValueError(sql_mutations.verdict(False, code, False) + "・期待した検査式の失敗ではない")


def check(folder, node, reason=""):
    result = folder / "result.xml"
    result.unlink(missing_ok=True)
    run = subprocess.run(
        # 隔離先にも合格した検査式を記録させる。元の作業先の pytest 設定には依存しない。
        [
            sys.executable,
            "-m",
            "pytest",
            "-q",
            "-o",
            "enable_assertion_pass_hook=true",
            "--junitxml=result.xml",
            node,
        ],
        cwd=folder,
        capture_output=True,
        text=True,
        timeout=90,
    )
    try:
        root = ElementTree.parse(result).getroot()
        validate(root, node, run.returncode, reason)
        return root
    except (OSError, ElementTree.ParseError, ValueError) as exc:
        raise RuntimeError(f"{node} {reason}: {exc}\n{run.stdout}") from exc


def copy_package_inputs(folder):
    """実装と実画面で共有する純粋処理を含めて隔離先へ複製する。"""
    shutil.copyfile("conftest.py", folder / "conftest.py")
    for package in ("backend", "model", "agent", "database", "frontend"):
        shutil.copytree(
            Path("packages") / package / "src",
            folder / "packages" / package / "src",
            ignore=shutil.ignore_patterns("__pycache__"),
        )


def copy_tool_inputs(folder):
    """隔離した変異先へ、実テストが参照する検査器の依存一式を複製する。"""
    shutil.copytree(
        "packages/tools", folder / "packages/tools", ignore=shutil.ignore_patterns("__pycache__", "node_modules")
    )


def preflight():
    """隔離・pytestを開始する前に、全変異の原本位置を照合する。"""
    errors = []
    for cid, filename, original, _, _, reason in CASES:
        label = f"{cid} {filename} {reason}"
        try:
            text = (Path("packages") / filename).read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"{label}: 原本を読めません ({type(exc).__name__})")
            continue
        count = text.count(original)
        if not original or count != 1:
            errors.append(f"{label}: 原本の一致数 {count} (期待1・空文字不可)")
    if errors:
        raise ValueError("変異対象が一意ではありません。\n" + "\n".join(errors))


def main():
    preflight()
    from packages.tools.ci.registry import catalog

    records = catalog()
    from packages.tools.testing.regression import benchmark, fixed

    results = []
    for cid, filename, original, mutant, suite, reason in CASES:
        test = records[cid.split("-")[0]]["conditions"][cid]
        node = f"tests/test_{suite}.py::{test}" + {
            "PUB-051": "[a]",
            "ACCESS-045": "[b]",
            "ACCESS-048": "[a]",
            "QA-210": "[publication]",
            "QA-216": "[personal]",
        }.get(cid, "")
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)
            copy_package_inputs(folder)
            shutil.copytree(
                "tests", folder / "tests", ignore=shutil.ignore_patterns("__pycache__", "node_modules")
            )
            copy_tool_inputs(folder)
            path = folder / "packages" / filename
            text = path.read_text(encoding="utf-8")
            if text.count(original) != 1:
                raise ValueError(f"変異対象が一意ではありません。{filename}")
            clean = check(folder, node)
            path.write_text(text.replace(original, mutant), encoding="utf-8")
            broken = check(folder, node, reason)
            issue = {
                "PUB-455": 455,
                "PUB-461": 457,
                "PUB-051": 105,
                "QA-210": 105,
                "QA-216": 187,
                "ACCESS-045": 105,
                "ACCESS-048": 105,
                "ACCESS-044": 105,
                "ACCESS-053": 111,
                "ACCESS-054": 111,
                "KNOW-041": 113,
                "QA-114": 97,
                "QA-149": 122,
                "QA-151": 123,
                "QA-148": 199,
                "PUB-035": 85,
                "ACCESS-040": 86,
                "OPS-051": 126,
                "OPS-053": 126,
                "OPS-055": 119,
                "QA-095": 98,
                "OPS-061": 119,
                "OPS-063": 119,
            }.get(cid, 87)
            proof = fixed(416 if suite == "sql_defects" else issue, node, reason, broken, clean)
            if suite == "sql_defects":
                from packages.tools.testing.recovery import source_identity

                proof["database"] = sql_mutations.replay(
                    folder,
                    cid,
                    node,
                    clean,
                    broken,
                    check,
                    source_identity(),
                    int(os.getenv("GITHUB_RUN_ATTEMPT", "1")),
                )
            results.append(
                dict(
                    condition=cid,
                    node=node,
                    observation=reason,
                    baseline="成功",
                    mutation="検出",
                    comparison=proof,
                    fixture_scores=benchmark(),
                )
            )
            print(f"検出 {cid} {test} {reason}")
    report = Path("build/evidence/mutations.json")
    report.parent.mkdir(exist_ok=True, parents=True)
    report.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
