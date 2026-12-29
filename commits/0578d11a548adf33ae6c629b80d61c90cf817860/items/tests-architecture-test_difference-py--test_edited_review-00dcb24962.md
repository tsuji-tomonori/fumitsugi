# 本文編集は元のコード検査を打ち切らず、最新の正文と同じPR・同じ版の成功した原本だけを照合する。

検査項目 `tests/architecture/test_difference.py::test_edited_review`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L305 check[True]["pull_request"]["types"] == ["opened", "synchronize", "reopened"] → ['opened', 's...', 'reopened'] == ['opened', 's...', 'reopened']
L306 check[True]["schedule"] and edited[True]["pull_request"]["types"] == ["edited"] → ([{'cron': '18 17 * * 1'}] and ['edited'] == ['edited']
L307 set(edited["jobs"]) == {"review"} and edited["concurrency"]["group"] != check["concurrency"]["group"] → ({'review'} == {'review'}
L308 edited["permissions"] == {"contents": "read", "actions": "read", "pull-requests": "read"} → {'contents': ...ests': 'read'} == {'contents': ...ests': 'read'}
L376 calls == ["要求", "理由・参照"] and receipt["code"] == prior and receipt["source"] == SOURCE → (['要求', '理由・参照'] == ['要求', '理由・参照']
L377 receipt["body_sha256"] == new["declaration"]["body_sha256"] → '35c33f61c017...ab30eb2e901c4' == '35c33f61c017...ab30eb2e901c4'
L378 receipt["body_sha256"] != original["declaration"]["body_sha256"] → '35c33f61c0173d899df591e76a57cd1eb85b493451019833994ab30eb2e901c4' != 'a886de2e592b97ab0b10574cdc68dcac76022f7972a00fcb4403762c3770972e'
期待した例外 ValueError → 本文、PR、先端、比較版が最新の編集と一致しません。
期待した例外 ValueError → 本文、PR、先端、比較版が最新の編集と一致しません。
期待した例外 ValueError → 本文、PR、先端、比較版が最新の編集と一致しません。
期待した例外 ValueError → 本文、PR、先端、比較版が最新の編集と一致しません。
期待した例外 ValueError → 本文、PR、先端、比較版が最新の編集と一致しません。
期待した例外 ValueError → 本文、PR、先端、比較版が最新の編集と一致しません。
期待した例外 ValueError → 本文、PR、先端、比較版が最新の編集と一致しません。
期待した例外 ValueError → 別のPR、版、試行、または古い本文の検査です。
期待した例外 ValueError → 別のPR、版、試行、または古い本文の検査です。
期待した例外 ValueError → 別のPR、版、試行、または古い本文の検査です。
期待した例外 ValueError → 検査したコードの影響範囲が異なります。
期待した例外 ValueError → ツリー、依存、実行方針または入力が異なります。
期待した例外 ValueError → ツリー、依存、実行方針または入力が異なります。
期待した例外 ValueError → ツリー、依存、実行方針または入力が異なります。
期待した例外 ValueError → 最新試行の原本が失効・欠落・重複しています。
期待した例外 ValueError → 成果物が別の版または実行です。
期待した例外 ValueError → 検査原本が変更されています。
期待した例外 ValueError → 検査原本の構成が異なります。
期待した例外 ValueError → 成果物を全件照合できません。
期待した例外 ValueError → 検査中に本文または最新の実行が変わりました。
```
