# 明示的な照会だけで非公開の割当記録を保存し、失敗時は前回の残量・認証情報・生のエラーを残さない。

検査項目 `tests/architecture/test_account_capacity.py::test_capacity_account_local_record`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L164 data["status"] == "取得済" and data["region"] == REGION and data["account_checked"] → ('\u53d6\u5f97\u6e08' == '\u53d6\u5f97\u6e08'
L165 data["source"]["sha"] == sha and data["reservation"]["remaining"] == 20 → ('405a64c44b16...304734b41a47b' == '405a64c44b16...304734b41a47b'
L166 data["endpoint"] == quota.RESOURCE and data["policy"] == quota.RESERVE → ('https://docs...Settings.html' == 'https://docs...Settings.html'
L167 datetime.fromisoformat(data["at"]).tzinfo and output.stat().st_mode & 0o777 == 0o600 → (datetime.timezone.utc and (33152 & 511) == 384)
L168 not output.is_relative_to(REPORT.parent) and not Path("build/evidence").exists() → (not False and not False)
L169 ACCOUNT not in output.read_text() + capsys.readouterr().out → '111111111111' not in '{"account_c...n に保存しました。\n'
期待した例外 SystemExit → 追加を見込んだ予約数が予約可能な残量を超えています。
L173 json.loads(output.read_text())["reservation"]["remaining"] == -1 → -1 == -1
期待した例外 SystemExit → 配布版・対象・取得権限と割当を確認できません。残量は未取得です。
L180 latest["status"] == "未取得" and latest["reservation"] is None → ('\u672a\u53d6\u5f97' == '\u672a\u53d6\u5f97'
L181 ACCOUNT not in output.read_text() + capsys.readouterr().err → '111111111111' not in '{"at": "202...s": "未取得"}\n'
```
