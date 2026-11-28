import json
import sys
import tomllib
from pathlib import Path


def main():
    limits = tomllib.loads(Path("pyproject.toml").read_text())["tool"]["fumitsugi"]["coverage"]
    files = json.loads(Path("build/coverage.json").read_text())["files"]
    for package in ("backend", "database", "agent", "model"):
        entries = [
            data["summary"]
            for path, data in files.items()
            if f"packages/{package}/src/" in path.replace(chr(92), "/")
        ]
        if not entries:
            sys.exit(f"{package}: 測定値がありません。")
        for name, numerator, denominator in [
            ("line", "covered_lines", "num_statements"),
            ("branch", "covered_branches", "num_branches"),
        ]:
            total = sum(r[denominator] for r in entries)
            percent = 100 * sum(r[numerator] for r in entries) / total if total else 100
            print(f"{package} {name}: {percent:.1f}%")
            if percent < limits[name]:
                sys.exit(1)


if __name__ == "__main__":
    main()
