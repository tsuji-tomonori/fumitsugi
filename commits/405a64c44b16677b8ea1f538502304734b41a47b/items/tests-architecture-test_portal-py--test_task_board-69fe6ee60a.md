# 兼務者のタスク件数と最終ページが一致し、失効した閲覧承認に操作画面を出さない。

検査項目 `tests/architecture/test_portal.py::test_task_board`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2039 (
        elapsed("2026-01-01T00:00:00Z", datetime.fromisoformat("2026-01-02T10:02:00+09:00"))
        == "経過 1日 1時間 2分"
    ) → '\u7d4c\u904e...u9593 2\u5206' == '\u7d4c\u904e...u9593 2\u5206'
L2046 counts == {"すべて": 54, "問い合わせ": 52, "閲覧承認": 1, "公開承認": 1} → {'すべて': 54, '... 1, '公開承認': 1} == {'すべて': 54, '... 1, '公開承認': 1}
L2047 current == last > 1 and page[-1][1]["id"] == "51" → (6 > 1 and '51' == '51'
L2048 board_page([], [], [], "公開承認", 1)[0] == [] → [] == []
L2049 not access_detail_available("取消済み") → not False
L2050 not access_detail_available("再申請が必要") → not False
L2051 access_detail_available("承認待ち") → True
L2052 access_detail_available("承認済み") → True
```
