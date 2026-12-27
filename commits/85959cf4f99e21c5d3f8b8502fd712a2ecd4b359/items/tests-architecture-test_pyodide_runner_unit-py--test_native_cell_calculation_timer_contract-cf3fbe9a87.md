# 製品の16msタイマーを実CPython loopで実行し、取消・順序・例外をWasm実UIとは独立に観測する。

検査項目 `tests/architecture/test_pyodide_runner_unit.py::test_native_cell_calculation_timer_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L418 calls == [] and retained.when() >= stamp + 0.016 and error_handle.when() >= stamp + 0.016 → ([] == []
L414 captured is other → <object object at 0x7f6a741fffa0> is <object object at 0x7f6a741fffa0>
L420 calls == ["other-event", (token, "123")] → ['other-event...f8a0>, '123')] == ['other-event...f8a0>, '123')]
L421 when >= stamp + 0.015  # Timer resolution may be rounded by the real CPython loop. → 321.317771341 >= (321.301100686 + 0.015)
L422 immediate.cancelled() and later.cancelled() and not retained.cancelled() → (True and True and not False)
L423 context["exception"] is fault → RuntimeError('independent scheduler error') is RuntimeError('independent scheduler error')
L439 not result.done() and not handle.cancelled() → (not False and not False)
L440 loop.run_until_complete(result) == "queued-before-run" → 'queued-before-run' == 'queued-before-run'
L504 {x.name for x in selected} == methods → {'calculate',..._calculation'} == {'calculate',..._calculation'}
L531 len(grid.sheet["cells"]) >= 200 → 210 >= 200
L547 editor.attrs["aria-busy"] == "true" and not cancel.hidden → ('true' == 'true'
L548 facade.calculation_pending is not None and grid.table == before → (<object object at 0x7f6a741fd8b0> is not None and {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L543 facade.calculation_handle is None and "aria-busy" not in editor.attrs and cancel.hidden → (None is None and 'aria-busy' not in {} and True)
L550 box.value == "not-a-number" and box.focused and box.attrs["aria-invalid"] == "true" → ('not-a-number' == 'not-a-number'
L551 not editor.hidden and grid.table == before and not refreshed → (not False and {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L543 facade.calculation_handle is None and "aria-busy" not in editor.attrs and cancel.hidden → (None is None and 'aria-busy' not in {} and True)
L560 old.cancelled() and box.value == "99" and grid.table == before and not refreshed → (True and '99' == '99'
L561 "中断" in messages[-1] and not editor.hidden → ('中断' in '計算を中断しました。入力を保持しています。再試行できます。' and not False)
L543 facade.calculation_handle is None and "aria-busy" not in editor.attrs and cancel.hidden → (None is None and 'aria-busy' not in {} and True)
L566 (
            "入力が変わりました" in messages[-1] and box.value == "100" and grid.table == before and not refreshed
        ) → ('入力が変わりました' in '計算前に入力が変わりました。新しい入力を保持しています。再試行してください。' and '100' == '100'
L543 facade.calculation_handle is None and "aria-busy" not in editor.attrs and cancel.hidden → (None is None and 'aria-busy' not in {} and True)
L572 editor.hidden and "aria-invalid" not in box.attrs and len(refreshed) == 1 → (True and 'aria-invalid' not in {} and 1 == 1)
L573 grid.cell(1, 1)["input"]["value"] == 100 and grid.cell(1, 2)["result"]["value"] == 200 → (100 == 100 and 200 == 200)
L576 grid.table == before → {'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
L578 grid.table == corrected and original == pristine and not unexpected → ({'id': 'aaaaa..., ...], ...}]} == {'id': 'aaaaa..., ...], ...}]}
```
