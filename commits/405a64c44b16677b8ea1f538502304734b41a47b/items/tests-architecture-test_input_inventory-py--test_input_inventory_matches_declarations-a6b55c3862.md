# 入力宣言と台帳を双方向に照合し、実試験の根拠と未検証事項を区別する。

検査項目 `tests/architecture/test_input_inventory.py::test_input_inventory_matches_declarations`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L133 key is not None → BinOp(left=Constant(value='grid-rule-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='grid-rule-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='grid-rule-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → Constant(value='grid-rule-group', kind=None) is not None
L133 key is not None → Constant(value='grid-rule-existing', kind=None) is not None
L133 key is not None → Constant(value='validation-kind', kind=None) is not None
L133 key is not None → Constant(value='choice-kind', kind=None) is not None
L133 key is not None → Constant(value='choices', kind=None) is not None
L133 key is not None → Constant(value='minimum', kind=None) is not None
L133 key is not None → Constant(value='maximum', kind=None) is not None
L133 key is not None → Constant(value='validation-formula', kind=None) is not None
L133 key is not None → Constant(value='grid-rule-allow-blank', kind=None) is not None
L133 key is not None → Constant(value='mode', kind=None) is not None
L133 key is not None → Constant(value='format-kind', kind=None) is not None
L133 key is not None → Constant(value='operator', kind=None) is not None
L133 key is not None → Constant(value='value-kind', kind=None) is not None
L133 key is not None → Constant(value='value', kind=None) is not None
L133 key is not None → Constant(value='format-formula', kind=None) is not None
L133 key is not None → Constant(value='foreground', kind=None) is not None
L133 key is not None → Constant(value='background', kind=None) is not None
L133 key is not None → Constant(value='icon', kind=None) is not None
L133 key is not None → Constant(value='grid-rule-bar', kind=None) is not None
L133 key is not None → JoinedStr(values=[Constant(value='native-import-column-', kind=None), FormattedValue(value=BinOp(left=Name(...), op=Add(...), right=Constant(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → Constant(value='native-import-file', kind=None) is not None
L133 key is not None → Constant(value='native-import-name', kind=None) is not None
L133 key is not None → Constant(value='native-import-sheet', kind=None) is not None
L133 key is not None → Constant(value='native-import-range', kind=None) is not None
L133 key is not None → Constant(value='native-import-encoding', kind=None) is not None
L133 key is not None → Constant(value='native-import-delimiter', kind=None) is not None
L133 key is not None → Constant(value='native-import-header', kind=None) is not None
L133 key is not None → Constant(value='native-import-loss', kind=None) is not None
L133 key is not None → Constant(value='grid-table', kind=None) is not None
L133 key is not None → Constant(value='grid-sheet', kind=None) is not None
L133 key is not None → Constant(value='grid-sheet-name', kind=None) is not None
L133 key is not None → Constant(value='grid-sheet-rows', kind=None) is not None
L133 key is not None → Constant(value='grid-sheet-columns', kind=None) is not None
L133 key is not None → Constant(value='grid-formula-text', kind=None) is not None
L133 key is not None → Constant(value='grid-cross-sheet', kind=None) is not None
L133 key is not None → Constant(value='grid-cross-named', kind=None) is not None
L133 key is not None → Constant(value='grid-cross-address', kind=None) is not None
L133 key is not None → Constant(value='grid-function-query', kind=None) is not None
L133 key is not None → Constant(value='grid-function-choice', kind=None) is not None
L133 key is not None → Constant(value='grid-pen-mode', kind=None) is not None
L133 key is not None → Constant(value='grid-border-placement', kind=None) is not None
L133 key is not None → Constant(value='grid-border-line', kind=None) is not None
L133 key is not None → Constant(value='grid-border-width', kind=None) is not None
L133 key is not None → Constant(value='grid-border-color', kind=None) is not None
L133 key is not None → Constant(value='grid-show-guides', kind=None) is not None
L133 key is not None → Constant(value='grid-value', kind=None) is not None
L133 key is not None → Constant(value='grid-value-kind', kind=None) is not None
L133 key is not None → Constant(value='grid-paste-mode', kind=None) is not None
L133 key is not None → Constant(value='grid-paste-text', kind=None) is not None
L133 key is not None → Constant(value='grid-clear-mode', kind=None) is not None
L133 key is not None → Constant(value='grid-fill-direction', kind=None) is not None
L133 key is not None → Constant(value='grid-fill-count', kind=None) is not None
L133 key is not None → Constant(value='grid-fill-series', kind=None) is not None
L133 key is not None → Constant(value='grid-search-query', kind=None) is not None
L133 key is not None → Constant(value='grid-search-mode', kind=None) is not None
L133 key is not None → Constant(value='grid-search-whole', kind=None) is not None
L133 key is not None → Constant(value='grid-search-results', kind=None) is not None
L133 key is not None → Constant(value='grid-replace-text', kind=None) is not None
L133 key is not None → BinOp(left=Constant(value='grid-format-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='grid-format-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → Constant(value='grid-merge-mode', kind=None) is not None
L133 key is not None → Constant(value='grid-merge-center', kind=None) is not None
L133 key is not None → BinOp(left=Constant(value='grid-size-', kind=None), op=Add(), right=Name(id='axis', ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='grid-frozen-', kind=None), op=Add(), right=Name(id='axis', ctx=Load())) is not None
L133 key is not None → Constant(value='contenteditable', kind=None) is not None
L133 key is not None → Constant(value='リンク先の https://、http:// または ./添付ファイル名を入力', kind=None) is not None
L133 key is not None → BinOp(left=Name(id='identifier', ctx=Load()), op=Add(), right=Constant(value='-view', kind=None)) is not None
L133 key is not None → Constant(value='native-book', kind=None) is not None
L133 key is not None → Constant(value='native-name', kind=None) is not None
L133 key is not None → Constant(value='native-rows', kind=None) is not None
L133 key is not None → Constant(value='native-columns', kind=None) is not None
L133 key is not None → Constant(value='native-candidate', kind=None) is not None
L133 key is not None → Constant(value='native-numeric', kind=None) is not None
L133 key is not None → Constant(value='native-existing', kind=None) is not None
L133 key is not None → Constant(value='native-export', kind=None) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Name(id='item', ctx=Load())], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Name(id='item', ctx=Load())], keywords=[]) is not None
L133 key is not None → Constant(value='existing', kind=None) is not None
L133 key is not None → Constant(value='table', kind=None) is not None
L133 key is not None → Constant(value='sheet', kind=None) is not None
L133 key is not None → Constant(value='source', kind=None) is not None
L133 key is not None → Constant(value='range', kind=None) is not None
L133 key is not None → Constant(value='orientation', kind=None) is not None
L133 key is not None → Constant(value='scope', kind=None) is not None
L133 key is not None → Constant(value='category', kind=None) is not None
L133 key is not None → JoinedStr(values=[Constant(value='series-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='name-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='color-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='stroke-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='marker-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → Constant(value='kind', kind=None) is not None
L133 key is not None → Constant(value='title', kind=None) is not None
L133 key is not None → Constant(value='alt', kind=None) is not None
L133 key is not None → Constant(value='x-label', kind=None) is not None
L133 key is not None → Constant(value='y-label', kind=None) is not None
L133 key is not None → Constant(value='unit', kind=None) is not None
L133 key is not None → Name(id='item', ctx=Load()) is not None
L133 key is not None → Constant(value='width', kind=None) is not None
L133 key is not None → Constant(value='height', kind=None) is not None
L133 key is not None → Name(id='item', ctx=Load()) is not None
L133 key is not None → BinOp(left=Constant(value='reply-', kind=None), op=Add(), right=Subscript(value=Name(id='row', ctx=Load(...)), slice=Constant(value='id', kind=None), ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='audit-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='audit-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='period-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → Constant(value='audience-id', kind=None) is not None
L133 key is not None → Constant(value='bulletin-title', kind=None) is not None
L133 key is not None → Constant(value='search', kind=None) is not None
L133 key is not None → Constant(value='metadata-filter', kind=None) is not None
L133 key is not None → Constant(value='question', kind=None) is not None
L133 key is not None → Constant(value='native-export-table', kind=None) is not None
L133 key is not None → Constant(value='native-export-sheet', kind=None) is not None
L133 key is not None → Constant(value='native-export-range', kind=None) is not None
L133 key is not None → Constant(value='native-export-columns', kind=None) is not None
L133 key is not None → Constant(value='native-export-formula', kind=None) is not None
L133 key is not None → BinOp(left=Constant(value='native-export-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → Constant(value='native-export-encoding', kind=None) is not None
L133 key is not None → Constant(value='native-export-delimiter', kind=None) is not None
L133 key is not None → Constant(value='native-export-paper', kind=None) is not None
L133 key is not None → Constant(value='native-export-orientation', kind=None) is not None
L133 key is not None → Constant(value='native-export-margin', kind=None) is not None
L133 key is not None → BinOp(left=Constant(value='native-export-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → Constant(value='native-export-breaks', kind=None) is not None
L133 key is not None → Constant(value='native-export-ack', kind=None) is not None
L133 key is not None → Constant(value='true', kind=None) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='name', kind=None)], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='select', kind=None)], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[JoinedStr(values=[Constant(value='sort-col-', kind=None), FormattedValue(value=Name(...), conversion=-1, format_spec=None)])], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[JoinedStr(values=[Constant(value='sort-kind-', kind=None), FormattedValue(value=Name(...), conversion=-1, format_spec=None)])], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[JoinedStr(values=[Constant(value='sort-dir-', kind=None), FormattedValue(value=Name(...), conversion=-1, format_spec=None)])], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='filter-column', kind=None)], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='filter-mode', kind=None)], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='filter-text', kind=None)], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='filter-low', kind=None)], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='filter-high', kind=None)], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Name(id='item', ctx=Load())], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='existing', kind=None)], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='source-sheet', kind=None)], keywords=[]) is not None
L133 key is not None → Constant(value='named', kind=None) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='source-range', kind=None)], keywords=[]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[Constant(value='destination', kind=None)], keywords=[]) is not None
L133 key is not None → JoinedStr(values=[FormattedValue(value=Name(id='axis', ctx=Load(...)), conversion=-1, format_spec=None), ..., FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[FormattedValue(value=Name(id='axis', ctx=Load(...)), conversion=-1, format_spec=None), ..., FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[FormattedValue(value=Name(id='axis', ctx=Load(...)), conversion=-1, format_spec=None), ..., FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → BinOp(left=Name(id='axis', ctx=Load()), op=Add(), right=Constant(value='-depth', kind=None)) is not None
L133 key is not None → JoinedStr(values=[Constant(value='value-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='aggregate-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='ratio-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → Constant(value='scope', kind=None) is not None
L133 key is not None → JoinedStr(values=[Constant(value='filter-col-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='filter-mode-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → Call(func=Name(id='key', ctx=Load()), args=[JoinedStr(values=[FormattedValue(value=Name(...), conversion=-1, format_spec=None), ..., FormattedValue(value=Name(...), conversion=-1, format_spec=None)])], keywords=[]) is not None
L133 key is not None → JoinedStr(values=[FormattedValue(value=Name(id='label', ctx=Load(...)), conversion=-1, format_spec=None), Constant(value=' セル入力', kind=None)]) is not None
L133 key is not None → JoinedStr(values=[FormattedValue(value=Name(id='label', ctx=Load(...)), conversion=-1, format_spec=None), Constant(value=' 入力の型', kind=None)]) is not None
L133 key is not None → Constant(value='reader-scope', kind=None) is not None
L133 key is not None → Constant(value='reader-question', kind=None) is not None
L133 key is not None → Constant(value='cover-attachment', kind=None) is not None
L133 key is not None → Constant(value='approval-preview-applicant', kind=None) is not None
L133 key is not None → Constant(value='viewers', kind=None) is not None
L133 key is not None → Constant(value='step-order', kind=None) is not None
L133 key is not None → Constant(value='access-order', kind=None) is not None
L133 key is not None → Constant(value='read-mode', kind=None) is not None
L133 key is not None → Constant(value='vote-reason', kind=None) is not None
L133 key is not None → Constant(value='title', kind=None) is not None
L133 key is not None → Constant(value='body', kind=None) is not None
L133 key is not None → Constant(value='doc-metadata', kind=None) is not None
L133 key is not None → Constant(value='keep-files', kind=None) is not None
L133 key is not None → Constant(value='files', kind=None) is not None
L133 key is not None → Constant(value='revision-reason', kind=None) is not None
L133 key is not None → Constant(value='project', kind=None) is not None
L133 key is not None → Constant(value='change-action', kind=None) is not None
L133 key is not None → Constant(value='change-target', kind=None) is not None
L133 key is not None → Constant(value='change-parent', kind=None) is not None
L133 key is not None → Constant(value='my-name', kind=None) is not None
L133 key is not None → Constant(value='my-display', kind=None) is not None
L133 key is not None → Constant(value='invite-email', kind=None) is not None
L133 key is not None → Constant(value='invite-name', kind=None) is not None
L133 key is not None → Constant(value='invite-display_name', kind=None) is not None
L133 key is not None → Constant(value='kind', kind=None) is not None
L133 key is not None → Constant(value='name', kind=None) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → Constant(value='parent', kind=None) is not None
L133 key is not None → Constant(value='leaders', kind=None) is not None
L133 key is not None → Constant(value='members', kind=None) is not None
L133 key is not None → Name(id='reason_key', ctx=Load()) is not None
L133 key is not None → Constant(value='field-key', kind=None) is not None
L133 key is not None → Constant(value='field-label', kind=None) is not None
L133 key is not None → Constant(value='field-scope', kind=None) is not None
L133 key is not None → Constant(value='publish-order', kind=None) is not None
L133 key is not None → Constant(value='read-order', kind=None) is not None
L133 key is not None → Constant(value='manual-search', kind=None) is not None
L133 key is not None → JoinedStr(values=[Constant(value='source-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='quote-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='truth-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → Constant(value='rule-title', kind=None) is not None
L133 key is not None → Constant(value='rule-project', kind=None) is not None
L133 key is not None → Constant(value='checks', kind=None) is not None
L133 key is not None → Constant(value='review-id', kind=None) is not None
L133 key is not None → Constant(value='import-files', kind=None) is not None
L133 key is not None → JoinedStr(values=[Constant(value='import-file-', kind=None), FormattedValue(value=Name(id='index', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → Constant(value='office-marks', kind=None) is not None
L133 key is not None → Constant(value='office-body-zoom', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='screen-search', kind=None) is not None
L133 key is not None → Constant(value='表示モード', kind=None) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → BinOp(left=Name(id='key', ctx=Load()), op=Add(), right=Constant(value='-mode', kind=None)) is not None
L133 key is not None → Name(id='name', ctx=Load()) is not None
L133 key is not None → Name(id='k', ctx=Load()) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → BinOp(left=Name(id='key', ctx=Load()), op=Add(), right=Constant(value='-choice', kind=None)) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → Constant(value='auto-values', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='office-format', kind=None) is not None
L133 key is not None → Constant(value='office-file', kind=None) is not None
L133 key is not None → Constant(value='office-sample-sheet', kind=None) is not None
L133 key is not None → Constant(value='office-sample-area', kind=None) is not None
L133 key is not None → Constant(value='office-replace', kind=None) is not None
L133 key is not None → Constant(value='office-sheet', kind=None) is not None
L133 key is not None → Constant(value='office-mode', kind=None) is not None
L133 key is not None → Constant(value='office-layout', kind=None) is not None
L133 key is not None → Constant(value='office-region', kind=None) is not None
L133 key is not None → Constant(value='office-operation', kind=None) is not None
L133 key is not None → Constant(value='office-target', kind=None) is not None
L133 key is not None → Constant(value='office-compare-file', kind=None) is not None
L133 key is not None → Constant(value='office-image-file', kind=None) is not None
L133 key is not None → Constant(value='office-value', kind=None) is not None
L133 key is not None → Constant(value='office-zoom', kind=None) is not None
L133 key is not None → Constant(value='office-auto', kind=None) is not None
L133 key is not None → Constant(value='office-function-search', kind=None) is not None
L133 key is not None → Constant(value='office-publish-area', kind=None) is not None
L133 key is not None → Constant(value='office-consent', kind=None) is not None
L133 key is not None → Constant(value='office-mail-file', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L179 all(count == 1 for count in declared.values()) → True
L183 contracted == fields.keys() → {'access-orde...-values', ...} == dict_keys(['i...cess-reason'])
L186 entry["operations"] or entry["non_form_reason"] → ([] or '許可された記事を端末内で絞り込む。業務データの保存を伴わない。')
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('条件IDと操作の語句を80文字まで受け付け、検索後のURLから絞り込みを復元する。' and ['manual-search'] and '操作ガイドの条件別記事')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '許可された記事を端末内で絞り込む。業務データの保存を伴わない。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/articles421.cjs#[manual-screen-permissions]', 'tests/e2e/flows/articles421.cjs#[manual-search-restored]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[manual-screen-permissions]' in 'const assert = require("node:assert/strict");\nconst steps = require("../guide_followups.json");\nconst source = requ...qual(await field.inputValue(),"");\n  console.log("Manual article verified",role,id,expected.length,paths.size);\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[manual-search-restored]' in 'const assert = require("node:assert/strict");\nconst steps = require("../guide_followups.json");\nconst source = requ...qual(await field.inputValue(),"");\n  console.log("Manual article verified",role,id,expected.length,paths.size);\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/inquiry-threads/{key}'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Inquiry Action', 'operationId': 'inquiry_action_api_inquiry_threads__key__post', 'parameters': [... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/InquiryAction'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/inquiry-threads/{key}：回答時だけ1–200字必須。空欄と201字を送らず、訂正後に同じタスクを確認。' and ['reply-{id}'] and 'タスク・問い合わせ')
L191 entry["form_fields"] or entry["non_form_reason"] → (['inquiry-answer'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/inquiry_reply108.cjs#reply-', 'tests/e2e/flows/inquiry_reply108.cjs#[ticket-draft-on-retry]', 'tests...8.cjs#[inquiry-answer-preserve-unicode]', 'tests/e2e/flows/inquiry_reply108.cjs#[inquiry-answer-length-no-write]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'reply-' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[ticket-draft-on-retry]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[inquiry-handoff-no-old-draft]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[inquiry-reply-field-error]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[inquiry-answer-preserve-unicode]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[inquiry-answer-length-no-write]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[inquiry-answer-single-post]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[inquiry-answer-single-notice]' in 'const assert = require("node:assert/strict");\nconst { mkdir } = require("node:fs/promises");\nconst { join } = requi...y_race108.cjs")(browser,portal,evidence));\n    return captures;\n  } finally {\n    await context.close();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['GET /api/usage', 'GET /api/documents/{key}/metrics', 'GET /api/documents/{key}/audit'])
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Usage Summary', 'operationId': 'usage_summary_api_usage_get', 'parameters': [{'name': 'start', 'i...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Metrics', 'operationId': 'metrics_api_documents__key__metrics_get', 'parameters': [{'name': 'key'...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Audit', 'operationId': 'audit_api_documents__key__audit_get', 'parameters': [{'name': 'key', 'in'...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('GET /api/usage, documents/{key}/metrics, /audit：独立した利用集計期間。日付は任意、空欄省略、開始日≤終了日、日本時間。' and ['period-start', 'period-end'] and '閲覧状況・監査')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'HTTP query date を dashboard_inputs.py で検証。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-period-before-request]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-corrected-requests]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-filters-optional]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dashboard-period-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dashboard-corrected-requests]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dashboard-filters-optional]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['GET /api/audit-records', 'POST /api/audit-export'])
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Audit Records', 'operationId': 'audit_records_api_audit_records_get', 'parameters': [{'name': 'st...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Audit Export', 'operationId': 'audit_export_api_audit_export_post', 'parameters': [{'name': 'sta...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('GET /api/audit-records・POST /api/audit-export：traceは任意UUID、document/operationは任意文字列。検索時の受領票で同一結果を出力。503後は条件を保持し再検索、再出力する。' and ['audit-trace', 'audit-document', 'audit-operation'] and '所属組織の監査検索・同一検索の出力')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'HTTP query。trace形式は dashboard_inputs.py、他の2項目は任意文字列。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-trace-before-request]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-corrected-requests]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-audit-snapshot-before-request]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dashboard-trace-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dashboard-corrected-requests]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dashboard-audit-snapshot-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['GET /api/audit-records', 'POST /api/audit-export'])
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Audit Records', 'operationId': 'audit_records_api_audit_records_get', 'parameters': [{'name': 'st...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Audit Export', 'operationId': 'audit_export_api_audit_export_post', 'parameters': [{'name': 'sta...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('GET /api/audit-records と POST /api/audit-export：利用集計とは独立の監査期間。開始日≤終了日、日本時間。空欄は指定なし。' and ['audit-start', 'audit-end'] and '所属組織の監査期間')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '監査専用のHTTP query日付を dashboard_inputs.py の検査を再利用して送信前に検証。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-audit-period-before-request]', 'tests/e2e/flows/dashboard_inputs115.cjs#[dashboard-filters-optional]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dashboard-audit-period-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dashboard-filters-optional]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...d=>old.id===r.id));assert.equal(saved.length,2);assert.equal(downloads,2);\n  } finally {await context.close();}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/bulletins'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Send Bulletin', 'operationId': 'send_bulletin_api_bulletins_post', 'requestBody': {'content': {'...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('周知の確認・送信：対象と内容は必須1–200字、確認票を照合し確定時だけ送信。' and ['audience-id', 'bulletin-title'] and '周知')
L191 entry["form_fields"] or entry["non_form_reason"] → (['audience-id', 'bulletin-title'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/bulletin115.cjs#[bulletin-invalid-no-preview]', 'tests/e2e/flows/bulletin115.cjs#[bulletin-cancel-no-send]', 'tests/e2e/flows/bulletin115.cjs#[bulletin-once]', 'tests/e2e/flows/bulletin115.cjs#[bulletin-codepoint-limit]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[bulletin-invalid-no-preview]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function bulletinInputs(browser, portal, guid...\n        assert.equal(calls.length,before+1);\n      }\n    }\n\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[bulletin-cancel-no-send]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function bulletinInputs(browser, portal, guid...\n        assert.equal(calls.length,before+1);\n      }\n    }\n\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[bulletin-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function bulletinInputs(browser, portal, guid...\n        assert.equal(calls.length,before+1);\n      }\n    }\n\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[bulletin-codepoint-limit]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function bulletinInputs(browser, portal, guid...\n        assert.equal(calls.length,before+1);\n      }\n    }\n\n  } finally {\n    await context.close();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/search', 'GET /api/documents'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Search', 'operationId': 'search_api_search_post', 'requestBody': {'content': {'application/json'...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'get' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/search：Query.query 最大200、空欄は送信しない。属性絞込みはURL/queryの表示条件。' and ['search', 'metadata-filter'] and '文書一覧検索')
L191 entry["form_fields"] or entry["non_form_reason"] → (['search'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/search_input115.cjs#assert.equal(await search.getAttribute("aria-describedby"),"validation-for-searc...ws/search_retry115.cjs#[list-search-503-position]', 'tests/e2e/flows/search_retry115.cjs#[list-search-503-retry-once]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.equal(await search.getAttribute("aria-describedby"),"validation-for-search")' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.equal(await page.locator("#search").inputValue(),"")' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function listReturn(browser, origin,guideCapt...GET"&&r[1]!=="/api/catalog"));\n    }finally{await old.close();}\n  } finally {\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[list-search-503-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[list-search-503-tag]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[list-search-503-position]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[list-search-503-retry-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function searchRetry(page, width, scope) {\n ...it count.filter({hasText:/20件\\s*2 \\/ 2 ページ/}).waitFor();\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/answers'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Answer', 'operationId': 'answer_api_answers_post', 'requestBody': {'content': {'application/json...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/answers：Query.query 必須1–200字、訂正時のみ送信。' and ['question'] and '公開文書への質問')
L191 entry["form_fields"] or entry["non_form_reason"] → (['question'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#question-before-request', 'tests/e2e/flows/question_example113.cjs#[question-example-keep-input]', 'tests/e2e/flows/question_example113.cjs#[question-example-retry-once]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'question-before-request' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[question-example-keep-input]' in 'const assert = require("node:assert/strict");\n\n// KNOW-006: 質問例は入力の補助であり、狭い画面でも明示的な送信だけを実行する。\nmodule.exports = asy...dth);\n      } finally {\n        release();\n      }\n    } finally {\n      await context.close();\n    }\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[question-example-retry-once]' in 'const assert = require("node:assert/strict");\n\n// KNOW-006: 質問例は入力の補助であり、狭い画面でも明示的な送信だけを実行する。\nmodule.exports = asy...dth);\n      } finally {\n        release();\n      }\n    } finally {\n      await context.close();\n    }\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/access-requests/{key}/votes'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Access Vote', 'operationId': 'access_vote_api_access_requests__key__votes_post', 'parameters': [...y': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/AccessVote'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/access-requests/{key}/votes：理由任意1–200字、版競合防止。' and ['reason-{id}'] and '閲覧承認')
L191 entry["form_fields"] or entry["non_form_reason"] → (['access-reason'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/access_stages116.cjs#[access-return-reason-bound]', 'tests/e2e/flows/access_stages116.cjs#[access-return-reason-before-request]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[access-return-reason-bound]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-008: 同じ画面にほかの申請があっても、文書名で対象の表を探せること。\nmodule.exports = asy...     } finally {\n        await context.close();\n      }\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[access-return-reason-before-request]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-008: 同じ画面にほかの申請があっても、文書名で対象の表を探せること。\nmodule.exports = asy...     } finally {\n        await context.close();\n      }\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['PUT /api/metadata/{key}'])
L189 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Configure Metadata', 'operationId': 'configure_metadata_api_metadata__key__put', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/MetadataField'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('PUT /api/metadata/{key}：新規キー英小文字1–63、ラベル必須1–200、公開範囲は三択、更新時は現行版とキー固定。' and ['field-key', 'field-label', 'field-scope'] and '属性の定義')
L191 entry["form_fields"] or entry["non_form_reason"] → (['field-key', 'field-label', 'field-scope'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#[metadata-key-before-request]', 'tests/e2e/portal.cjs#[metadata-label-before-request]', 'tests/...lows/form_retry115.cjs#[metadata-corrected-once]', 'tests/e2e/flows/form_retry115.cjs#[metadata-conflict-denied]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-key-before-request]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-label-before-request]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-error-input-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-cancel-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-corrected-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-conflict-denied]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-conflict-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-conflict-current]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['PUT /api/approval-policy'])
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Approval Policy', 'operationId': 'approval_policy_api_approval_policy_get', 'responses': {'200': ...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('PUT /api/approval-policy：公開・閲覧経路は任意最大32段、要素1–200字、ロールはAPIが照合。' and ['publish-order', 'read-order'] and '全体承認経路')
L191 entry["form_fields"] or entry["non_form_reason"] → (['publish-order', 'read-order'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#publish-order', 'tests/e2e/portal.cjs#read-order', 'tests/e2e/flows/legacy_route_bounds115.cjs#...cjs#[legacy-route-choice-cancel-no-write]', 'tests/e2e/flows/legacy_route_bounds115.cjs#[legacy-route-saved-readback]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'publish-order' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'read-order' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-length-kept]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-server-rejected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-choice-cancel-no-write]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-saved-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents', 'POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('Markdown/添付の選択はローカル。IMPORT_LIMITSで検証後の文書作成・版保存のみAPI操作。未選択・不適合は送信しない。 直接作成と取り込みは同じ作成済みID・条件・結果不明の状態を共有する。' and ['import-files', 'import-file-{index}'] and 'Markdown取り込み')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '生成IMPORT_LIMITSとローカル選択。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/markdown-intake.cjs#取り込んで編集', 'tests/e2e/flows/intake_retry145.cjs#setInputFiles', 'tests/e2e/flows/docume...15.cjs#[markdown-boundary-no-request]', 'tests/e2e/flows/markdown_bounds115.cjs#[markdown-boundary-created-once]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '取り込んで編集' in 'const assert = require("node:assert/strict");\nconst { execFileSync } = require("node:child_process");\nconst { mkdir...    } finally { await browser.close(); }\n  })().catch(error => { console.error(error); process.exitCode = 1; });\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'setInputFiles' in 'const assert = require("node:assert/strict");\nconst {mkdir} = require("node:fs/promises");\nconst {join} = require("...e))); }\n    finally { await browser.close(); }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[document-guard-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[markdown-boundary-input-retained]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[markdown-boundary-no-request]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[markdown-boundary-created-once]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[markdown-boundary-published-once]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-known-commit-retry-no-post]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_document_create_recovery_contract' in '"""画面案内と入力部品の実装を検証する。"""\n\nimport ast\nimport json\nfrom pathlib import Path\n\nfrom packages.backend.src.schemas im...or image in ids\n        for mode in ("light", "dark")\n        for kind in ("original", "marked")\n    } <= names()\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/answers'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Answer', 'operationId': 'answer_api_answers_post', 'requestBody': {'content': {'application/json...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/answers：質問必須1–200字、文書IDは任意（現在文書が既定、公開文書全体なら省略）。' and ['reader-scope', 'reader-question'] and '文書内の質問')
L191 entry["form_fields"] or entry["non_form_reason"] → (['reader-question'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/reader_anchor145.cjs#[reader-question-keeps-original]', 'tests/e2e/flows/reader_anchor145.cjs#[reade...sts/e2e/flows/reader_panel.cjs#[reader-deadline-inline]', 'tests/e2e/flows/reader_panel.cjs#[reader-deadline-cleared]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[reader-question-keeps-original]' in 'const assert = require("node:assert/strict");\nconst {mkdir,readFile} = require("node:fs/promises");\nconst {join} = ...); }\n    finally { await browser.close(); }\n  })().catch(error=>{ console.error(error); process.exitCode=1; });\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[reader-question-before-request]' in 'const assert = require("node:assert/strict");\nconst {mkdir,readFile} = require("node:fs/promises");\nconst {join} = ...); }\n    finally { await browser.close(); }\n  })().catch(error=>{ console.error(error); process.exitCode=1; });\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[reader-drawer-deadline]' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[reader-drawer-cleared]' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[reader-deadline-inline]' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[reader-deadline-cleared]' in 'const assert = require("node:assert/strict");\nconst {createHash} = require("node:crypto");\nconst {execFileSync} = r... finally {\n      await browser.close();\n    }\n  })().catch(error=>{console.error(error);process.exitCode=1;});\n}\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/rules/{key}/reviews'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Evaluate', 'operationId': 'evaluate_api_rules__key__reviews_post', 'parameters': [{'name': 'key'...y': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Evaluation'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/rules/{key}/reviews：yes/noでFactのdocument/revision/sectionと引用1–1500必須、?ではFactなし。' and ['source-{i}', 'quote-{i}', 'truth-{i}'] and '規程判定')
L191 entry["form_fields"] or entry["non_form_reason"] → (['source', 'quote'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/rule_review.cjs#quote-', 'tests/e2e/flows/rule_review.cjs#truth-', 'tests/e2e/flows/rule_review.cjs#...rity115.cjs#[review-old-source-denied]', 'tests/e2e/flows/review_authority115.cjs#[review-denied-source-removed]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'quote-' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'truth-' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[fact-backend-rejected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[fact-backend-input-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[review-old-source-denied]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[review-denied-source-removed]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[review-new-source-confirmed-once]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[review-rights-loss-denied]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[review-rights-loss-filtered]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/rules'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Rules', 'operationId': 'rules_api_rules_get', 'responses': {'200': {'description': 'Successful Re...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/rules：題名・所属プロジェクト必須、観点1–24、各行1–200字、重複禁止。' and ['rule-title', 'rule-project', 'checks'] and '規程の提案')
L191 entry["form_fields"] or entry["non_form_reason"] → (['rule-title', 'rule-project', 'checks'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/rule_review.cjs#[rule-required]', 'tests/e2e/flows/rule_review.cjs#[rule-cancel-keeps-input]', 'test...m_retry115.cjs#[rule-title-codepoint-retention]', 'tests/e2e/flows/form_retry115.cjs#[rule-title-before-request]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-required]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-cancel-keeps-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-item-length-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-duplicate-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-title-codepoint-retention]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-title-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-proposal-keep-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-proposal-retry-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports=async function formRetry(browser,portal,capture=async...ility],"[metadata-conflict-current]");\n    assert.equal(writes.length,3);\n  } finally {await context.close();}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['GET /api/reviews/{key}'])
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Replay', 'operationId': 'replay_api_reviews__key__get', 'parameters': [{'name': 'key', 'in': 'pat...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('GET /api/reviews/{key}：判定IDで既存判定・根拠を再読込。' and ['review-id'] and '過去判定の再生')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'API pathは判定ID。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/rule_review.cjs#review-id', 'tests/e2e/flows/rule_review.cjs#[replay-empty-no-request]', 'tests/e2e/...rity115.cjs#[replay-rights-loss-denied]', 'tests/e2e/flows/review_authority115.cjs#[replay-denied-proof-removed]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'review-id' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[replay-empty-no-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[replay-backend-input-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[replay-corrected-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function ruleReview({switchActor, currentPage...apture("100-three-valued",outcome);\n      }\n    }\n  }\n  return {verdict:verifiedVerdict,proof:initialProof};\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[replay-rights-loss-denied]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[replay-denied-proof-removed]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[replay-rights-restored]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function reviewAuthority(browser,portal,capture=a...    await api("approval-policy","PUT",{...before,expected:current.generation});\n    await context.close();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('整形操作とリンク入力はローカル。本文をMarkdownへ変換してRevision/PersonalDraft保存の検査対象とする。' and ['contenteditable', 'リンク先入力（window.prompt）'] and 'リッチエディター')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '本文の編集支援。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/rich_editor.cjs#page.locator("#rich-body', "tests/e2e/rich_editor.cjs#page.locator('#rich-body", 'tests/e2...or_limits115.cjs#[editor-section-before-request]', 'tests/e2e/flows/link_input115.cjs#[link-input-cancel-source]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'page.locator("#rich-body' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {submitPublication} = require("....ingify(structures));\n  return guideCapture?screenshots.slice(1):screenshots;\n } finally {await actor.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → "page.locator('#rich-body" in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {submitPublication} = require("....ingify(structures));\n  return guideCapture?screenshots.slice(1):screenshots;\n } finally {await actor.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.ok(observations.includes(reading) && observations.includes(converted))' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {submitPublication} = require("....ingify(structures));\n  return guideCapture?screenshots.slice(1):screenshots;\n } finally {await actor.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[ime-draft-roundtrip]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {submitPublication} = require("....ingify(structures));\n  return guideCapture?screenshots.slice(1):screenshots;\n } finally {await actor.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[editor-section-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[link-input-cancel-source]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function linkInput(page){\n const origin=new URL(...ue(),initial);\n  assert.deepEqual(writes,[],"[link-input-no-writes]");\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[link-input-invalid-source]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function linkInput(page){\n const origin=new URL(...ue(),initial);\n  assert.deepEqual(writes,[],"[link-input-no-writes]");\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[link-input-corrected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function linkInput(page){\n const origin=new URL(...ue(),initial);\n  assert.deepEqual(writes,[],"[link-input-no-writes]");\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[link-input-no-writes]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function linkInput(page){\n const origin=new URL(...ue(),initial);\n  assert.deepEqual(writes,[],"[link-input-no-writes]");\n }finally{page.off("request",observe);}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/search'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Search', 'operationId': 'search_api_search_post', 'requestBody': {'content': {'application/json'...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/search：空欄・IME未確定は送信せず、最大200コードポイント。検索原文を送信。' and ['screen-search'] and 'ヘッダー検索')
L191 entry["form_fields"] or entry["non_form_reason"] → (['screen-search'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/search_input115.cjs#screen-search', 'tests/e2e/flows/header_search_ime145.cjs#変換中のキー操作はIMEに渡す'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'screen-search' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture = async () => {}) => {\n  cons...undary},{query:"復旧"}],"[header-search-empty-no-request]");\n  } finally {\n    page.off("request",observe);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '変換中のキー操作はIMEに渡す' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function headerSearchIme(page, capture = asyn...作ガイド",exact:true}).waitFor();\n  } finally {\n    page.off("request",observe);\n    await session.detach();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → ([] or 'localStorage表示設定。')
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('light/dark等の表示設定。APIの業務更新ではない。' and ['表示モード'] and '表示モード')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'localStorage表示設定。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#表示モード'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '表示モード' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L186 entry["operations"] or entry["non_form_reason"] → ([] or '個々の業務項目は呼出し元の行に登録。')
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('生成FORM_FIELDSを必須・文字数・件数・行長・正規表現に接続。呼出し元が入力値の契約を指定。' and ['field(key): textarea', 'field(key): input', 'choices(key): select'] and '共通入力部品')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '個々の業務項目は呼出し元の行に登録。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#[group-dictionary-bound]', 'tests/e2e/flows/invitation115.cjs#[invite-required-marker]', 'tests/e2e/flows/profile_input115.cjs#[profile-full-unicode-input]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[group-dictionary-bound]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[invite-required-marker]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[profile-full-unicode-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileInputs(browser, origin, guide...ame);\n    assert.equal(await display.inputValue(),goodDisplay);\n  } finally {\n    await context.close();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → ([] or '各route_input呼出し元の生成契約を使う既存順次方式。並列方式の宣言は別項目。')
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('承認担当の追加選択はローカル。各要素をRouteSettings.steps/access_stepsの行へ追加する。' and ['{key}-choice', '{key}'] and '承認経路選択部品')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '各route_input呼出し元の生成契約を使う既存順次方式。並列方式の宣言は別項目。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/document_guard115.cjs#[document-guard-retains-route]', 'tests/e2e/flows/document_guard115.cjs#[docum...cjs#[legacy-route-choice-cancel-no-write]', 'tests/e2e/flows/legacy_route_bounds115.cjs#[legacy-route-saved-readback]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[document-guard-retains-route]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[document-guard-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-length-kept]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-server-rejected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-choice-cancel-no-write]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-saved-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['PUT /api/approval-policy', 'POST /api/groups', 'PUT /api/groups/{key}', 'POST /api/documents', 'PUT /api/documents/{key}/settings'])
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Approval Policy', 'operationId': 'approval_policy_api_approval_policy_get', 'responses': {'200': ...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Groups', 'operationId': 'groups_api_groups_get', 'responses': {'200': {'description': 'Successful...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Doc Settings', 'operationId': 'doc_settings_api_documents__key__settings_put', 'parameters': [{'n...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Document'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('RouteSettings.auto_valuesは任意最大32件。' and ['auto-values'] and '閲覧承認省略の選択')
L191 entry["form_fields"] or entry["non_form_reason"] → (['auto-values'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/collection_limits115.cjs#auto-values', 'tests/e2e/flows/collection_limits115.cjs#[selection-count-po...limits115.cjs#[selection-count-group-once]', 'tests/e2e/flows/collection_limits115.cjs#[selection-count-group-cancel]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'auto-values' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[selection-count-policy-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[selection-count-policy-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[selection-count-group-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[selection-count-group-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('Revision/PersonalDraft attachments最大5、1件base64 700000以下、合計1MB、名1–100・重複不可。カバーは任意250KB、PNG内容はサーバー検査。既存添付は保持選択。' and ['cover-attachment', 'keep-files', 'files'] and 'カバー・添付')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '生成IMPORT_LIMITS/COVER_MAX_BYTESと添付PII保護。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/editor_limits115.cjs#[editor-file-before-publication]', 'tests/e2e/flows/editor_limits115.cjs#[edito.../flows/cover_input115.cjs#[cover-server-', 'tests/e2e/flows/cover_input115.cjs#[cover-server-rejected-no-change]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[editor-file-before-publication]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[editor-file-before-draft]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[editor-cover-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'cover_attachment' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst sample = "iVBORw0KGgoAAAANSUhEUg...qual(errors,[]);assert.deepEqual(external,[]);\n  }finally{release();await viewer.close();await outsider.close()}\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[cover-server-' in 'const assert=require("node:assert/strict");\nconst {deflateSync}=require("node:zlib");\nfunction crc32(data){\n let c...ver-rejected-no-change]");\n }\n assert.deepEqual(attempted,["malformed","dimension"]);\n};\nmodule.exports.png=png;\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[cover-server-rejected-no-change]' in 'const assert=require("node:assert/strict");\nconst {deflateSync}=require("node:zlib");\nfunction crc32(data){\n let c...ver-rejected-no-change]");\n }\n assert.deepEqual(attempted,["malformed","dimension"]);\n};\nmodule.exports.png=png;\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_personal_draft_response_consistency' in '"""実装とUIの表計算上限、候補性能の母集団、保存再試行を独立に照合する。"""\n\nimport copy\nimport json\nfrom pathlib import Path\n\nfrom packages.back...lues"]) for r in shown["items"]] == [("営業", [16])]\n    assert original == pristine and before["sheets"][0] == sheet\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'check_draft_response_matcher' in '"""直接編集の公開と個人下書きの保存契約を別々に確認する。"""\n\nimport json\nfrom pathlib import Path\n\nfrom pydantic import ValidationError\n\...nal_retry" not in state\n    rejections.append((failure.typename, "personal_retry" in state))\n    return rejections\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/groups', 'PUT /api/groups/{key}', 'POST /api/documents', 'PUT /api/documents/{key}/settings'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Groups', 'operationId': 'groups_api_groups_get', 'responses': {'200': {'description': 'Successful...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Doc Settings', 'operationId': 'doc_settings_api_documents__key__settings_put', 'parameters': [{'n...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Document'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('Group/Document.viewer最大32、承認経路最大32・各200字、request_access事前承認boolean初期false。' and ['viewers', 'step-order', 'access-order', 'read-mode'] and '閲覧範囲・文書公開設定')
L191 entry["form_fields"] or entry["non_form_reason"] → (['viewers', 'step-order', 'access-order'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/collection_limits115.cjs#viewers', 'tests/e2e/flows/document_guard115.cjs#[document-guard-no-write]'...s115.cjs#[legacy-route-length-kept]', 'tests/e2e/flows/legacy_route_bounds115.cjs#[legacy-route-server-rejected]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'viewers' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[document-guard-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[selection-count-group-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[selection-count-group-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-length-kept]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-server-rejected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-choice-cancel-no-write]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[legacy-route-saved-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/votes'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Vote', 'operationId': 'vote_api_documents__key__votes_post', 'parameters': [{'name': 'key', 'in'...estBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Vote'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/documents/{key}/votes：差戻し時だけUIで理由1–200字必須、承認時は省略。' and ['vote-reason'] and '公開承認の差戻し')
L191 entry["form_fields"] or entry["non_form_reason"] → (['vote-reason'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/review_diff145.cjs#vote-reason', 'tests/e2e/flows/review_diff145.cjs#[review-return-reason-keeps-tex...ows/review_diff145.cjs#[return-reason-retained]', 'tests/e2e/flows/review_diff145.cjs#[return-reason-retry-once]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'vote-reason' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[review-return-reason-keeps-text]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[review-return-reason-before-request]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[return-reason-unavailable]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[return-reason-retained]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[return-reason-retry-once]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...bserved,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");\n    }\n  } finally {\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[return-reason-cancelled]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function returnCancel(page,reason,getState,votePa...請版・段階を保持");\n  assert.deepEqual(sends,[],"[return-cancel-no-request]");\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[return-cancel-preserves-request]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function returnCancel(page,reason,getState,votePa...請版・段階を保持");\n  assert.deepEqual(sends,[],"[return-cancel-no-request]");\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[return-cancel-no-request]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function returnCancel(page,reason,getState,votePa...請版・段階を保持");\n  assert.deepEqual(sends,[],"[return-cancel-no-request]");\n }finally{page.off("request",observe);}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('Revision題名1–200、節1–50、見出し1–200、節1–8000、本文50000UTF8バイト。PersonalDraftは節未完成を許容し本文50000UTF8。属性任意32、理由任意1–200。' and ['title', 'body', 'doc-metadata', 'revision-reason'] and '直接編集・個人下書き')
L191 entry["form_fields"] or entry["non_form_reason"] → (['title', 'body', 'doc-metadata', 'revision-reason'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/editor_limits115.cjs#[editor-section-before-request]', 'tests/e2e/flows/editor_limits115.cjs#[editor... 'tests/e2e/flows/collection_limits115.cjs#doc-metadata', 'tests/e2e/flows/draft_feedback145.cjs#revision-reason', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[editor-section-before-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[editor-unfinished-draft-once]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[editor-publication-corrected-once]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[personal-draft-over-limit-retained]' in 'const assert = require("node:assert/strict");\nconst {mkdir} = require("node:fs/promises");\nconst {join} = require("...ound,label);\n  assert.equal(stop.border,stop.foreground,label);\n  assert.ok(main.focus && neutral.focus,label);\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'doc-metadata' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (browser,portal,capture=async()=>{}) => {\n  ...uire("./metadata_publication115.cjs")(page,api,project.id,tags);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'revision-reason' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst path = require("node:pa...\n    assert.deepEqual(issues,[],"プレビューと下書き保存の表示で公開・保存中・失敗を区別");\n  } finally {\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-publication-before-request]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...on,...values}=previous;\n   await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[metadata-publication-readback]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...on,...values}=previous;\n   await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[publication-503-all-input-retained]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...(await page.getByRole("dialog",{name:"公開内容を確認"}).isVisible(),false);\n return response.request().postDataJSON();\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[publication-503-no-business-change]' in 'const assert=require("node:assert/strict");\nconst {submitPublication}=require("./publication145.cjs");\n\nmodule.exp...(await page.getByRole("dialog",{name:"公開内容を確認"}).isVisible(),false);\n return response.request().postDataJSON();\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[publication-503-corrected-same-request]' in 'const assert = require("node:assert/strict");\nconst {submitPublication} = require("./publication145.cjs");\n\nmodule...0);\n    assert.deepEqual(result.attachments,[attachment.name]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_personal_draft_response_consistency' in '"""実装とUIの表計算上限、候補性能の母集団、保存再試行を独立に照合する。"""\n\nimport copy\nimport json\nfrom pathlib import Path\n\nfrom packages.back...lues"]) for r in shown["items"]] == [("営業", [16])]\n    assert original == pristine and before["sheets"][0] == sheet\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'check_draft_response_matcher' in '"""直接編集の公開と個人下書きの保存契約を別々に確認する。"""\n\nimport json\nfrom pathlib import Path\n\nfrom pydantic import ValidationError\n\...nal_retry" not in state\n    rejections.append((failure.typename, "personal_retry" in state))\n    return rejections\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Doc New', 'operationId': 'doc_new_api_documents_post', 'requestBody': {'required': True, 'conten...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/documents：所属プロジェクト1件必須。未所属は選べない。 作成確定後に一覧詳細取得に失敗した場合は同一IDの再取得のみ、別プロジェクト・経路では明示拒否する。送信結果が不明なら文書一覧を確認してから再試行を明示選択し、取消なら入力保持・送信0。' and ['project'] and '文書作成')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'Document.projectの必須選択を所属情報で制限。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#project', 'tests/e2e/flows/document_guard115.cjs#assert.equal(writes[0][2].project,group.id)', ...js#[create-post-503-no-persist]', 'tests/e2e/flows/document_guard115.cjs#[create-uncertain-retry-cancel-no-post]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'project' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.equal(writes[0][2].project,group.id)' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[document-create-cancel-list]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[document-create-cancel-no-write]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function legacyRouteBounds(browser,portal){\n ass...  await api("approval-policy","PUT",{...values,expected:current.generation});\n  }\n  await context.close();\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-post-503-no-persist]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-uncertain-retry-cancel-no-post]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-known-commit-one-document]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-changed-project-no-repeat]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-changed-conditions-no-repeat]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-known-commit-retry-no-post]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-known-commit-retry-no-additional-document]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-new-form-normal-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-forbidden-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[create-access-lost-no-repeat]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function documentGuard(browser, portal, guide...item.id===ownDoc.id),\n    });\n  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/organization-changes/preview', 'POST /api/organization-changes'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Preview Change', 'operationId': 'preview_change_api_organization_changes_preview_post', 'request...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Commit Change', 'operationId': 'commit_change_api_organization_changes_post', 'requestBody': {'c...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/organization-changes/preview, /organization-changes：action五択、target必須1–200、移管時だけparent必須、確認票と一致。' and ['change-action', 'change-target', 'change-parent'] and '組織管理変更')
L191 entry["form_fields"] or entry["non_form_reason"] → (['change-target'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/operation_evidence94.cjs#change-parent', 'tests/e2e/flows/org_delete_actions116.cjs#[org-action-clea...tests/test_governance.py#apply(wiki, command, initial[', 'tests/test_governance.py#apply(wiki, command, current[', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'change-parent' in 'const assert = require("node:assert/strict");\n\n// 他の試験が使う所属には触れない。初回の申請と、移管だけに使う別の組織を用意する。\nmodule.exports = async ...ransfer-saved",parent);\n  assert.deepEqual(await readOnlyAppearance(),appearance,"撮影は移管後の読み取り専用外観・実保存値を変更しない");\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-action-clearance]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function orgDangerActions(page, confirm, canc...served.ring && observed.hit && observed.fits,\n    "[org-action-clearance] "+label+" "+JSON.stringify(observed));\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-transfer-no-mutation]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-transfer-required]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'apply(wiki, command, initial[' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n... "http": received[0], "external_calls": len(lookups), "profile_reads": len(reads)}\n            ),\n        )\n    )\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'apply(wiki, command, current[' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n... "http": received[0], "external_calls": len(lookups), "profile_reads": len(reads)}\n            ),\n        )\n    )\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'apply(wiki, alternate, stale[' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n... "http": received[0], "external_calls": len(lookups), "profile_reads": len(reads)}\n            ),\n        )\n    )\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'role-mismatch' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n... "http": received[0], "external_calls": len(lookups), "profile_reads": len(reads)}\n            ),\n        )\n    )\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[organization-change-failure-no-state-change]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function organizationChangeRetry(page,endpoint,co...alue(),command.parent);\n  assert.equal(await page.getByRole("button",{name:"変更を確定",exact:true}).count(),0);\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'readChange' in 'const assert = require("node:assert/strict");\n\n// 他の試験が使う所属には触れない。初回の申請と、移管だけに使う別の組織を用意する。\nmodule.exports = async ...ransfer-saved",parent);\n  assert.deepEqual(await readOnlyAppearance(),appearance,"撮影は移管後の読み取り専用外観・実保存値を変更しない");\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['PUT /api/profile'])
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'My Profile', 'operationId': 'my_profile_api_profile_get', 'parameters': [{'name': 'contact', 'in'...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('PUT /api/profile：氏名/表示名1–200、既存値の変更はexpected版一致。' and ['my-name', 'my-display'] and '本人プロフィール')
L191 entry["form_fields"] or entry["non_form_reason"] → (['my-name', 'my-display'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/profile_input115.cjs#[profile-oversize-no-update]', 'tests/e2e/flows/profile_cancel116.cjs#my-displa...lict111.cjs#[profile-contact-keeps-dirty]', 'tests/e2e/flows/profile_conflict111.cjs#[profile-contact-read-only]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[profile-oversize-no-update]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileInputs(browser, origin, guide...ame);\n    assert.equal(await display.inputValue(),goodDisplay);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'my-display' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileCancel(page, capture) {\n  co...y {\n    page.off("dialog",decide);\n    page.off("request",record);\n    await page.setViewportSize(size);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[profile-conflict-keep-input]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-043: 同一利用者の別タブから古い入力を保存しても、先の保存は失われない。\nmodule.exports = a...deCapture(second,"100-profile-contact-unconfirmed",unconfirmed);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[profile-conflict-no-overwrite]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-043: 同一利用者の別タブから古い入力を保存しても、先の保存は失われない。\nmodule.exports = a...deCapture(second,"100-profile-contact-unconfirmed",unconfirmed);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[profile-contact-keeps-dirty]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-043: 同一利用者の別タブから古い入力を保存しても、先の保存は失われない。\nmodule.exports = a...deCapture(second,"100-profile-contact-unconfirmed",unconfirmed);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[profile-contact-read-only]' in 'const assert = require("node:assert/strict");\n\n// ACCESS-043: 同一利用者の別タブから古い入力を保存しても、先の保存は失われない。\nmodule.exports = a...deCapture(second,"100-profile-contact-unconfirmed",unconfirmed);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[profile-dirty-cancel]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileCancel(page, capture) {\n  co...y {\n    page.off("dialog",decide);\n    page.off("request",record);\n    await page.setViewportSize(size);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[profile-no-update]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function profileCancel(page, capture) {\n  co...y {\n    page.off("dialog",decide);\n    page.off("request",record);\n    await page.setViewportSize(size);\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/invitations'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Invite Member', 'operationId': 'invite_member_api_invitations_post', 'requestBody': {'content': ...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/invitations：メール形式最大254・氏名・表示名1–200の全必須。 合成ブラウザー応答・模擬招待サービスによる保存照合。実メール配送はこの試験の対象外。' and ['invite-email', 'invite-name', 'invite-display_name'] and '利用者招待')
L191 entry["form_fields"] or entry["non_form_reason"] → (['invite-email', 'invite-name', 'invite-display_name'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/invitation115.cjs#[invite-required-marker]', 'tests/e2e/flows/invitation115.cjs#[invite-format]', 't...invitation115.cjs#[invite-over-limit-before-request]', 'tests/e2e/flows/invitation115.cjs#[invite-boundary-once]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[invite-required-marker]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[invite-format]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[invite-no-mutation]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[invite-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[invite-over-limit-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[invite-boundary-once]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, capture) => {\n  const origin = new UR...e => route.abort()));\n    await page.unroute(target,intercept);\n    await page.setViewportSize(viewport);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_directory_invitation' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n... "http": received[0], "external_calls": len(lookups), "profile_reads": len(reads)}\n            ),\n        )\n    )\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'function.invoke.assert_not_called()' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n... "http": received[0], "external_calls": len(lookups), "profile_reads": len(reads)}\n            ),\n        )\n    )\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert json.loads(function.invoke.call_args.kwargs' in 'import pytest\n\nfrom packages.backend.src.api import app, principal\nfrom packages.backend.src.wiki import Problem\n... "http": received[0], "external_calls": len(lookups), "profile_reads": len(reads)}\n            ),\n        )\n    )\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/groups', 'PUT /api/groups/{key}'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Groups', 'operationId': 'groups_api_groups_get', 'responses': {'200': {'description': 'Successful...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST/PUT /api/groups：name/kind必須1–200、リーダー1–64、メンバー0–1000、各1–200。新規の親種別/権限限定、既存kind/parent不変、非管理者本人リーダー必須。' and ['kind', 'name', 'parent', 'leaders', 'members'] and '組織作成・変更')
L191 entry["form_fields"] or entry["non_form_reason"] → (['kind', 'name', 'leaders', 'members'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/organization_inputs115.cjs#[org-parent-candidates]', 'tests/e2e/flows/organization_inputs115.cjs#[or...15.cjs#[group-cancel-avoids-writes]', 'tests/e2e/flows/organization_inputs115.cjs#[org-existing-parent-retained]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-parent-candidates]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-parent-immutable]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-self-leader-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-self-leader-corrected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[group-cancel-avoids-writes]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async (page, guideCapture) => {\n  const title = "入...   }\n    await require("./dictionary_edit115.cjs")(page);\n\n  } finally {\n    page.off("request",watch);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-existing-parent-retained]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-existing-self-leader-before-request]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[org-existing-self-leader-corrected]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function organizationInputs(browser,portal,ca...ther);\n  } finally {\n    for(const context of contexts)await context.close();\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[hidden-parent-not-in-visible-groups]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function hiddenParent(page,api,child,parent){\n a...nt("部署"),"PUT",{\n   label:previous.label,visibility:previous.visibility,expected:current.generation,\n  });\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[hidden-parent-name-protected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function hiddenParent(page,api,child,parent){\n a...nt("部署"),"PUT",{\n   label:previous.label,visibility:previous.visibility,expected:current.generation,\n  });\n }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[hidden-parent-retains-id]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function hiddenParent(page,api,child,parent){\n a...nt("部署"),"PUT",{\n   label:previous.label,visibility:previous.visibility,expected:current.generation,\n  });\n }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/groups', 'PUT /api/groups/{key}'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'get': {'summary': 'Groups', 'operationId': 'groups_api_groups_get', 'responses': {'200': {'description': 'Successful...hema': {...}}}}, '403': {'description': '操作権限がありません。', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('Group.aliases/keywords/exclusionsは任意各32、要素1–200字。分類値にだけ表示・送信。' and ['aliases', 'keywords', 'exclusions'] and '属性値の辞書')
L191 entry["form_fields"] or entry["non_form_reason"] → (['aliases', 'keywords', 'exclusions'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/portal.cjs#[group-dictionary-bound]', 'tests/e2e/portal.cjs#[group-dictionary-item-bound]', 'tests/e2e/flo...cjs#[dictionary-edit-cancel-readback]', 'tests/e2e/flows/dictionary_edit115.cjs#[dictionary-edit-corrected-once]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[group-dictionary-bound]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[group-dictionary-item-bound]' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dictionary-edit-bound-retained]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dictionary-edit-before-request]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dictionary-edit-cancel-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dictionary-edit-corrected-once]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[dictionary-edit-saved-readback]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function dictionaryEdit(page){\n const origin=new..."入力を中止",exact:true}).click();\n  await panel.waitFor({state:"hidden"});\n }finally{page.off("request",observe);}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/approval-preview'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Approval Preview', 'operationId': 'approval_preview_api_documents__key__approval_preview_post', ...red': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/ApprovalPreview-Input'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('POST /api/documents/{key}/approval-preview: 申請者IDは1–200文字、本人または管理者。試行は設定や版を保存しない。' and ['approval-preview-applicant'] and '文書承認経路の試行')
L191 entry["form_fields"] or entry["non_form_reason"] → (['approval-preview-applicant'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/approval_preview105.cjs#approval-preview-applicant', 'tests/test_approval_preview.py#approval_previe...licant-boundary-domain-rejected]', 'tests/e2e/flows/approval_preview_input115.cjs#[preview-applicant-correction-only]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'approval-preview-applicant' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalPreview(browser, portal, cap...\n      } finally {\n        await context.close();\n      }\n    }\n  } finally {\n    await seed.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'approval_preview' in 'from pathlib import Path\n\nfrom packages.backend.src.api import app, principal\nfrom packages.database.src.store imp...and original_revision["votes"] == []\n        assert db.get("doc", doc["id"])["published"] == published["published"]\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[preview-applicant-bound-retained]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function approvalPreviewInput(page,resource,getSt...icant-correction-only]");\n  assert.deepEqual(await getState(),before);\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[preview-applicant-before-request]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function approvalPreviewInput(page,resource,getSt...icant-correction-only]");\n  assert.deepEqual(await getState(),before);\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[preview-applicant-boundary-domain-rejected]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function approvalPreviewInput(page,resource,getSt...icant-correction-only]");\n  assert.deepEqual(await getState(),before);\n }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[preview-applicant-correction-only]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function approvalPreviewInput(page,resource,getSt...icant-correction-only]");\n  assert.deepEqual(await getState(),before);\n }finally{page.off("request",observe);}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['PUT /api/approval-policy', 'PUT /api/groups/{key}', 'PUT /api/documents/{key}/settings', 'POST /api/documents/{key}/approval-preview'])
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Approval Policy', 'operationId': 'approval_policy_api_approval_policy_get', 'responses': {'200': ...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Group Edit', 'operationId': 'group_edit_api_groups__key__put', 'parameters': [{'name': 'key', 'in...stBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Group'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'put': {'summary': 'Doc Settings', 'operationId': 'doc_settings_api_documents__key__settings_put', 'parameters': [{'n...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Document'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Approval Preview', 'operationId': 'approval_preview_api_documents__key__approval_preview_post', ...red': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/ApprovalPreview-Input'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('順次／構造化ApprovalStageを別々に検証。段階最大32、段階ID・担当だけ必須、先行・適用/除外条件は任意。API定義の長さ・件数・形式・既定値を生成し、不正入力は該当行/欄へ戻す。循環・未知担当を拒否し、無効化時は既存経路を変更しない。' and ['方式', '{key}-{index}-id', 'assignee', 'after', 'when_any', 'unless_any', ...] and '全体・組織・文書の並列承認経路')
L191 entry["form_fields"] or entry["non_form_reason"] → (['graph-id', 'graph-assignee', 'graph-after', 'graph-when_any', 'graph-unless_any'])
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/approval_graph105.cjs#data-graph-field', 'tests/e2e/flows/approval_graph_layers105.cjs#data-graph-fi..._bounds115.cjs#[graph-assignee-bound]', 'tests/e2e/flows/graph_input_bounds115.cjs#[graph-predecessor-duplicate]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'data-graph-field' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'data-graph-field' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_parallel_access_graph' in 'import json\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.backend.src.api import app, principal\nfrom p...   json.dumps({"layer": layer, "route": route, "status": 422, **receipt}, ensure_ascii=False, sort_keys=True)\n    )\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-id-bound]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-assignee-bound]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-predecessor-duplicate]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-predecessor-unknown]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-condition-bound-' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-corrected-input-still-unsaved]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-stage-count-bound]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-stage-count-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-stage-count-restored]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'boundGroups,true' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'page,panel,"read-order"' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'page,panel,"access-order"' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-disabled-retains-stored]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-disabled-no-write]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_joint_graph_native_off_transition' in 'import json\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.backend.src.api import app, principal\nfrom p...   json.dumps({"layer": layer, "route": route, "status": 422, **receipt}, ensure_ascii=False, sort_keys=True)\n    )\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'verify_graph_stage_input_contract' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-required-markers]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-invalid-field-focus]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-hidden-mode-input]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-marker-negative-control]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-write-negative-control]' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function graphInputBounds(page, panel, key, c...)).id;\n    await panel.locator("ol.stages li").filter({hasText:new RegExp("^"+id+"：")}).first().waitFor();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-policy-single-in-flight]' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-policy-cancel-kept]' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-policy-cancel-readback]' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-policy-cancel-no-write]' in 'const assert = require("node:assert/strict");\n\n// 実際の全体設定・部署設定から継承した並列経路を文書で試行し、旧申請を別経路で確定させない。\nmodule.exports = a...   await policy(original.steps,original.access_steps,original.auto_values||[]);\n    await fixture.close();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/votes', 'POST /api/access-requests/{key}/votes'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Vote', 'operationId': 'vote_api_documents__key__votes_post', 'parameters': [{'name': 'key', 'in'...estBody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Vote'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Access Vote', 'operationId': 'access_vote_api_access_requests__key__votes_post', 'parameters': [...y': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/AccessVote'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('実行時に現在許可された段階IDから選ぶ。未選択や古い申請・許可外の段階は拒否。' and ['{key}（判断する承認段階）'] and '承認実行段階の選択')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '投票可能な段階から候補を生成し実APIのstageに渡す。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/approval_graph105.cjs#stage', 'tests/test_approval_graph.py#test_parallel_access_graph', 'tests/e2e/..._selection_cancel115.cjs#[graph-stage-selection-cancelled]', 'tests/e2e/flows/approval_graph105.cjs#/access-requests/'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'stage' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_parallel_access_graph' in 'import json\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.backend.src.api import app, principal\nfrom p...   json.dumps({"layer": layer, "route": route, "status": 422, **receipt}, ensure_ascii=False, sort_keys=True)\n    )\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[graph-stage-selection-cancelled]' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function stageSelectionCancel(page,selection,chos...pEqual(sends,[]);\n    await selection.selectOption(chosen);\n  }finally{\n    page.off("request",observe);\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '/access-requests/' in 'const assert = require("node:assert/strict");\n\nmodule.exports = async function approvalGraph(browser, portal, captu...s,access_steps:policy.access_steps,auto_values:policy.auto_values||[],\n    });\n    await context.close();\n  }\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('表名1–200、行1–1000、列1–100、文書に属する表ID、配置の整合、表計算全体500 KB以内。変換列の選択は候補表の現在内容に対応。本文と表を同一版/個人下書きに保存。 Markdown変換は行1–1000・列1–100・5,000セル・各値8,000コードポイントを検査。' and ['native-book（隠し正本）', 'native-name', 'native-rows', 'native-columns', 'native-candidate', 'native-numeric', ...] and '本文へのネイティブ表計算挿入・変換')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '隠し正本と書出し欄・候補選択は生成契約外のローカル構造であり、APIではWorkbookと本文の整合を検証。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_tables.cjs#native-name', 'tests/test_native_spreadsheets.py#test_native_spreadsheet_revision_roundt...ry.py#test_native_optional_tool_required_fields', 'tests/e2e/native_grid189.cjs#[native-name-codepoint-boundary]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'native-name' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst { chromium }=req...on no-store GET before export; stale/revoked no output; no writes"},exportBrowser:"Chromium "+browser.version()};\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_spreadsheet_revision_roundtrip' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-name-codepoint-retained]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-name-action-required]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_optional_tool_required_fields' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-name-codepoint-boundary]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-create-axis-before-request]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-boundaries-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'maximum = new_table' in '"""#188: 原文の指定表だけを安全に表計算へ置き換える。"""\n\nimport copy\nfrom itertools import product\n\nfrom packages.frontend.src.web_ap...)\n    assert not editor.draft_response_matches(sent, saved | {"spreadsheet": native | {"tables": [{"name": "別"}]}})\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-max-axes-created]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-max-axes-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '5,000セル' in '"""#188: 原文の指定表だけを安全に表計算へ置き換える。"""\n\nimport copy\nfrom itertools import product\n\nfrom packages.frontend.src.web_ap...)\n    assert not editor.draft_response_matches(sent, saved | {"spreadsheet": native | {"tables": [{"name": "別"}]}})\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-markdown-axes-retained]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-markdown-cell-bound-retained]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-markdown-invalid-no-write]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-markdown-oversize-no-persist]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-markdown-oversize-undo]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-markdown-corrected-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_personal_draft_response_consistency' in '"""実装とUIの表計算上限、候補性能の母集団、保存再試行を独立に照合する。"""\n\nimport copy\nimport json\nfrom pathlib import Path\n\nfrom packages.back...lues"]) for r in shown["items"]] == [("営業", [16])]\n    assert original == pristine and before["sheets"][0] == sheet\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'check_draft_response_matcher' in '"""直接編集の公開と個人下書きの保存契約を別々に確認する。"""\n\nimport json\nfrom pathlib import Path\n\nfrom pydantic import ValidationError\n\...nal_retry" not in state\n    rejections.append((failure.typename, "personal_retry" in state))\n    return rejections\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('入力型は文字列/数値。行列IDとシート参照の一意性・寸法1–2000px・固定範囲・最大件数を検証し、表計算正本と本文を同じ保存契約へ渡す。' and ['grid-sheet', 'grid-value', 'grid-value-kind', 'grid-size-row/column', 'grid-frozen-row/column'] and '表計算セル・行列・固定範囲編集')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'グリッドの編集欄はローカル編集操作、Workbookの型付き契約を利用。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_grid189.cjs#grid-value', 'tests/test_native_grid.py#test_native_grid_selection_and_values', 'tests/...e/native_grid189.cjs#[native-grid-number-boundary]', 'tests/e2e/native_grid189.cjs#[native-grid-freeze-retained]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-value' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_grid_selection_and_values' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-grid-codepoint-retained]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-grid-codepoint-boundary]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-grid-number-boundary]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-grid-freeze-retained]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-boundaries-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-max-axes-rejection-unchanged]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-max-axes-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '5000セルは編集モデル' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-markdown-oversize-no-persist]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-markdown-corrected-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-paste-5000-sparse]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-paste-invalid-atomic]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-paste-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_axis_sheet_and_discard_action_contract' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-dimension-action-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-freeze-action-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-dirty-cancel-no-write]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...erage.checkpoint("border-"+width+"-final",page);\n    return "border-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-cell-discard-kept]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_value_filter_and_sort_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-grid-value-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('文字列または数値を選択し本文の同じセルIDへ反映。未確定時は保存・切替を拒否し、取消で元の値、行列位置を維持。' and ['動的セル入力', '入力の型'] and '本文内の表計算セル編集')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'DOMヘルパーで動的に作成する編集部品。Workbookの型付き契約を用いる。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_grid189.cjs#inlineInput', 'tests/e2e/native_grid189.cjs#assert.equal(await secondInput.inputValue()...ve_grid189.cjs#[native-boundaries-http-readback]', 'tests/e2e/native_grid189.cjs#[native-inline-number-boundary]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'inlineInput' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.equal(await secondInput.inputValue(),"表内")' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-inline-codepoint-retained]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-inline-codepoint-boundary]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-boundaries-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-inline-number-boundary]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_value_filter_and_sort_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-inline-value-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('罫線の種類と位置は列挙値、線幅1–6px、RGB色指定。適用範囲に対応する辺だけを変更し、隣接セルとの境界・取消を整合させる。' and ['grid-border-line', 'grid-border-placement', 'grid-border-width', 'grid-border-color', 'grid-pen-mode', 'grid-show-guides'] and '表計算の罫線・ガイド・描画モード')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '編集部品の選択はローカル状態。適用された罫線だけWorkbook型付き保存契約へ渡す。ガイド表示は編集時の表示設定。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_borders190.cjs#grid-border-line', 'tests/e2e/native_borders190.cjs#grid-show-guides', 'tests/e2e/na...t_native_grid.py#test_native_borders_render_and_rollback', 'tests/e2e/native_borders190.cjs#[border-width-focus]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-border-line' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...erage.checkpoint("border-"+width+"-final",page);\n    return "border-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-show-guides' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...erage.checkpoint("border-"+width+"-final",page);\n    return "border-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-pen-mode' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...erage.checkpoint("border-"+width+"-final",page);\n    return "border-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_borders_single_edges' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_borders_render_and_rollback' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[border-width-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...erage.checkpoint("border-"+width+"-final",page);\n    return "border-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('結合範囲は行列の有効範囲。結合・解除・既存値損失の確認、取消、元のセル境界・値の維持。' and ['grid-merge-mode', 'grid-merge-center'] and '表計算の結合・解除')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'ローカルの結合操作選択と確認を経てWorkbookの型付き保存契約へ渡す。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_merge191.cjs#grid-merge-confirm', 'tests/e2e/native_merge191.cjs#grid-merge-center', 'tests/test_na...rge191.cjs#[merge191-mode-change-invalidates]', 'tests/e2e/native_merge191.cjs#[merge191-merge-row-column-modes]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-merge-confirm' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...overage.checkpoint("merge-"+width+"-final",page);\n    return "merge-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-merge-center' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...overage.checkpoint("merge-"+width+"-final",page);\n    return "merge-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_merge_preserves_boundaries_and_values' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert_native_merge_hidden_legacy_navigation' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[merge191-mode-change-invalidates]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...overage.checkpoint("merge-"+width+"-final",page);\n    return "merge-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[merge191-merge-row-column-modes]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...overage.checkpoint("merge-"+width+"-final",page);\n    return "merge-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[merge191-row-column-draft]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...overage.checkpoint("merge-"+width+"-final",page);\n    return "merge-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[merge191-row-column-reopen]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...overage.checkpoint("merge-"+width+"-final",page);\n    return "merge-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[merge191-managed-undo-restores]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\n\nasync function pixel...overage.checkpoint("merge-"+width+"-final",page);\n    return "merge-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('書式は許可された列挙値と明示的な色#RRGGBB。空色欄は現状維持。表示書式により値の型・実値を変更しない。' and ['grid-format-font/font_size/bold/italic/underline/strikethrough/alignment/vertical/indent/wrap/orientation/negative/zero/number_format', 'grid-format-foreground/background'] and '表計算の文字・表示書式')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'ローカルで書式差分を計算し、適用されたWorkbookを同じ版/個人下書きの型付き契約へ渡す。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_format192.cjs#grid-format-example', 'tests/e2e/native_format192.cjs#grid-format-foreground', 'tests..._native_grid.py#test_native_format_preserves_typed_values', 'tests/e2e/native_format192.cjs#[format-color-focus]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-format-example' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...erage.checkpoint("format-"+width+"-final",page);\n    return "format-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-format-foreground' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...erage.checkpoint("format-"+width+"-final",page);\n    return "format-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-format-background' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...erage.checkpoint("format-"+width+"-final",page);\n    return "format-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-format-mixed' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...erage.checkpoint("format-"+width+"-final",page);\n    return "format-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_format_preserves_typed_values' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[format-color-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...erage.checkpoint("format-"+width+"-final",page);\n    return "format-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('TSVはUTF-8最大100,000バイト、1セル最大8,000コードポイント、最大5,000セル。貼付・消去・連続入力のモードは列挙値、追加行列数1–1000かつ対象範囲内。拒否時は元の正本を維持。 5,000矩形の疎TSVと密TSVを区別し、正規化後容量の上限も別に適用。' and ['grid-paste-mode', 'grid-paste-text', 'grid-clear-mode', 'grid-fill-direction', 'grid-fill-count', 'grid-fill-series'] and '表計算のコピー・貼付・消去・連続入力')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'ローカル編集とコピー領域。貼付・切取確定・消去・連続入力結果だけWorkbook型付き契約を経て保存。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_batch193.cjs#grid-paste-text', 'tests/e2e/native_batch193.cjs#grid-paste-mode', 'tests/e2e/native_b...ve_grid.py#test_native_batch_tsv_copy_cut_fill_atomic', 'tests/test_native_grid.py#test_native_grid_paste_limits', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-paste-text' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-paste-mode' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-fill-series' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-clear-mode' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_batch_tsv_copy_cut_fill_atomic' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_grid_paste_limits' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-paste-5000-sparse]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-paste-invalid-input-kept]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-paste-before-save-no-write]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-paste-invalid-atomic]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[grid-paste-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert = require("node:assert/strict");\n\nmodule.exports=asy...adsheet,published.spreadsheet);\n    assert.deepEqual(writes,["PUT"]);\n  }finally{page.off("request",observe);}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[QA-190]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '1000",/範囲外/' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_grid_action_and_loss_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[fill-count-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_value_filter_and_sort_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-tsv-value-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('空でない検索語、表示値／数式の選択、シート全体／選択範囲での部分一致、現在の検索結果の選択。置換後のセル値は最大8,000コードポイント。検索条件変更時は再検索し、確認前は変更しない。' and ['grid-search-query', 'grid-search-mode', 'grid-search-whole', 'grid-search-results', 'grid-replace-text'] and '表計算の検索・置換')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '検索はローカル読み取り・候補選択。同一検索結果を確認してから置換したWorkbookを保存。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_batch193.cjs#grid-search-query', 'tests/e2e/native_batch193.cjs#grid-search-results', 'tests/e2e/na...earch_replace_clear_history', 'tests/e2e/native_batch193.cjs#検索条件が変化', 'tests/e2e/native_batch193.cjs#preReplace', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-search-query' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-search-results' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-replace-cancel' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_batch_search_replace_clear_history' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '検索条件が変化' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'preReplace' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'id==="other"' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '"あ" * 7999' in '"""#189のグリッド編集。表ID・行列ID・セルを別々に保持する。"""\n\nimport copy\nfrom pathlib import Path\n\nimport pytest\n\nfrom packages.bac...xpected_error(ValueError, match="非表示"):\n        matrix(small.sheet, (0, 2, 0, 2))\n    assert small.sheet == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_grid_action_and_loss_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[search-query-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_value_filter_and_sort_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-replace-value-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("batch-"+width+"-final",page);\n    return "batch-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('通常文字列の=始まりは実行しない。明示数式は=で始まり2,000コードポイント以内、構文・参照・演算資源上限を検査、未確定時の保存不可、取消で原本保持。再計算結果をサーバでも照合する。' and ['grid-formula-text', '既存grid-value-kind／本文内動的セル入力のformula型選択'] and '表計算の明示数式入力・参照')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'ローカル数式編集、範囲選択、参照挿入。結果と式はWorkbook型付き契約へ渡し、本文と同一版または本人下書きに保存。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_formula194.cjs#grid-formula-text', 'tests/e2e/native_formula194.cjs#1".repeat(2000)', 'tests/e2e/na...urce_and_boundary_limits', 'tests/test_spreadsheet_formula.py#test_formula_dependencies_and_reference_operations', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-formula-text' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("formula-"+width+"-final",page);\n    return "formula-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '1".repeat(2000)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("formula-"+width+"-final",page);\n    return "formula-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '数式欄を取消' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("formula-"+width+"-final",page);\n    return "formula-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'forged.tables' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("formula-"+width+"-final",page);\n    return "formula-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_formula_resource_and_boundary_limits' in '"""数式の実行を同一正本で検証し、表示キャッシュを信頼して保存しない。"""\n\nimport copy\nfrom decimal import Decimal\n\nfrom packages.frontend.src.web...100.0\n    restored, _, _ = book.recalculate(cross.table)\n    assert book.equivalent(restored) and restored == full\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_formula_dependencies_and_reference_operations' in '"""数式の実行を同一正本で検証し、表示キャッシュを信頼して保存しない。"""\n\nimport copy\nfrom decimal import Decimal\n\nfrom packages.frontend.src.web...100.0\n    restored, _, _ = book.recalculate(cross.table)\n    assert book.equivalent(restored) and restored == full\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_managed_formula_authoritative_http' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_grid_action_and_loss_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[formula-action-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("formula-"+width+"-final",page);\n    return "formula-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('関数名・用途のローカル検索で41登録関数から候補を絞る。現在の候補から関数を選び入力例を明示数式欄へ挿入する。挿入・計算の確定条件は明示数式と同じ。日付・時刻の式は版に専用のUTC秒観測時刻とAsia/Tokyoを保存して再計算と照合。' and ['grid-function-query', 'grid-function-choice'] and '表計算の関数検索・入力例の挿入')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '検索・候補選択はローカル状態。関数例を数式欄へ挿入した後の確定値のみ型付きWorkbookへ保存する。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_functions195.cjs#grid-function-query', 'tests/e2e/native_functions195.cjs#query.fill("条件集計")', 'tes.../native_functions195.cjs#[function-choice-focus]', 'tests/e2e/native_functions195.cjs#[function-choice-required]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-function-query' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...checkpoint("functions-"+width+"-final",page);\n    return "functions-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'query.fill("条件集計")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...checkpoint("functions-"+width+"-final",page);\n    return "functions-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'choice.selectOption("XLOOKUP")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...checkpoint("functions-"+width+"-final",page);\n    return "functions-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'query.fill("不存在")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...checkpoint("functions-"+width+"-final",page);\n    return "functions-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[function-choice-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...checkpoint("functions-"+width+"-final",page);\n    return "functions-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[function-choice-required]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...checkpoint("functions-"+width+"-final",page);\n    return "functions-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[function-catalog-example]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...checkpoint("functions-"+width+"-final",page);\n    return "functions-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_clock_formula_revision_snapshot_http' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_value_schema_contract' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('新規作成時だけ必須の明細名1〜200 Unicode文字（全文書の保存条件にはしない）。空・空白・201字を拒否し、訂正・中止でエラーを解除する。表範囲は見出し＋明細1行以上。空欄・重複・数式見出し、結合・重複する行を拒否する。閲覧側は既存表に対する一時表示のみ。 旧公開版の固定履歴（archive）には一時操作を表示せず、現行の閲覧表示とは別の識別子で保持する。' and ['grid-table-name', 'grid-table-select', 'reader-table-<tableID>-<index>-view'] and '名前付き表の作成・選択')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'APIの型付きWorkbookのみ保存。閲覧側の並べ替え・絞り込み・選択はローカルの一時状態で書き込み0。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_data196.cjs#grid-table-name', 'tests/e2e/native_data196.cjs#grid-table-select', 'tests/e2e/native_d...hive-revision', 'tests/test_native_spreadsheets.py#test_native_review_same_amount_approval_rejection_and_archive', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-table-name' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-table-select' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.deepEqual(writes,[])' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_named_table_model_rejects_invalid_layout_and_types' in '"""名前付き明細の行対応、フィルター、数式・書式継承を同一値から検証する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_grid import Gri...ValueError):\n            Sheet.model_validate(rejected)\n        assert table(g.sheet, identifier)["name"] == valid\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'data-archive-revision' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("review-"+width+"-archive",page);\n    return "review-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_review_same_amount_approval_rejection_and_archive' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-table-required-marker]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-table-name-kept]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-table-name-no-write]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-table-cancel-no-write]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-table-name-200-saved]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-table-name-reopened]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_named_table_name_contract' in '"""名前付き明細の行対応、フィルター、数式・書式継承を同一値から検証する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_grid import Gri...ValueError):\n            Sheet.model_validate(rejected)\n        assert table(g.sheet, identifier)["name"] == valid\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-table-current-controls]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("review-"+width+"-archive",page);\n    return "review-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-table-archive-readonly]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("review-"+width+"-archive",page);\n    return "review-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('現在の表の列を1〜3キーで指定し、文字・数値・日付・日時・時刻・真偽値の型と方向に従って安定順序で行単位に並べ替える。執筆側は明細と関連データ保持、閲覧側は原本不変。' and ['grid-table-sort-col-{1..3}', 'grid-table-sort-kind-{1..3}', 'grid-table-sort-dir-{1..3}'] and '表の複数キー並べ替え')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'APIの型付きWorkbookのみ保存。閲覧側の並べ替え・絞り込み・選択はローカルの一時状態で書き込み0。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_data196.cjs#grid-table-sort-col-1', 'tests/e2e/native_data196.cjs#grid-table-sort-col-2', 'tests/e2...emporary_and_typed', 'tests/architecture/test_input_inventory.py#test_native_value_filter_and_sort_action_inputs', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-table-sort-col-1' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-table-sort-col-2' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'readerControls' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_named_table_sort_filters_and_subtotal' in '"""名前付き明細の行対応、フィルター、数式・書式継承を同一値から検証する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_grid import Gri...ValueError):\n            Sheet.model_validate(rejected)\n        assert table(g.sheet, identifier)["name"] == valid\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_reader_named_view_is_temporary_and_typed' in '"""名前付き明細の行対応、フィルター、数式・書式継承を同一値から検証する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_grid import Gri...ValueError):\n            Sheet.model_validate(rejected)\n        assert table(g.sheet, identifier)["name"] == valid\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_value_filter_and_sort_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-sort-field-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('現在の表の列を対象とするvalues/contains/number/date/blank/nonblankの条件。選択値は最大1000件、重複拒否、文字1〜8000文字、数値／日付範囲は片側以上必須で同型、逆順・余分な条件・範囲外列・数式入力列を拒否。' and ['grid-table-filter-values input[data-filter-choice]', 'grid-table-filter-column', 'grid-table-filter-mode', 'grid-table-filter-text', 'grid-table-filter-low', 'grid-table-filter-high'] and '表の条件フィルター')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'APIの型付きWorkbookのみ保存。閲覧側の並べ替え・絞り込み・選択はローカルの一時状態で書き込み0。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_data196.cjs#grid-table-filter-values', 'tests/e2e/native_data196.cjs#grid-table-filter-low', 'tests..._data_table_http', 'tests/test_spreadsheet_data_table.py#test_named_table_model_rejects_invalid_layout_and_types', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-table-filter-values' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-table-filter-low' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-table-filter-text' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-table-filter-mode' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_named_data_table_http' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_named_table_model_rejects_invalid_layout_and_types' in '"""名前付き明細の行対応、フィルター、数式・書式継承を同一値から検証する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_grid import Gri...ValueError):\n            Sheet.model_validate(rejected)\n        assert table(g.sheet, identifier)["name"] == valid\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_named_table_append_and_atomic_guards' in '"""名前付き明細の行対応、フィルター、数式・書式継承を同一値から検証する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_grid import Gri...ValueError):\n            Sheet.model_validate(rejected)\n        assert table(g.sheet, identifier)["name"] == valid\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_value_filter_and_sort_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[named-filter-field-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...age.checkpoint("data-"+width+"-final",page);\n    return "data-table-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('集計元を既存明細表か選択範囲のいずれか一方に指定。選択変更後は元に戻しても再指定が必須。出力A1位置は存在する行・列IDに変換し、集計範囲・出力セル・式参照との衝突不可。5,000セル出力上限。' and ['grid-pivot-existing', 'grid-pivot-named', 'grid-pivot-destination', 'grid-pivot-*（共通選択生成）'] and 'ピボットの既存定義・集計元・出力位置')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '集計定義はローカル検証・プレビューから版のWorkbookへ保存。閲覧側は公開済み明細から派生表示し、通信書き込み0。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_pivot197.cjs#p("named").selectOption', 'tests/e2e/native_pivot197.cjs#p("destination").fill("A1")',.../native_pivot197.cjs#[pivot-destination-focus]', 'tests/e2e/native_pivot197.cjs#[pivot-source-reselect-no-write]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("named").selectOption' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("destination").fill("A1")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_pivot_collision_refusal_and_immutable_cells' in '"""集計値・根拠・位置衝突・明細変更は保存された原本を変更しない。"""\n\nimport copy\n\nfrom packages.model.src import spreadsheet_pivot as p\nfrom t...", "#REF!"), ("number", 0)]\n    assert sorted(values, key=p.order_key) == sorted(reversed(values), key=p.order_key)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_pivot_revision_http' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[pivot-destination-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[pivot-source-reselect-no-write]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('行・列各3軸以内、元の列ID指定、重複不可、値/年月グループ、昇順/降順。展開階層0〜3かつ軸長以下。' and ['grid-pivot-{row,column}-{0..2}', 'grid-pivot-{row,column}-group-{0..2}', 'grid-pivot-{row,column}-dir-{0..2}', 'grid-pivot-{row,column}-depth'] and 'ピボットの行列軸と展開階層')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '集計定義はローカル検証・プレビューから版のWorkbookへ保存。閲覧側は公開済み明細から派生表示し、通信書き込み0。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_pivot197.cjs#p("row-0").selectOption', 'tests/e2e/native_pivot197.cjs#p("row-depth").selectOption',...s#[pivot-axis-metric-focus]', 'tests/architecture/test_input_inventory.py#test_native_style_chart_print_action_inputs'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("row-0").selectOption' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("row-depth").selectOption' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_pivot_typed_hierarchy_totals_and_ratios' in '"""集計値・根拠・位置衝突・明細変更は保存された原本を変更しない。"""\n\nimport copy\n\nfrom packages.model.src import spreadsheet_pivot as p\nfrom t...", "#REF!"), ("number", 0)]\n    assert sorted(values, key=p.order_key) == sorted(reversed(values), key=p.order_key)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_pivot_validation_resource_and_reference_boundaries' in '"""集計値・根拠・位置衝突・明細変更は保存された原本を変更しない。"""\n\nimport copy\n\nfrom packages.model.src import spreadsheet_pivot as p\nfrom t...", "#REF!"), ("number", 0)]\n    assert sorted(values, key=p.order_key) == sorted(reversed(values), key=p.order_key)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[pivot-axis-metric-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('集計値1〜6、元列ID、sum/count/count_numbers/average/min/max、なし/行総計比/列総計比。実明細と型付き集計を照合、結果セルは読み取り専用。' and ['grid-pivot-value-{0..5}', 'grid-pivot-aggregate-{0..5}', 'grid-pivot-ratio-{0..5}'] and 'ピボットの集計値・集計方法・比率')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '集計定義はローカル検証・プレビューから版のWorkbookへ保存。閲覧側は公開済み明細から派生表示し、通信書き込み0。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_pivot197.cjs#p("value-"+i)', 'tests/e2e/native_pivot197.cjs#p("aggregate-"+i)', 'tests/e2e/native_p...ative_spreadsheets.py#test_native_pivot_revision_http', 'tests/e2e/native_pivot197.cjs#[pivot-destination-focus]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("value-"+i)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("aggregate-"+i)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'aria-readonly' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_pivot_typed_hierarchy_totals_and_ratios' in '"""集計値・根拠・位置衝突・明細変更は保存された原本を変更しない。"""\n\nimport copy\n\nfrom packages.model.src import spreadsheet_pivot as p\nfrom t...", "#REF!"), ("number", 0)]\n    assert sorted(values, key=p.order_key) == sorted(reversed(values), key=p.order_key)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_pivot_revision_http' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[pivot-destination-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[pivot-axis-metric-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('全件/表示行のみ、集計内条件最大3。contains/number/date/blank/nonblankの元列・検索語/片側以上の型付き範囲指定、余計な条件・逆順・対象外列は拒否。読者の一時明細条件で集計表示を変えても版不変。' and ['grid-pivot-scope', 'grid-pivot-filter-col-{0..2}', 'grid-pivot-filter-mode-{0..2}', 'grid-pivot-filter-low/high-{0..2}'] and 'ピボットの抽出範囲と条件')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '集計定義はローカル検証・プレビューから版のWorkbookへ保存。閲覧側は公開済み明細から派生表示し、通信書き込み0。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_pivot197.cjs#p("scope")', 'tests/e2e/native_pivot197.cjs#assert.deepEqual(writes,[])', 'tests/test_...ivot_revision_http', 'tests/architecture/test_input_inventory.py#test_native_value_filter_and_sort_action_inputs', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("scope")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.deepEqual(writes,[])' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_pivot_visible_scope_updates_and_zero_rows' in '"""集計値・根拠・位置衝突・明細変更は保存された原本を変更しない。"""\n\nimport copy\n\nfrom packages.model.src import spreadsheet_pivot as p\nfrom t...", "#REF!"), ("number", 0)]\n    assert sorted(values, key=p.order_key) == sorted(reversed(values), key=p.order_key)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_pivot_validation_resource_and_reference_boundaries' in '"""集計値・根拠・位置衝突・明細変更は保存された原本を変更しない。"""\n\nimport copy\n\nfrom packages.model.src import spreadsheet_pivot as p\nfrom t...", "#REF!"), ("number", 0)]\n    assert sorted(values, key=p.order_key) == sorted(reversed(values), key=p.order_key)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_pivot_revision_http' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_value_filter_and_sort_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[pivot-filter-value-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...overage.checkpoint("pivot-"+width+"-final",page);\n    return "pivot-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('同一文書の元表・シート、セル範囲/名前付き明細/ピボットのいずれか一つ、明細行を含む存在する範囲をA1:B2形式で指定し行列IDへ変換。列/行、全件/表示行、元の項目を選ぶ。参照切れは明示、最大1000点。' and ['native-chart-existing', 'native-chart-table', 'native-chart-sheet', 'native-chart-source', 'native-chart-range', 'native-chart-orientation', ...] and 'グラフの元表・シート・参照範囲')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '元の版の表・ピボットを参照しローカルプレビュー。グラフ定義・配置はWorkbookと本文マーカーで版保存。閲覧側の一時絞り込みは元版を変更しない。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_chart198.cjs#c("range").inputValue()', 'tests/e2e/native_chart198.cjs#c("source").selectOption("piv..._exact_series_and_drawn_points', 'tests/test_native_spreadsheets.py#test_native_chart_version_and_placement_http', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("range").inputValue()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("source").selectOption("pivot:pv")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("source").selectOption("named:details")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("scope").selectOption("visible")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_chart_pivot_filter_updates_exact_series_and_drawn_points' in '"""グラフの元データ、欠測、描画、本文位置は同一版から確認する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_tables import change..., ns))\n    assert any(label in node.text for node in root.findall("s:rect/s:title", ns))\n    assert book == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_chart_version_and_placement_http' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[chart-source-range-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('系列1〜6、項目・系列フィールド1〜1000文字・重複不可、系列名1〜200。色#RRGGBB、線種solid/dash/dot、マーカーcircle/square/none。円は1系列のみ、負値・合計0・軸範囲を拒否。' and ['native-chart-series-{0..5}', 'native-chart-name-{0..5}', 'native-chart-color-{0..5}', 'native-chart-stroke-{0..5}', 'native-chart-marker-{0..5}'] and 'グラフの系列・系列表示')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '元の版の表・ピボットを参照しローカルプレビュー。グラフ定義・配置はWorkbookと本文マーカーで版保存。閲覧側の一時絞り込みは元版を変更しない。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_chart198.cjs#c("series-0").selectOption', 'tests/e2e/native_chart198.cjs#c("name-0").fill', 'tests/...readsheets.py#test_native_chart_version_and_placement_http', 'tests/e2e/native_chart198.cjs#[chart-series-focus]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("series-0").selectOption' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("name-0").fill' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_chart_seven_kinds_and_missing_not_zero' in '"""グラフの元データ、欠測、描画、本文位置は同一版から確認する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_tables import change..., ns))\n    assert any(label in node.text for node in root.findall("s:rect/s:title", ns))\n    assert book == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_chart_settings_and_invalid_resources' in '"""グラフの元データ、欠測、描画、本文位置は同一版から確認する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_tables import change..., ns))\n    assert any(label in node.text for node in root.findall("s:rect/s:title", ns))\n    assert book == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_chart_version_and_placement_http' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[chart-series-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('7種bar/horizontal/stacked/line/pie/area/scatter、タイトル1〜200・代替説明1〜500必須、軸名各200以内、単位50以内、凡例と数値ラベル真偽値。欠測を0と扱わず数値表と代替説明を保持。' and ['native-chart-kind', 'native-chart-title', 'native-chart-alt', 'native-chart-x-label', 'native-chart-y-label', 'native-chart-unit', ...] and 'グラフ種別・タイトル・説明・軸の表示')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '元の版の表・ピボットを参照しローカルプレビュー。グラフ定義・配置はWorkbookと本文マーカーで版保存。閲覧側の一時絞り込みは元版を変更しない。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_chart198.cjs#c("title").fill', 'tests/e2e/native_chart198.cjs#[chart-action-required-marker]', 'tes...'tests/e2e/native_chart198.cjs#svg "+selector', 'tests/e2e/native_chart198.cjs#c("kind").selectOption("scatter")', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("title").fill' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[chart-action-required-marker]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_optional_tool_required_fields' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("alt").fill' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'svg "+selector' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("kind").selectOption("scatter")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_chart_seven_kinds_and_missing_not_zero' in '"""グラフの元データ、欠測、描画、本文位置は同一版から確認する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_tables import change..., ns))\n    assert any(label in node.text for node in root.findall("s:rect/s:title", ns))\n    assert book == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_chart_settings_and_invalid_resources' in '"""グラフの元データ、欠測、描画、本文位置は同一版から確認する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_tables import change..., ns))\n    assert any(label in node.text for node in root.findall("s:rect/s:title", ns))\n    assert book == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[chart-axis-text-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('軸値は省略可能または±10^15の有限値、最大＞最小・種別に適した範囲。幅240〜1200、高さ180〜900整数。変更後も元表・マーカーを保持。' and ['native-chart-x-min/max', 'native-chart-y-min/max', 'native-chart-width', 'native-chart-height'] and 'グラフ軸範囲・寸法')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '元の版の表・ピボットを参照しローカルプレビュー。グラフ定義・配置はWorkbookと本文マーカーで版保存。閲覧側の一時絞り込みは元版を変更しない。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_chart198.cjs#chart_views[0].width,480', 'tests/test_spreadsheet_chart.py#test_chart_settings_and_in...on_and_placement_http', 'tests/e2e/native_chart198.cjs#"239","1201"', 'tests/e2e/native_chart198.cjs#"179","901"', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'chart_views[0].width,480' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_chart_settings_and_invalid_resources' in '"""グラフの元データ、欠測、描画、本文位置は同一版から確認する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_tables import change..., ns))\n    assert any(label in node.text for node in root.findall("s:rect/s:title", ns))\n    assert book == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_chart_sparse_axis_and_invalid_pivot_output' in '"""グラフの元データ、欠測、描画、本文位置は同一版から確認する。"""\n\nimport copy\n\nfrom packages.frontend.src.web_app.native_tables import change..., ns))\n    assert any(label in node.text for node in root.findall("s:rect/s:title", ns))\n    assert book == before\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_chart_version_and_placement_http' in '"""#187: 保存形式と公開版・個人下書きの原子性を合成データのHTTPで検証する。"""\n\nimport copy\nimport json\n\nimport pytest\nfrom fastapi.testclient...nal["tables"] == [] and final["removed_tables"] == [target]\n    assert (objects / old_id).read_bytes() == old_bytes\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '"239","1201"' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '"179","901"' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'c("width").fill("240")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[chart-dimension-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...}\n  }finally{\n    await page.setViewportSize(viewport);await theme.selectOption(previous);\n  }\n  return rows;\n}\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('選択長方形の存在する行列IDに設定、1規則5,000セル・全規則合計20,000セル、3種各20件、解除ID100件。結合の一部・範囲逆順・重複ID/再利用を拒否し、保護範囲・値/式の変更は編集者が明示解除してから実施する。' and ['grid-rule-group', 'grid-rule-existing', 'grid-rule-*（共通入力・選択生成）'] and '規則・保護の対象範囲と既存選択')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'ローカルの規則設定・選択・プレビュー。Workbookの安定行列ID・規則IDと型付き契約を経て版・個人下書きに保存する。保護は編集操作の制約であり閲覧認可の代用ではない。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_rules201.cjs#rule("group").selectOption("protections")', 'tests/e2e/native_rules201.cjs#rule("exist...ct_warn_and_explicit_unlock', 'tests/test_native_rules.py#test_native_rule_scope_comparison_and_transition_boundaries'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rule("group").selectOption("protections")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rule("existing").selectOption(lock)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '解除を取消' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_format_order_and_protection' in '"""実セル操作と保存境界を共通の入力規則・条件書式・保護正本で検査する。"""\n\nimport copy\n\nfrom packages.backend.src.spreadsheet import Workbook\nfro...n    )\n    assert sheet["removed_rules"] == [lock]\n    assert Workbook.model_validate(saved).model_dump() == saved\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_rules_http_reject_warn_and_explicit_unlock' in '"""実セル操作と保存境界を共通の入力規則・条件書式・保護正本で検査する。"""\n\nimport copy\n\nfrom packages.backend.src.spreadsheet import Workbook\nfro...n    )\n    assert sheet["removed_rules"] == [lock]\n    assert Workbook.model_validate(saved).model_dump() == saved\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_rule_scope_comparison_and_transition_boundaries' in '"""実セル操作と保存境界を共通の入力規則・条件書式・保護正本で検査する。"""\n\nimport copy\n\nfrom packages.backend.src.spreadsheet import Workbook\nfro...n    )\n    assert sheet["removed_rules"] == [lock]\n    assert Workbook.model_validate(saved).model_dump() == saved\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('規則kind list/integer/number/date/length/formula、選択肢1〜100重複無し・型付き、範囲は同型・昇順、整数または文字数0〜8000の整数、式は=先頭・2,000文字以内・解析可能で時計関数禁止。各kind以外の入力は受け付けない。空欄の許可、違反時reject/warnを区別し、拒否時保存行・元入力を保持。' and ['grid-rule-validation-kind', 'grid-rule-choice-kind', 'grid-rule-mode', 'grid-rule-minimum', 'grid-rule-maximum', 'grid-rule-validation-formula', ...] and '入力規則・型・選択肢・上下限')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'ローカルの規則設定・選択・プレビュー。Workbookの安定行列ID・規則IDと型付き契約を経て版・個人下書きに保存する。保護は編集操作の制約であり閲覧認可の代用ではない。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_rules201.cjs#rule("validation-kind").selectOption', 'tests/e2e/native_rules201.cjs#rule("minimum")....#test_native_rule_invalid_combinations_and_formula_fail_closed', 'tests/e2e/native_rules201.cjs#"1".repeat(2000)', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rule("validation-kind").selectOption' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rule("minimum").fill' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rule("mode").selectOption("warn")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_validation_boundaries_and_atomicity' in '"""実セル操作と保存境界を共通の入力規則・条件書式・保護正本で検査する。"""\n\nimport copy\n\nfrom packages.backend.src.spreadsheet import Workbook\nfro...n    )\n    assert sheet["removed_rules"] == [lock]\n    assert Workbook.model_validate(saved).model_dump() == saved\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_rule_invalid_combinations_and_formula_fail_closed' in '"""実セル操作と保存境界を共通の入力規則・条件書式・保護正本で検査する。"""\n\nimport copy\n\nfrom packages.backend.src.spreadsheet import Workbook\nfro...n    )\n    assert sheet["removed_rules"] == [lock]\n    assert Workbook.model_validate(saved).model_dump() == saved\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '"1".repeat(2000)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'length:101' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'choices.length,100' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'exact + " "' in '"""実セル操作と保存境界を共通の入力規則・条件書式・保護正本で検査する。"""\n\nimport copy\n\nfrom packages.backend.src.spreadsheet import Workbook\nfro...n    )\n    assert sheet["removed_rules"] == [lock]\n    assert Workbook.model_validate(saved).model_dump() == saved\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-conditional-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_value_filter_and_sort_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[native-rule-value-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-formula-valid-limit]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('条件value/duplicate/blank/formula、比較eq/ne/gt/ge/lt/leと型付き値（空/エラー値除外）、解析可能な非時計式は2,000文字以内。適用する文字色/背景#RRGGBB・check/warning/dot・バーのいずれか1つ以上。条件外の値/数式を拒否。順序を維持し元セル値・標準書式を変更しない。' and ['grid-rule-format-kind', 'grid-rule-operator', 'grid-rule-value-kind', 'grid-rule-icon', 'grid-rule-value', 'grid-rule-format-formula', ...] and '条件書式の条件・比較値・表示')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'ローカルの規則設定・選択・プレビュー。Workbookの安定行列ID・規則IDと型付き契約を経て版・個人下書きに保存する。保護は編集操作の制約であり閲覧認可の代用ではない。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_rules201.cjs#rule("format-kind").selectOption("value")', 'tests/e2e/native_rules201.cjs#rule("opera...order_and_protection', 'tests/test_native_rules.py#test_native_rule_invalid_combinations_and_formula_fail_closed', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rule("format-kind").selectOption("value")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rule("operator").selectOption("gt")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rule("background").fill(' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rule("bar").check()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_format_order_and_protection' in '"""実セル操作と保存境界を共通の入力規則・条件書式・保護正本で検査する。"""\n\nimport copy\n\nfrom packages.backend.src.spreadsheet import Workbook\nfro...n    )\n    assert sheet["removed_rules"] == [lock]\n    assert Workbook.model_validate(saved).model_dump() == saved\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_rule_invalid_combinations_and_formula_fail_closed' in '"""実セル操作と保存境界を共通の入力規則・条件書式・保護正本で検査する。"""\n\nimport copy\n\nfrom packages.backend.src.spreadsheet import Workbook\nfro...n    )\n    assert sheet["removed_rules"] == [lock]\n    assert Workbook.model_validate(saved).model_dump() == saved\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-conditional-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-color-retained]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[rule-format-group-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f..."+width+"-reader",reading);\n    await reading.close();return "rules-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('同一表のシート1〜10件・名前はtrim/NFC/casefold後空でなく一意かつ1〜200文字・行1〜1000・列1〜100。初期表示は存在する可視シート、最後の可視シートの非表示/削除は禁止。安定ID、明示削除済みID100件、旧形式への降格・履歴の消失を拒否。非表示は閲覧権限に代用せず許可済み原本を保持。' and ['grid-sheet-name', 'grid-sheet-rows', 'grid-sheet-columns'] and '表計算のシート追加・改名・複製')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '表計算ローカル状態を編集し、Table/Sheetの型・安定IDと配置版を含むWorkbookで保存。操作中の入力と確定版は区別する。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_sheets202.cjs#sheetName.fill("集計 2")', 'tests/e2e/native_sheets202.cjs#rowCount.fill("8")', 'tests/...t_native_sheet_layout_stable_selection', 'tests/test_native_sheets.py#test_native_sheet_http_version_and_refusal', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'sheetName.fill("集計 2")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'rowCount.fill("8")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'colCount.fill("4")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'シートの削除を確定' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_sheet_layout_stable_selection' in '"""同じ表の複数シート・参照・版の境界を独立に照合する。"""\n\nimport copy\nimport json\n\nfrom packages.backend.src import native_evidence\nfro...attr, value):\n            with expected_error(formula.FormulaLimit):\n                workbook.recalculate(g.table)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_sheet_http_version_and_refusal' in '"""同じ表の複数シート・参照・版の境界を独立に照合する。"""\n\nimport copy\nimport json\n\nfrom packages.backend.src import native_evidence\nfro...attr, value):\n            with expected_error(formula.FormulaLimit):\n                workbook.recalculate(g.table)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '"あ".repeat(201)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '"0","1001"' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'maxSheetName' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_axis_sheet_and_discard_action_contract' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-name-action-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-axis-action-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-ten-add]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-eleven-refused]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-refusal-keeps-tabs]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-no-notice]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-cancel-keeps-original]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-ten-duplicate]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-saving-rejects-repeat]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-single-draft]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-http-readback]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-public-unchanged]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[sheet-cap-draft-no-notice]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('同一表に存在するシート・名前付き明細・セルまたは範囲を選択し式へ挿入する。表内参照式の管理marker必須、計算済みの結果と実再計算の一致、参照削除後に値を捏造せず#REF!、公開前は参照エラー拒否、下書きにエラーを保持。旧未管理式を暗黙活性化しない。' and ['grid-cross-sheet', 'grid-cross-named', 'grid-cross-address'] and '同一表の別シート参照式の入力')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '式を挿入するローカル選択であり、構文・管理版と計算結果の一致をWorkbook経由で検査する。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_sheets202.cjs#grid-cross-sheet").selectOption("source")', 'tests/e2e/native_sheets202.cjs#grid-cros...ross_cycles_and_old_format', 'tests/architecture/test_input_inventory.py#test_native_grid_action_and_loss_inputs', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-cross-sheet").selectOption("source")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-cross-address").fill("B2")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'grid-cross-named").selectOption("details")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_sheet_formula_cross_references' in '"""同じ表の複数シート・参照・版の境界を独立に照合する。"""\n\nimport copy\nimport json\n\nfrom packages.backend.src import native_evidence\nfro...attr, value):\n            with expected_error(formula.FormulaLimit):\n                workbook.recalculate(g.table)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_sheet_formula_cross_cycles_and_old_format' in '"""同じ表の複数シート・参照・版の境界を独立に照合する。"""\n\nimport copy\nimport json\n\nfrom packages.backend.src import native_evidence\nfro...attr, value):\n            with expected_error(formula.FormulaLimit):\n                workbook.recalculate(g.table)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_grid_action_and_loss_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[cross-address-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('集計元は同じ表のシート・存在する範囲または名前付き明細を選択する。選択変更後は元に戻しても再指定が必須。別シートの指定は配置版1、別表/未知ID、別ピボット出力の直接集計を拒否。旧同シート版は省略可能。元シートが非表示の場合も閲覧許可は変えないが検索・回答の根拠から除外。' and ['grid-pivot-source-range', 'grid-pivot-source-sheet'] and '別シート集計元の指定')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '集計条件のローカル選択で、WorkbookのPivotView.source_sheet・range/名前付き明細と型・配置の整合を保存時に検査する。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_sheets202.cjs#p("source-sheet").selectOption("source")', 'tests/e2e/native_sheets202.cjs#p("source-...native_sheet_cross_pivot_chart_and_hidden_evidence', 'tests/e2e/native_sheets202.cjs#[pivot-foreign-range-focus]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("source-sheet").selectOption("source")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("source-range").fill("Z99:Z100")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("source-range").fill("A1:B3")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'p("named").selectOption("details")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_sheet_cross_pivot_chart_and_hidden_evidence' in '"""同じ表の複数シート・参照・版の境界を独立に照合する。"""\n\nimport copy\nimport json\n\nfrom packages.backend.src import native_evidence\nfro...attr, value):\n            with expected_error(formula.FormulaLimit):\n                workbook.recalculate(g.table)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[pivot-foreign-range-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[pivot-foreign-source-reselect-no-write]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nmodule.exports=async f...+width+"-reader",reading);\n    await reading.close();return "sheets-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('ExcelまたはCSVを1ファイル（拡張子xlsx/csv、1〜5,000,000bytes）。ZIP展開12,000,000bytes・512部品・展開比250以内、CRC/暗号/マクロ/外部定義を検査し、外部通信・実行を行わない。表名1〜200文字。既知値/書式の損失は位置と影響を表示し明示同意、確定値不明の式や上限超過は同意しても取込不可。取消は本文・元ファイル・添付を変更しない。' and ['native-import-file', 'native-import-name', 'native-import-loss'] and 'Excel・CSVの取込元と新規表名')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'ブラウザー内の新規表プレビューであり生ファイルはAPIへ送らず、確定時に既存Workbookの型と保存上限で検査する。元添付の追加や削除とは別操作。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_import203.cjs#n("file").setInputFiles', 'tests/e2e/native_import203.cjs#[import-action-required-mar...me").fill("検証表")', 'tests/e2e/native_import203.cjs#n("loss").check()', 'tests/e2e/native_import203.cjs#ファイル取込を取消', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("file").setInputFiles' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[import-action-required-marker]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_optional_tool_required_fields' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("name").fill("検証表")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("loss").check()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'ファイル取込を取消' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_spreadsheet_import_security_bounds_and_no_unknown_cache' in '"""ExcelとCSVの純変換を実バイトの合成原本と独立の期待値で照合する。"""\n\nimport io\nimport zipfile\nfrom hashlib import sha256\n\nfrom packages....sv_rows(base64.b64decode(data["cp932"]), "cp932", ",") == csv\n    assert csv[1][0] == "001" and csv[2][1] == "=1+2"\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_grid_action_and_loss_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[import-loss-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('OPC内部に解決された存在するシート。A1またはA1:B2形式、昇順、1,000行/100列/5,000セル・8,000文字以内。結合の一部・外部や未対応数式は位置と影響を明示し、既知値のみ変換、値が不明なら拒否する。値・日付/時刻・罫線・結合・列幅・対応式を型付き保存。' and ['native-import-sheet', 'native-import-range'] and 'Excelの対象シート・セル範囲')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '解析済みファイルに対するローカル条件であり、プレビュー時の条件と確定時の条件が一致する場合のみWorkbookに挿入する。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_import203.cjs#n("sheet").selectOption("別シート")', 'tests/e2e/native_import203.cjs#n("range").fill("A1...mport203.cjs#[import-range-focus]', 'tests/architecture/test_input_inventory.py#test_native_conditional_action_inputs'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("sheet").selectOption("別シート")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("range").fill("A1:D4")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_spreadsheet_import_xlsx_styles_formula_and_loss' in '"""ExcelとCSVの純変換を実バイトの合成原本と独立の期待値で照合する。"""\n\nimport io\nimport zipfile\nfrom hashlib import sha256\n\nfrom packages....sv_rows(base64.b64decode(data["cp932"]), "cp932", ",") == csv\n    assert csv[1][0] == "001" and csv[2][1] == "=1+2"\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_spreadsheet_import_security_bounds_and_no_unknown_cache' in '"""ExcelとCSVの純変換を実バイトの合成原本と独立の期待値で照合する。"""\n\nimport io\nimport zipfile\nfrom hashlib import sha256\n\nfrom packages....sv_rows(base64.b64decode(data["cp932"]), "cp932", ",") == csv\n    assert csv[1][0] == "001" and csv[2][1] == "=1+2"\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[import-range-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/revisions', 'PUT /api/documents/{key}/personal-draft'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Revision', 'operationId': 'revision_api_documents__key__revisions_post', 'parameters': [{'name':...ody': {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/Revision'}}}}, ...}}
L189 method.lower() in paths.get(path, {}) → 'put' in {'get': {'summary': 'Draft Read', 'operationId': 'draft_read_api_documents__key__personal_draft_get', 'parameters': [{... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/PersonalDraft'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('UTF-8（BOM）/CP932の厳密デコード、カンマ/タブ/セミコロン、引用符内改行・区切りを保持し矩形のみ許可。全列にtext/number/date/time/datetime/boolean型を選択、見出しは文字列。先頭ゼロ、数式に見える文字列、不正型値を実行・0化せず元文字列の保持と同意を要求。列1〜100、行1〜1,000、5,000セル、1セル8,000文字・500KBの正規化上限。' and ['native-import-encoding', 'native-import-delimiter', 'native-import-header', 'native-import-column-*'] and 'CSVの文字コード・区切り・見出し・各列の型')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'CSVファイルのプレビュー設定で、生ファイルは送信せずWorkbookの型付きセル値へ変換し確定前に照合する。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_import203.cjs#n("encoding").selectOption', 'tests/e2e/native_import203.cjs#n("header").uncheck()', ...st_spreadsheet_import_csv_encodings_typed_literals', 'tests/e2e/native_import203.cjs#[import-csv-encoding-focus]', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("encoding").selectOption' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("header").uncheck()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("delimiter").selectOption("semicolon")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'native-import-column-2").selectOption("number")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_spreadsheet_import_csv_encodings_typed_literals' in '"""ExcelとCSVの純変換を実バイトの合成原本と独立の期待値で照合する。"""\n\nimport io\nimport zipfile\nfrom hashlib import sha256\n\nfrom packages....sv_rows(base64.b64decode(data["cp932"]), "cp932", ",") == csv\n    assert csv[1][0] == "001" and csv[2][1] == "=1+2"\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[import-csv-encoding-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[import-csv-type-invalidate]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[import-csv-no-old-consent]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fixtures=require...+width+"-reader",reading);\n    await reading.close();return "import-"+width;\n  }finally{await context.close()}\n};\n'
L186 entry["operations"] or entry["non_form_reason"] → (['GET /api/documents/{key}'])
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Doc Read', 'operationId': 'doc_read_api_documents__key__get', 'parameters': [{'name': 'key', 'in'...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('表示している公開版の文書ID・版IDで毎回no-store再取得、失効/旧版は拒否。存在する表・可視シート・範囲（A1またはA1:B2、1,000行/100列/5,000セル内）、範囲内の順序付き重複なし出力列。非表示/未選択行列・範囲外の原値を除き、依存式は表示値に固定・警告。' and ['native-export-table', 'native-export-sheet', 'native-export-range', 'native-export-columns'] and '読者の公開版・表・シート・範囲・出力列')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '得られた許可済み公開版をブラウザー内で選択・射影する。バイナリ生成は保存操作でなく、APIは表示版確認のGETのみ。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_export204.cjs#n("table").selectOption', 'tests/e2e/native_export204.cjs#n("sheet").locator("option"...acheTrace.every', 'tests/test_spreadsheet_export.py#test_spreadsheet_export_visible_projection_and_formula_scope', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("table").selectOption' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("sheet").locator("option").count()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("range").fill("A1:D7")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("columns").fill("A,B,D")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'cacheTrace.every' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_spreadsheet_export_visible_projection_and_formula_scope' in '"""公開表の出力範囲、実Excel往復、CSV注入防止、画像・印刷の純境界を独立照合する。"""\n\nimport copy\nimport csv\nimport io\nimport zipfile\nfrom xml.etr...alueError, match="欠落"):\n        exp.physical_pages(projected, damaged, [30, 180, 70, 70, 150, 150], [100, 190], 50)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("sheet").selectOption' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[export-range-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[export-column-input-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['GET /api/documents/{key}'])
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Doc Read', 'operationId': 'doc_read_api_documents__key__get', 'parameters': [{'name': 'key', 'in'...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('Excelは対応式保持/値のみ（非管理・隠れた依存や範囲外は警告と固定値）、書式・罫線・結合を対象範囲に限る。集計は表示済み値・隠れ原明細なし、画像は範囲内可視原明細のSVG。CSVはUTF-8 BOM/CP932、カンマ・タブ・セミコロン、引用符改行を保持、式風文字列にアポストロフィを付け、数値符号は変更しない。' and ['native-export-formula', 'native-export-pivots', 'native-export-charts', 'native-export-encoding', 'native-export-delimiter'] and 'ExcelとCSV・ピボット・グラフ出力条件')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '公開版を読む権限を再検証した後にローカル生成する出力条件。版と元表は変更せず、CSV/Excel/画像の生成に外部通信は不要。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_export204.cjs#n("formula").selectOption("value")', 'tests/e2e/native_export204.cjs#n("pivots").chec...ectOption("semicolon")', 'tests/test_spreadsheet_export.py#test_spreadsheet_export_excel_roundtrip_csv_injection', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("formula").selectOption("value")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("pivots").check()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("charts").check()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("encoding").selectOption("cp932")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("delimiter").selectOption("semicolon")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_spreadsheet_export_excel_roundtrip_csv_injection' in '"""公開表の出力範囲、実Excel往復、CSV注入防止、画像・印刷の純境界を独立照合する。"""\n\nimport copy\nimport csv\nimport io\nimport zipfile\nfrom xml.etr...alueError, match="欠落"):\n        exp.physical_pages(projected, damaged, [30, 180, 70, 70, 150, 150], [100, 190], 50)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_spreadsheet_export_pivot_chart_scope_and_image' in '"""公開表の出力範囲、実Excel往復、CSV注入防止、画像・印刷の純境界を独立照合する。"""\n\nimport copy\nimport csv\nimport io\nimport zipfile\nfrom xml.etr...alueError, match="欠落"):\n        exp.physical_pages(projected, damaged, [30, 180, 70, 70, 150, 150], [100, 190], 50)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['GET /api/documents/{key}'])
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Doc Read', 'operationId': 'doc_read_api_documents__key__get', 'parameters': [{'name': 'key', 'in'...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('A4/A3/Letter、縦/横、余白5〜30mm整数。横幅収容か合わせる選択。改ページ開始は選択後の2行目以降、重複なし昇順、結合分断禁止。先頭見出し繰り返しは縦結合を跨がない。プレビューと印刷の射影・用紙条件同一で、長い文字と罫線・結合・許可画像を同じデータから出す。' and ['native-export-paper', 'native-export-orientation', 'native-export-margin', 'native-export-fit', 'native-export-repeat', 'native-export-breaks'] and '印刷・PDFページ条件')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or '表示版の再認可後に同じローカル射影から印刷範囲・ページを構成する。OS印刷/PDF保存はブラウザー自身の操作。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_export204.cjs#n("orientation").selectOption("landscape")', 'tests/e2e/native_export204.cjs#n("margi...fText=execFileSync("pdftotext"', 'tests/test_spreadsheet_export.py#test_spreadsheet_export_print_plan_and_errors', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("orientation").selectOption("landscape")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("margin").fill("12")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("breaks").fill("4")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'locator("thead").count()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'pdfText=execFileSync("pdftotext"' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_spreadsheet_export_print_plan_and_errors' in '"""公開表の出力範囲、実Excel往復、CSV注入防止、画像・印刷の純境界を独立照合する。"""\n\nimport copy\nimport csv\nimport io\nimport zipfile\nfrom xml.etr...alueError, match="欠落"):\n        exp.physical_pages(projected, damaged, [30, 180, 70, 70, 150, 150], [100, 190], 50)\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("paper").selectOption("A3")' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("fit").uncheck()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("repeat").uncheck()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[export-print-input-focus]' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_style_chart_print_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['GET /api/documents/{key}'])
L189 method.lower() in paths.get(path, {}) → 'get' in {'get': {'summary': 'Doc Read', 'operationId': 'doc_read_api_documents__key__get', 'parameters': [{'name': 'key', 'in'...: {...}}}}, '422': {'description': 'Validation Error', 'content': {'application/json': {'schema': {...}}}}, ...}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('同一版・同一出力条件のプレビュー後、値固定・非表示除外・非対応書式やCSV型損失・画像への変換の確認を明示同意。条件変更・失効・版変更時はプレビュー同意を無効化し、新しい取得と出力確定を拒否する。' and ['native-export-ack'] and '出力変換・除外の同意')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'ローカルの出力承認であり、外部送信と版の編集・公開には使わない。取得のたびに許可を確認する。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/native_export204.cjs#n("ack").check()', 'tests/e2e/native_export204.cjs#assert.equal(downloads.length,0)',...h:2})', 'tests/e2e/native_export204.cjs#assert.equal(await page.locator("#native-export-print-sheet").count(),0)', ...])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'n("ack").check()' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.equal(downloads.length,0)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.equal(downloads.length,before)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.equal(await n("ack").isChecked(),false)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'heldExport("印刷・PDFへ",sameRange,{nth:2})' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'assert.equal(await page.locator("#native-export-print-sheet").count(),0)' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'cacheTrace.every' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '同意してください' in 'const coverage=require("./native_coverage.cjs");\nconst assert=require("node:assert/strict");\nconst fs=require("node...export-revoked",n("status"));\n    await page.close();return "export-"+width;\n  }finally{await context.close()}\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → 'test_native_conditional_action_inputs' in '"""画面入力の宣言箇所と契約・観測根拠の台帳を照合する。\n\nこの検査の合格は台帳の完全性だけを意味する。未検証欄は試験成功ではない。\n"""\n\nimport ast\nimport json\nfrom collectio...script = (Path("tests/e2e") / file).read_text()\n        assert all(script.count(marker) == 1 for marker in markers)\n'
L186 entry["operations"] or entry["non_form_reason"] → (['POST /api/documents/{key}/office'])
L189 method.lower() in paths.get(path, {}) → 'post' in {'post': {'summary': 'Office File', 'operationId': 'office_file_api_documents__key__office_post', 'parameters': [{'nam... {'required': True, 'content': {'application/json': {'schema': {'$ref': '#/components/schemas/OfficeCommand'}}}}, ...}}
L190 entry["contract"] and entry["inputs"] and entry["screens"] → ('OfficeCommand の入力、OfficeSource のバイト上限、操作の選択肢と世代を照合する。' and ['id無し', 'id無し', 'id無し', 'id無し', 'office-marks', 'office-body-zoom', ...] and '編集・承認のExcel ブック・Word 文書')
L191 entry["form_fields"] or entry["non_form_reason"] → ([] or 'Officeの操作と文書の公開申請を分け、対象の世代と公開範囲を照合する。')
L192 isinstance(entry["remaining"], list) → True
L193 entry["evidence"] or entry["remaining"] → (['tests/e2e/flows/office454.cjs#[office-calculation]', 'tests/e2e/flows/office454.cjs#[office-inspection]', 'tests/e2e...e-conflict]', 'tests/e2e/flows/office454.cjs#[office-visible-only]', 'tests/e2e/flows/office454.cjs#[office-accepted]'])
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[office-calculation]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst {submitPublication} = r...\\.zip$/,"[office-mail-zip]");\n    assert.deepEqual(errors,[]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[office-inspection]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst {submitPublication} = r...\\.zip$/,"[office-mail-zip]");\n    assert.deepEqual(errors,[]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[office-conflict]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst {submitPublication} = r...\\.zip$/,"[office-mail-zip]");\n    assert.deepEqual(errors,[]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[office-visible-only]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst {submitPublication} = r...\\.zip$/,"[office-mail-zip]");\n    assert.deepEqual(errors,[]);\n  } finally {\n    await context.close();\n  }\n};\n'
L196 path.startswith("tests/") → True
L197 observation in Path(path).read_text() → '[office-accepted]' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs/promises");\nconst {submitPublication} = r...\\.zip$/,"[office-mail-zip]");\n    assert.deepEqual(errors,[]);\n  } finally {\n    await context.close();\n  }\n};\n'
L278 definition["model"] == ApprovalStage.__name__ and definition["attribute"] == name → ('ApprovalStage' == 'ApprovalStage'
L279 definition["required"] == (name in schema["required"]) → True == ('id' in ['id', 'assignee'])
L280 definition["pattern"] == prop.get("pattern") → '^[A-Za-z0-9_-]{1,24}$' == '^[A-Za-z0-9_-]{1,24}$'
L281 definition["maximum"] == prop.get("maxLength") → None == None
L282 definition["maximum_items"] == prop.get("maxItems") → None == None
L283 definition["maximum_item_length"] == prop.get("items", {}).get("maxLength") → None == None
L284 definition["default"] == prop.get("default") → None == None
L278 definition["model"] == ApprovalStage.__name__ and definition["attribute"] == name → ('ApprovalStage' == 'ApprovalStage'
L279 definition["required"] == (name in schema["required"]) → True == ('assignee' in ['id', 'assignee'])
L280 definition["pattern"] == prop.get("pattern") → '\\S' == '\\S'
L281 definition["maximum"] == prop.get("maxLength") → 200 == 200
L282 definition["maximum_items"] == prop.get("maxItems") → None == None
L283 definition["maximum_item_length"] == prop.get("items", {}).get("maxLength") → None == None
L284 definition["default"] == prop.get("default") → None == None
L278 definition["model"] == ApprovalStage.__name__ and definition["attribute"] == name → ('ApprovalStage' == 'ApprovalStage'
L279 definition["required"] == (name in schema["required"]) → False == ('after' in ['id', 'assignee'])
L280 definition["pattern"] == prop.get("pattern") → None == None
L281 definition["maximum"] == prop.get("maxLength") → None == None
L282 definition["maximum_items"] == prop.get("maxItems") → 32 == 32
L283 definition["maximum_item_length"] == prop.get("items", {}).get("maxLength") → None == None
L284 definition["default"] == prop.get("default") → [] == []
L278 definition["model"] == ApprovalStage.__name__ and definition["attribute"] == name → ('ApprovalStage' == 'ApprovalStage'
L279 definition["required"] == (name in schema["required"]) → False == ('when_any' in ['id', 'assignee'])
L280 definition["pattern"] == prop.get("pattern") → None == None
L281 definition["maximum"] == prop.get("maxLength") → None == None
L282 definition["maximum_items"] == prop.get("maxItems") → 32 == 32
L283 definition["maximum_item_length"] == prop.get("items", {}).get("maxLength") → 200 == 200
L284 definition["default"] == prop.get("default") → [] == []
L278 definition["model"] == ApprovalStage.__name__ and definition["attribute"] == name → ('ApprovalStage' == 'ApprovalStage'
L279 definition["required"] == (name in schema["required"]) → False == ('unless_any' in ['id', 'assignee'])
L280 definition["pattern"] == prop.get("pattern") → None == None
L281 definition["maximum"] == prop.get("maxLength") → None == None
L282 definition["maximum_items"] == prop.get("maxItems") → 32 == 32
L283 definition["maximum_item_length"] == prop.get("items", {}).get("maxLength") → 200 == 200
L284 definition["default"] == prop.get("default") → [] == []
L286 (
        fields["step-order"]["maximum_items"] == routes["steps"]["maxItems"] == routes["access_steps"]["maxItems"]
    ) → 32 == 32
L305 attrs["required"] == (name in schema["required"]) → True == ('id' in ['id', 'assignee'])
L306 attrs["aria_required"] == ("true" if name in schema["required"] else "false") → 'true' == 'true'
L307 attrs.get("data_max_characters") == schema["properties"][name].get("maxLength") → None == None
L305 attrs["required"] == (name in schema["required"]) → True == ('assignee' in ['id', 'assignee'])
L306 attrs["aria_required"] == ("true" if name in schema["required"] else "false") → 'true' == 'true'
L307 attrs.get("data_max_characters") == schema["properties"][name].get("maxLength") → 200 == 200
L305 attrs["required"] == (name in schema["required"]) → False == ('after' in ['id', 'assignee'])
L306 attrs["aria_required"] == ("true" if name in schema["required"] else "false") → 'false' == 'false'
L307 attrs.get("data_max_characters") == schema["properties"][name].get("maxLength") → None == None
L305 attrs["required"] == (name in schema["required"]) → False == ('when_any' in ['id', 'assignee'])
L306 attrs["aria_required"] == ("true" if name in schema["required"] else "false") → 'false' == 'false'
L307 attrs.get("data_max_characters") == schema["properties"][name].get("maxLength") → None == None
L305 attrs["required"] == (name in schema["required"]) → False == ('unless_any' in ['id', 'assignee'])
L306 attrs["aria_required"] == ("true" if name in schema["required"] else "false") → 'false' == 'false'
L307 attrs.get("data_max_characters") == schema["properties"][name].get("maxLength") → None == None
L313 scope["explain"](stages, role, groups) == [[first], [second]] → [[{'id': 's1'...y': [], ...}]] == [[{'id': 's1'...y': [], ...}]]
期待した例外 GraphInputError → 段階IDは英数字・ハイフン・アンダースコア24文字以内で入力してください。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'id') == (1, 'id')
期待した例外 GraphInputError → 段階IDは英数字・ハイフン・アンダースコア24文字以内で入力してください。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'id') == (1, 'id')
期待した例外 GraphInputError → 段階IDが重複しています。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'id') == (1, 'id')
期待した例外 GraphInputError → 不明な承認担当があります。役割・組織IDまたは登録された利用者を指定してください。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'assignee') == (1, 'assignee')
期待した例外 GraphInputError → 不明な承認担当があります。役割・組織IDまたは登録された利用者を指定してください。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'assignee') == (1, 'assignee')
期待した例外 GraphInputError → 承認担当は200文字以内で指定してください。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'assignee') == (1, 'assignee')
期待した例外 GraphInputError → 同じ先行段階を複数指定できません。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'after') == (1, 'after')
期待した例外 GraphInputError → 存在しない先行段階があります。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'after') == (1, 'after')
期待した例外 GraphInputError → 循環しているか、到達できない段階があります。
L333 (error.value.index, error.value.field) == (index, field) → (0, 'after') == (0, 'after')
期待した例外 GraphInputError → 適用・省略条件に不明な所属・役職IDがあります。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'when_any') == (1, 'when_any')
期待した例外 GraphInputError → 適用・省略条件に不明な所属・役職IDがあります。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'unless_any') == (1, 'unless_any')
期待した例外 GraphInputError → 先行段階・適用条件・省略条件はそれぞれ32個以内にしてください。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'when_any') == (1, 'when_any')
期待した例外 GraphInputError → 先行段階・適用条件・省略条件はそれぞれ32個以内にしてください。
L333 (error.value.index, error.value.field) == (index, field) → (1, 'unless_any') == (1, 'unless_any')
期待した例外 GraphInputError → 適用条件が成立しません。
L338 (error.value.index, error.value.field) == (1, "unless_any") → (1, 'unless_any') == (1, 'unless_any')
期待した例外 GraphInputError → 32段階以内にしてください。
L342 (error.value.index, error.value.field) == (32, "id") → (32, 'id') == (32, 'id')
L343 stages == [first, second] → [{'id': 's1',...ny': [], ...}] == [{'id': 's1',...ny': [], ...}]
L133 key is not None → Constant(value='example', kind=None) is not None
L133 key is not None → Constant(value='example', kind=None) is not None
L133 key is not None → Constant(value='another', kind=None) is not None
期待した例外 ValueError → 未登録入力: ["sample:show:field:'another'"]; 余分な登録: []
期待した例外 ValueError → 未登録入力: []; 余分な登録: ["sample:show:field:'example'"]
L133 key is not None → BinOp(left=Constant(value='period-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='period-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
期待した例外 ValueError → 未登録入力: ["sample:show:input:'period-' + key | key in ('start', 'end', 'extra')"]; 余分な登録: ["sample:show:input:'period-' + key | key in ('start', 'end')"]
L133 key is not None → Constant(value='input', kind=None) is not None
L133 key is not None → Constant(value='contenteditable', kind=None) is not None
L133 key is not None → Constant(value='追加入力', kind=None) is not None
L133 key is not None → JoinedStr(values=[Constant(value='value-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='value-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L229 sum(pivot.values()) == 1 → 1 == 1
期待した例外 ValueError → 未登録入力: ["native_pivot_ui:controls:pivot-select:f'value-{i}' | i in range(4)"]; 余分な登録: ["native_pivot_ui:controls:pivot-select:f'value-{i}' | i in range(3)"]
L133 key is not None → JoinedStr(values=[Constant(value='series-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='name-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='series-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='name-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L240 sum(chart.values()) == 2 → 2 == 2
期待した例外 ValueError → 未登録入力: ["native_chart_ui:controls:chart-select:f'series-{i}' | i in range(7)", "native_chart_ui:controls:field:f'name-{i}' | i in range(7)"]; 余分な登録: ["native_chart_ui:controls:chart-select:f'series-{i
L133 key is not None → Constant(value='choices', kind=None) is not None
L133 key is not None → Constant(value='choices', kind=None) is not None
L245 sum(rule.values()) == 1 → 1 == 1
期待した例外 ValueError → 未登録入力: ["native_rule_ui:controls:rule-input[False]:'choices'"]; 余分な登録: ["native_rule_ui:controls:rule-input[True]:'choices'"]
L133 key is not None → JoinedStr(values=[Constant(value='native-import-column-', kind=None), FormattedValue(value=BinOp(left=Name(...), op=Add(...), right=Constant(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='another-column-', kind=None), FormattedValue(value=BinOp(left=Name(...), op=Add(...), right=Constant(...)), conversion=-1, format_spec=None)]) is not None
L258 sum(imported.values()) == 1 → 1 == 1
期待した例外 ValueError → 未登録入力: ["native_import_ui:columns:import-column-select:f'another-column-{i + 1}' | (i, name) in enumerate(rows[0])"]; 余分な登録: ["native_import_ui:columns:import-column-select:f'native-import-column-{i +
L261 sum(direct.values()) == 3 → 3 == 3
期待した例外 ValueError → 未登録入力: ["sample:show:DOM:'contenteditable'", "sample:show:DOM:'input'", "sample:show:prompt:'追加入力'"]; 余分な登録: []
```
