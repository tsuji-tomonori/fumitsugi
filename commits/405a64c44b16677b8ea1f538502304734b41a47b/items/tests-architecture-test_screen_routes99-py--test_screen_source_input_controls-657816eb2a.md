# 全入力台帳の実ソース箇所を部品・入力・イベントの抽出表と照合し、欠落した補助入力を拒否する。

検査項目 `tests/architecture/test_screen_routes99.py::test_screen_source_input_controls`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L133 key is not None → Constant(value='reader-scope', kind=None) is not None
L133 key is not None → Constant(value='reader-question', kind=None) is not None
L133 key is not None → BinOp(left=Constant(value='reply-', kind=None), op=Add(), right=Subscript(value=Name(id='row', ctx=Load(...)), slice=Constant(value='id', kind=None), ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='audit-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='audit-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → BinOp(left=Constant(value='period-', kind=None), op=Add(), right=Name(id='key', ctx=Load())) is not None
L133 key is not None → Constant(value='audience-id', kind=None) is not None
L133 key is not None → Constant(value='bulletin-title', kind=None) is not None
L133 key is not None → Constant(value='search', kind=None) is not None
L133 key is not None → Constant(value='metadata-filter', kind=None) is not None
L133 key is not None → Constant(value='question', kind=None) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → BinOp(left=Name(id='key', ctx=Load()), op=Add(), right=Constant(value='-mode', kind=None)) is not None
L133 key is not None → Name(id='name', ctx=Load()) is not None
L133 key is not None → Name(id='k', ctx=Load()) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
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
L133 key is not None → Constant(value='office-marks', kind=None) is not None
L133 key is not None → Constant(value='office-body-zoom', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='id無し', kind=None) is not None
L133 key is not None → Constant(value='screen-search', kind=None) is not None
L133 key is not None → Constant(value='表示モード', kind=None) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → BinOp(left=Name(id='key', ctx=Load()), op=Add(), right=Constant(value='-choice', kind=None)) is not None
L133 key is not None → Name(id='key', ctx=Load()) is not None
L133 key is not None → Constant(value='auto-values', kind=None) is not None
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
L133 key is not None → JoinedStr(values=[Constant(value='native-import-column-', kind=None), FormattedValue(value=BinOp(left=Name(...), op=Add(...), right=Constant(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → Constant(value='native-import-file', kind=None) is not None
L133 key is not None → Constant(value='native-import-name', kind=None) is not None
L133 key is not None → Constant(value='native-import-sheet', kind=None) is not None
L133 key is not None → Constant(value='native-import-range', kind=None) is not None
L133 key is not None → Constant(value='native-import-encoding', kind=None) is not None
L133 key is not None → Constant(value='native-import-delimiter', kind=None) is not None
L133 key is not None → Constant(value='native-import-header', kind=None) is not None
L133 key is not None → Constant(value='native-import-loss', kind=None) is not None
L133 key is not None → JoinedStr(values=[FormattedValue(value=Name(id='label', ctx=Load(...)), conversion=-1, format_spec=None), Constant(value=' セル入力', kind=None)]) is not None
L133 key is not None → JoinedStr(values=[FormattedValue(value=Name(id='label', ctx=Load(...)), conversion=-1, format_spec=None), Constant(value=' 入力の型', kind=None)]) is not None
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
L133 key is not None → BinOp(left=Name(id='identifier', ctx=Load()), op=Add(), right=Constant(value='-view', kind=None)) is not None
L133 key is not None → Constant(value='native-book', kind=None) is not None
L133 key is not None → Constant(value='native-name', kind=None) is not None
L133 key is not None → Constant(value='native-rows', kind=None) is not None
L133 key is not None → Constant(value='native-columns', kind=None) is not None
L133 key is not None → Constant(value='native-candidate', kind=None) is not None
L133 key is not None → Constant(value='native-numeric', kind=None) is not None
L133 key is not None → Constant(value='native-existing', kind=None) is not None
L133 key is not None → Constant(value='native-export', kind=None) is not None
L133 key is not None → Name(id='reason_key', ctx=Load()) is not None
L133 key is not None → Constant(value='field-key', kind=None) is not None
L133 key is not None → Constant(value='field-label', kind=None) is not None
L133 key is not None → Constant(value='field-scope', kind=None) is not None
L133 key is not None → Constant(value='publish-order', kind=None) is not None
L133 key is not None → Constant(value='read-order', kind=None) is not None
L133 key is not None → Constant(value='import-files', kind=None) is not None
L133 key is not None → JoinedStr(values=[Constant(value='import-file-', kind=None), FormattedValue(value=Name(id='index', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → Constant(value='manual-search', kind=None) is not None
L133 key is not None → JoinedStr(values=[Constant(value='source-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='quote-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → JoinedStr(values=[Constant(value='truth-', kind=None), FormattedValue(value=Name(id='i', ctx=Load(...)), conversion=-1, format_spec=None)]) is not None
L133 key is not None → Constant(value='rule-title', kind=None) is not None
L133 key is not None → Constant(value='rule-project', kind=None) is not None
L133 key is not None → Constant(value='checks', kind=None) is not None
L133 key is not None → Constant(value='review-id', kind=None) is not None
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
L133 key is not None → Constant(value='contenteditable', kind=None) is not None
L133 key is not None → Constant(value='リンク先の https://、http:// または ./添付ファイル名を入力', kind=None) is not None
L1421 sum(locations.values()) == sum(declared.values()) → 244 == 244
L1422 all(count == 1 for count in declared.values()) → True
L1459 {name for _, name in extracted} == kinds → {'button', 'd...'view_button'} == {'button', 'd...'view_button'}
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('actions/reader_ai.py:218', 'button')]
期待した例外 ValueError → 未登録入力: [('actions/reader_ai.py:218', 'button')]; 余分な登録: []
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('app.py:180', 'link')]
期待した例外 ValueError → 未登録入力: [('app.py:180', 'link')]; 余分な登録: []
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('components/approval_ui.py:155', 'dom_button')]
期待した例外 ValueError → 未登録入力: [('components/approval_ui.py:155', 'dom_button')]; 余分な登録: []
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('components/approval_ui.py:334', 'view_button')]
期待した例外 ValueError → 未登録入力: [('components/approval_ui.py:334', 'view_button')]; 余分な登録: []
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('app.py:470', 'edit_button')]
期待した例外 ValueError → 未登録入力: [('app.py:470', 'edit_button')]; 余分な登録: []
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('components/approval_ui.py:348', 'remove_button')]
期待した例外 ValueError → 未登録入力: [('components/approval_ui.py:348', 'remove_button')]; 余分な登録: []
L1476 rows → [(('native_chart_ui.py:560', 'controls', 'select（補助選択）', "'existing'", "'既存グラフ'、on_change=self.load", '—'), ('native_c...選択）', "'scope'", "'対象行'、(('all', '全件'), ('visible', '表示行のみ'))", '—'), ('native_chart_ui.py:571', 'controls', 12)), ...]
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('native_chart_ui.py:560', 'controls', 12)]
期待した例外 ValueError → 未登録入力: [('native_chart_ui.py:560', 'controls', 12)]; 余分な登録: []
L1476 rows → [(('native_rule_ui.py:374', 'controls', 'self.select（規則入力）', "'validation-kind'", "'入力制限'、VALIDATIONS.items()、self.vis...', '数値'), ('text', '文字列'), ('date', '日付'), ('boolean', '真偽値'))", '—'), ('native_rule_ui.py:411', 'controls', 20)), ...]
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('native_rule_ui.py:374', 'controls', 16)]
期待した例外 ValueError → 未登録入力: [('native_rule_ui.py:374', 'controls', 16)]; 余分な登録: []
L1476 rows → [(('native_rule_ui.py:387', 'controls', 'self.input（規則入力）', "'choices'", "'選択肢（1行に1件、型付き配列はJSON）'、True、required=True",...力）', "'format-formula'", "'条件数式（=で開始、選択範囲の左上基準）'、required=True", '—'), ('native_rule_ui.py:418', 'controls', 20)), ...]
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('native_rule_ui.py:387', 'controls', 20)]
期待した例外 ValueError → 未登録入力: [('native_rule_ui.py:387', 'controls', 20)]; 余分な登録: []
L1476 rows → [(('native_grid_ui.py:74', '__init__', 'DataControls（表の操作群）', "'grid-table'", 'lambda: self.grid、self.render、report=se...and scope != 'archive' / (index, sheet) in enumerate(table['sheets'])"), ('native_table_ui.py:211', 'draw_table', 31))]
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('native_grid_ui.py:74', '__init__', 29)]
期待した例外 ValueError → 未登録入力: [('native_grid_ui.py:74', '__init__', 29)]; 余分な登録: []
L1476 rows → [(('rich_editor.py:419', 'make_link', 'window.prompt（入力ダイアログ）', "'リンク先の https://、http:// または ./添付ファイル名を入力'", "str(link.getAttribute('data-rich-link')) if link else ''", '—'), ('rich_editor.py:419', 'make_link', 18))]
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('rich_editor.py:419', 'make_link', 18)]
期待した例外 ValueError → 未登録入力: [('rich_editor.py:419', 'make_link', 18)]; 余分な登録: []
L1476 rows → [(('rich_editor.py:133', 'editable', 'node.setAttribute（編集可能領域）', "'contenteditable'", "'true'", '—'), ('rich_editor.py:133', 'editable', 4))]
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('rich_editor.py:133', 'editable', 4)]
期待した例外 ValueError → 未登録入力: [('rich_editor.py:133', 'editable', 4)]; 余分な登録: []
L1476 rows → [(('native_import_ui.py:174', 'columns', 'document.createElement', "'select'", "結果=chooser、id=key、key=f'native-import-...data-import-column', str(i + 1))", '— / (i, name) in enumerate(rows[0])'), ('native_import_ui.py:174', 'columns', 22))]
期待した例外 ValueError → 未登録入力: []; 余分な登録: [('native_import_ui.py:174', 'columns', 22)]
期待した例外 ValueError → 未登録入力: [('native_import_ui.py:174', 'columns', 22)]; 余分な登録: []
L1483 "|view_button|'記事を検索'|on_click=search|" in output → "|view_button|'記事を検索'|on_click=search|" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L1484 "|dom_button|'danger'|結果=action、textContent='外す'" in output → "|dom_button|'danger'|結果=action、textContent='外す'" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L1485 "action.setAttribute('aria-label'" in output → "action.setAttribute('aria-label'" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L1486 "|dom_button|'view'|結果=card、className='approval-graph-node'|editable" in output → "|dom_button|'view'|結果=card、className='approval-graph-node'|editable" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L1487 "|document.createElement|'div'|結果=card、className='approval-graph-node'|not (editable)" in output → "|document.createElement|'div'|結果=card、className='approval-graph-node'|not (editable)" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L1488 "render_label=render_label、**attrs" in output → 'render_label=render_label、**attrs' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L1489 "native-import-column-{i + 1}" in output and "enumerate(rows[0])" in output → ('native-import-column-{i + 1}' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|" and 'enumerate(rows[0])' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し
L1490 "data-import-column" in output and "id=key" in output → ('data-import-column' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|" and 'id=key' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全
L1491 "select（補助選択）|f'series-{i}'" in output and "i in range(6)" in output → ("select（補助選択）|f'series-{i}'" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|" and 'i in range(6)' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は
L1492 "self.input（規則入力）|'choices'" in output → "self.input（規則入力）|'choices'" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L1493 "DataControls（表の操作群）|identifier + '-view'" in output and "temporary=True" in output → ("DataControls（表の操作群）|identifier + '-view'" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|" and 'temporary=True' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。
L1494 "node.setAttribute（編集可能領域）|'contenteditable'|'true'" in output → "node.setAttribute（編集可能領域）|'contenteditable'|'true'" in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L1495 "window.prompt（入力ダイアログ）" in output and "t.figcaption（表示部品）" in output → ('window.prompt（入力ダイアログ）' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|" and 't.figcaption（表示部品）' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件
L1496 "getattr(t, tag)（表示部品）" in output → 'getattr(t, tag)（表示部品）' in "\n## コード上の出典（静的な在庫）\n\n画面の入口は navigation.PATHS と menu の表示条件から取得する。実際の許可はAPIの権限条件とも照合する。\n下記の呼出し式と分岐条件は字面の抽出で、呼出しグラフや全...time/reader_state.py:69|refresh_visible_results|state.get|'url'|not hidden() and state.get('refresh_results') == href|"
L1513 "first-{i}" in select[4] and "data-filter-choice" in select[4] and "second" not in select[4] → ('first-{i}' in "結果=elem、id=key、key=f'first-{i}'、elem.setAttribute('data-filter-choice', 'choice')" and 'data-filter-choice' in "結果=elem、id=key、key=f'first-{i}'、elem.setAttribute('data-filter-choice', 'choice')" and 'second' not in "結果=elem、id=...', 'choice')"
L1514 "second" in second[4] and third[4] == "結果=式／戻り値不使用" → ('second' in "結果=elem、id='second'" and '\u7d50\u679c...d\u4f7f\u7528' == '\u7d50\u679c...d\u4f7f\u7528'
L1515 fourth[4] == "結果=state.item" → '\u7d50\u679c=state.item' == '\u7d50\u679c=state.item'
L1516 "i in range(2)" in select[-1] → 'i in range(2)' in '— / i in range(2)'
L1527 [row[4] for row in unusual.controls] == ["結果=elem", "結果=inner", "結果=extra"] → ['結果=elem', '...', '結果=extra'] == ['結果=elem', '...', '結果=extra']
期待した例外 ValueError → 未登録入力: [('new.py:1', 'module', 0)]; 余分な登録: []
```
