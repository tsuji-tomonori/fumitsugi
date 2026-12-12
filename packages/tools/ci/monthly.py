"""日本時間の月別に、入口で測った応答と配賦後の円建て費用を照合する。"""

import json
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

TARGET_MS = {"閲覧": 2000, "検索": 4000, "承認": 4000, "質問": 15000}
BUDGET = Decimal(500)
COSTS = {"固定", "従量", "税", "共有"}


def evaluate(month, today, samples, expected, invoice, *, synthetic=False):
    start = date.fromisoformat(month + "-01")
    if start.isoformat()[:7] != month or today < start:
        raise ValueError("対象月を確認してください。")
    closed = today.strftime("%Y-%m") > month
    seen = {}
    for row in samples:
        if row["month"] != month or row["synthetic"] is not synthetic:
            continue
        key = row["id"]
        if not key or row["route"] not in TARGET_MS or (key in seen and seen[key] != row):
            raise ValueError("要求の分類か重複を確認してください。")
        seen[key] = row
    routes = {}
    for name, limit in TARGET_MS.items():
        rows = [row for row in seen.values() if row["route"] == name]
        n = len(rows)
        times = sorted(r["ms"] for r in rows if type(r.get("ms")) is int and r["ms"] >= 0)
        good = sum(r["result"] == "成功" for r in rows)
        p95 = times[(95 * n - 1) // 100] if n and len(times) == n else None
        complete = closed and p95 is not None and expected.get(name) == n
        routes[name] = dict(
            count=n,
            expected=expected.get(name),
            p95_ms=p95,
            limit_ms=limit,
            success=good / n if n else None,
            timeout=sum(r["result"] == "期限超過" for r in rows),
            passed=(good * 100 >= 99 * n and p95 <= limit) if complete else None,
        )
    costs = {}
    if invoice and invoice["month"] == month and invoice["synthetic"] is synthetic:
        parts = invoice["yen"]
        if set(parts) != COSTS:
            raise ValueError("費用の内訳が不足しています。")
        values = [Decimal(str(v)) for v in parts.values()]
        if not all(v.is_finite() and v >= 0 for v in values):
            raise ValueError("費用の値を確認してください。")
        costs = dict(parts=parts, total=str(sum(values)), confirmed=invoice["confirmed"] is True)
    return dict(
        month=month,
        kind="合成" if synthetic else "実績",
        measurement="入口から応答終了まで（日本時間）",
        investigation="権限者はCloudWatchの入口集計と請求明細を同月で照合",
        success_target=0.99,
        routes=routes,
        budget_yen=int(BUDGET),
        cost=costs,
        within_budget=Decimal(costs["total"]) <= BUDGET if closed and costs.get("confirmed") else None,
    )


if __name__ == "__main__":
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    data["today"] = date.fromisoformat(data["today"])
    print(json.dumps(evaluate(**data), ensure_ascii=False, indent=2))
