# 合成設定とソースを並べ替えても台帳が一致し、変更した方式を反映し未知の方式と秘密値を除外する。

検査項目 `tests/architecture/test_infrastructure.py::test_crypto_inventory`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L640 (right / name).read_text() == content and secret not in content → ('[\n  {\n    ...8f"\n  }\n]\n' == '[\n  {\n    ...8f"\n  }\n]\n'
L641 all(
            value in content
            for value in ("RS256", "HMAC-SHA-256", "PKCE / S256", "verify-full", "sigv4", "AES256")
        ) → True
L640 (right / name).read_text() == content and secret not in content → ('# \u6697\u53...-approved/)\n' == '# \u6697\u53...-approved/)\n'
L641 all(
            value in content
            for value in ("RS256", "HMAC-SHA-256", "PKCE / S256", "verify-full", "sigv4", "AES256")
        ) → True
期待した例外 ValueError → 認証構成の対応付けが必要です。
L654 "TLSv1.2_2025" in result and secret not in result → ('TLSv1.2_2025' in '[{"用途": "DB接続", "方式": "TLS / verify-full", "保護対象": "DB認証と文書メタデータ", "AWS依存": "Aurora DSQL", "移行判断": "接続側のCAとサーバー対応を照合"...名", "方式": "sigv4 / always", "保護対象": "公開サイトのS3取得", "AWS依存": "CloudFront・S3", "移行判断": "AWSの署名方式に追随", "回帰検査": "OPS-040"}]' and 'private-exa...secret-value' not in '[{"用途": "DB... "OPS-040"}]'
期待した例外 ValueError → 未分類の暗号設定です。値を出力せずに停止しました。
L660 source_algorithms(fixture) == {"SHA-384"} → {'SHA-384'} == {'SHA-384'}
期待した例外 ValueError → 未分類の暗号設定です。値を出力せずに停止しました。
```
