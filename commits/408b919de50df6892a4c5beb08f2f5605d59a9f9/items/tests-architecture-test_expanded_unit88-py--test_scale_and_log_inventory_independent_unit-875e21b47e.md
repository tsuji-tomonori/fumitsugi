# SQLiteの合成件数・索引・検索順序・権限・ページ・予算とCLIの失敗境界を独立照合する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_scale_and_log_inventory_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L8815 [r[0] for r in rows].count("group") == 2 → 2 == 2
L8816 [r[0] for r in rows].count("doc") == 4 → 4 == 4
L8817 [r[0] for r in rows].count("rev") == 8 → 8 == 8
L8818 [r[0] for r in rows].count("index") == 8 → 8 == 8
L8819 [r[0] for r in rows].count("audit") == 8 → 8 == 8
L8820 rows[1][1]["published"] == "p0000-d000-v2" → 'p0000-d000-v2' == 'p0000-d000-v2'
L8821 rows[1][1]["request_access"] and not rows[8][1]["request_access"] → (True and not False)
L8823 audit["history_rows"] == 11 and audit["returned"] == 2 → (11 == 11 and 2 == 2)
L8824 audit["engine"] == "SQLite" and audit["vm_steps_under"] <= 600 → ('SQLite' == 'SQLite'
L8827 result["authorized"] == 18 and result["documents"] == 24 and result["audit_events"] == 288 → (18 == 18 and 24 == 24 and 288 == 288)
L8828 result["revisions"] == 72 and result["requires_approval"] == 6 → (72 == 72 and 6 == 6)
L8829 result["commit"] == "a" * 40 and len(result["dataset_sha256"]) == 64 → ('aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
L8830 result["audit_index"]["history_rows"] == 291 → 291 == 291
期待した例外 ValueError → queries の予算超過: 9 > 8
期待した例外 ValueError → decoded_payload_bytes の予算超過: 19201 > 19200
期待した例外 ValueError → p95_ms の予算超過: 1501 > 1500
期待した例外 ValueError → 文書別の索引照会を確認できません。['SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id>? AND id<?)', 'SEARCH entries USING INDEX sqlite_autoindex_entries_1 (kind=? AND id<?)'] progress=0
期待した例外 ValueError → 検索の順序・許可版が期待と異なります。
期待した例外 ValueError → 検索の順序・許可版が期待と異なります。
期待した例外 ValueError → 末尾ページの内容が異なります。
期待した例外 ValueError → 監査明細の出力が異なります。
期待した例外 Problem → 別の失敗
L8865 err.value.code == 404 → 404 == 404
期待した例外 ValueError → 監査担当者以外に明細が開示されました。
期待した例外 SystemExit → 2
L8877 err.value.code == 2 → 2 == 2
L8880 json.loads(capsys.readouterr().out)["history_rows"] == 12 → 12 == 12
L8884 json.loads(capsys.readouterr().out)["projects"] == 8 → 8 == 8
L9047 len(sites) == 9 and sum(map(len, sites.values())) == 10 → (9 == 9 and 10 == 10)
L9051 f"| `{route}` | `Api` |" in report → '| `GET /api/example` | `Api` |' in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象のロググループ：`Group`。配送関数：`Repor...loudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。\nLambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。\n'
L9051 f"| `{route}` | `Api` |" in report → '| `POST /api/example` | `Api` |' in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象のロググループ：`Group`。配送関数：`Repor...loudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。\nLambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。\n'
L9051 f"| `{route}` | `Api` |" in report → '| `HEAD /api/other` | `Api` |' in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象のロググループ：`Group`。配送関数：`Repor...loudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。\nLambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。\n'
L9052 "synthetic-not-a-log-value" not in report and "配送関数" in report → ('synthetic-not-a-log-value' not in '# API・Lambd...時間帯を案内します。\n'
L9053 "実環境のログ" in report and "不正な相関" in report → ('実環境のログ' in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象のロググループ：`Group`。配送関数：`Repor...loudWatchの閲覧権限が必要です。配送関数自身は通知元から外し、転送元グループも照合します。\nLambdaが生成する形式のストリーム名だけをリンクに使います。不明な名前は転記せず、固定の購読グループと調査時間帯を案内します。\n' and '不正な相関' in '# API・Lambdaのログ経路\n\nFastAPIのOpenAPIとCDKの合成結果を突合した設計情報です。実環境のログや通知を読み出した結果ではありません。\n\n通知対象のロググループ：`Group`。配送関数：`Repor...loudWatchの
L9054 all(f"`{key[0]}:{line}`" in report for key, lines in sites.items() for line in lines) → True
L9055 logs.applies("POST /api/{proxy+}", "post", "/api/nested/path") → True
L9056 not logs.applies("POST /api/{proxy+}", "get", "/api/nested/path") → not False
L9057 not logs.applies("ANY /api/{proxy+}", "get", "/api/") → not False
L9058 (
        logs.operation_functions(spec, {"GET /api/example": "Exact", "ANY /api/{proxy+}": "Api"})[
            "GET /api/example"
        ]
        == "Exact"
    ) → 'Exact' == 'Exact'
期待した例外 ValueError → APIのログ経路が不明または重複しています。GET /api/example
期待した例外 ValueError → CloudFormationの参照先を解決できません。
期待した例外 ValueError → CloudFormationの参照先を解決できません。
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
期待した例外 ValueError → 業務ログの障害購読条件が登録と一致しません。
期待した例外 ValueError → 障害の通知経路は合成結果上で一意である必要があります。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路の関数またはロググループが不明です。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → APIの関数が業務ログの通知対象から外れています。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務ログの形式はJSONである必要があります。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害通知の配送関数を通知元に含められません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務イベントの掲載先がありません。index
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → AWS実行ログ専用の業務関数が障害通知対象から外れています。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → AWS実行ログ専用の業務関数が障害通知対象から外れています。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → AWS実行ログ専用の業務関数が障害通知対象から外れています。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 配送関数の通知元グループが購読先と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 障害の通知経路または配送権限が合成結果と一致しません。
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → APIの統合先を解決できません。ANY /api/{proxy+}
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → APIの統合先を解決できません。ANY /api/{proxy+}
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → APIの関数が不明または重複しています。ANY /api/{proxy+}
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → APIの関数が不明または重複しています。ANY /api/{proxy+}
L9079 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
L9121 (tmp_path / "log-inventory.md").read_text() == report → '# API\u30fbL...u3059\u3002\n' == '# API\u30fbL...u3059\u3002\n'
期待した例外 ValueError → 業務イベントの掲載先がありません。index、publication
期待した例外 ValueError → 業務ログの出力式が不明です。
期待した例外 ValueError → 業務ログの種別が不明です。
期待した例外 ValueError → 業務ログの種別が不明です。
期待した例外 ValueError → APIログの出力式が不明です。
期待した例外 ValueError → 業務ログの実出力箇所と運用台帳が一致しません。
期待した例外 ValueError → 業務ログ型の種別と出力箇所が一致しません。
```
