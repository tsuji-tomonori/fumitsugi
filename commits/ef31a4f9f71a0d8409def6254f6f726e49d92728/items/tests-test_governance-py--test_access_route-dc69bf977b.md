# 閲覧申請者は進捗と差戻しを確認し、再申請して全段の承認を受けた後に本文と添付を読める。

検査項目 `tests/test_governance.py::test_access_route`

#### 実行コマンド

```sh
python -m pytest --cov=packages.backend.src --cov=packages.database.src --cov=packages.agent.src --cov=packages.model.src --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 観測結果

```text
L41 wiki.listing()[0]["requires_request"] → True
L42 not list(wiki.evidence_sections()) → not []
L46 wiki.request_access(d["id"]) == req → {'id': 'ced4c...editor'], ...} == {'id': 'ced4c...editor'], ...}
L47 wiki.access_requests()[0]["stages"][1]["status"] == "未到達" → '\u672a\u5230\u9054' == '\u672a\u5230\u9054'
L51 not wiki.access_requests() → not []
L55 wiki.access_requests()[0]["stages"][0]["actor"] == "leader" → 'leader' == 'leader'
L62 wiki.access_requests()[0]["can_vote"] → True
L65 wiki.read(d["id"])["title"] == "復旧手順" → '\u5fa9\u65e7\u624b\u9806' == '\u5fa9\u65e7\u624b\u9806'
L66 len(list(wiki.evidence_sections())) == 1 → 1 == 1
L70 wiki.access_requests()[0]["status"] == "再申請が必要" → '\u518d\u7533...c\u5fc5\u8981' == '\u518d\u7533...c\u5fc5\u8981'
L71 wiki.listing()[0]["requires_request"] → True
L72 wiki.request_access(d["id"])["status"] == "承認済み" → '\u627f\u8a8d\u6e08\u307f' == '\u627f\u8a8d\u6e08\u307f'
```
