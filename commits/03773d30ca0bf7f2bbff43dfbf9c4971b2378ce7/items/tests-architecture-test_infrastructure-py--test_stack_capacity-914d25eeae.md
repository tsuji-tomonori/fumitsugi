# 合成した全資源の用途と関数をたどり、割当の境界・超過・未取得を区別する。

検査項目 `tests/architecture/test_infrastructure.py::test_stack_capacity`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L394 all(key in rows for key in data["Resources"]) → True
L395 "未判定" in rows → '未判定' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|管理タグ|依存先|\n|---|---|---|---|\n|AdminGroup|構築パスなし ・ AWS::Cognito::UserPoolGroup|タグ未観測|U...判定|未取得|未取得|\n|最大関数サイズ（バイト）|未取得|アカウント|未取得|未判定|未取得|未取得|\n|同時実行|未取得|公式|未取得|未判定|未取得|未取得|\n|同時実行|未取得|アカウント|未取得|未判定|未取得|未取得|'
L397 all(key in report for key in template.find_resources("AWS::Lambda::Function")) → True
L398 "GET /api/me" in report and "相関ID" in report → ('GET /api/me' in '\n## 関数と出力条件\n\n|論理ID|呼び出し先|出力|確認先|\n|---|---|---|---|\n|ApiHandler5E7490E8|packages.backend.src.api.handler|api・publ...応答時）・OPS\n- `GET /api/documents/{key}/metrics`\u3000api（応答時）・OPS\n- `GET /api/documents/{key}/audit`\u3000api（応答時）・OPS' and '相関ID' in '\n## 関数と出力条件\n\n|論理ID|呼び出し先|出力|確認先|\n|---|---|---|---|\n|ApiHandler5E7490E8|packages.backend.src.api.handler|api・publ...応答時）・O
L401 [margin(n, limit) for n in (9, 10, 11)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
L402 margin(10, None) is None → None is None
期待した例外 ValueError → 割当の出所か値が不正です。
L401 [margin(n, limit) for n in (9, 10, 11)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
L402 margin(10, None) is None → None is None
期待した例外 ValueError → 割当の出所か値が不正です。
L401 [margin(n, limit) for n in (9, 10, 11)] == [1, 0, -1] → [1, 0, -1] == [1, 0, -1]
L402 margin(10, None) is None → None is None
期待した例外 ValueError → 割当の出所か値が不正です。
```
