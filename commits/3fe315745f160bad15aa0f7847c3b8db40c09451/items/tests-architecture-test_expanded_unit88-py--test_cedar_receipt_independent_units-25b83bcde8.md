# Cedarとの比較用の全役割・段階・公開履歴のJUnit受領で属性欠落・拒否時更新・別版・二重計測を拒否する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_cedar_receipt_independent_units`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L6573 len(extracted) == 180 and {r["actor"] for r in extracted} == set(authorization_cases.ACTORS) → (180 == 180 and {'approver', ...er', 'reader'} == {'approver', ...er', 'reader'}
L6574 all(not r["allowed"] for r in extracted if r["operation"] == "unknown") → True
期待した例外 ValueError → 役割・段階の欠落
期待した例外 ValueError → HTTP判定の重複または欠落
期待した例外 ValueError → 役割・段階の欠落
期待した例外 ValueError → HTTP判定の重複または欠落
L6595 extract(path)["rows"] == original → [{'actor': 'a...se, ...}, ...] == [{'actor': 'a...se, ...}, ...]
期待した例外 ValueError → 追加認可のHTTP実測が一意ではありません。
期待した例外 ValueError → 追加認可のHTTP実測が一意ではありません。
L6595 extract(path)["rows"] == original → [{'actor': 'o...se, ...}, ...] == [{'actor': 'o...se, ...}, ...]
期待した例外 ValueError → 文書管理・失効のHTTP実測が一意ではありません。
期待した例外 ValueError → 文書管理・失効のHTTP実測が一意ではありません。
L6595 extract(path)["rows"] == original → [{'actor': 'o...ue, ...}, ...] == [{'actor': 'o...ue, ...}, ...]
期待した例外 ValueError → 残りHTTP実測が一意ではありません。
期待した例外 ValueError → 残りHTTP実測が一意ではありません。
L6595 extract(path)["rows"] == original → [{'actor': 'o...se, ...}, ...] == [{'actor': 'o...se, ...}, ...]
期待した例外 ValueError → 固定公開履歴の観測が欠落または重複しています。
期待した例外 ValueError → 固定公開履歴の観測が欠落または重複しています。
L6595 extract(path)["rows"] == original → [{'case': 'pu...se, ...}, ...] == [{'case': 'pu...se, ...}, ...]
期待した例外 ValueError → 並列認可の観測ケースが欠落または重複
期待した例外 ValueError → 並列認可の観測ケースが欠落または重複
L6595 extract(path)["rows"] == original → [{'case': 'be...00, ...}, ...] == [{'case': 'be...00, ...}, ...]
期待した例外 ValueError → Native認可ケースが欠落または重複
期待した例外 ValueError → Native認可ケースが欠落または重複
期待した例外 ValueError → 文書管理・失効の画面・操作・受入条件が一致しません。
期待した例外 ValueError → 拒否された操作の確定行が変化しています。
期待した例外 ValueError → 文書管理・失効の組織属性が不正です。
期待した例外 ValueError → 同一主体の確定属性が異なる実測を混ぜています。
期待した例外 ValueError → 文書管理・失効の閲覧付与属性が不足しています。
期待した例外 ValueError → Cedarの比較先が現行APIにありません。
期待した例外 ValueError → 残り認可の独立期待値・対象操作とHTTPが不一致です。
期待した例外 ValueError → 拒否時の確定行または外部副作用が変化しています。
期待した例外 ValueError → 監査検索票の取得元が不足しています。
期待した例外 ValueError → 残り認可の確定行記録が不一致です。
期待した例外 ValueError → 固定公開履歴の独立期待値と実HTTPが不一致です。
期待した例外 ValueError → 固定公開履歴の確定した版・公開監査・所属属性が不一致です。
期待した例外 ValueError → 固定公開履歴の監査以外の確定行または原本が変化しています。
期待した例外 ValueError → 固定公開履歴の監査以外の確定行または原本が変化しています。
期待した例外 ValueError → 固定公開履歴の監査以外の確定行または原本が変化しています。
期待した例外 ValueError → 固定公開履歴の観測ケースが欠落しています。
期待した例外 ValueError → 固定公開履歴の観測ケースが不明または重複しています。
期待した例外 ValueError → 並列認可ケースが欠落
期待した例外 ValueError → 並列認可ケースが不明または重複
期待した例外 ValueError → 並列認可の独立期待と実測が不一致
期待した例外 ValueError → 並列認可の確定属性が不足
期待した例外 ValueError → 並列認可の確定属性が不正
期待した例外 ValueError → 並列認可の条件属性が不正
期待した例外 ValueError → 並列認可の確定段階・資格属性が不正
期待した例外 ValueError → 並列認可の確定段階・資格属性が不正
期待した例外 ValueError → 並列認可の確定段階・資格属性が不正
期待した例外 ValueError → Native認可ケースが欠落
期待した例外 ValueError → Native認可ケースが不明または重複
期待した例外 ValueError → Native認可の独立期待・確定行が不一致
期待した例外 ValueError → Native認可の確定属性が不一致
期待した例外 ValueError → Native認可の付与属性が不足
期待した例外 ValueError → Native認可の別主体付与属性が混入
L6680 json.loads(Path("build/cedar-observations.json").read_text()) == extracted → [{'actor': 'a...: False}, ...] == [{'actor': 'a...: False}, ...]
L6689 json.loads(Path("build/cedar-" + name + ".json").read_text())["rows"] == rows → [{'actor': 'a...se, ...}, ...] == [{'actor': 'a...se, ...}, ...]
L6689 json.loads(Path("build/cedar-" + name + ".json").read_text())["rows"] == rows → [{'actor': 'o...se, ...}, ...] == [{'actor': 'o...se, ...}, ...]
L6689 json.loads(Path("build/cedar-" + name + ".json").read_text())["rows"] == rows → [{'actor': 'o...ue, ...}, ...] == [{'actor': 'o...ue, ...}, ...]
L6689 json.loads(Path("build/cedar-" + name + ".json").read_text())["rows"] == rows → [{'actor': 'o...se, ...}, ...] == [{'actor': 'o...se, ...}, ...]
L6689 json.loads(Path("build/cedar-" + name + ".json").read_text())["rows"] == rows → [{'case': 'pu...se, ...}, ...] == [{'case': 'pu...se, ...}, ...]
L6689 json.loads(Path("build/cedar-" + name + ".json").read_text())["rows"] == rows → [{'case': 'be...00, ...}, ...] == [{'case': 'be...00, ...}, ...]
```
