# 期限の質問には関連する見出しで一つに定まる原文を示し、候補が複数なら断定しない。

検査項目 `tests/test_embeddings.py::test_deadline_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L81 extract(q, rank(q, [source])) == {"answer": source["text"], "citations": [source], "status": "引用"} → {'answer': '帰...status': '引用'} == {'answer': '帰...status': '引用'}
L82 extract(q, [source | {"text": "精算の期限は個別に確認してください。"}])["answer"] != source["text"] → '閲覧できる公開文書から回答の根拠を確認できませんでした。' != '帰着後5営業日以内'
L83 extract(q, [source | {"text": "仮締めは3営業日以内。確定は5営業日以内。"}])["citations"] == [] → [] == []
L84 extract(q, [source | {"title": "福利厚生", "heading": "会場案内"}])["citations"] == [] → [] == []
L106 extract(question, evidence) == {"answer": period, "citations": [mixed], "status": "引用"} → {'answer': '点...status': '引用'} == {'answer': '点...status': '引用'}
L107 extract(attachment_question, [mixed])["answer"] == link → '[\u8a2d\u509...c\u7968.xlsx)' == '[\u8a2d\u509...c\u7968.xlsx)'
L109 extract(question, [no_deadline])["status"] == "根拠不足" → '\u6839\u62e0\u4e0d\u8db3' == '\u6839\u62e0\u4e0d\u8db3'
L106 extract(question, evidence) == {"answer": period, "citations": [mixed], "status": "引用"} → {'answer': '2...status': '引用'} == {'answer': '2...status': '引用'}
L107 extract(attachment_question, [mixed])["answer"] == link → '[\u5165\u992...4b\u9806.pdf)' == '[\u5165\u992...4b\u9806.pdf)'
L109 extract(question, [no_deadline])["status"] == "根拠不足" → '\u6839\u62e0\u4e0d\u8db3' == '\u6839\u62e0\u4e0d\u8db3'
L112 extract("速報はいつまで？", [mixed])["answer"] == "速報は1営業日以内。" → '\u901f\u5831...5\u5185\u3002' == '\u901f\u5831...5\u5185\u3002'
L113 extract(q, [mixed])["status"] == "根拠不足" → '\u6839\u62e0\u4e0d\u8db3' == '\u6839\u62e0\u4e0d\u8db3'
L126 extract(question, rank(question, [registration])) == {
            "answer": expected,
            "citations": [registration],
            "status": "引用",
        } → {'answer': '[...status': '引用'} == {'answer': '[...status': '引用'}
L126 extract(question, rank(question, [registration])) == {
            "answer": expected,
            "citations": [registration],
            "status": "引用",
        } → {'answer': '公...status': '引用'} == {'answer': '公...status': '引用'}
L137 extract("出張精算速報はいつまで？", [two_deadlines]) == {
        "answer": "出張精算速報は3営業日以内。",
        "citations": [two_deadlines],
        "status": "引用",
    } → {'answer': '出...status': '引用'} == {'answer': '出...status': '引用'}
L142 extract("精算期限はいつまで？", [two_deadlines])["citations"] == [] → [] == []
L154 extract("出張精算速報はいつまで？", [cell]) == {
        "answer": cell["text"],
        "citations": [cell],
        "status": "引用",
    } → {'answer': '出...status': '引用'} == {'answer': '出...status': '引用'}
L159 evidence_key(two_deadlines) == ("wiki", "approved-travel", 1) → ('wiki', 'approved-travel', 1) == ('wiki', 'approved-travel', 1)
L160 evidence_key(cell) == ("wiki", "approved-travel", 1, "cell", "travel", "guide", 1, 1, None) → ('wiki', 'app... 'guide', ...) == ('wiki', 'app... 'guide', ...)
L163 extract(by_cell, [cell, dict(cell)])["citations"] == [cell] → [{'title': '出... 'wiki', ...}] == [{'title': '出... 'wiki', ...}]
L165 extract(by_cell, [cell, another]) == {
        "answer": "閲覧できる公開文書から回答の根拠を確認できませんでした。",
        "citations": [],
        "status": "根拠不足",
    } → {'answer': '閲...atus': '根拠不足'} == {'answer': '閲...atus': '根拠不足'}
L190 rank(query, [strong, weak]) == [strong] → [{'title': '設...ection', ...}] == [{'title': '設...ection', ...}]
L191 rank_keys(query, [strong, weak], scores) == [
        ("inspection", "approved-inspection", 1),
        ("portrait", "approved-portrait", 1),
    ] → [('inspection...portrait', 1)] == [('inspection...portrait', 1)]
L198 result["status"] == "根拠不足" and result["citations"] == [] → ('\u6839\u62e0\u4e0d\u8db3' == '\u6839\u62e0\u4e0d\u8db3'
L198 result["status"] == "根拠不足" and result["citations"] == [] → ('\u6839\u62e0\u4e0d\u8db3' == '\u6839\u62e0\u4e0d\u8db3'
L200 extract(query, [supported, weak]) == {
        "answer": supported["text"],
        "citations": [supported],
        "status": "引用",
    } → {'answer': '点...status': '引用'} == {'answer': '点...status': '引用'}
```
