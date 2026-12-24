# OpenAPIのURL制約変更、拒否・競合・依存先障害の応答掲載漏れ・検査未実行を独立に検出する。

検査項目 `tests/architecture/test_http_evidence.py::test_negative_http_receipts_are_independent`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1382 missing_negative_receipts(expected, checked) == [] → [] == []
L1393 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'PUT /api/met..._errors\uff09' == 'PUT /api/met..._errors\uff09'
L1393 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'GET /api/doc...journey\uff09' == 'GET /api/doc...journey\uff09'
L1393 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'POST /api/do...journey\uff09' == 'POST /api/do...journey\uff09'
L1393 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'PUT /api/met...ameters\uff09' == 'PUT /api/met...ameters\uff09'
L1393 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'POST /api/in...itation\uff09' == 'POST /api/in...itation\uff09'
期待した例外 ValueError → OpenAPIに拒否応答がありません: POST /api/invitations → 503
期待した例外 ValueError → OpenAPIのURL入力制約と境界検査の差分があります。
期待した例外 ValueError → OpenAPIのURL入力制約と境界検査の差分があります。
期待した例外 ValueError → URL入力の境界検査が未登録です: [('tests/test_http_contracts.py::test_openapi_parameters', 'PUT-/api/metadata/{key}-key-0')]
```
