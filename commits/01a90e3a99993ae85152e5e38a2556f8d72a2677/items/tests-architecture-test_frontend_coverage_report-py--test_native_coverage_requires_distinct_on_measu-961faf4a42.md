# 同一の配布版で表計算有効の全局面と無効版を別に記録し、欠落・別実行・水増しを拒む。

検査項目 `tests/architecture/test_frontend_coverage_report.py::test_native_coverage_requires_distinct_on_measurements`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L729 re.findall(r'capability:"([^"]+)"', native.SCRIPT.read_text()) == ["native-spreadsheet-187-206"] → ['native-spreadsheet-187-206'] == ['native-spreadsheet-187-206']
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L740 len(positions) == 1 → 1 == 1
L759 cell_line != decoration_line → 288 != 165
L760 measure.PUBLIC_CELL_DRAW in lines[cell_line - 1] → '                                        t.span(text)' in '                                        t.span(text)'
L761 measure.PUBLIC_CELL_DRAW not in lines[decoration_line - 1] → '           ...t.span(text)' not in '            t.span(text)'
L762 [index for index, line in enumerate(lines, 1) if measure.PUBLIC_CELL_DRAW in line] == [cell_line] → [288] == [288]
L764 f'const publicCellDraw="{measure.PUBLIC_CELL_DRAW}";' in script → 'const publicCellDraw="                                        t.span(text)";' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n'
L765 script.count("publicCellDraw,") == 7 → 7 == 7
L766 '["t.span(",' not in script and "['t.span('," not in script → ('["t.span(",' not in '// Native f...t,finish};\n'
L783 formula_read.lineno < formula_write.lineno → 1260 < 1269
L784 measure.FORMULA_COMMIT == 'self.grid.write(text, kind="formula")' → 'self.grid.wr...nd="formula")' == 'self.grid.wr...nd="formula")'
L796 ack_guard.lineno < ack_error.lineno → 419 < 420
L797 (
        measure.EXPORT_ACK_REJECTION
        == 'input_error(self.node("ack"), "プレビューの変換内容を確認し、同意してください。")'
    ) → 'input_error(...u3044\u3002")' == 'input_error(...u3044\u3002")'
L806 [ast.dump(n) for n in input_error.body] == [
        ast.dump(n)
        for n in ast.parse(
            'node.setAttribute("aria-invalid", "true")\nnode.focus()\nraise ValueError(message)'
        ).body
    ] → ["Expr(value=...x=Load())]))'] == ["Expr(value=...x=Load())]))']
