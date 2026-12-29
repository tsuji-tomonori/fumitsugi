# 既定数値だけ一行にし、元の書式・値・明示折返し・縦書きは変更しない。

検査項目 `tests/test_native_travel_journey.py::test_reader_numeric_default_wrap_is_typed_and_nonmutating`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L463 reader_number_no_wrap(cell, derived) is nowrap → True is True
L464 (cell, derived) == before → ({'input': {'...90123}}, None) == ({'input': {'...90123}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → True is True
L464 (cell, derived) == before → ({'input': {'...90123}}, None) == ({'input': {'...90123}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({'input': {'...0123'}}, None) == ({'input': {'...0123'}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({'input': {'...0123'}}, None) == ({'input': {'...0123'}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → True is True
L464 (cell, derived) == before → ({'input': {'..., 'value': 0}) == ({'input': {'..., 'value': 0})
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({'input': {'...empty': True}) == ({'input': {'...empty': True})
L463 reader_number_no_wrap(cell, derived) is nowrap → True is True
L464 (cell, derived) == before → ({'input': {'...ratio': True}) == ({'input': {'...ratio': True})
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({'input': {'... None}}, None) == ({'input': {'... None}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({'input': {'... True}}, None) == ({'input': {'... True}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({'input': {'...False}}, None) == ({'input': {'...False}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({'input': {'...ical'}}, None) == ({'input': {'...ical'}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({'input': {'...ated'}}, None) == ({'input': {'...ated'}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → True is True
L464 (cell, derived) == before → ({'input': {'...ntal'}}, None) == ({'input': {'...ntal'}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → True is True
L464 (cell, derived) == before → ({'input': {'... None}}, None) == ({'input': {'... None}}, None)
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({'input': {'...234567890123}) == ({'input': {'...234567890123})
L463 reader_number_no_wrap(cell, derived) is nowrap → False is False
L464 (cell, derived) == before → ({}, None) == ({}, None)
```
