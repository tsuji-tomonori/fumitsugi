# 同一の配布版で表計算有効の全局面と無効版を別に記録し、欠落・別実行・水増しを拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L735 re.findall(r'capability:"([^"]+)"', native.SCRIPT.read_text()) == ["native-spreadsheet-187-206"] → ['native-spreadsheet-187-206'] == ['native-spreadsheet-187-206']
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L746 len(positions) == 1 → 1 == 1
L765 cell_line != decoration_line → 288 != 165
L766 measure.PUBLIC_CELL_DRAW in lines[cell_line - 1] → '                                        t.span(text)' in '                                        t.span(text)'
L767 measure.PUBLIC_CELL_DRAW not in lines[decoration_line - 1] → '           ...t.span(text)' not in '            t.span(text)'
L768 [index for index, line in enumerate(lines, 1) if measure.PUBLIC_CELL_DRAW in line] == [cell_line] → [288] == [288]
L770 f'const publicCellDraw="{measure.PUBLIC_CELL_DRAW}";' in script → 'const publicCellDraw="                                        t.span(text)";' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n'
L771 script.count("publicCellDraw,") == 7 → 7 == 7
L772 '["t.span(",' not in script and "['t.span('," not in script → ('["t.span(",' not in '// Native f...t,finish};\n'
L789 formula_read.lineno < formula_write.lineno → 1260 < 1269
L790 measure.FORMULA_COMMIT == 'self.grid.write(text, kind="formula")' → 'self.grid.wr...nd="formula")' == 'self.grid.wr...nd="formula")'
L802 ack_guard.lineno < ack_error.lineno → 419 < 420
L803 (
        measure.EXPORT_ACK_REJECTION
        == 'input_error(self.node("ack"), "プレビューの変換内容を確認し、同意してください。")'
    ) → 'input_error(...u3044\u3002")' == 'input_error(...u3044\u3002")'
L812 [ast.dump(n) for n in input_error.body] == [
        ast.dump(n)
        for n in ast.parse(
            'node.setAttribute("aria-invalid", "true")\nnode.focus()\nraise ValueError(message)'
        ).body
    ] → ["Expr(value=...x=Load())]))'] == ["Expr(value=...x=Load())]))']