L812 f"const formulaCommit='{measure.FORMULA_COMMIT}';" in script and script.count("formulaCommit,") == 4 → ('const formulaCommit=\'self.grid.write(text, kind="formula")\';' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n' and 4 == 4)
L813 (
        f"const exportAckRejection='{measure.EXPORT_ACK_REJECTION}';" in script
        and script.count("exportAckRejection,") == 1
    ) → ('const exportAckRejection=\'input_error(self.node("ack"), "プレビューの変換内容を確認し、同意してください。")\';' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n' and 1 == 1)
L837 pivot_assignment in cross_sheet.body and not cross_sheet.orelse → (Assign(targets=[Subscript(value=Name(id='candidate', ctx=Load(...)), slice=Constant(value='source_sheet', kind=None), ...ubscript(value=Name(id='source', ctx=Load(...)), slice=Constant(value='id', kind=None), ctx=Load()), type_comment=None) in [Assign(targets=[Subscript(value=Name(id='candidate', ctx=Load(...)), slice=Constant(value='source_sheet', kind=None),...bscript(value=Name(id='source', ct
L851 cross_sheet.lineno < pivot_assignment.lineno < source_validation.lineno < source_confirmation.lineno → 257 < 258
L852 measure.PIVOT_SOURCE_SHEET == 'candidate["source_sheet"] = source["id"]' → 'candidate["s... source["id"]' == 'candidate["s... source["id"]'
L853 f"const pivotSourceSheet='{measure.PIVOT_SOURCE_SHEET}';" in script → 'const pivotSourceSheet=\'candidate["source_sheet"] = source["id"]\';' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n'
L854 script.count("pivotSourceSheet,") == 1 → 1 == 1
L888 {
        phase: label
        for phases in measure.PHASES.values()
        for phase in phases
        for label, (_, expression) in measure.expected_anchors(phase).items()
        if expression in {measure.FORMULA_COMMIT, measure.EXPORT_ACK_REJECTION, measure.PIVOT_SOURCE_SHEET}
    } == changed_labels → {'travel-pare... '数式の確定', ...} == {'formula-128... '関数の確定', ...}
L903 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: formula-1280-edited 数式の確定
期待した例外 ValueError → 表計算の操作位置が未実行: formula-1280-edited 数式の確定
L903 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: formula-320-edited 数式の確定
期待した例外 ValueError → 表計算の操作位置が未実行: formula-320-edited 数式の確定
L903 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: functions-1280-edited 関数の確定
期待した例外 ValueError → 表計算の操作位置が未実行: functions-1280-edited 関数の確定
L903 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: functions-320-edited 関数の確定
期待した例外 ValueError → 表計算の操作位置が未実行: functions-320-edited 関数の確定
L903 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: review-1280-submitted 数式の確定
期待した例外 ValueError → 表計算の操作位置が未実行: review-1280-submitted 数式の確定
L903 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: review-320-submitted 数式の確定
期待した例外 ValueError → 表計算の操作位置が未実行: review-320-submitted 数式の確定
L903 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: travel-parent-formula-copy 式を確定
期待した例外 ValueError → 表計算の操作位置が未実行: travel-parent-formula-copy 式を確定
L903 receipt["flow_trace"][label]["line"] == real → 1269 == 1269
期待した例外 ValueError → 表計算の操作位置が未実行: travel-independent-formula-copy 式を確定
期待した例外 ValueError → 表計算の操作位置が未実行: travel-independent-formula-copy 式を確定
L903 receipt["flow_trace"][label]["line"] == real → 420 == 420
期待した例外 ValueError → 表計算の操作位置が未実行: export-1280-preview 同意のない出力を拒否
期待した例外 ValueError → 表計算の操作位置が未実行: export-1280-preview 同意のない出力を拒否
L903 receipt["flow_trace"][label]["line"] == real → 420 == 420
期待した例外 ValueError → 表計算の操作位置が未実行: export-320-preview 同意のない出力を拒否
期待した例外 ValueError → 表計算の操作位置が未実行: export-320-preview 同意のない出力を拒否
L903 receipt["flow_trace"][label]["line"] == real → 256 == 256
期待した例外 ValueError → 表計算の操作位置が未実行: sheets-1280-pivot 別シートを集計元に設定
期待した例外 ValueError → 表計算の操作位置が未実行: sheets-1280-pivot 別シートを集計元に設定
L903 receipt["flow_trace"][label]["line"] == real → 256 == 256
期待した例外 ValueError → 表計算の操作位置が未実行: sheets-320-pivot 別シートを集計元に設定
期待した例外 ValueError → 表計算の操作位置が未実行: sheets-320-pivot 別シートを集計元に設定
L918 f"const pivotChartRows='{measure.PIVOT_CHART_ROWS}';" in script → 'const pivotChartRows=\'return field_ids, result["headers"], matrix\';' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n'
L919 script.count("pivotChartRows,") == 1 → 1 == 1
L921 measure.expected_anchors(f"sheets-{width}-chart")["異なるシートのピボットを描画"] == (
            "spreadsheet_chart.py",
            measure.PIVOT_CHART_ROWS,
        ) → ('spreadsheet...rs"], matrix') == ('spreadsheet...rs"], matrix')
L921 measure.expected_anchors(f"sheets-{width}-chart")["異なるシートのピボットを描画"] == (
            "spreadsheet_chart.py",
            measure.PIVOT_CHART_ROWS,
        ) → ('spreadsheet...rs"], matrix') == ('spreadsheet...rs"], matrix')
L1174 len(measure.stage_receipts(base_row, source, files, tmp_path, None, {"base"})) == len(
        measure.PHASES["base"]
    ) → 9 == 9
L1179 f'coverage.checkpoint("{managed_phase}",reader)' in guide_script → 'coverage.checkpoint("guide-managed-delete-readback",reader)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst {execFileSync}=r...nt("guide-managed-delete-readback",reader);\n    }finally{await reader.close()}\n\n  }finally{await page.close()}\n}\n'
L1180 f'phase==="{managed_phase}"' in script → 'phase==="guide-managed-delete-readback"' in '// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.\nconst assert=require("...y({\n    stage,observations,receipts,\n  },null,2)+"\\n",{flag:"wx"});\n}\nmodule.exports={route,checkpoint,finish};\n'
L1181 measure.expected_anchors(managed_phase) == {
        "公開表の描画": ("native_table_ui.py", measure.PUBLIC_CELL_DRAW),
    } → {'公開表の描画': ('....span(text)')} == {'公開表の描画': ('....span(text)')}
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: base
期待した例外 ValueError → 表計算計測の工程・通常版との実操作比較が不一致です: base
期待した例外 ValueError → 表計算の操作位置が不足: guide-managed-delete-readback
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
期待した例外 ValueError → 表計算の計測元の能力世代が不一致です。
L1218 measure.check_report(bundle, source, files, tmp_path, baseline, normal) == report → {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1219 len(report["native"]["stages"]) == 196 → 196 == 196
L1220 (
        stages["sheets-1280"]["observations"]["sheetCases"] + stages["sheets-320"]["observations"]["sheetCases"]
        == native.SHEETS_CASES
    ) → ['sheets-1280', 'sheets-320'] == ['sheets-1280', 'sheets-320']
L1224 (
        stages["rules-1280"]["observations"]["rulesCases"] + stages["rules-320"]["observations"]["rulesCases"]
        == native.RULES_CASES
    ) → ['rules-1280', 'rules-320'] == ['rules-1280', 'rules-320']
L1228 (
        stages["evidence-1280"]["observations"]["evidenceCases"]
        + stages["evidence-320"]["observations"]["evidenceCases"]
        == native.EVIDENCE_CASES
    ) → ['evidence-12...evidence-320'] == ['evidence-12...evidence-320']
L1233 (
        stages["review-1280"]["observations"]["reviewCases"] + stages["review-320"]["observations"]["reviewCases"]
        == native.REVIEW_CASES
    ) → ['review-1280', 'review-320'] == ['review-1280', 'review-320']
L1237 (
        stages["base"]["observations"]["gridCases"] + stages["bounds"]["observations"]["gridCases"]
        == native.GRID_CASES
    ) → ['grid-1280',...ds-1280', ...] == ['grid-1280',...ds-1280', ...]
L1241 (
        stages["base"]["observations"]["gridObservations"] | stages["bounds"]["observations"]["gridObservations"]
        == baseline["gridObservations"]
    ) → {'fixture': '... '5000/100KB'} == {'fixture': '... '5000/100KB'}
L1245 (
        report["native"]["totals"]["line"]["total"]
        == report["normal"]["totals"]["line"]["total"]
        == report["union"]["totals"]["line"]["total"]
    ) → 177 == 177
L1250 "unvisited.py" not in report["native_sources"]["files"] → 'unvisited.py' not in {'native_batch.py': {'source': {'source': 'packages/frontend/src/web_app/native_batch.py', 'sha256': 'e13d4ef2afd09ceb... 5, 'total': 6}, 'branch': {'covered': 1, 'total': 2}}, 'missing_lines': [6], 'missing_branches': [[2, -1]], ...}, ...}
L1251 report["native_sources"]["files"]["native_unvisited.py"]["counts"]["branch"] == {
        "covered": 0,
        "total": 2,
    } → {'covered': 0, 'total': 2} == {'covered': 0, 'total': 2}
L1255 report["native_sources"]["files"]["native_unvisited.py"]["missing_branches"] == [[2, -1], [2, 3]] → [[2, -1], [2, 3]] == [[2, -1], [2, 3]]
L1256 report["native"]["files"]["unvisited.py"]["branch"] == {"covered": 0, "total": 2} → {'covered': 0, 'total': 2} == {'covered': 0, 'total': 2}
L1257 report["union"]["totals"]["branch"]["covered"] > report["native"]["totals"]["branch"]["covered"] → 64 > 32
L1258 report["union"]["files"]["unvisited.py"]["line"]["covered"] == 0 → 0 == 0
L1259 report["verdict"]["normal"]["branch"]["status"] == "未達" → '\u672a\u9054' == '\u672a\u9054'
L1260 (
        measure.verdict({"totals": {"line": {"covered": 90, "total": 100}}}, {"line": 90})["line"]["status"]
        == "合格"
    ) → '\u5408\u683c' == '\u5408\u683c'
L1264 (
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
L1410 sealed["attempt"] == 3 and sealed["distribution_producer"]["artifact"] == "21" → (3 == 3 and '21' == '21'
L1411 measure.check_sealed(sealed, source, tmp_path, distribution_root, producer, 3) == report → {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1412 any("有効・表計算専用" in line for line in measure.markdown(report)) → True
期待した例外 ValueError → 表計算計測の生成元・元データ・集計結果が不一致です。
期待した例外 ValueError → 表計算計測の生成元・元データ・集計結果が不一致です。
期待した例外 ValueError → 表計算計測の生成元・元データ・集計結果が不一致です。
期待した例外 ValueError → 表計算計測の試行が不一致です。
期待した例外 ValueError → 表計算計測の配布生成元・試行が不正です。
期待した例外 ValueError → 表計算計測の生成元・元データ・集計結果が不一致です。
期待した例外 ValueError → 表計算計測の実行時間または工程が不正です。
期待した例外 ValueError → 表計算計測の固定依存が不一致です。
期待した例外 ValueError → 表計算計測の配布入力が改変されています: normal
L1454 raw["baseline_matched"] is False and "native" not in raw["inputs_sha256"] → (False is False and 'native' not in {'distribution': '40dce8df5f6c18a2525f60c4cadebaf9dbb190fe5589268da4011dc2f009def1', 'frontend': '7cb97a457329db3def4a...f80c0b2d9e0f76be14fae53de3dacf6c5bcbabd6c', 'lock': '5677af2f3da4d865bc7f31d3514fbf39648bed3715a9438a2412afb8f4ac2cd0'})
L1455 raw["measurements"]["report"] == report → {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1467 final["baseline_matched"] is True and final["measurements"]["report"] == report → (True is True and {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1468 final["baseline_inputs_sha256"]["core"] == raw["inputs_sha256"]["distribution"] → '40dce8df5f6c...11dc2f009def1' == '40dce8df5f6c...11dc2f009def1'
L1470 len(measure.partition()) == 33 → 33 == 33
L1471 sum(len(phases) for phases in measure.PHASES.values()) == 196 → 196 == 196
L1472 not (measure.partition("a") & measure.partition("b")) → not ({'base', 'bounds', 'chart', 'evidence-1280', 'export-1280', 'import-1280', ...} & {'batch', 'border', 'data', 'evidence-320', 'export-320', 'format', ...})
L1473 not (measure.partition("a") & measure.partition("c")) → not ({'base', 'bounds', 'chart', 'evidence-1280', 'export-1280', 'import-1280', ...} & {'perf-1280-derived', 'perf-1280-input', 'perf-1280-recovery', 'perf-768-derived', 'perf-768-input', 'perf-768-recovery'})
L1474 not (measure.partition("b") & measure.partition("c")) → not ({'batch', 'border', 'data', 'evidence-320', 'export-320', 'format', ...} & {'perf-1280-derived', 'perf-1280-input', 'perf-1280-recovery', 'perf-768-derived', 'perf-768-input', 'perf-768-recovery'})
L1475 measure.partition("a") | measure.partition("b") | measure.partition("c") == measure.partition() → {'base', 'bat..., 'data', ...} == {'base', 'bat..., 'data', ...}
期待した例外 ValueError → 表計算の分割工程に欠落・重複または不正な局面があります。
期待した例外 ValueError → 表計算の分割工程に欠落・重複または不正な局面があります。
期待した例外 ValueError → 表計算の分割工程に欠落・重複または不正な局面があります。
L1512 measure.read_canonical_record(path) == record → {'attempt': 3...babd6c'}, ...} == {'part': 'a',...mpt': 3}, ...}
L1513 record["baseline_matched"] is False and record["source"] == source → (False is False and {'sha': 'f2bf...re/repo', ...} == {'sha': 'f2bf...re/repo', ...}
L1514 set(record["stages"]) == measure.partition(key) → {'base', 'bou...rt-1280', ...} == {'base', 'bou...rt-1280', ...}
L1515 record["locations"]["totals"]["line"]["total"] == report["native"]["totals"]["line"]["total"] → 177 == 177
L1512 measure.read_canonical_record(path) == record → {'attempt': 3...babd6c'}, ...} == {'part': 'b',...mpt': 3}, ...}
L1513 record["baseline_matched"] is False and record["source"] == source → (False is False and {'sha': 'f2bf...re/repo', ...} == {'sha': 'f2bf...re/repo', ...}
L1514 set(record["stages"]) == measure.partition(key) → {'batch', 'bo...'format', ...} == {'batch', 'bo...'format', ...}
L1515 record["locations"]["totals"]["line"]["total"] == report["native"]["totals"]["line"]["total"] → 177 == 177
L1512 measure.read_canonical_record(path) == record → {'attempt': 3...babd6c'}, ...} == {'part': 'c',...mpt': 3}, ...}
L1513 record["baseline_matched"] is False and record["source"] == source → (False is False and {'sha': 'f2bf...re/repo', ...} == {'sha': 'f2bf...re/repo', ...}
L1514 set(record["stages"]) == measure.partition(key) → {'perf-1280-d...768-recovery'} == {'perf-1280-d...768-recovery'}
L1515 record["locations"]["totals"]["line"]["total"] == report["native"]["totals"]["line"]["total"] → 177 == 177
期待した例外 ValueError → 分割計測の元データが正規化された実測原本と一致しません。
L1521 merged["baseline_matched"] is False → False is False
L1522 merged["measurements"]["report"] == report → {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1523 merged["timing"]["wall_ms"] == sum(part["timing"]["wall_ms"] for part in parts.values()) → 360 == 360
L1524 merged["timing_scope"] == "sum of runner work; not parallel elapsed wall time" → 'sum of runne...sed wall time' == 'sum of runne...sed wall time'
L1526 merged["parts"][key]["sha256"] == hashlib.sha256(measure.canonical_record(parts[key])).hexdigest() → 'd8a3c9315073...4a57a6c1192bb' == 'd8a3c9315073...4a57a6c1192bb'
L1526 merged["parts"][key]["sha256"] == hashlib.sha256(measure.canonical_record(parts[key])).hexdigest() → 'e6d7f99d8a6c...394db2e85309b' == 'e6d7f99d8a6c...394db2e85309b'
L1526 merged["parts"][key]["sha256"] == hashlib.sha256(measure.canonical_record(parts[key])).hexdigest() → '5a2bd60f0873...344d3eceeef18' == '5a2bd60f0873...344d3eceeef18'
L1530 proven["baseline_matched"] is True and proven["measurements"]["report"] == report → (True is True and {'native': {'....}, ...}, ...} == {'native': {'....}, ...}, ...}
L1531 proven["parts"] == merged["parts"] → {'a': {'produ...it': True}}}}} == {'a': {'produ...it': True}}}}}
L1572 measure.read_canonical_record(cli_part) == parts["a"] → {'attempt': 3...babd6c'}, ...} == {'part': 'a',...mpt': 3}, ...}
期待した例外 SystemExit → 2
L1589 not cli_merged.exists() → not False
L1592 measure.read_canonical_record(cli_merged) == merged → {'attempt': 3...babd6c'}, ...} == {'source': {'...ac2cd0'}, ...}
期待した例外 ValueError → 分割計測の現在の生成元が不足です。
L1612 measure.read_canonical_record(cli_final) == proven → {'attempt': 3...cccccc'}, ...} == {'source': {'...ac2cd0'}, ...}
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
L1686 set(selected["jobs"]) == {"acceptance", "distribution", "scale"} → {'acceptance'...ion', 'scale'} == {'acceptance'...ion', 'scale'}
L1687 selected["native_coverage"]["artifact"] == "7" → '7' == '7'
期待した例外 ValueError → 表計算計測の生成元が不足しています。
期待した例外 ValueError → 生成元の失敗または別試行: native-coverage
期待した例外 ValueError → 独立計測の生成元が重複しています。
L1708 staged["needs"] == ["distribution-core", *parts] and staged["timeout-minutes"] == 10 → (['distributio...e-coverage-c'] == ['distributio...e-coverage-c']
L1709 {"native-coverage", *parts} <= set(jobs["reports"]["needs"]) → {'native-coverage', 'native-coverage-a', 'native-coverage-b', 'native-coverage-c'} <= {'acceptance', 'architecture', 'distribution', 'native-coverage', 'native-coverage-a', 'native-coverage-b', ...}
L1710 set(jobs["G5"]["needs"]) == {"reports", "native-pyodide-unit", "native-coverage", *parts} → {'native-cove...t', 'reports'} == {'native-cove...t', 'reports'}
L1713 part_job["needs"] == ["distribution-core"] and part_job["timeout-minutes"] == 25 → (['distribution-core'] == ['distribution-core']
L1714 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-core.outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in part_job["steps"]
        ) → True
L1719 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs." + name + ".outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in staged["steps"]
        ) → True
L1713 part_job["needs"] == ["distribution-core"] and part_job["timeout-minutes"] == 25 → (['distribution-core'] == ['distribution-core']
L1714 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-core.outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in part_job["steps"]
        ) → True
L1719 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs." + name + ".outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in staged["steps"]
        ) → True
L1713 part_job["needs"] == ["distribution-core"] and part_job["timeout-minutes"] == 25 → (['distribution-core'] == ['distribution-core']
L1714 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-core.outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in part_job["steps"]
        ) → True
L1719 any(
            step.get("with", {}).get("artifact-ids") == "${{ needs." + name + ".outputs.artifact }}"
            and step.get("with", {}).get("digest-mismatch") == "error"
            for step in staged["steps"]
        ) → True
L1724 any(
        step.get("with", {}).get("digest-mismatch") == "error"
        and step.get("with", {}).get("artifact-ids") == "${{ needs.distribution-core.outputs.artifact }}"
        for step in staged["steps"]
    ) → True
L1729 any(
        step.get("with", {}).get("digest-mismatch") == "error"
        and step.get("with", {}).get("artifact-ids") == "${{ needs.native-coverage.outputs.artifact }}"
        for step in jobs["reports"]["steps"]
    ) → True
L1734 any(step.get("env", {}).get("NATIVE_PRODUCER_REQUIRED") == "1" for step in jobs["reports"]["steps"]) → True
L1738 selected["native_pure_unit"] == pure["outputs"] → {'artifact': ...bbbbbbbbbbbb'} == {'artifact': ...bbbbbbbbbbbb'}
期待した例外 ValueError → Wasm純処理の生成元が不足しています。
期待した例外 ValueError → Wasm純処理の過去試行を採用できません。
期待した例外 ValueError → 独立計測の生成元が重複しています。
期待した例外 ValueError → 成果物のハッシュ不正: native-pyodide-unit
期待した例外 ValueError → 生成元の失敗または別試行: native-pyodide-unit
L1755 any(
        step.get("env", {}).get("NATIVE_PURE_PRODUCER_REQUIRED") == "1" for step in jobs["reports"]["steps"]
    ) → True
L1767 selected["native_coverage_parts"] == {name.rsplit("-", 1)[-1]: split[name]["outputs"] for name in parts} → {'a': {'artif...ttempt': '3'}} == {'a': {'artif...ttempt': '3'}}
L1768 set(selected["jobs"]) == {"acceptance", "distribution", "scale"} → {'acceptance'...ion', 'scale'} == {'acceptance'...ion', 'scale'}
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
L1790 any(
        step.get("env", {}).get("NATIVE_PART_PRODUCERS_REQUIRED") == "1" for step in jobs["reports"]["steps"]
    ) → True
L1794 pure_job["needs"] == ["distribution-core"] → ['distribution-core'] == ['distribution-core']
L1795 pure_job["timeout-minutes"] == 10 → 10 == 10
L1796 any("frontend_pyodide_unit.cjs" in step.get("run", "") for step in pure_job["steps"]) → True
L1797 any(
        step.get("with", {}).get("artifact-ids") == "${{ needs.native-pyodide-unit.outputs.artifact }}"
        and step.get("with", {}).get("digest-mismatch") == "error"
        for step in jobs["reports"]["steps"]
    ) → True
```
