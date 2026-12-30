# 式の値化、型・キャッシュ・図・参照先・番号・コメント・改ページの欠損を個別に位置まで判別できる。

検査項目 `tests/test_office_evidence.py::test_office_459_2_oracle`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L203 list(check_round(rounds)) == rounds["checks"] → [{'issue': 45...x', ...}, ...] == [{'ac': 2, 'f...し', ...}, ...]
L204 len(rounds["checks"]) == 12 and all(row["success"] for row in rounds["checks"]) → (12 == 12 and True)
L205 len(rounds["files"]) == 19 and len(rounds["desktop"]["normalOpen"]) == 9 → (19 == 19 and 9 == 9)
L206 rounds["desktop"]["wordSaved"] == [name + "-return.docx" for name in DOCUMENTS] → ['long-return...-return.docx'] == ['long-return...-return.docx']
L208 before["large-original.xlsx"] == before["large.xlsx"] → {'count': 1, .../x:font[1]'}]} == {'count': 1, .../x:font[1]'}]}
L209 rounds["returned"]["total"] == rounds["desktop"]["control"] == 50015000 → 50015000 == 50015000
L210 rounds["desktop"]["pages"] == 100 → 100 == 100
L212 not list(sdk_differences(before, order)) → not []
L213 set(sdk_differences(before)) == {"baseline.xlsx", "recalculated.xlsx"} → {'baseline.xl...culated.xlsx'} == {'baseline.xl...culated.xlsx'}
L214 list(sdk_differences(before | {"large.xlsx": before["baseline.xlsx"]}, order)) == ["large.xlsx"] → ['large.xlsx'] == ['large.xlsx']
L117 not list(sdk_differences({filename: expected}, order)) → not []
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L117 not list(sdk_differences({filename: expected}, order)) → not []
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['baseline.xlsx'] == ['baseline.xlsx']
L117 not list(sdk_differences({filename: expected}, order)) → not []
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L117 not list(sdk_differences({filename: expected}, order)) → not []
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L119 list(sdk_differences({filename: result}, order)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L130 not next(check_round(rounds | {"returned": returned | {"order": damaged}}))["success"] → not False
L131 list(sdk_differences(rounds["sdk"]["validations"], damaged)) == [filename] → ['recalculated.xlsx'] == ['recalculated.xlsx']
L216 rounds["qualification"]["実機"]["target"] == "未測定" → '\u672a\u6e2c\u5b9a' == '\u672a\u6e2c\u5b9a'
L219 list(check_excel(excel)) == excel["checks"] and len(excel["files"]) == 52 → ([{'issue': 45...se, ...}, ...] == [{'ac': 2, 'f...証', ...}, ...]
L220 len(excel["checks"]) == 28 and [(r["issue"], r["ac"]) for r in excel["checks"] if not r["success"]] == [
        (463, 2),
        (463, 3),
    ] → (28 == 28 and [(463, 2), (463, 3)] == [(463, 2), (463, 3)]
L224 excel["books"]["expanded"] == ["#NAME?"] * 5 and excel["returned"]["unsupported"] → (['#NAME?', '#...E?', '#NAME?'] == ['#NAME?', '#...E?', '#NAME?']
L225 excel["returned"]["retained"] == [
        "_xlfn.SEQUENCE(A3,2,1,2)",
        "SUM(_xlfn.ANCHORARRAY(G1))",
        "_xlfn.LET(n,10,n+1)",
        "_xlfn.LAMBDA(_xlpm.y,_xlpm.y*2)(5)",
    ] → ['_xlfn.SEQUE...xlpm.y*2)(5)'] == ['_xlfn.SEQUE...xlpm.y*2)(5)']
L233 set(orders) == {"dynamic-returned.xlsx", "array-control.xlsx"} → {'array-contr...eturned.xlsx'} == {'array-contr...eturned.xlsx'}
L234 not list(sdk_differences(validations, orders)) → not []
L235 set(sdk_differences(validations)) == set(orders) → {'array-contr...eturned.xlsx'} == {'array-contr...eturned.xlsx'}
L236 list(sdk_differences(validations | {"rules.xlsx": validations["openpyxl.xlsx"]}, orders)) == [
        "rules.xlsx"
    ] → ['rules.xlsx'] == ['rules.xlsx']
L241 trace["formulas"]["G1"] == "G1:H3" and len(cells) == 12 → ('G1:H3' == 'G1:H3'
L244 list(sdk_differences(validations, corrupted)) == [file] → ['array-control.xlsx'] == ['array-control.xlsx']
L244 list(sdk_differences(validations, corrupted)) == [file] → ['array-control.xlsx'] == ['array-control.xlsx']
L244 list(sdk_differences(validations, corrupted)) == [file] → ['array-control.xlsx'] == ['array-control.xlsx']
L246 list(sdk_differences({file: dict(count=len(invalid), locations=invalid)}, orders)) == [file] → ['array-control.xlsx'] == ['array-control.xlsx']
L241 trace["formulas"]["G1"] == "G1:H3" and len(cells) == 12 → ('G1:H3' == 'G1:H3'
L244 list(sdk_differences(validations, corrupted)) == [file] → ['dynamic-returned.xlsx'] == ['dynamic-returned.xlsx']
L244 list(sdk_differences(validations, corrupted)) == [file] → ['dynamic-returned.xlsx'] == ['dynamic-returned.xlsx']
L244 list(sdk_differences(validations, corrupted)) == [file] → ['dynamic-returned.xlsx'] == ['dynamic-returned.xlsx']
L246 list(sdk_differences({file: dict(count=len(invalid), locations=invalid)}, orders)) == [file] → ['dynamic-returned.xlsx'] == ['dynamic-returned.xlsx']
L247 all(
        v["count"] == 0
        for k, v in validations.items()
        if k in {"rules.xlsx", "rich.xlsx", "print.xlsx", "analysis.xlsx"}
    ) → True
L253 len(new_charts["normalOpen"]) == 2 and new_charts["Excel"]["language"] == 1041 → (2 == 2 and 1041 == 1041)
L255 validations[key + ".xlsx"] == validations["native-charts-returned.xlsx"] → {'count': 1, ...r:cNvPr[1]'}]} == {'count': 1, ...r:cNvPr[1]'}]}
L255 validations[key + ".xlsx"] == validations["native-charts-returned.xlsx"] → {'count': 1, ...r:cNvPr[1]'}]} == {'count': 1, ...r:cNvPr[1]'}]}
L255 validations[key + ".xlsx"] == validations["native-charts-returned.xlsx"] → {'count': 1, ...r:cNvPr[1]'}]} == {'count': 1, ...r:cNvPr[1]'}]}
L255 validations[key + ".xlsx"] == validations["native-charts-returned.xlsx"] → {'count': 1, ...r:cNvPr[1]'}]} == {'count': 1, ...r:cNvPr[1]'}]}
L255 validations[key + ".xlsx"] == validations["native-charts-returned.xlsx"] → {'count': 1, ...r:cNvPr[1]'}]} == {'count': 1, ...r:cNvPr[1]'}]}
L256 list(sdk_differences(validations | {"bars-final.xlsx": validations["charts.xlsx"]}, orders)) == [
        "bars-final.xlsx"
    ] → ['bars-final.xlsx'] == ['bars-final.xlsx']
