# 表の先頭・前後・末尾へ移動し、非表示行を除き結合範囲を同じページで読める。

検査項目 `tests/test_native_capacity.py::test_native_capacity_page_selection`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L621 view.pages(rows[:60], cols, 59) == (rows[:60], {}) → ([0, 1, 2, 3, 4, 5, ...], {}) == ([0, 1, 2, 3, 4, 5, ...], {})
L623 first == rows[:35] → [0, 1, 2, 3, 4, 5, ...] == [0, 1, 2, 3, 4, 5, ...]
L624 links == {"先頭へ": 0, "前のページ": 0, "次のページ": 35, "末尾へ": 995} → {'先頭へ': 0, '前...5, '末尾へ': 995} == {'先頭へ': 0, '前...5, '末尾へ': 995}
L625 view.layout(29, 6, first, cols) == ((29, 34, 6, 7), list(range(29, 35)), [6, 7]) → ((29, 34, 6, ..., 34], [6, 7]) == ((29, 34, 6, ..., 34], [6, 7])
L626 view.layout(30, 7, first, cols) is None → None is None
L627 view.layout(42, 5, first, cols) is None → None is None
L629 last == rows[995:] → [995, 996, 997, 998, 999] == [995, 996, 997, 998, 999]
L630 buttons == {"先頭へ": 0, "前のページ": 965, "次のページ": 995, "末尾へ": 995} → {'先頭へ': 0, '前...5, '末尾へ': 995} == {'先頭へ': 0, '前...5, '末尾へ': 995}
L637 view.layout(30, 6, page, cols) == ((29, 34, 6, 7), list(range(30, 35)), [6, 7]) → ((29, 34, 6, ..., 34], [6, 7]) == ((29, 34, 6, ..., 34], [6, 7])
L638 page[0] == start and actions["先頭へ"] == 2 → (2 == 2 and 2 == 2)
L642 actions["次のページ"] > start → 35 > 2
L638 page[0] == start and actions["先頭へ"] == 2 → (35 == 35 and 2 == 2)
L642 actions["次のページ"] > start → 65 > 35
L638 page[0] == start and actions["先頭へ"] == 2 → (65 == 65 and 2 == 2)
L642 actions["次のページ"] > start → 96 > 65
L638 page[0] == start and actions["先頭へ"] == 2 → (96 == 96 and 2 == 2)
L642 actions["次のページ"] > start → 126 > 96
L638 page[0] == start and actions["先頭へ"] == 2 → (126 == 126 and 2 == 2)
L642 actions["次のページ"] > start → 156 > 126
L638 page[0] == start and actions["先頭へ"] == 2 → (156 == 156 and 2 == 2)
L642 actions["次のページ"] > start → 186 > 156
L638 page[0] == start and actions["先頭へ"] == 2 → (186 == 186 and 2 == 2)
L642 actions["次のページ"] > start → 216 > 186
L638 page[0] == start and actions["先頭へ"] == 2 → (216 == 216 and 2 == 2)
L642 actions["次のページ"] > start → 246 > 216
L638 page[0] == start and actions["先頭へ"] == 2 → (246 == 246 and 2 == 2)
L642 actions["次のページ"] > start → 276 > 246
L638 page[0] == start and actions["先頭へ"] == 2 → (276 == 276 and 2 == 2)
L642 actions["次のページ"] > start → 307 > 276
L638 page[0] == start and actions["先頭へ"] == 2 → (307 == 307 and 2 == 2)
L642 actions["次のページ"] > start → 337 > 307
L638 page[0] == start and actions["先頭へ"] == 2 → (337 == 337 and 2 == 2)
L642 actions["次のページ"] > start → 367 > 337
L638 page[0] == start and actions["先頭へ"] == 2 → (367 == 367 and 2 == 2)
L642 actions["次のページ"] > start → 397 > 367
L638 page[0] == start and actions["先頭へ"] == 2 → (397 == 397 and 2 == 2)
L642 actions["次のページ"] > start → 427 > 397
L638 page[0] == start and actions["先頭へ"] == 2 → (427 == 427 and 2 == 2)
L642 actions["次のページ"] > start → 457 > 427
L638 page[0] == start and actions["先頭へ"] == 2 → (457 == 457 and 2 == 2)
L642 actions["次のページ"] > start → 487 > 457
L638 page[0] == start and actions["先頭へ"] == 2 → (487 == 487 and 2 == 2)
L642 actions["次のページ"] > start → 517 > 487
L638 page[0] == start and actions["先頭へ"] == 2 → (517 == 517 and 2 == 2)
L642 actions["次のページ"] > start → 547 > 517
L638 page[0] == start and actions["先頭へ"] == 2 → (547 == 547 and 2 == 2)
L642 actions["次のページ"] > start → 577 > 547
L638 page[0] == start and actions["先頭へ"] == 2 → (577 == 577 and 2 == 2)
L642 actions["次のページ"] > start → 607 > 577
L638 page[0] == start and actions["先頭へ"] == 2 → (607 == 607 and 2 == 2)
L642 actions["次のページ"] > start → 637 > 607
L638 page[0] == start and actions["先頭へ"] == 2 → (637 == 637 and 2 == 2)
L642 actions["次のページ"] > start → 667 > 637
L638 page[0] == start and actions["先頭へ"] == 2 → (667 == 667 and 2 == 2)
L642 actions["次のページ"] > start → 697 > 667
L638 page[0] == start and actions["先頭へ"] == 2 → (697 == 697 and 2 == 2)
L642 actions["次のページ"] > start → 727 > 697
L638 page[0] == start and actions["先頭へ"] == 2 → (727 == 727 and 2 == 2)
L642 actions["次のページ"] > start → 757 > 727
L638 page[0] == start and actions["先頭へ"] == 2 → (757 == 757 and 2 == 2)
L642 actions["次のページ"] > start → 787 > 757
L638 page[0] == start and actions["先頭へ"] == 2 → (787 == 787 and 2 == 2)
L642 actions["次のページ"] > start → 817 > 787
L638 page[0] == start and actions["先頭へ"] == 2 → (817 == 817 and 2 == 2)
L642 actions["次のページ"] > start → 847 > 817
L638 page[0] == start and actions["先頭へ"] == 2 → (847 == 847 and 2 == 2)
L642 actions["次のページ"] > start → 877 > 847
L638 page[0] == start and actions["先頭へ"] == 2 → (877 == 877 and 2 == 2)
L642 actions["次のページ"] > start → 907 > 877
L638 page[0] == start and actions["先頭へ"] == 2 → (907 == 907 and 2 == 2)
L642 actions["次のページ"] > start → 937 > 907
L638 page[0] == start and actions["先頭へ"] == 2 → (937 == 937 and 2 == 2)
L642 actions["次のページ"] > start → 967 > 937
L638 page[0] == start and actions["先頭へ"] == 2 → (967 == 967 and 2 == 2)
L642 actions["次のページ"] > start → 997 > 967
L638 page[0] == start and actions["先頭へ"] == 2 → (997 == 997 and 2 == 2)
L644 seen == visible → [2, 3, 4, 5, 6, 7, ...] == [2, 3, 4, 5, 6, 7, ...]
```
