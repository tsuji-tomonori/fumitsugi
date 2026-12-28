# 検証担当者は古い判定による許可、競合成功、二重履歴、同期点の欠測、過剰再送と応答消失の誤分類を拒否する。

検査項目 `tests/architecture/test_conflict_schedule.py::test_schedule_integrity`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L23 model.PAIRS.keys() == {"admin", "move", "epoch", "publish", "grant", "search", "quote", "worker"} → dict_keys(['a...e', 'worker']) == {'admin', 'ep... 'quote', ...}
L24 model.outcome("admin", False)["admins"] == ["operator"] → ['operator'] == ['operator']
L25 model.outcome("admin", True)["admins"] == ["other"] → ['other'] == ['other']
L26 model.outcome("move", True)["parent"] is None → None is None
L27 model.outcome("epoch", False)["status"] == "承認待ち" → '\u627f\u8a8d\u5f85\u3061' == '\u627f\u8a8d\u5f85\u3061'
L28 model.outcome("grant", True)["generation"] == 5 → 5 == 5
L29 model.outcome("publish", True)["audit"] == ["公開", "承認"] → ['公開', '承認'] == ['公開', '承認']
L30 model.outcome("worker", True)["notifications"] == [["index", "r5"], ["notice", "r5"]] → [['index', 'r...otice', 'r5']] == [['index', 'r...otice', 'r5']]
期待した例外 ValueError → 競合の組と順序が未登録です。
期待した例外 ValueError → 競合の組と順序が未登録です。
期待した例外 ValueError → 競合の組と順序が未登録です。
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。admin ['admins']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。quote ['hits']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。search ['latest']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。move ['parent']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。epoch ['status']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。publish ['versions']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['audit']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。worker ['duplicate']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。lost-publish ['unchanged']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['connections']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → 競合の順序、応答、再送または確定行が不一致です。grant ['events']
期待した例外 ValueError → SQLの同期点が実測されていません。
期待した例外 ValueError → 未登録の同期点です。
L85 len(report["cases"]) == 18 and report["attempt"] == 3 → (18 == 18 and 3 == 3)
L86 report["source"] == graph["source"] and report["boundary"] == boundary → ({'run': '5', ...aaaaaaaaaaaa'} == {'sha': 'aaaa...', 'run': '5'}
L87 "実DSQLの計測を含めない" in (tmp_path / "conflicts.md").read_text() → '実DSQLの計測を含めない' in '# 二者の確定順と応答消失\n\n対象版 `aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa`\u3000実行 5\u3000試行 3\n\nSQLiteの独立接続で読取時点を固定。書込み競合の実験では...\u3000接続 2\u3000同期点 9\n- [tests/test_conflict_schedules.py::test_response_loss[grant]](item.md)\u3000接続 2\u3000同期点 9\n'
期待した例外 ValueError → 競合再生の実行原本に過不足があります。
期待した例外 ValueError → 外部送信または模擬競合の扱いが一致しません。
```
