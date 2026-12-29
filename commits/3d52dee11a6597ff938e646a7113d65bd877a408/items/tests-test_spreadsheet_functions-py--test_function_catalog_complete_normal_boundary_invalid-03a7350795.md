# 41件それぞれの正常・境界・異常を独立の期待値で照合する。

検査項目 `tests/test_spreadsheet_functions.py::test_function_catalog_complete_normal_boundary_invalid`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L160 len(FUNCTIONS) == 41 and set(FUNCTIONS) == set(cases) → (41 == 41 and {'ABS', 'AND'...'CONCAT', ...} == {'ABS', 'AND'...'CONCAT', ...}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '集計' and '数値の合計' and '数値・範囲, …')
L166 actual == expectation(value) → {'kind': 'num...'value': 4200} == {'kind': 'num...'value': 4200}
L166 actual == expectation(value) → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '集計' and '数値の平均（空集合は#DIV/0!）' and '数値・範囲, …')
L166 actual == expectation(value) → {'kind': 'num...'value': 1400} == {'kind': 'num...'value': 1400}
L166 actual == expectation(value) → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L166 actual == expectation(value) → {'kind': 'err...e': '#DIV/0!'} == {'kind': 'err...e': '#DIV/0!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '集計' and '最小の数値' and '数値・範囲, …')
L166 actual == expectation(value) → {'kind': 'num... 'value': 700} == {'kind': 'num... 'value': 700}
L166 actual == expectation(value) → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '集計' and '最大の数値' and '数値・範囲, …')
L166 actual == expectation(value) → {'kind': 'num...'value': 2500} == {'kind': 'num...'value': 2500}
L166 actual == expectation(value) → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '集計' and '数値の個数' and '数値・範囲, …')
L166 actual == expectation(value) → {'kind': 'number', 'value': 3} == {'kind': 'number', 'value': 3}
L166 actual == expectation(value) → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '集計' and '空欄以外の個数（空文字も含む）' and '値・範囲, …')
L166 actual == expectation(value) → {'kind': 'number', 'value': 3} == {'kind': 'number', 'value': 3}
L166 actual == expectation(value) → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '集計' and '空欄と空文字の個数' and '範囲')
L166 actual == expectation(value) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L166 actual == expectation(value) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '丸め' and '四捨五入（負数は絶対値基準）' and '数値, 桁数')
L166 actual == expectation(value) → {'kind': 'num... 'value': 1.3} == {'kind': 'num... 'value': 1.3}
L166 actual == expectation(value) → {'kind': 'num...'value': -1.3} == {'kind': 'num...'value': -1.3}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '丸め' and 'ゼロから離れる方向に丸め' and '数値, 桁数')
L166 actual == expectation(value) → {'kind': 'num... 'value': 1.3} == {'kind': 'num... 'value': 1.3}
L166 actual == expectation(value) → {'kind': 'num...'value': -1.3} == {'kind': 'num...'value': -1.3}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '丸め' and 'ゼロへ近づく方向に丸め' and '数値, 桁数')
L166 actual == expectation(value) → {'kind': 'num... 'value': 1.2} == {'kind': 'num... 'value': 1.2}
L166 actual == expectation(value) → {'kind': 'num...'value': -1.2} == {'kind': 'num...'value': -1.2}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '丸め' and '絶対値' and '数値')
L166 actual == expectation(value) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L166 actual == expectation(value) → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '集計' and '小計（1〜11、101〜111は非表示行除外、入れ子小計を除外）' and '集計番号, 範囲, …')
L166 actual == expectation(value) → {'kind': 'num...'value': 4200} == {'kind': 'num...'value': 4200}
L166 actual == expectation(value) → {'kind': 'num...'value': 1700} == {'kind': 'num...'value': 1700}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件' and '条件により一方だけ評価' and '条件, 真の場合, [偽の場合]')
L166 actual == expectation(value) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L166 actual == expectation(value) → {'kind': 'boo...value': False} == {'kind': 'boo...value': False}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件' and '最初に成立した条件を評価' and '条件, 値, …')
L166 actual == expectation(value) → {'kind': 'number', 'value': 5} == {'kind': 'number', 'value': 5}
L166 actual == expectation(value) → {'kind': 'err...alue': '#N/A'} == {'kind': 'err...alue': '#N/A'}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件' and '通常の計算エラーを代替（循環・資源超過は隠さない）' and '式, 代替値')
L166 actual == expectation(value) → {'kind': 'number', 'value': 7} == {'kind': 'number', 'value': 7}
L166 actual == expectation(value) → {'kind': 'number', 'value': 7} == {'kind': 'number', 'value': 7}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件' and 'すべて真' and '条件, …')
L166 actual == expectation(value) → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L166 actual == expectation(value) → {'kind': 'boo...value': False} == {'kind': 'boo...value': False}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件' and 'いずれか真' and '条件, …')
L166 actual == expectation(value) → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L166 actual == expectation(value) → {'kind': 'boo...value': False} == {'kind': 'boo...value': False}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件' and '真偽を反転' and '条件')
L166 actual == expectation(value) → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L166 actual == expectation(value) → {'kind': 'boo...'value': True} == {'kind': 'boo...'value': True}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件集計' and '一条件で合計' and '条件範囲, 条件, [合計範囲]')
L166 actual == expectation(value) → {'kind': 'num...'value': 3500} == {'kind': 'num...'value': 3500}
L166 actual == expectation(value) → {'kind': 'number', 'value': 0} == {'kind': 'number', 'value': 0}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件集計' and '複数条件で合計' and '合計範囲, 条件範囲, 条件, …')
L166 actual == expectation(value) → {'kind': 'num...'value': 3500} == {'kind': 'num...'value': 3500}
L166 actual == expectation(value) → {'kind': 'num...'value': 2500} == {'kind': 'num...'value': 2500}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件集計' and '一条件で件数' and '条件範囲, 条件')
L166 actual == expectation(value) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L166 actual == expectation(value) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件集計' and '複数条件で件数' and '条件範囲, 条件, …')
L166 actual == expectation(value) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L166 actual == expectation(value) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件集計' and '一条件で平均' and '条件範囲, 条件, [平均範囲]')
L166 actual == expectation(value) → {'kind': 'num...'value': 1750} == {'kind': 'num...'value': 1750}
L166 actual == expectation(value) → {'kind': 'err...e': '#DIV/0!'} == {'kind': 'err...e': '#DIV/0!'}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '条件集計' and '複数条件で平均' and '平均範囲, 条件範囲, 条件, …')
L166 actual == expectation(value) → {'kind': 'num...'value': 1750} == {'kind': 'num...'value': 1750}
L166 actual == expectation(value) → {'kind': 'num...'value': 2500} == {'kind': 'num...'value': 2500}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '検索' and '一列/一行検索。完全一致0・近似±1・ワイルドカード2、検索方向±1' and '検索値, 検索範囲, 戻り範囲, [不一致値, 照合方式, 検索方向]')
L166 actual == expectation(value) → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L166 actual == expectation(value) → {'kind': 'tex...'value': 'なし'} == {'kind': 'tex...'value': 'なし'}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '検索' and '先頭列で検索。FALSE完全一致、TRUE昇順近似' and '検索値, 表, 列番号, [近似]')
L166 actual == expectation(value) → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L166 actual == expectation(value) → {'kind': 'text', 'value': '二'} == {'kind': 'text', 'value': '二'}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '検索' and '範囲内の一つの値（1始まり）' and '範囲, 行番号, [列番号]')
L166 actual == expectation(value) → {'kind': 'num...'value': 2500} == {'kind': 'num...'value': 2500}
L166 actual == expectation(value) → {'kind': 'num...'value': 1000} == {'kind': 'num...'value': 1000}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '検索' and '一列/一行の位置。0完全一致（ワイルドカード可）、1昇順近似、-1降順近似' and '検索値, 範囲, [照合方式]')
L166 actual == expectation(value) → {'kind': 'number', 'value': 3} == {'kind': 'number', 'value': 3}
L166 actual == expectation(value) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L166 actual == expectation(value) → {'kind': 'err...alue': '#N/A'} == {'kind': 'err...alue': '#N/A'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '文字列' and '左から指定文字数' and '文字列, [文字数]')
L166 actual == expectation(value) → {'kind': 'tex...'value': '日本'} == {'kind': 'tex...'value': '日本'}
L166 actual == expectation(value) → {'kind': 'text', 'value': ''} == {'kind': 'text', 'value': ''}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '文字列' and '右から指定文字数' and '文字列, [文字数]')
L166 actual == expectation(value) → {'kind': 'tex...'value': '本語'} == {'kind': 'tex...'value': '本語'}
L166 actual == expectation(value) → {'kind': 'text', 'value': ''} == {'kind': 'text', 'value': ''}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '文字列' and '1始まりの位置から文字数分' and '文字列, 開始位置, 文字数')
L166 actual == expectation(value) → {'kind': 'text', 'value': '本'} == {'kind': 'text', 'value': '本'}
L166 actual == expectation(value) → {'kind': 'text', 'value': ''} == {'kind': 'text', 'value': ''}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '文字列' and 'Unicodeコードポイント数' and '文字列')
L166 actual == expectation(value) → {'kind': 'number', 'value': 3} == {'kind': 'number', 'value': 3}
L166 actual == expectation(value) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '文字列' and '前後と連続する空白を整える' and '文字列')
L166 actual == expectation(value) → {'kind': 'tex...value': 'A B'} == {'kind': 'tex...value': 'A B'}
L166 actual == expectation(value) → {'kind': 'text', 'value': ''} == {'kind': 'text', 'value': ''}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '文字列' and '文字列・範囲を連結' and '値・範囲, …')
L166 actual == expectation(value) → {'kind': 'tex...'value': 'AB'} == {'kind': 'tex...'value': 'AB'}
L166 actual == expectation(value) → {'kind': 'tex...value': '一二三'} == {'kind': 'tex...value': '一二三'}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '文字列' and '書式付き文字列。0、#,##0、0.0%、円、yyyy-mm-dd、hh:mmなど許可書式' and '値, 書式')
L166 actual == expectation(value) → {'kind': 'tex...lue': '12.5%'} == {'kind': 'tex...lue': '12.5%'}
L166 actual == expectation(value) → {'kind': 'tex... '2024-02-29'} == {'kind': 'tex... '2024-02-29'}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '日付' and '年・月・日から実在日付を生成' and '年, 月, 日')
L166 actual == expectation(value) → {'kind': 'dat... '2024-02-29'} == {'kind': 'dat... '2024-02-29'}
L166 actual == expectation(value) → {'kind': 'dat... '0001-01-01'} == {'kind': 'dat... '0001-01-01'}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '日付' and '日付/日時から年' and '日付・日時')
L166 actual == expectation(value) → {'kind': 'num...'value': 2024} == {'kind': 'num...'value': 2024}
L166 actual == expectation(value) → {'kind': 'num...'value': 9999} == {'kind': 'num...'value': 9999}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '日付' and '日付/日時から月' and '日付・日時')
L166 actual == expectation(value) → {'kind': 'number', 'value': 2} == {'kind': 'number', 'value': 2}
L166 actual == expectation(value) → {'kind': 'num..., 'value': 12} == {'kind': 'num..., 'value': 12}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '日付' and '日付/日時から日' and '日付・日時')
L166 actual == expectation(value) → {'kind': 'num..., 'value': 29} == {'kind': 'num..., 'value': 29}
L166 actual == expectation(value) → {'kind': 'number', 'value': 1} == {'kind': 'number', 'value': 1}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '日付' and '記録された計算時点の日本日付' and '引数なし')
L166 actual == expectation(value) → {'kind': 'dat... '2026-12-25'} == {'kind': 'dat... '2026-12-25'}
L166 actual == expectation(value) → {'kind': 'num...'value': 2026} == {'kind': 'num...'value': 2026}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
L163 len(triples) == 3 and FUNCTIONS[name][0] and FUNCTIONS[name][1] and FUNCTIONS[name][2] → (3 == 3 and '日付' and '記録された計算時点の日本日時' and '引数なし')
L166 actual == expectation(value) → {'kind': 'dat...-25T00:00:00'} == {'kind': 'dat...-25T00:00:00'}
L166 actual == expectation(value) → {'kind': 'num..., 'value': 25} == {'kind': 'num..., 'value': 25}
L166 actual == expectation(value) → {'kind': 'err...e': '#VALUE!'} == {'kind': 'err...e': '#VALUE!'}
```
