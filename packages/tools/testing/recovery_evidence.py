"""隔離復旧の実測値を同じJUnitの検査式・ソースに結ぶ。"""

import ast
import json
from datetime import datetime, timezone
from pathlib import Path

from packages.tools.testing.recovery import source_identity, validate_receipt

NODE = "tests/architecture/test_infrastructure.py::test_isolated_recovery"
KEY = "isolated_recovery122"


def assertion_line():
    path, name = NODE.split("::")
    definition = next(
        node
        for node in ast.parse(Path(path).read_text()).body
        if isinstance(node, ast.FunctionDef) and node.name == name
    )
    lines = [
        node.lineno
        for node in definition.body
        if isinstance(node, ast.Assert)
        and ast.unparse(node.test) == "validate_receipt(execution, source_identity(), data) is None"
    ]
    if len(lines) != 1:
        raise ValueError("復元と構成を照合する検査式がありません。")
    return lines[0]


def render(values, node):
    if node != NODE:
        if KEY in values:
            raise ValueError("隔離復旧の証跡が別の受入条件に登録されています。")
        return []
    if len(values.get(KEY, [])) != 1:
        raise ValueError("隔離復旧の実測証跡が欠落または重複しています。")
    result = json.loads(values[KEY][0])
    validate_receipt(result, source_identity())
    if assertion_line() not in {int(line) for line in values.get("assertion_line", [])}:
        raise ValueError("隔離復旧の検査式が未実行です。")

    def wall(key):
        return datetime.fromtimestamp(result[key] / 1_000_000_000, timezone.utc).isoformat(timespec="milliseconds")

    return [
        "#### 隔離復旧の局所実測（OPS-050）",
        f"- 対象コミット：`{result['source']['sha']}`、合成構成/復元点指紋：`{result['template_fingerprint']}` / `{result['checkpoint_fingerprint']}`",
        f"- 復元点 {wall('point')} ・ 復元開始 {wall('start')} ・ 再開 {wall('resumed')} ・ 削除確認 {wall('deleted')}",
        f"- 合成RPO {result['rpo_ns'] / 1_000_000_000:.6f} 秒、合成RTO {result['rto_ns'] / 1_000_000_000:.6f} 秒、再開後の片付け {result['cleanup_ns'] / 1_000_000_000:.6f} 秒。単調時計から算出。",
        f"- 実観測：承認判断 {result['measurements']['decision_records']} 票、取消世代 {result['measurements']['retained_revocations']} 件、未復元版 {result['measurements']['lost_revisions']} 件、中断・破損の拒否 {result['measurements']['failed_restore_attempts']} 回。",
        f"- 対象は `{result['target']}` の合成DB・原本、外部利用額 {result['budget_yen']} 円。",
        "- 結果：" + "、".join(result["observations"]),
        "- 実演習未実施：" + "、".join(result["unavailable"]),
        "- 本番のRPO・RTOは未確定。合成結果から推定しない。",
    ]
