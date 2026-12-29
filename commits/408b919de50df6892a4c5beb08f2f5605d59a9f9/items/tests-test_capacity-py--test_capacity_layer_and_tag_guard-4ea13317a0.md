# 実ZIPの展開量と関数当たりのレイヤー数を分け、用途タグ欠落・重複、境界超過と破損ZIPを拒否する。

検査項目 `tests/test_capacity.py::test_capacity_layer_and_tag_guard`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L19 record["account"]["status"] == "未取得" and record["observations"]["同時実行"] is None → ('\u672a\u53d6\u5f97' == '\u672a\u53d6\u5f97'
期待した例外 ValueError → バケットの管理用途タグが構築要素と一致しません。
期待した例外 ValueError → バケットの管理用途タグが構築要素と一致しません。
期待した例外 ValueError → 管理タグが重複しています。
期待した例外 ValueError → バケットの管理用途タグが構築要素と一致しません。
期待した例外 ValueError → Lambdaレイヤー参照が重複しています。
期待した例外 ValueError → 付属Lambdaレイヤー参照が重複または未確認です。
L59 measured["functions"]["Api"]["total"] == 3 + count * 5 → 13 == (3 + (2 * 5))
L59 measured["functions"]["Api"]["total"] == 3 + count * 5 → 18 == (3 + (3 * 5))
L59 measured["functions"]["Api"]["total"] == 3 + count * 5 → 23 == (3 + (4 * 5))
L67 count <= 5 → 4 <= 5
L68 checked["observations"]["最大付属レイヤー数"] == count → 4 == 4
L69 f"|最大付属レイヤー数|{count}|公式|5（関数当たりの固定上限）|{5 - count}|" in "\n".join(
                inventory(template, checked["limits"], checked["observations"])
            ) → '|最大付属レイヤー数|4|公式|5（関数当たりの固定上限）|1|' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|Api|Fumitsugi/ApiHandler/Resource ・ 文書・承認・認可API|...カウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/s3.html)|3・9997|未取得・未取得・未判定|'
L59 measured["functions"]["Api"]["total"] == 3 + count * 5 → 28 == (3 + (5 * 5))
L67 count <= 5 → 5 <= 5
L68 checked["observations"]["最大付属レイヤー数"] == count → 5 == 5
L69 f"|最大付属レイヤー数|{count}|公式|5（関数当たりの固定上限）|{5 - count}|" in "\n".join(
                inventory(template, checked["limits"], checked["observations"])
            ) → '|最大付属レイヤー数|5|公式|5（関数当たりの固定上限）|0|' in '\n## 構成要素と参照先\n\n|論理ID|構築パス・用途|種別|管理タグ|依存先|\n|---|---|---|---|---|\n|Api|Fumitsugi/ApiHandler/Resource ・ 文書・承認・認可API|...カウント（既定割当・調整可能） [2026-12-28T04:21:45+00:00](https://docs.aws.amazon.com/general/latest/gr/s3.html)|3・9997|未取得・未取得・未判定|'
L59 measured["functions"]["Api"]["total"] == 3 + count * 5 → 33 == (3 + (6 * 5))
L65 count == 6 and "レイヤー数" in str(exc) → (6 == 6 and 'レイヤー数' in '付属Lambdaレイヤー数が公式上限を超えています。')
期待した例外 ValueError → 配布資材にファイルがありません。
L81 unpacked_size(archive, "file") == 23 → 23 == 23
期待した例外 ValueError → 配布ZIPの上限または内容が不正です。
期待した例外 ValueError → 配布ZIPの参照先またはリンクが不正です。
```
