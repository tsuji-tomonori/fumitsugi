# ピボットの型付き階層別集計値・根拠明細・総計比と原本不変を照合する。

検査項目 `tests/test_spreadsheet_pivot.py::test_pivot_typed_hierarchy_totals_and_ratios`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L37 [line[0]["value"] for line in result["matrix"]] == ["営業", "総務", "総計"] → ['営業', '総務', '総計'] == ['営業', '総務', '総計']
L48 p.label(typed) == literal → '\u7dcf\u8a08' == '\u7dcf\u8a08'
L49 p.label((("text", literal),)) == f"「{literal}」" → '\u300c\u7dcf\u8a08\u300d' == '\u300c\u7dcf\u8a08\u300d'
L48 p.label(typed) == literal → '\u7a7a\u6b04' == '\u7a7a\u6b04'
L49 p.label((("text", literal),)) == f"「{literal}」" → '\u300c\u7a7a\u6b04\u300d' == '\u300c\u7a7a\u6b04\u300d'
L48 p.label(typed) == literal → '\u771f' == '\u771f'
L49 p.label((("text", literal),)) == f"「{literal}」" → '\u300c\u771f\u300d' == '\u300c\u771f\u300d'
L48 p.label(typed) == literal → '\u507d' == '\u507d'
L49 p.label((("text", literal),)) == f"「{literal}」" → '\u300c\u507d\u300d' == '\u300c\u507d\u300d'
L48 p.label(typed) == literal → '\u6570\u5024 1' == '\u6570\u5024 1'
L49 p.label((("text", literal),)) == f"「{literal}」" → '\u300c\u6570\u5024 1\u300d' == '\u300c\u6570\u5024 1\u300d'
L48 p.label(typed) == literal → '\u5e74\u6708 2024-01' == '\u5e74\u6708 2024-01'
L49 p.label((("text", literal),)) == f"「{literal}」" → '\u300c\u5e74...2024-01\u300d' == '\u300c\u5e74...2024-01\u300d'
L48 p.label(typed) == literal → '\u30a8\u30e9\u30fc #REF!' == '\u30a8\u30e9\u30fc #REF!'
L49 p.label((("text", literal),)) == f"「{literal}」" → '\u300c\u30a8...c #REF!\u300d' == '\u300c\u30a8...c #REF!\u300d'
L48 p.label(typed) == literal → '\u55b6\u696d / A' == '\u55b6\u696d / A'
L49 p.label((("text", literal),)) == f"「{literal}」" → '\u300c\u55b6\u696d / A\u300d' == '\u300c\u55b6\u696d / A\u300d'
L50 p.label((("text", "営業 小計"),)) == "「営業 小計」" → '\u300c\u55b6...f\u8a08\u300d' == '\u300c\u55b6...f\u8a08\u300d'
L51 p.label((("error", "#REF!"),), stored=True) == "エラー:#REF!" → '\u30a8\u30e9\u30fc:#REF!' == '\u30a8\u30e9\u30fc:#REF!'
L52 [v["value"] for v in result["matrix"][0][1:]] == [3500, 2, 1750] → [3500, 2, 1750] == [3500, 2, 1750]
L53 result["matrix"][0][1]["rows"] == [g.sheet["rows"][i]["id"] for i in (1, 3)] → ['r2', 'r4'] == ['r2', 'r4']
L54 result["matrix"][-1][1]["value"] == 6500 → 6500 == 6500
L61 any("2024-01" in name for name in result["headers"]) → True
L62 any("小計" in row[0]["value"] for row in result["matrix"]) → True
L63 result["matrix"][-1][-1]["value"] == 1 → 1.0 == 1
L64 result["matrix"][-1][-1]["ratio"] → True
L66 len(p.compute(g.sheet, cfg)["matrix"]) == 1 → 1 == 1
L67 g.sheet == before → {'id': 'sheet...'}, ...], ...} == {'id': 'sheet...'}, ...], ...}
```
