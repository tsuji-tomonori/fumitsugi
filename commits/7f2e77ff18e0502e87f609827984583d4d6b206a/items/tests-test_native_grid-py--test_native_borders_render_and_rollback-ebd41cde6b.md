# 線種・RGB・線幅、二方向斜線を同じ型付き版に保存し、旧幅や数式入力は暗黙に変更しない。

検査項目 `tests/test_native_grid.py::test_native_borders_render_and_rollback`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L398 "3px double #001122" in css(Borders(grid.sheet).displayed(1, 1, range(4), range(4))) → '3px double #001122' in 'border-bottom:3px double #001122'
L399 grid.cell() == before → {'row': 'r2',...1122'}}}, ...} == {'row': 'r2',...1122'}}}, ...}
L403 saved["formula"] == before["formula"] → '=1+2' == '=1+2'
L404 saved["result"] == before["result"] → {'kind': 'number', 'value': 3} == {'kind': 'number', 'value': 3}
L405 saved["style"]["borders"]["bottom"]["width"] == 2 → 2 == 2
L407 "data:image/svg+xml," in declarations → 'data:image/svg+xml,' in 'border-bottom:3px double #001122;background-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org...-effect%3D%22non-scaling-stroke%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E");background-size:100% 100%;background-repeat:no-repeat'
L408 "diagonal_up" in declarations → 'diagonal_up' in 'border-bottom:3px double #001122;background-image:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org...-effect%3D%22non-scaling-stroke%22%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E");background-size:100% 100%;background-repeat:no-repeat'
期待した例外 ValueError → 線種・線幅1〜6px・RGB色を確認してください。
期待した例外 ValueError → 線種・線幅1〜6px・RGB色を確認してください。
期待した例外 ValueError → 線種・線幅1〜6px・RGB色を確認してください。
L412 grid.cell() == saved → {'row': 'r2',...3456'}}}, ...} == {'row': 'r2',...3456'}}}, ...}
L387 Workbook.model_validate(book.model_dump()).model_dump() == book.model_dump() → {'format_vers...3e57d5f038'}]} == {'format_vers...3e57d5f038'}]}
```