L818 f"const formulaCommit='{measure.FORMULA_COMMIT}';" in script and script.count("formulaCommit,") == 4 → ('const formulaCommit=\'self.grid.write(text, kind="formula")\';' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n' and 4 == 4)
L819 (
        f"const exportAckRejection='{measure.EXPORT_ACK_REJECTION}';" in script
        and script.count("exportAckRejection,") == 1
    ) → ('const exportAckRejection=\'input_error(self.node("ack"), "プレビューの変換内容を確認し、同意してください。")\';' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n' and 1 == 1)
L843 pivot_assignment in cross_sheet.body and not cross_sheet.orelse → (Assign(targets=[Subscript(value=Name(id='candidate', ctx=Load(...)), slice=Constant(value='source_sheet', kind=None), ...ubscript(value=Name(id='source', ctx=Load(...)), slice=Constant(value='id', kind=None), ctx=Load()), type_comment=None) in [Assign(targets=[Subscript(value=Name(id='candidate', ctx=Load(...)), slice=Constant(value='source_sheet', kind=None),...bscript(value=Name(id='source', ct
L857 cross_sheet.lineno < pivot_assignment.lineno < source_validation.lineno < source_confirmation.lineno → 257 < 258
L858 measure.PIVOT_SOURCE_SHEET == 'candidate["source_sheet"] = source["id"]' → 'candidate["s... source["id"]' == 'candidate["s... source["id"]'
L859 f"const pivotSourceSheet='{measure.PIVOT_SOURCE_SHEET}';" in script → 'const pivotSourceSheet=\'candidate["source_sheet"] = source["id"]\';' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n'
L860 script.count("pivotSourceSheet,") == 1 → 1 == 1
L894 {
        phase: label
        for phases in measure.PHASES.values()
        for phase in phases
        for label, (_, expression) in measure.expected_anchors(phase).items()
        if expression in {measure.FORMULA_COMMIT, measure.EXPORT_ACK_REJECTION, measure.PIVOT_SOURCE_SHEET}
    } == changed_labels → {'travel-pare... '数式の確定', ...} == {'formula-128... '関数の確定', ...}
L909 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: formula-1280-edited 数式の確定
期待した例外 ValueError → 表計算の操作位置が未実行: formula-1280-edited 数式の確定
L909 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: formula-320-edited 数式の確定
期待した例外 ValueError → 表計算の操作位置が未実行: formula-320-edited 数式の確定
L909 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: functions-1280-edited 関数の確定
期待した例外 ValueError → 表計算の操作位置が未実行: functions-1280-edited 関数の確定
L909 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: functions-320-edited 関数の確定
期待した例外 ValueError → 表計算の操作位置が未実行: functions-320-edited 関数の確定
L909 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: review-1280-submitted 数式の確定
期待した例外 ValueError → 表計算の操作位置が未実行: review-1280-submitted 数式の確定
L909 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: review-320-submitted 数式の確定
期待した例外 ValueError → 表計算の操作位置が未実行: review-320-submitted 数式の確定
L909 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: travel-parent-formula-copy 式を確定
期待した例外 ValueError → 表計算の操作位置が未実行: travel-parent-formula-copy 式を確定
L909 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: travel-independent-formula-copy 式を確定
期待した例外 ValueError → 表計算の操作位置が未実行: travel-independent-formula-copy 式を確定
L909 receipt["flow_trace"][label]["line"] == real → 420 == 420
期待した例外 ValueError → 表計算の操作位置が未実行: export-1280-preview 同意のない出力を拒否
期待した例外 ValueError → 表計算の操作位置が未実行: export-1280-preview 同意のない出力を拒否
L909 receipt["flow_trace"][label]["line"] == real → 420 == 420
期待した例外 ValueError → 表計算の操作位置が未実行: export-320-preview 同意のない出力を拒否
期待した例外 ValueError → 表計算の操作位置が未実行: export-320-preview 同意のない出力を拒否
L909 receipt["flow_trace"][label]["line"] == real → 256 == 256
期待した例外 ValueError → 表計算の操作位置が未実行: sheets-1280-pivot 別シートを集計元に設定
期待した例外 ValueError → 表計算の操作位置が未実行: sheets-1280-pivot 別シートを集計元に設定
L909 receipt["flow_trace"][label]["line"] == real → 256 == 256
期待した例外 ValueError → 表計算の操作位置が未実行: sheets-320-pivot 別シートを集計元に設定
期待した例外 ValueError → 表計算の操作位置が未実行: sheets-320-pivot 別シートを集計元に設定
L924 f"const pivotChartRows='{measure.PIVOT_CHART_ROWS}';" in script → 'const pivotChartRows=\'return field_ids, result["headers"], matrix\';' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n'
L925 script.count("pivotChartRows,") == 1 → 1 == 1
L927 measure.expected_anchors(f"sheets-{width}-chart")["異なるシートのピボットを描画"] == (
            "spreadsheet_chart.py",
            measure.PIVOT_CHART_ROWS,
        ) → ('spreadsheet...rs"], matrix') == ('spreadsheet...rs"], matrix')
L927 measure.expected_anchors(f"sheets-{width}-chart")["異なるシートのピボットを描画"] == (
            "spreadsheet_chart.py",
            measure.PIVOT_CHART_ROWS,
        ) → ('spreadsheet...rs"], matrix') == ('spreadsheet...rs"], matrix')
L1180 len(measure.stage_receipts(base_row, source, files, tmp_path, None, {"base"})) == len(
        measure.PHASES["base"]
    ) → 9 == 9
L1185 f'coverage.checkpoint("{managed_phase}",reader)' in guide_script → 'coverage.checkpoint("guide-managed-delete-readback",reader)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst {execFileSync}=r...nt("guide-managed-delete-readback",reader);\n    }finally{await reader.close()}\n\n  }finally{await page.close()}\n}\n'
L1186 f'phase==="{managed_phase}"' in script → 'phase==="guide-managed-delete-readback"' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n'
L1187 measure.expected_anchors(managed_phase) == {
        "公開表の描画": ("native_table_ui.py", measure.PUBLIC_CELL_DRAW),
    } → {'公開表の描画': ('....span(text)')} == {'公開表の描画': ('....span(text)')}
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: base
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: base
期待した例外 ValueError → 表計算の操作位置が不足: guide-managed-delete-readback
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
L1226 len(traces) == 6 → 6 == 6
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算性能試験のブラウザー契約と正本が不一致です。
L1237 measure.check_report(bundle, source, files, tmp_path, baseline, normal) == report → {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1238 len(report["native"]["stages"]) == 196 → 196 == 196
L1239 (
        stages["sheets-1280"]["observations"]["sheetCases"] + stages["sheets-320"]["observations"]["sheetCases"]
        == native.SHEETS_CASES
    ) → ['sheets-1280', 'sheets-320'] == ['sheets-1280', 'sheets-320']
L1243 (
        stages["rules-1280"]["observations"]["rulesCases"] + stages["rules-320"]["observations"]["rulesCases"]
        == native.RULES_CASES
    ) → ['rules-1280', 'rules-320'] == ['rules-1280', 'rules-320']
L1247 (
        stages["evidence-1280"]["observations"]["evidenceCases"]
        + stages["evidence-320"]["observations"]["evidenceCases"]
        == native.EVIDENCE_CASES
    ) → ['evidence-12...evidence-320'] == ['evidence-12...evidence-320']
L1252 (
        stages["review-1280"]["observations"]["reviewCases"] + stages["review-320"]["observations"]["reviewCases"]
        == native.REVIEW_CASES
    ) → ['review-1280', 'review-320'] == ['review-1280', 'review-320']
L1256 (
        stages["base"]["observations"]["gridCases"] + stages["bounds"]["observations"]["gridCases"]
        == native.GRID_CASES
    ) → ['grid-1280',...ds-1280', ...] == ['grid-1280',...ds-1280', ...]
L1260 (
        stages["base"]["observations"]["gridObservations"] | stages["bounds"]["observations"]["gridObservations"]
        == baseline["gridObservations"]
    ) → {'fixture': '... '5000/100KB'} == {'fixture': '... '5000/100KB'}
L1264 (
        report["native"]["totals"]["line"]["total"]
        == report["normal"]["totals"]["line"]["total"]
        == report["union"]["totals"]["line"]["total"]
    ) → 177 == 177
L1269 "unvisited.py" not in report["native_sources"]["files"] → 'unvisited.py' not in {'native_batch.py': {'source': {'source': 'packages/frontend/src/web_app/native_batch.py', 'sha256': 'e13d4ef2afd09ceb... 5, 'total': 6}, 'branch': {'covered': 1, 'total': 2}}, 'missing_lines': [6], 'missing_branches': [[2, -1]], ...}, ...}
L1270 report["native_sources"]["files"]["native_unvisited.py"]["counts"]["branch"] == {
        "covered": 0,
        "total": 2,
    } → {'covered': 0, 'total': 2} == {'covered': 0, 'total': 2}
L1274 report["native_sources"]["files"]["native_unvisited.py"]["missing_branches"] == [[2, -1], [2, 3]] → [[2, -1], [2, 3]] == [[2, -1], [2, 3]]
L1275 report["native"]["files"]["unvisited.py"]["branch"] == {"covered": 0, "total": 2} → {'covered': 0, 'total': 2} == {'covered': 0, 'total': 2}
L1276 report["union"]["totals"]["branch"]["covered"] > report["native"]["totals"]["branch"]["covered"] → 64 > 32
L1277 report["union"]["files"]["unvisited.py"]["line"]["covered"] == 0 → 0 == 0
L1278 report["verdict"]["normal"]["branch"]["status"] == "未達" → '\u672a\u9054' == '\u672a\u9054'
L1279 (
        measure.verdict({"totals": {"line": {"covered": 90, "total": 100}}}, {"line": 90})["line"]["status"]
        == "合格"
    ) → '\u5408\u683c' == '\u5408\u683c'
L1283 (
        measure.verdict({"totals": {"branch": {"covered": 84, "total": 100}}}, {"branch": 85})["branch"]["status"]
        == "未達"
    ) → '\u672a\u9054' == '\u672a\u9054'
期待した例外 ValueError → 表計算計測の工程または通常版が不一致です。
期待した例外 ValueError → 表計算計測の工程または通常版が不一致です。
期待した例外 ValueError → 表計算計測の工程または通常版が不一致です。
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: review-320
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: sheets-320
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: import-320
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: export-320
期待した例外 ValueError → 表計算性能の計測器付き時間の範囲が不一致です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算性能試験のp95・判定が実サンプルと不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算性能試験の幅・fixture・CPU・配布環境が不一致です。
期待した例外 ValueError → 表計算の実時間が不足または不正です。
期待した例外 ValueError → 表計算計測の工程または通常版が不一致です。
期待した例外 ValueError → 旅費業務証跡: 引用の版またはセル参照がずれています。
期待した例外 ValueError → 旅費業務証跡: シナリオの欠落・重複・順序不一致。
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: travel-independent-after
期待した例外 ValueError → 表計算計測の工程または通常版が不一致です。
期待した例外 ValueError → 旅費業務計測の工程が不一致です。
期待した例外 ValueError → 旅費業務の独立計測で同じ文書を再使用しています。
期待した例外 ValueError → グラフ表示の幅・テーマ・コントラスト・焦点が不一致です。
期待した例外 ValueError → グラフ表示の幅・テーマ・コントラスト・焦点が不一致です。
期待した例外 ValueError → グラフ表示の幅・テーマ・コントラスト・焦点が不一致です。
期待した例外 ValueError → グラフ表示の幅・テーマ・コントラスト・焦点が不一致です。
期待した例外 ValueError → 表計算計測の工程または通常版が不一致です。
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: rules-320
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: evidence-320
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: bounds
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: base
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: base
期待した例外 ValueError → 表計算計測の版・有効状態・配布元が不一致です: base-reader
期待した例外 ValueError → 表計算計測の版・有効状態・配布元が不一致です: base-reader
期待した例外 ValueError → 表計算の操作位置が不足: base-reader
期待した例外 ValueError → 表計算の操作位置が未実行: base-reader 公開表の描画
期待した例外 ValueError → 網羅率ファイル欠落: ['unvisited.py']
期待した例外 ValueError → ブラウザーPythonの計測環境が一致しません。
期待した例外 ValueError → 表計算計測の集計が実行位置と不一致です。
期待した例外 ValueError → 表計算計測の実行元が不一致です。
L1429 sealed["attempt"] == 3 and sealed["distribution_producer"]["artifact"] == "21" → (3 == 3 and '21' == '21'
L1430 measure.check_sealed(sealed, source, tmp_path, distribution_root, producer, 3) == report → {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1431 any("有効・表計算専用" in line for line in measure.markdown(report)) → True
期待した例外 ValueError → 表計算計測の生成元・元データ・集計結果が不一致です。
期待した例外 ValueError → 表計算計測の生成元・元データ・集計結果が不一致です。
期待した例外 ValueError → 表計算計測の生成元・元データ・集計結果が不一致です。
期待した例外 ValueError → 表計算計測の試行が不一致です。
期待した例外 ValueError → 表計算計測の配布生成元・試行が不正です。
期待した例外 ValueError → 表計算計測の生成元・元データ・集計結果が不一致です。
期待した例外 ValueError → 表計算計測の実行時間または工程が不正です。
期待した例外 ValueError → 表計算計測の固定依存が不一致です。
期待した例外 ValueError → 表計算計測の配布入力が改変されています: normal
L1473 raw["baseline_matched"] is False and "native" not in raw["inputs_sha256"] → (False is False and 'native' not in {'distribution': '18a4705824ad6bf55c8fc45e990b25ee0d4778feeb136f0b883bcbe6da51b3ed', 'frontend': 'c2b2e66d3f89474512cd...8a3b13036088ae0384e2643181e0773f3e42ed4fd', 'lock': '5677af2f3da4d865bc7f31d3514fbf39648bed3715a9438a2412afb8f4ac2cd0'})
L1474 raw["measurements"]["report"] == report → {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1486 final["baseline_matched"] is True and final["measurements"]["report"] == report → (True is True and {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1487 final["baseline_inputs_sha256"]["core"] == raw["inputs_sha256"]["distribution"] → '18a4705824ad...bcbe6da51b3ed' == '18a4705824ad...bcbe6da51b3ed'
L1489 len(measure.partition()) == 33 → 33 == 33
L1490 sum(len(phases) for phases in measure.PHASES.values()) == 196 → 196 == 196
L1491 not (measure.partition("a") & measure.partition("b")) → not ({'base', 'bounds', 'evidence-1280', 'export-1280', 'import-1280', 'review-1280', ...} & {'border', 'evidence-320', 'export-320', 'format', 'formula', 'import-320', ...})
L1492 not (measure.partition("a") & measure.partition("c")) → not ({'base', 'bounds', 'evidence-1280', 'export-1280', 'import-1280', 'review-1280', ...} & {'batch', 'chart', 'data', 'functions', 'perf-1280-derived', 'perf-1280-input', ...})
L1493 not (measure.partition("b") & measure.partition("c")) → not ({'border', 'evidence-320', 'export-320', 'format', 'formula', 'import-320', ...} & {'batch', 'chart', 'data', 'functions', 'perf-1280-derived', 'perf-1280-input', ...})
L1494 measure.partition("a") | measure.partition("b") | measure.partition("c") == measure.partition() → {'base', 'bat..., 'data', ...} == {'base', 'bat..., 'data', ...}
期待した例外 ValueError → 表計算の分割工程に欠落・重複または不正な局面があります。
期待した例外 ValueError → 表計算の分割工程に欠落・重複または不正な局面があります。
期待した例外 ValueError → 表計算の分割工程に欠落・重複または不正な局面があります。
L1518 before == measure.part_inputs(core_root, source, core_producer, 3) → ({'native_gri...'attempt': 3}) == ({'native_gri...'attempt': 3})
L1519 before[2]["capture"] == hashlib.sha256((captured / CAPTURE).read_bytes()).hexdigest() → 'd2a44f6f905c...e57a221451ec9' == 'd2a44f6f905c...e57a221451ec9'
期待した例外 ValueError → 撮影の原本が正規形と異なります。
期待した例外 ValueError → 撮影と分割計測の実行元・配布入力が不一致です。
期待した例外 ValueError → 撮影と通常配布の生成元が重複しています。
L1554 measure.read_canonical_record(path) == record → {'attempt': 3...ac2cd0'}, ...} == {'part': 'a',...mpt': 3}, ...}
L1555 record["baseline_matched"] is False and record["source"] == source → (False is False and {'sha': 'de5b...re/repo', ...} == {'sha': 'de5b...re/repo', ...}
L1556 set(record["stages"]) == measure.partition(key) → {'base', 'bou...ew-1280', ...} == {'base', 'bou...ew-1280', ...}
L1557 record["locations"]["totals"]["line"]["total"] == report["native"]["totals"]["line"]["total"] → 177 == 177
L1554 measure.read_canonical_record(path) == record → {'attempt': 3...ac2cd0'}, ...} == {'part': 'b',...mpt': 3}, ...}
L1555 record["baseline_matched"] is False and record["source"] == source → (False is False and {'sha': 'de5b...re/repo', ...} == {'sha': 'de5b...re/repo', ...}
L1556 set(record["stages"]) == measure.partition(key) → {'border', 'e...ort-320', ...} == {'border', 'e...ort-320', ...}
L1557 record["locations"]["totals"]["line"]["total"] == report["native"]["totals"]["line"]["total"] → 177 == 177
L1554 measure.read_canonical_record(path) == record → {'attempt': 3...ac2cd0'}, ...} == {'part': 'c',...mpt': 3}, ...}
L1555 record["baseline_matched"] is False and record["source"] == source → (False is False and {'sha': 'de5b...re/repo', ...} == {'sha': 'de5b...re/repo', ...}
L1556 set(record["stages"]) == measure.partition(key) → {'batch', 'ch...0-input', ...} == {'batch', 'ch...0-input', ...}
L1557 record["locations"]["totals"]["line"]["total"] == report["native"]["totals"]["line"]["total"] → 177 == 177
期待した例外 ValueError → 分割計測の元データが正規化された実測原本と一致しません。
L1563 merged["baseline_matched"] is False → False is False
L1564 merged["measurements"]["report"] == report → {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1565 merged["timing"]["wall_ms"] == sum(part["timing"]["wall_ms"] for part in parts.values()) → 360 == 360
L1566 merged["timing_scope"] == "sum of runner work; not parallel elapsed wall time" → 'sum of runne...sed wall time' == 'sum of runne...sed wall time'
L1568 merged["parts"][key]["sha256"] == hashlib.sha256(measure.canonical_record(parts[key])).hexdigest() → '8599544497ac...b66c733cd1b7a' == '8599544497ac...b66c733cd1b7a'
L1568 merged["parts"][key]["sha256"] == hashlib.sha256(measure.canonical_record(parts[key])).hexdigest() → 'd0b0222399d3...cce16943150b9' == 'd0b0222399d3...cce16943150b9'
L1568 merged["parts"][key]["sha256"] == hashlib.sha256(measure.canonical_record(parts[key])).hexdigest() → '816a082a9768...d985768098bc0' == '816a082a9768...d985768098bc0'
L1572 proven["baseline_matched"] is True and proven["measurements"]["report"] == report → (True is True and {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1573 proven["parts"] == merged["parts"] → {'a': {'produ...it': True}}}}} == {'a': {'produ...it': True}}}}}
L1615 measure.read_canonical_record(cli_part) == parts["a"] → {'attempt': 3...ac2cd0'}, ...} == {'part': 'a',...mpt': 3}, ...}
期待した例外 SystemExit → 2
L1632 not cli_merged.exists() → not False
L1635 measure.read_canonical_record(cli_merged) == merged → {'attempt': 3...2ed4fd'}, ...} == {'source': {'...ac2cd0'}, ...}
期待した例外 ValueError → 分割計測の現在の生成元が不足です。
L1655 measure.read_canonical_record(cli_final) == proven → {'attempt': 3...cccccc'}, ...} == {'source': {'...ac2cd0'}, ...}
期待した例外 ValueError → 分割計測の生成元が不足しています。
期待した例外 ValueError → 分割計測の生成元が重複しています。
期待した例外 ValueError → 分割計測の生成元が重複しています。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 分割計測の生成元が重複しています。
期待した例外 ValueError → 分割計測の工程原本が不足しています。
期待した例外 ValueError → 分割計測の工程原本が不正です。
期待した例外 ValueError → 表計算計測の工程が不足または重複しています。
期待した例外 ValueError → 配布生成元の成果物ID・digest・試行が不正です。
期待した例外 ValueError → 分割計測の原本・実行元・計測位置が不一致です。
期待した例外 ValueError → 分割計測の配布元の試行が一致しません。
期待した例外 ValueError → 分割計測の生成元・元データ・合成結果が不一致です。
期待した例外 ValueError → 表計算計測の生成元・元データ・集計結果が不一致です。
期待した例外 ValueError → 表計算計測の試行が不一致です。
期待した例外 ValueError → 通常版の行列・貼付境界が不足しています。
L1729 set(selected["jobs"]) == {"acceptance", "distribution", "scale"} → {'acceptance'...ion', 'scale'} == {'acceptance'...ion', 'scale'}
L1730 selected["native_coverage"]["artifact"] == "7" → '7' == '7'
期待した例外 ValueError → 表計算計測の生成元が不足しています。
期待した例外 ValueError → 生成元の失敗または別試行: native-coverage
期待した例外 ValueError → 独立計測の生成元が重複しています。
L1751 staged["needs"] == ["distribution-core", *parts] and staged["timeout-minutes"] == 10 → (['distributio...e-coverage-c'] == ['distributio...e-coverage-c']
L1752 {"native-coverage", *parts} <= set(jobs["reports"]["needs"]) → {'native-coverage', 'native-coverage-a', 'native-coverage-b', 'native-coverage-c'} <= {'acceptance', 'architecture', 'distribution', 'native-coverage', 'native-coverage-a', 'native-coverage-b', ...}
L1753 set(jobs["G5"]["needs"]) == {"reports", "native-pyodide-unit", "native-coverage", *parts} → {'native-cove...t', 'reports'} == {'native-cove...t', 'reports'}
L1756 part_job["needs"] == ["distribution-capture"] and part_job["timeout-minutes"] == 25 → (['distribution-capture'] == ['distribution-capture']
L1757 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-capture.outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in part_job["steps"]
        ) → True
L1762 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs." + name + ".outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in staged["steps"]
        ) → True
L1756 part_job["needs"] == ["distribution-capture"] and part_job["timeout-minutes"] == 25 → (['distribution-capture'] == ['distribution-capture']
L1757 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-capture.outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in part_job["steps"]
        ) → True
L1762 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs." + name + ".outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in staged["steps"]
        ) → True
L1756 part_job["needs"] == ["distribution-capture"] and part_job["timeout-minutes"] == 25 → (['distribution-capture'] == ['distribution-capture']
L1757 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-capture.outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in part_job["steps"]
        ) → True
L1762 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs." + name + ".outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in staged["steps"]
        ) → True
L1767 any(
        step.get("with", {}).get("digest-mismatch") == "error"
        and step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-core.outputs.artifact }}"
        for step in staged["steps"]
    ) → True
L1772 any(
        step.get("with", {}).get("digest-mismatch") == "error"
        and step.get("with", {}).get("artifact-ids") == "${{ needs.native-coverage.outputs.artifact }}"
        for step in jobs["reports"]["steps"]
    ) → True
L1777 any(step.get("env", {}).get("NATIVE_PRODUCER_REQUIRED") == "1" for step in jobs["reports"]["steps"]) → True
L1781 selected["native_pure_unit"] == pure["outputs"] → {'artifact': ...bbbbbbbbbbbb'} == {'artifact': ...bbbbbbbbbbbb'}
期待した例外 ValueError → Wasm純処理の生成元が不足しています。
期待した例外 ValueError → Wasm純処理の過去試行を採用できません。
期待した例外 ValueError → 独立計測の生成元が重複しています。
期待した例外 ValueError → 成果物のハッシュ不正: native-pyodide-unit
期待した例外 ValueError → 生成元の失敗または別試行: native-pyodide-unit
L1798 any(
        step.get("env", {}).get("NATIVE_PURE_PRODUCER_REQUIRED") == "1" for step in jobs["reports"]["steps"]
    ) → True
L1810 selected["native_coverage_parts"] == {name.rsplit("-", 1)[-1]: split[name]["outputs"] for name in parts} → {'a': {'artif...ttempt': '3'}} == {'a': {'artif...ttempt': '3'}}
L1811 set(selected["jobs"]) == {"acceptance", "distribution", "scale"} → {'acceptance'...ion', 'scale'} == {'acceptance'...ion', 'scale'}
期待した例外 ValueError → 表計算分割計測の生成元が不足しています。
期待した例外 ValueError → 表計算分割計測の生成元が不足しています。
期待した例外 ValueError → 表計算分割計測の生成元が不足しています。
期待した例外 ValueError → 表計算分割計測の生成元が不足しています。
期待した例外 ValueError → 表計算分割計測の生成元が不足しています。
期待した例外 ValueError → 表計算分割計測の過去試行を採用できません。
期待した例外 ValueError → 独立計測の生成元が重複しています。
期待した例外 ValueError → 成果物のハッシュ不正: native-coverage-b
期待した例外 ValueError → 表計算分割・結合の成果物ハッシュが重複しています。
期待した例外 ValueError → 表計算分割・結合の成果物ハッシュが重複しています。
期待した例外 ValueError → 表計算結合の過去試行を採用できません。
期待した例外 ValueError → 生成元の失敗または別試行: native-coverage-a
L1833 any(
        step.get("env", {}).get("NATIVE_PART_PRODUCERS_REQUIRED") == "1" for step in jobs["reports"]["steps"]
    ) → True
L1837 pure_job["needs"] == ["distribution-core"] → ['distribution-core'] == ['distribution-core']
L1838 pure_job["timeout-minutes"] == 10 → 10 == 10
L1839 any("frontend_pyodide_unit.cjs" in step.get("run", "") for step in pure_job["steps"]) → True
L1840 any(
        step.get("with", {}).get("artifact-ids") == "${{ needs.native-pyodide-unit.outputs.artifact }}"
        and step.get("with", {}).get("digest-mismatch") == "error"
        for step in jobs["reports"]["steps"]
    ) → True
```
