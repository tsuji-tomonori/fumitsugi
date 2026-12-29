# 閲覧申請者は進捗と差戻しを確認し、再申請して全段の承認を受けた後に本文と添付を読める。

検査項目 `tests/test_governance.py::test_access_route`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L40 wiki.listing()[0]["requires_request"] → True
L41 not list(wiki.evidence_sections()) → not []
期待した例外 Problem → 文書が見つかりません。
L45 wiki.request_access(d["id"]) == req → {'id': 'cb8ee...0+00:00', ...} == {'id': 'cb8ee...0+00:00', ...}
L46 wiki.access_requests()[0]["stages"][1]["status"] == "未到達" → '\u672a\u5230\u9054' == '\u672a\u5230\u9054'
期待した例外 Problem → この操作を行う権限がありません。
L50 not wiki.access_requests() → not []
L54 wiki.access_requests()[0]["stages"][0]["actor"] == "leader" → 'leader' == 'leader'
期待した例外 Problem → 申請状態または承認経路が変わりました。
L61 wiki.access_requests()[0]["can_vote"] → True
L64 wiki.read(d["id"])["title"] == "復旧手順" → '\u5fa9\u65e7\u624b\u9806' == '\u5fa9\u65e7\u624b\u9806'
L65 len(list(wiki.evidence_sections())) == 1 → 1 == 1
L69 wiki.access_requests()[0]["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
L70 wiki.listing()[0]["requires_request"] → True
L71 wiki.request_access(d["id"])["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
```
