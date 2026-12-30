# 合成した全資源の用途と関数をたどり、割当の境界・超過・未取得を区別する。

検査項目 `tests/architecture/test_infrastructure.py::test_stack_capacity`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L672 all(key in rows for key in data["Resources"]) → True
L673 "未判定" in rows → '未判定' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|AdminGroup|Fumitsugi/AdminGroup ・ 管理者の認証グループ|構成要...能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/step-functions.html)|1・99999|未取得・未取得・未判定|'
L675 all(key in report for key in template.find_resources("AWS::Lambda::Function")) → True
L676 "GET /api/me" in report and "相関ID" in report → ('GET /api/me' in '\n## 関数と出力条件\n\n|論理ID|呼び出し先|出力|確認先|\n|---|---|---|---|\n|ApiHandler5E7490E8|packages.backend.src.api.handler|api・publ...応答時）・OPS\n- `GET /api/documents/{key}/metrics`\u3000api（応答時）・OPS\n- `GET /api/documents/{key}/audit`\u3000api（応答時）・OPS' and '相関ID' in '\n## 関数と出力条件\n\n|論理ID|呼び出し先|出力|確認先|\n|---|---|---|---|\n|ApiHandler5E7490E8|packages.backend.src.api.handler|api・publ...応答時）・O
L679 [margin(n, limit) for n in (9, 10, 11)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
L680 margin(10, None) is None → None is None
期待した例外 ValueError → 割当の出所か値が不正です。
L679 [margin(n, limit) for n in (9, 10, 11)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
L680 margin(10, None) is None → None is None
期待した例外 ValueError → 割当の出所か値が不正です。
L679 [margin(n, limit) for n in (9, 10, 11)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
L680 margin(10, None) is None → None is None
期待した例外 ValueError → 割当の出所か値が不正です。
```
