import argparse
import json
import tomllib
from pathlib import Path

import yaml

from packages.tools.design_docs import api_docs, database_docs, formal_docs, infra_docs, save


def generate(require_infra=False):
    from packages.backend.src.api import app
    from packages.tools.ci.requirements import main as requirements

    requirements()

    out = Path("build/evidence")
    out.mkdir(parents=True, exist_ok=True)
    spec = app.openapi()
    (out / "openapi.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
    api_docs(out, spec)
    database_docs(out)
    formal_docs(out, Path("tests/formal"))
    jobs = yaml.safe_load(Path(".github/workflows/check.yml").read_text(encoding="utf-8"))["jobs"]
    limits = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    rows = [
        "# 完成の定義",
        "",
        *[f"- {step['name']}" for job in jobs.values() for step in job["steps"] if step.get("name")],
        f"- パッケージ別 C0 {limits['line']}％、C1 {limits['branch']}％",
    ]
    (out / "completion.md").write_text("\n".join(rows) + "\n", encoding="utf-8")
    template = Path("cdk.out/Fumitsugi.template.json")
    links = [
        ("API一覧", "api.md"),
        ("OpenAPI", "openapi.json"),
        ("入出力スキーマ", "schemas.md"),
        ("データベース定義", "database.md"),
        ("レコードの読み書き", "crud.md"),
        ("形式仕様の検証条件", "formal.md"),
        ("受入条件", "requirements.json"),
        ("完成の定義", "completion.md"),
    ]
    if require_infra or template.exists():
        infra_docs(out, json.loads(template.read_text(encoding="utf-8")))
        links.append(("AWS構成・設定値", "infrastructure.md"))
    if (out / "evidence.md").is_file():
        links.append(("受入条件別の証跡", "evidence.md"))
    save(out / "README.md", ["# 文継の設計資料と検証結果", "", *[f"- [{title}]({url})" for title, url in links]])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--require-infra", action="store_true")
    generate(parser.parse_args().require_infra)
