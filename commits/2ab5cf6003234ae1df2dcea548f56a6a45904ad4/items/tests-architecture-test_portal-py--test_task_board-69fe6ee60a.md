# 兼務者の問い合わせ・閲覧承認・公開承認の件数と絞り込んだ最終ページが一致する。

検査項目 `tests/architecture/test_portal.py::test_task_board`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L188 (
        elapsed("2026-01-01T00:00:00Z", datetime.fromisoformat("2026-01-02T10:02:00+09:00"))
        == "経過 1日 1時間 2分"
    ) → '\u7d4c\u904e...u9593 2\u5206' == '\u7d4c\u904e...u9593 2\u5206'
L195 counts == {"すべて": 54, "問い合わせ": 52, "閲覧承認": 1, "公開承認": 1} → {'すべて': 54, '... 1, '公開承認': 1} == {'すべて': 54, '... 1, '公開承認': 1}
L196 current == last > 1 and page[-1][1]["id"] == "51" → (6 > 1 and '51' == '51'
L197 board_page([], [], [], "公開承認", 1)[0] == [] → [] == []
```