L259 len(excel["books"]["normalOpen"]) == 11 and len(excel["desktop"]["normalOpen"]) == 9 → (11 == 11 and 9 == 9)
L261 excel[name]["Excel"]["language"] == 1041 and excel[name]["excelFont"] and excel[name]["version"] → (1041 == 1041 and '游ゴシック' and '16.0.19127.21032')
L262 all(r["alerts"] and not r["readOnly"] for r in excel[name]["normalOpen"]) → True
L261 excel[name]["Excel"]["language"] == 1041 and excel[name]["excelFont"] and excel[name]["version"] → (1041 == 1041 and '游ゴシック' and '16.0.19127.21032')
L262 all(r["alerts"] and not r["readOnly"] for r in excel[name]["normalOpen"]) → True
L264 measured["art"]["wordSaved"] == ["art-returned.docx"] → ['art-returned.docx'] == ['art-returned.docx']
L266 len(saved) == 26 and set(saved) == {n for n in measured["files"] if n.endswith("-returned.docx")} → (26 == 26 and {'accepted-re...ed.docx', ...} == {'accepted-re...ed.docx', ...}
L267 len(measured["desktop"]["normalOpen"]) == 28 → 28 == 28
L268 all(row["alerts"] and not row["readOnly"] for row in measured["desktop"]["normalOpen"]) → True
L269 list(check_word(measured)) == measured["checks"] → [{'issue': 45...ue, ...}, ...] == [{'ac': 2, 'f...能', ...}, ...]
L270 len(measured["checks"]) == 33 and all(row["success"] for row in measured["checks"]) → (33 == 33 and True)
L271 len(measured["files"]) == 55 → 55 == 55
L144 damaged == [(issue, ac)] → [(464, 1)] == [(464, 1)]
L144 damaged == [(issue, ac)] → [(464, 2)] == [(464, 2)]
L144 damaged == [(issue, ac)] → [(465, 2)] == [(465, 2)]
L144 damaged == [(issue, ac)] → [(466, 3)] == [(466, 3)]
L144 damaged == [(issue, ac)] → [(467, 1)] == [(467, 1)]
L144 damaged == [(issue, ac)] → [(467, 1)] == [(467, 1)]
L144 damaged == [(issue, ac)] → [(467, 3)] == [(467, 3)]
L144 damaged == [(issue, ac)] → [(467, 3)] == [(467, 3)]
L144 damaged == [(issue, ac)] → [(468, 1)] == [(468, 1)]
L144 damaged == [(issue, ac)] → [(468, 3)] == [(468, 3)]
L144 damaged == [(issue, ac)] → [(470, 2)] == [(470, 2)]
L144 damaged == [(issue, ac)] → [(472, 1)] == [(472, 1)]
L144 damaged == [(issue, ac)] → [(472, 2)] == [(472, 2)]
L144 damaged == [(issue, ac)] → [(473, 1)] == [(473, 1)]
L144 damaged == [(issue, ac)] → [(473, 2)] == [(473, 2)]
L144 damaged == [(issue, ac)] → [(474, 1)] == [(474, 1)]
L144 damaged == [(issue, ac)] → [(474, 2)] == [(474, 2)]
L144 damaged == [(issue, ac)] → [(474, 3)] == [(474, 3)]
L144 damaged == [(issue, ac)] → [(475, 1)] == [(475, 1)]
L144 damaged == [(issue, ac)] → [(475, 2)] == [(475, 2)]
L144 damaged == [(issue, ac)] → [(475, 3)] == [(475, 3)]
L144 damaged == [(issue, ac)] → [(476, 2)] == [(476, 2)]
L144 damaged == [(issue, ac)] → [(476, 3)] == [(476, 3)]
L144 damaged == [(issue, ac)] → [(478, 1)] == [(478, 1)]
L144 damaged == [(issue, ac)] → [(478, 2)] == [(478, 2)]
L144 damaged == [(issue, ac)] → [(479, 2)] == [(479, 2)]
L144 damaged == [(issue, ac)] → [(480, 3)] == [(480, 3)]
L144 damaged == [(issue, ac)] → [(481, 3)] == [(481, 3)]
L144 damaged == [(issue, ac)] → [(482, 1)] == [(482, 1)]
L144 damaged == [(issue, ac)] → [(482, 2)] == [(482, 2)]
L144 damaged == [(issue, ac)] → [(482, 3)] == [(482, 3)]
L273 measured["printComparison"]["countsMatch"] → True
L274 measured["printComparison"]["pdfPages"] == {"japanese": 2, "section": 4, "form": 3} → {'form': 3, '... 'section': 4} == {'japanese': ... 4, 'form': 3}
L276 not oracle.book(book, 4) → not []
L284 oracle.book(corrupt(book, fault), 4) == [where] → ['式/明細!E4'] == ['式/明細!E4']
L284 oracle.book(corrupt(book, fault), 4) == [where] → ['ピボットキャッシュ/明細!C4'] == ['ピボットキャッシュ/明細!C4']
L284 oracle.book(corrupt(book, fault), 4) == [where] → ['図/xl/drawin...awing1.xml#1'] == ['図/xl/drawin...awing1.xml#1']
L284 oracle.book(corrupt(book, fault), 4) == [where] → ['型/明細!E4'] == ['型/明細!E4']
L284 oracle.book(corrupt(book, fault), 4) == [where] → ['関連先/xl/draw...ml.rels#rId1'] == ['関連先/xl/draw...ml.rels#rId1']
L291 not oracle.policy_changes(expected, raw) → not []
L297 oracle.policy_changes(expected, corrupt(raw, fault)) == [where] → ['段落番号/word/d....xml/P3/ilvl'] == ['段落番号/word/d....xml/P3/ilvl']
L297 oracle.policy_changes(expected, corrupt(raw, fault)) == [where] → ['コメント/word/comments.xml#0'] == ['コメント/word/comments.xml#0']
L297 oracle.policy_changes(expected, corrupt(raw, fault)) == [where] → ['改ページ/word/document.xml/P2'] == ['改ページ/word/document.xml/P2']
L301 sdk.keys() == receipt["files"].keys() and source["count"] == 2 → (dict_keys(['c...hanged.xlsx']) == dict_keys(['c...hanged.xlsx'])
L302 {r["id"] for r in source["locations"]} == {
        "Sch_UndeclaredAttribute",
        "Sch_InvalidElementContentExpectingComplex",
    } → {'Sch_Invalid...redAttribute'} == {'Sch_Invalid...redAttribute'}
L307 (
            row["part"] == "/xl/charts/chart1.xml"
            and row["position"] == "/c:chartSpace[1]/c:chart[1]/c:extLst[1]/c:ext[1]"
        ) → ('/xl/charts/chart1.xml' == '/xl/charts/chart1.xml'
L307 (
            row["part"] == "/xl/charts/chart1.xml"
            and row["position"] == "/c:chartSpace[1]/c:chart[1]/c:extLst[1]/c:ext[1]"
        ) → ('/xl/charts/chart1.xml' == '/xl/charts/chart1.xml'
L315 entry["count"] == 0 → 0 == 0
L315 entry["count"] == 0 → 0 == 0
L315 entry["count"] == 0 → 0 == 0
L313 entry == source → {'count': 2, ...]/c:ext[1]'}]} == {'count': 2, ...]/c:ext[1]'}]}
L315 entry["count"] == 0 → 0 == 0
L313 entry == source → {'count': 2, ...]/c:ext[1]'}]} == {'count': 2, ...]/c:ext[1]'}]}
L315 entry["count"] == 0 → 0 == 0
L315 entry["count"] == 0 → 0 == 0
L315 entry["count"] == 0 → 0 == 0
L313 entry == source → {'count': 2, ...]/c:ext[1]'}]} == {'count': 2, ...]/c:ext[1]'}]}
L315 entry["count"] == 0 → 0 == 0
L313 entry == source → {'count': 2, ...]/c:ext[1]'}]} == {'count': 2, ...]/c:ext[1]'}]}
```
