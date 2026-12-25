"""受入の適用範囲、実行結果と開発規則を検査対象から組み立てる。"""

import io
import json
import re
import tokenize
from typing import NamedTuple

from packages.tools.ci.formal_scope import BINDINGS
from packages.tools.ci.registry import catalog
from packages.tools.ci.suite_layout import SUITES
from packages.tools.design_docs import save


class Rule(NamedTuple):
    identifier: str
    scope: str
    why: str
    test: str


RULES = (
    Rule("DEV-001", "API・要求", "公開操作と要件の対応を保つ", "test_requirement_changes"),
    Rule("DEV-002", "権限・配布", "文字列の直接実行とテスト用依存の混入を防ぐ", "test_source_safety"),
    Rule("DEV-003", "配備", "別の試行を配備しない", "test_retry_selection"),
    Rule("DEV-004", "受入", "意図しない失敗を合格にしない", "test_mutation_judgement"),
    Rule("DEV-005", "Git", "共有履歴を保持し機密値を防ぐ", "test_repository_hooks"),
    Rule("DEV-006", "配布", "検査した資材と配備する資材をそろえる", "test_offline_inventory"),
    Rule("DEV-007", "網羅率", "未計測の配布ソースを見逃さない", "test_coverage_inventory"),
    Rule("DEV-008", "障害", "既存の正常な操作を維持する", "test_regression_control"),
    Rule("DEV-009", "依存", "取得失敗を監査成功と区別する", "test_audit_outcomes"),
    Rule("DEV-010", "証跡", "本文と認証情報の混入を防ぐ", "test_masked_http_trace"),
    Rule("DEV-011", "開発規則", "抑止や未実行の理由を追跡する", "test_rule_inventory"),
    Rule(
        "DEV-012",
        "画面の依存",
        "純粋な編集処理から画面・取り込み処理への逆依存を禁止し、共通のリンク解析を一箇所で維持する",
        "test_dependency_rule_examples",
    ),
)


def suppressions(text):
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type != tokenize.COMMENT:
            continue
        value = token.string
        if re.match(
            r"#\s*(?:noqa|type:\s*ignore|pyright:\s*ignore|ruff:\s*noqa)", value, re.I
        ) and not re.fullmatch(
            r"# (?:noqa: [A-Z]+\d+|(?:type|pyright): ignore\[[\w-]+\])\s+#\s*[^\s]{6,}.*", value
        ):
            raise ValueError(f"規則と理由のない抑止: {token.start[0]}")


def rules(results):
    seen = set()
    for item in RULES:
        matches = [(cid, row) for cid, row in results.items() if row["test"] == item.test]
        if item.identifier in seen or len(matches) != 1 or not item.why.strip():
            raise ValueError(f"規則の参照不正: {item.identifier}")
        seen.add(item.identifier)
        [(cid, row)] = matches
        if row["status"] != "合格" or not row["cases"] or any(case["result"] != "合格" for case in row["cases"]):
            raise ValueError(f"開発規則が未実行または未達: {cid}")
        yield f"| {item.identifier} | {item.scope} | {item.why} | [{cid}]({row['cases'][0]['item']}) | {row['status']} |"


def write(out):
    data = json.loads((out / "condition-results.json").read_text())["conditions"]
    req = json.loads((out / "requirements.json").read_text())
    ids = {cid for goal in catalog().values() for cid in goal["conditions"]}
    if ids != set(data):
        raise ValueError("受入条件の掲載漏れです。")
    lines = [
        "# 開発規則と検証の範囲",
        "",
        "| ID | 範囲 | 目的 | 正負対照 | 実測 |",
        "|---|---|---|---|---|",
        *rules(data),
        "",
        "API商品の外部中継やSDK配布は文継の対象外。",
        "",
        "## 条件別の追試",
        "",
    ]
    for cid, row in sorted(data.items()):
        lines.extend([f"### {cid}", "", f"[業務目的](objectives.md#{row['objective'].lower()})　{row['status']}"])
        sources = BINDINGS.get(cid, ())
        if sources:
            scope = "Leanの規程判定" if any(p.endswith(".lean") for p in sources) else "有限モデルと実装再生"
            lines.append(f"{scope}　{'、'.join(sources)}。対象は列挙した状態と操作に限る。")
        else:
            lines.append("実装検査。対応する独立モデルを登録していないため、形式保証の対象外。")
        for case in row["cases"]:
            node = case["node"]
            path = node.partition("::")[0]
            claim = req[node.partition("[")[0]]
            lines.append(f"- {SUITES[path][0]}　[{claim}]({case['item']})　{case['result']}")
            lines.append(f"  - `uv run --locked --all-groups pytest -q '{node}'`")
        lines.append("")
    save(out / "assurance.md", lines)
