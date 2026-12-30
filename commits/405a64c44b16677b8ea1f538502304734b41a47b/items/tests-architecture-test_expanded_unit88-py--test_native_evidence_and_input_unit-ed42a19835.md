# 表示用の表根拠と保存入力を、固定原本・非表示・破損・上限・型の独立単体で検証する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_native_evidence_and_input_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2485 key == "revision" → 'revision' == 'revision'
L2489 native_evidence.book_for(objects, revision) == (body, book) → ({'spreadshee.../one'}], ...}) == ({'spreadshee.../one'}], ...})
L2485 key == "revision" → 'revision' == 'revision'
L2490 native_evidence.available(objects, revision) == (body, book) → ({'spreadshee.../one'}], ...}) == ({'spreadshee.../one'}], ...})
L2491 calls == ["revision", "revision"] → ['revision', 'revision'] == ['revision', 'revision']
L2495 native_evidence.available(SimpleNamespace(read=lambda _: old_body), old_revision) == (old_body, None) → ({'spreadshee...-->'}]}, None) == ({'spreadshee...-->'}]}, None)
L2485 key == "revision" → 'revision' == 'revision'
L2496 native_evidence.available(objects, revision | {"spreadsheet_digest": "0" * 64}) == (None, None) → (None, None) == (None, None)
L2485 key == "revision" → 'revision' == 'revision'
L2497 native_evidence.available(
        objects, revision | {"native_derivation": {"version": 1, "digest": "0" * 64}}
    ) == (None, None) → (None, None) == (None, None)
L2501 native_evidence.available(absent, revision) == (None, None) → (None, None) == (None, None)
L2506 native_evidence.index_receipt(items) == {
        "version": 1,
        "count": 2,
        "digest": hashlib.sha256(expected_raw).hexdigest(),
    } → {'version': 1...6fd3abf8913b'} == {'version': 1...6fd3abf8913b'}
L2511 native_evidence.index_receipt([]) == {
        "version": 1,
        "count": 0,
        "digest": hashlib.sha256(b"").hexdigest(),
    } → {'version': 1...991b7852b855'} == {'version': 1...991b7852b855'}
L2516 native_evidence.index_receipt(items[::-1])["digest"] != native_evidence.index_receipt(items)["digest"] → '79520e3a4b24fe625bd2e3a246e66e9a4a46c393fc2ffcf0f14b273f90e2ee72' != 'cc9b78f44e594756700a6ac8ffab198b30e87c55670a6f92a2666fd3abf8913b'
L2524 visible_pivots == [] → [] == []
L2542 any("支店精算" in q["text"] for q in projections) → True
L2544 (
        len(plotted) == 1
        and plotted[0]["native"]["source_range"] == "A1:B3"
        and "表示行のみ" in plotted[0]["text"]
    ) → (1 == 1 and 'A1:B3' == 'A1:B3'
L2549 not any(q["native"]["kind"] == "cell" and q["native"]["range"] in {"B3", "A4"} for q in projections) → not False
L2553 not any(q["native"]["kind"] == "chart" for q in native_evidence.projections(projected_book)) → not False
L2556 not any(q["native"]["kind"] == "chart" for q in native_evidence.projections(projected_book)) → not False
L2562 all(q["native"]["kind"] == "cell" for q in merged) → True
L2563 merged[0]["native"]["range"] == "A1:B1" → 'A1:B1' == 'A1:B1'
L2564 not any(q["native"]["range"] == "B1" for q in merged) → not False
L2565 list(native_evidence.projections(None)) == [] → [] == []
L2567 list(native_evidence.projections(projected_book)) == [] → [] == []
L2568 native_evidence.public_text([{"heading": "題<!--表計算:" + document + "/one-->", "text": "本文"}]) == [
        {"heading": "題", "text": "本文"}
    ] → [{'heading': ...'text': '本文'}] == [{'heading': ...'text': '本文'}]
L2573 (
        schemas.OrganizationChange.model_validate({"action": "移管", "target": "p", "parent": "d"}).parent == "d"
    ) → 'd' == 'd'
L2576 schemas.OrganizationChange.model_validate({"action": "削除", "target": "p"}).parent is None → None is None
期待した例外 ValidationError → 1 validation error for OrganizationChange
期待した例外 ValidationError → 1 validation error for OrganizationChange
L2580 schemas.Rule.model_validate({"project": "p", "title": "規程", "checks": ["一", "二"]}).checks == [
        "一",
        "二",
    ] → ['一', '二'] == ['一', '二']
期待した例外 ValidationError → 1 validation error for Rule
L2586 (
        schemas.InquiryAction.model_validate({"action": "回答", "expected": 1, "answer": "完了"}).answer == "完了"
    ) → '\u5b8c\u4e86' == '\u5b8c\u4e86'
L2589 schemas.InquiryAction.model_validate({"action": "確認", "expected": 1}).answer is None → None is None
期待した例外 ValidationError → 1 validation error for InquiryAction
期待した例外 ValidationError → 1 validation error for InquiryAction
L2603 sum(len(s.text.encode()) for s in accepted.sections) == 50000 → 50000 == 50000
期待した例外 ValidationError → 1 validation error for Revision
L2608 schemas.Revision.model_validate(data).spreadsheet is not None → Workbook(format_version=1, document='aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', tables=[Table(id='aaaaaaaaaaaaaaaaaaaaaaaaaaaa...=[ChartPlacement(section=1, chart='aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/chart-one')], removed_charts=[], removed_tables=[]) is not None
期待した例外 ValidationError → 1 validation error for Revision
期待した例外 ValidationError → 1 validation error for Revision
期待した例外 ValidationError → 1 validation error for Revision
L2626 len(schemas.Revision.model_validate(revision_input | {"attachments": files}).attachments) == 2 → 2 == 2
L2628 len(schemas.PersonalDraft.model_validate(draft).text.encode()) == 50000 → 50000 == 50000
期待した例外 ValidationError → 1 validation error for PersonalDraft
L2631 schemas.PersonalDraft.model_validate(draft | {"attachments": []}).attachments == [] → [] == []
L2632 schemas.PersonalDraft.model_validate(draft).attachments is None → None is None
L2633 schemas.PersonalDraft.model_validate(draft).retry_id is None → None is None
L2634 schemas.PersonalDraft.model_validate(draft | {"retry_id": "a" * 32}).retry_id == "a" * 32 → 'aaaaaaaaaaaa...aaaaaaaaaaaaa' == 'aaaaaaaaaaaa...aaaaaaaaaaaaa'
期待した例外 ValidationError → 1 validation error for PersonalDraft
期待した例外 ValidationError → 1 validation error for PersonalDraft
期待した例外 ValidationError → 1 validation error for PersonalDraft
期待した例外 ValidationError → 1 validation error for PersonalDraft
期待した例外 ValidationError → 1 validation error for PersonalDraft
```
