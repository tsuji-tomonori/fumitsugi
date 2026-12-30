"""設計と検証結果の生成。

入出力：API・検査定義・実測結果から設計資料と証跡の索引を生成する。
副作用：指定された出力先にファイルを書き出す。
"""

import argparse
import json
import tomllib
from pathlib import Path

import yaml

from packages.frontend.src.web_app.runtime.guide import GUIDES
from packages.tools.ci.objectives import trace
from packages.tools.design_docs import (
    api_docs,
    architecture_docs,
    boundary_docs,
    database_docs,
    formal_docs,
    infra_docs,
    log_dictionary,
    save,
)
from packages.tools.testing.coverage_gate import coverage_report
from packages.tools.testing.http_contracts import contract_docs


def generate(require_infra=False, out=Path("build/evidence")):
    from packages.backend.src.api import app
    from packages.tools.ci.developer_guide import materialize
    from packages.tools.ci.entrypoints import check_generated
    from packages.tools.ci.office_report import write as office_report
    from packages.tools.ci.requirements import main as requirements

    requirements(out)
    office_report(out, json.loads((out / "requirements.json").read_text(encoding="utf-8")))
    out.mkdir(parents=True, exist_ok=True)
    plan = out / "test-plan.json"
    trace(
        out,
        json.loads((out / "requirements.json").read_text(encoding="utf-8")),
        json.loads(plan.read_text(encoding="utf-8")) if plan.exists() and (out / "evidence.md").exists() else [],
        verify=require_infra,
    )
    spec = app.openapi()
    (out / "openapi.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
    from packages.tools.testing.permission_inventory import inventory

    save(out / "api-permissions.md", inventory(spec))
    api_docs(out, spec)
    database_docs(out)
    log_dictionary(out)
    from packages.tools.testing.authorization_cases import ACTORS, CONDITIONS, STAGES

    save(
        out / "authorization-cases.md",
        [
            "# 文書認可の検証範囲",
            "",
            f"Quintの有限モデルから{len(ACTORS)}役割・{len(STAGES)}段階の判定を生成します。",
            "",
            "| 操作 | 要件・受入条件 |",
            "| --- | --- |",
            *(f"| {op} | {cid} |" for op, cid in CONDITIONS.items()),
            "",
            "単体は業務の認可判定、HTTP・DB結合は保存状態と外部処理回数を照合します。それぞれの実行結果はreplayのJUnitに記録します。",
            "Leanの証明対象は規程レビューの適合・不適合です。三値判定のPythonとの照合結果をleanジョブに記録します。",
        ],
    )
    architecture_docs(out)
    boundary_docs(out, Path(__file__).resolve().parents[1])
    formal_docs(out, Path("tests/formal"))
    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text(encoding="utf-8"))["jobs"]
    limits = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    rows = [
        "# 完成の定義",
        "",
        f"- パッケージ別 C0 {limits['line']}％、C1 {limits['branch']}％",
    ]
    pending = ["test"]
    required = set()
    while pending:
        job = pending.pop()
        if job not in required:
            required.add(job)
            needs = jobs[job].get("needs", [])
            pending.extend([needs] if isinstance(needs, str) else needs)
    for name, job in jobs.items():
        if name in required:
            needs = job.get("needs", [])
            dependencies = [needs] if isinstance(needs, str) else needs
            rows.extend(["", f"## {name}", "", "先行ジョブ：" + ("、".join(dependencies) or "なし"), ""])
            rows.extend(f"- {step['name']}" for step in job["steps"] if step.get("name"))
    save(out / "completion.md", rows)
    template = Path("cdk.out/Fumitsugi.template.json")
    materialize(out=out, infra=require_infra or template.exists())
    links = [
        ("開発環境・検証・配備と個別テスト", "developer-guide.md"),
        ("業務パッケージ間の依存", "architecture.md"),
        ("公開モジュールの責務", "boundaries.md"),
        ("リポジトリの責務と実配置", "repository-layout.md"),
        ("API一覧", "api.md"),
        ("OpenAPI", "openapi.json"),
        ("入出力スキーマ", "schemas.md"),
        ("業務ログの項目と値", "log-dictionary.md"),
        ("データベース定義", "database.md"),
        ("レコードの読み書き", "crud.md"),
        ("文書認可の検証範囲", "authorization-cases.md"),
        ("形式仕様の検証条件", "formal.md"),
        ("要求と受入条件", "objectives.md"),
        ("受入条件", "requirements.json"),
        ("Officeの操作と実測範囲", "office.md"),
        ("Officeの互換判定と検体", "office.json"),
        ("完成の定義", "completion.md"),
    ]
    if require_infra or template.exists():
        from packages.tools.log_inventory import write_log_inventory
        from packages.tools.testing.crypto_inventory import generate as crypto_inventory

        infrastructure = json.loads(template.read_text(encoding="utf-8"))
        from packages.tools.ci.capacity import REPORT, sha_file, validate_report
        from packages.tools.ci.native_pyodide_unit import REPORT as NATIVE_PURE
        from packages.tools.ci.native_pyodide_unit import markdown as native_pure_summary
        from packages.tools.ci.native_spreadsheet_coverage import REPORT as NATIVE_COVERAGE
        from packages.tools.ci.native_spreadsheet_coverage import markdown as native_coverage_summary
        from packages.tools.ci.provenance import identity

        capacity_file = out / REPORT.name
        if require_infra or capacity_file.exists():
            capacity = validate_report(
                infrastructure,
                json.loads(capacity_file.read_text(encoding="utf-8")),
                identity(),
                sha_file(template),
            )
        else:
            capacity = None
        infra_docs(out, infrastructure, capacity)
        crypto_inventory(out, infrastructure, Path(__file__).resolve().parents[2])
        write_log_inventory(out, infrastructure, spec)
        links.append(("API・Lambdaのログ経路", "log-inventory.md"))
        links.append(("暗号技術台帳", "crypto-inventory.md"))
        links.append(("AWS構成・設定値", "infrastructure.md"))
    if require_infra:
        if not (out / "evidence.md").is_file():
            raise ValueError("受入条件別の証跡を生成してください。")
        from packages.tools.ci.assurance import write
        from packages.tools.ci.conflict_schedule import write as conflict_schedule
        from packages.tools.ci.decision_report import write as decision_report
        from packages.tools.ci.development import write as development
        from packages.tools.ci.finite_check import write as finite_check
        from packages.tools.ci.history import history
        from packages.tools.ci.lean_proofs import write as lean_proofs
        from packages.tools.ci.migration_report import write as migration_report
        from packages.tools.ci.obligations import write as obligation_report
        from packages.tools.ci.operation_report import write as operation_report
        from packages.tools.ci.spec_coverage import write as spec_coverage
        from packages.tools.ci.sql_proofs import write as sql_proofs
        from packages.tools.ci.static_receipt import write as static_analysis
        from packages.tools.ci.video import write as tutorials

        write(out)
        history(out)
        graph = obligation_report(out, infrastructure)
        spec_coverage(out, graph)
        conflict_schedule(out, graph)
        migration_report(out, graph)
        finite_check(out, graph)
        lean_proofs(out, graph)
        sql_proofs(out, graph)
        tutorials(out, graph)
        development(out, graph)
        static_analysis(out, graph)
        links.append(("配布・開発コードの静的解析", "static-analysis.md"))
        links.append(("開発規則と継手の採否", "development-rules.md"))
        links.append(("開発規則の完了条件と逆引き", "development-done.md"))
        links.append(("操作動画の実操作・復号検査", "tutorial.md"))
        links.append(("発行SQLの抽象意味と実DB", "sql-meaning.md"))
        links.append(("業務定理の独立再検査", "lean-proofs.md"))
        links.append(("有限モデルと操作列の実装照合", "finite-models.md"))
        links.append(("移行停止と旧新アプリの相互運用", "migration-resumption.md"))
        links.append(("競合順と再送・応答消失", "conflicts.md"))
        links.append(("仕様網羅と生成した回帰", "spec-coverage.md"))
        decision_report(out, graph)
        links.append(("判定表と独立した業務例", "decision-space.md"))
        links.append(("主張・実行箇所・検証義務の逆引き", "obligations.md"))
        links.append(("要件変更の第一親履歴", "history.md"))
        links.append(("受入条件から統合SHAを逆引き", "history-by-condition.md"))
        links.append(("開発規則・条件別の追試", "assurance.md"))
        from packages.tools.testing.browser_contract import report

        report(out, spec)
        links.append(("画面・操作・権限と実行SQL", "browser-contract.md"))
        contract_docs(out, spec)
        from packages.tools.ci.browser_coverage import REPORT as BROWSER_COVERAGE
        from packages.tools.ci.browser_coverage import markdown as browser_coverage_summary
        from packages.tools.ci.provenance import identity
        from packages.tools.testing.coverage_gate import (
            COMPATIBILITY_TOOLS_REPORT,
            ENCODER_TOOLS_REPORT,
            FAILURE_TOOL_REPORT,
            SYNTHETIC_TOOL_REPORT,
            verify_compatibility_tools,
            verify_encoder_tools,
            verify_failure_tools,
            verify_synthetic_tools,
        )
        from packages.tools.testing.encoder_unit import PROBE, REPORT, check_report
        from packages.tools.testing.frontend_build_coverage import REPORT as FRONTEND_BUILD_REPORT
        from packages.tools.testing.frontend_build_coverage import summary as frontend_build_summary
        from packages.tools.testing.frontend_build_coverage import verify_receipt as verify_frontend_build
        from packages.tools.testing.lambda_build_coverage import REPORT as LAMBDA_REPORT
        from packages.tools.testing.lambda_build_coverage import summary as lambda_coverage_summary
        from packages.tools.testing.lambda_build_coverage import verify_checkout_receipt
        from packages.tools.testing.synthetic_lifecycle import REPORT as SYNTHETIC_REPORT
        from packages.tools.testing.synthetic_lifecycle import TEMPLATE as SYNTHETIC_TEMPLATE
        from packages.tools.testing.synthetic_lifecycle import verify as verify_synthetic
        from packages.tools.testing.tools_cli_coverage import REPORT as TOOLS_CLI_REPORT
        from packages.tools.testing.tools_cli_coverage import summary as tools_cli_summary
        from packages.tools.testing.tools_cli_coverage import verify_receipt

        synthetic = json.loads((out / SYNTHETIC_REPORT).read_bytes())
        verify_synthetic(synthetic, out / SYNTHETIC_TEMPLATE, identity(), synthetic["attempt"], template)
        links.append(("合成AWS経路の実測・未実行（本番G6とは別）", SYNTHETIC_REPORT))
        synthetic_tools = verify_synthetic_tools(
            Path.cwd(),
            out,
            json.loads((out / SYNTHETIC_TOOL_REPORT.name).read_text()),
            identity(),
            synthetic["attempt"],
        )
        failure_tools = verify_failure_tools(
            Path.cwd(),
            out,
            json.loads((out / FAILURE_TOOL_REPORT.name).read_text()),
            identity(),
            synthetic["attempt"],
        )
        links.append(("合成障害通知の配信実測（実メール・AWSは別）", "failure-delivery.json"))
        links.append(("模擬試験に渡した合成構成", SYNTHETIC_TEMPLATE))

        encoder = check_report(
            Path.cwd(),
            json.loads((out / REPORT.name).read_text()),
            json.loads((out / PROBE.name).read_text()),
            identity(),
        )
        operation_report(out, graph, encoder)
        links.append(("操作別の読取・書込・返却", "operation-contract.md"))
        encoder_tools = verify_encoder_tools(
            Path.cwd(), out, json.loads((out / ENCODER_TOOLS_REPORT.name).read_text()), identity()
        )
        lambda_coverage = json.loads((out / LAMBDA_REPORT.name).read_text())
        verify_checkout_receipt(Path.cwd(), lambda_coverage, identity()["sha"])
        cli_record = json.loads((out / TOOLS_CLI_REPORT.name).read_text())
        cli_coverage = verify_receipt(cli_record, Path.cwd(), identity(), cli_record["attempt"])
        compat_record = json.loads((out / COMPATIBILITY_TOOLS_REPORT.name).read_text())
        compatibility = verify_compatibility_tools(
            Path.cwd(), out, compat_record, identity(), compat_record["attempt"], compat_record["base"]
        )
        frontend_build = verify_frontend_build(
            json.loads((out / FRONTEND_BUILD_REPORT.name).read_text()), Path.cwd(), identity()
        )
        save(
            out / "coverage.md",
            [
                *coverage_report(require_registered=True),
                "",
                "## 単体測定の対象モジュール",
                "",
                *coverage_report("build/unit-coverage.json")[2:],
                "",
                "## 配布したエンコーダーの専用単体計測",
                "",
                f"[単体の実測値]({REPORT.name})・[実モデルの順位]({PROBE.name})",
                "",
                "専用ロックでビルドした配布物のPythonソースが対象です。ネイティブライブラリ内部や"
                "AWS上の実行は網羅率に含みません。",
                "",
                "| 指標 | 通過数 / 総数 | 実測 | 合格条件 |",
                "| --- | ---: | ---: | ---: |",
                *(
                    f"| {name} | {count} / {total} | {count * 100 / total:.2f}％ | {limit}％ |"
                    for name, (count, total, limit) in zip(
                        ("C0（行）", "C1（分岐）"), encoder.values(), strict=True
                    )
                ),
                "",
                "## エンコーダー検査器の独立単体計測",
                "",
                f"[全計測位置]({ENCODER_TOOLS_REPORT.name})",
                "",
                "| 対象 | C0 | C1 |",
                "| --- | ---: | ---: |",
                *(
                    f"| {name} | {row['line'][0]}/{row['line'][1]} | {row['branch'][0]}/{row['branch'][1]} |"
                    for name, row in sorted(encoder_tools.items())
                ),
                "",
                *lambda_coverage_summary(lambda_coverage),
                "",
                *tools_cli_summary(cli_coverage),
                "",
                "## 合成ライフサイクル検査器の独立位置別計測",
                "",
                f"[全計測位置]({SYNTHETIC_TOOL_REPORT.name})・[実合成経路と未実行境界]({SYNTHETIC_REPORT})",
                "",
                "| 対象 | C0 | C1 |",
                "| --- | ---: | ---: |",
                *(
                    f"| {name} | {row['line'][0]}/{row['line'][1]} | {row['branch'][0]}/{row['branch'][1]} |"
                    for name, row in sorted(synthetic_tools.items())
                ),
                "",
                "## 合成障害配信検査器の独立位置別計測",
                "",
                f"[全計測位置]({FAILURE_TOOL_REPORT.name})・[合成障害配信原本](failure-delivery.json)",
                "",
                "| 対象 | C0 | C1 |",
                "| --- | ---: | ---: |",
                *(
                    f"| {name} | {row['line'][0]}/{row['line'][1]} | {row['branch'][0]}/{row['branch'][1]} |"
                    for name, row in sorted(failure_tools.items())
                ),
                "",
                "## 旧版・新版の互換検査器の独立位置別計測",
                "",
                f"[全計測位置]({COMPATIBILITY_TOOLS_REPORT.name})・[承認原本](approval-graph-compatibility.json)・[表計算原本](native-spreadsheet-compatibility.json)",
                "同じ合成DBで新旧版を接続した実HTTPと、検査器自身の行・分岐です。本番有効化ではありません。",
                "",
                "| 対象 | C0 | C1 |",
                "| --- | ---: | ---: |",
                *(
                    f"| {name} | {row['line'][0]}/{row['line'][1]} | {row['branch'][0]}/{row['branch'][1]} |"
                    for name, row in sorted(compatibility.items())
                ),
                "",
                *frontend_build_summary(frontend_build),
                "",
                "## ブラウザー専用の行・分岐計測",
                "",
                *browser_coverage_summary(json.loads((out / BROWSER_COVERAGE.name).read_text())["report"]),
                "",
                "## 表計算有効版の独立ブラウザー計測",
                "",
                *native_coverage_summary(
                    json.loads((out / NATIVE_COVERAGE.name).read_text())["measurements"]["report"]
                ),
                "",
                "## 配布Wasm純処理の独立単体検査",
                "",
                f"[全計測位置と独立fixture証跡]({NATIVE_PURE.name})",
                *native_pure_summary(json.loads((out / NATIVE_PURE.name).read_text())["report"]),
            ],
        )
    from packages.tools.ci.guide_traceability import write as write_guide_traceability

    write_guide_traceability(
        out, json.loads((out / "requirements.json").read_text(encoding="utf-8")), verify=require_infra
    )
    guide = ["# 役割別クイックスタート", "", "[全受入条件と役割別の画面索引](guide-traceability.md)"]
    for role, steps in GUIDES.items():
        guide.extend(["", f"## {role}"])
        for number, (page, key, instruction) in enumerate(steps, 1):
            guide.extend(["", f"### {number}. {page}", "", instruction])
            picture = f"screenshots/{key}.png"
            if (out / picture).is_file():
                guide.extend(["", f"![{page}の操作箇所]({picture})"])
            elif require_infra:
                raise ValueError(f"操作案内の画像がありません。{picture}")
    save(out / "quickstart.md", guide)
    links.append(("役割別クイックスタート", "quickstart.md"))
    links.append(("全受入条件と操作ガイド・画面追試", "guide-traceability.md"))
    if require_infra:
        from packages.tools.ci.input_observations import write as write_inputs

        write_inputs(out)
        links.append(("画面入力の宣言・実行範囲と受入結果", "input-observations.md"))
    for title, filename in (
        ("受入条件別の証跡", "evidence.md"),
        ("条件ID別の合否・実行元", "condition-results.json"),
        ("試験配備の失敗検知と復旧", "recovery.json"),
        ("品質ゲートの運用と引き継ぎ", "quality-gates.md"),
        ("配布入口と孤立・循環・未到達資材の差分", "reachability.json"),
        ("変更の静的影響候補・未追跡・宣言照合（実行合格とは別）", "pr-impact.json"),
        ("操作別のHTTP応答と受入テスト", "http-contracts.md"),
        ("パッケージ別カバレッジ実測値", "coverage.md"),
        ("監査照会の実測値とSQLiteの実行計画", "audit-scale.json"),
    ):
        if (out / filename).is_file():
            links.append((title, filename))
    if (out / "demo-review/index.html").is_file():
        links.append(("文継のデモと実画面の比較", "demo-review/index.html"))
    elif (out / "demo-review/manifest.json").is_file():
        links.append(("デモの承認場面と実画面", "demo-review/manifest.json"))
    save(out / "README.md", ["# 文継の設計資料と検証結果", "", *[f"- [{title}]({url})" for title, url in links]])
    check_generated(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--require-infra", action="store_true")
    generate(parser.parse_args().require_infra)
