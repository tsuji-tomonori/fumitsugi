# OpenAPIのURL制約変更、拒否・競合・依存先障害の応答掲載漏れ・検査未実行を独立に検出する。

検査項目 `tests/architecture/test_http_evidence.py::test_negative_http_receipts_are_independent`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1405 missing_negative_receipts(expected, checked) == [] → [] == []
L1416 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'GET /api/me ...journey\uff09' == 'GET /api/me ...journey\uff09'
L1416 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'GET /api/app..._change\uff09' == 'GET /api/app..._change\uff09'
L1416 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'GET /api/gro...itation\uff09' == 'GET /api/gro...itation\uff09'
L1416 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'POST /api/do...preview\uff09' == 'POST /api/do...preview\uff09'
L1416 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'PUT /api/met...ontract\uff09' == 'PUT /api/met...ontract\uff09'
L1416 missing == f"{route[0]} {route[1]} → {status}: 操作別の拒否・境界検査が未実行（{key}：{node}）" → 'GET /api/pro...contact\uff09' == 'GET /api/pro...contact\uff09'
期待した例外 ValueError → OpenAPIに拒否応答がありません: POST /api/invitations → 503
期待した例外 ValueError → OpenAPIのURL入力制約と境界検査の差分があります。
期待した例外 ValueError → OpenAPIのURL入力制約と境界検査の差分があります。
期待した例外 ValueError → 共通HTTP拒否検査が未登録です: GET /api/profile → 403
期待した例外 ValueError → 共通HTTP拒否検査が未登録です: GET /api/profile → 500
期待した例外 ValueError → ブラウザー証明の拒否検査が未登録です: GET /api/profile → missing-cookie
期待した例外 ValueError → ブラウザー証明の拒否検査が未登録です: GET /api/profile → mismatched-cookie
L1460 len(DECLARED_ONLY_422) == 6 → 6 == 6
L1461 "個別422は未実測" in unmeasured_reason("GET", "/api/documents/{key}/versions", "422") → '個別422は未実測' in '宣言のみ・個別未実測（文字列keyのみの自動生成応答定義。不存在は404、個別422は未実測）'
期待した例外 ValueError → 422の宣言のみの経路に入力制約の変更があります: GET /api/documents/{key}/versions
期待した例外 ValueError → 公開HTTP操作・入力の母集団差分: []
期待した例外 ValueError → 認証資格情報を同時に必要とするHTTP契約が変更されています。
L1483 validation_body(valid_error) → True
L1492 not validation_body(invalid) → not False
L1492 not validation_body(invalid) → not False
L1492 not validation_body(invalid) → not False
L1492 not validation_body(invalid) → not False
L1492 not validation_body(invalid) → not False
L1492 not validation_body(invalid) → not False
期待した例外 ValueError → HTTPエラー本文の型・必須項目・追加項目禁止の契約が変更されています。
期待した例外 ValueError → 対象404の拒否検査が未登録です: GET /api/reviews/{key}
期待した例外 ValueError → 承認経路試行の競合検査が未登録です。
期待した例外 ValueError → 回答問い合わせの証明ヘッダー・本人限定・本文禁止の契約が変更されています。
期待した例外 ValueError → 回答問い合わせの証明ヘッダー・本人限定・本文禁止の契約が変更されています。
期待した例外 ValueError → 回答問い合わせの証明境界が未登録です。
期待した例外 ValueError → 本文入力の必須項目・追加禁止・フィールドの差分: Revision
期待した例外 ValueError → 本文入力スキーマの境界・型・既定値・組合せの差分: ['Section']
期待した例外 ValueError → 本文入力スキーマの境界・型・既定値・組合せの差分: ['Query']
期待した例外 ValueError → 本文入力スキーマの境界・型・既定値・組合せの差分: ['ApprovalStage']
期待した例外 ValueError → 正常側・連絡先照合のHTTP検査が未登録です。
期待した例外 ValueError → 本文入力の境界検査が未登録です: PUT-/api/profile-expected-required
期待した例外 ValueError → URL入力の境界検査が未登録です: [('tests/test_http_contracts.py::test_openapi_parameters', 'PUT-/api/metadata/{key}-key-0')]
```
