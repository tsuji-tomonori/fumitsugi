# 書込み・SQLの未登録別名や動的呼出しを静的台帳から消さず、既存の実参照と正規API定義を維持する。

検査項目 `tests/test_storage.py::test_storage_write_call_shapes`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3191 baseline == sources() and check_writers(tmp_path) == check_writers() → ([('access', '...efetch'), ...] == [('access', '...efetch'), ...]
期待した例外 ValueError → 保存先の別名が未登録です。activity.py:173
期待した例外 ValueError → 保存先の別名が未登録です。activity.py:173
期待した例外 ValueError → 保存先の別名が未登録です。activity.py:173
期待した例外 ValueError → 保存先の別名・非直接呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の反射呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の読取り・SQL呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の書込み呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の別名・非直接呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の別名・非直接呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の別名・非直接呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の別名・非直接呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の反射呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の反射呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の反射呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の書込み呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の書込み呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の読取り・SQL呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の読取り・SQL呼出しが未登録です。activity.py:173
期待した例外 ValueError → 保存先の書込み呼出しが未登録です。activity.py:173
期待した例外 ValueError → 未登録または消失した更新箇所があります。
L3222 baseline == sources(tmp_path) → [('access', '...efetch'), ...] == [('access', '...efetch'), ...]
```
