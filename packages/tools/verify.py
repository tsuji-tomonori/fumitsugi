import json
import tomllib
from pathlib import Path

import yaml


def generate():
    from packages.backend.src.api import app
    from packages.tools.ci.requirements import main as requirements

    requirements()

    out = Path("build/evidence")
    out.mkdir(parents=True, exist_ok=True)
    (out / "openapi.json").write_text(json.dumps(app.openapi(), ensure_ascii=False, indent=2), encoding="utf-8")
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
    if template.exists():
        resources = json.loads(template.read_text())["Resources"]
        (out / "infrastructure.md").write_text(
            "# AWS構成\n\n" + "\n".join(f"- {key} — {v['Type']}" for key, v in resources.items()) + "\n",
            encoding="utf-8",
        )


if __name__ == "__main__":
    generate()
