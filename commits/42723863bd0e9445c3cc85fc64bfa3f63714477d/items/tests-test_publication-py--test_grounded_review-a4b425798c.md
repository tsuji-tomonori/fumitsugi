# 承認済み規程と版・節の引用から三値を再現し、失効した閲覧権を確認する。

検査項目 `tests/test_publication.py::test_grounded_review`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
期待した例外 Problem → この操作を行う権限がありません。
L160 reviews.rules()[0]["approved_by"] == "lead" → 'lead' == 'lead'
期待した例外 Problem → 引用が指定の節と一致しません。
期待した例外 Problem → 観点が重複しているか規程に含まれていません。
期待した例外 Problem → 指定の節が存在しません。
L176 partial["verdict"] == "根拠不足" → <Verdict.UNKN...\u4e0d\u8db3'> == '\u6839\u62e0\u4e0d\u8db3'
L178 missing["verdict"] == "根拠不足" → <Verdict.UNKN...\u4e0d\u8db3'> == '\u6839\u62e0\u4e0d\u8db3'
L179 [(line["check"], line["evidence"] is None) for line in missing["trace"]] == [
        ("復旧", False),
        ("責任者", True),
    ] → [('復旧', False), ('責任者', True)] == [('復旧', False), ('責任者', True)]
L184 passed["verdict"] == reviews.replay(passed["id"])["verdict"] == "OK" → <Verdict.PASS: 'OK'> == 'OK'
L185 reviews.evaluate(rule["id"], [{**fact, "holds": False}])["verdict"] == "NG" → <Verdict.FAIL: 'NG'> == 'NG'
期待した例外 Problem → 根拠を閲覧できません。
```
