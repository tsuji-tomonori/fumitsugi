# 初回登録から廃止・復元不能版をまたぐ固定IDの再利用を拒否し、同名検査や重複IDの誤帰属を防ぐ。

検査項目 `tests/architecture/test_history_impact.py::test_history_condition_identity_lifetime`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1139 "既知の固定ID 2 件" in (out / "history.md").read_text() → '既知の固定ID 2 件' in '# 要件変更の履歴\n\n各版の第一親との差分。比較できない版は変更を推測しない。Gitの件名は出典を示すもので、要件の変更理由ではない。\n要求の目的・利用者・用語・前提・公開操作、およびテストが静的に参照する同モジュールの定義、共...p\n\n第一親を復元できず比較不能\n\n変更理由：Gitに明記なし（件名のみ）\n\n実装・資材影響：当時の固定IDまたは第一親の比較不能\n- 静的変更 0 件、影響候補 0 条件、未追跡 0 件、復元不能 0 ファイル。\n\n'
L1140 [r["sha"] for r in rows] == [initial, gap, recovered] → ['dfad874364c...21ad52302e39'] == ['dfad874364c...21ad52302e39']
L1141 rows[1]["status"] == "旧形式を復元できず" → '\u65e7\u5f62...7\u304d\u305a' == '\u65e7\u5f62...7\u304d\u305a'
L1142 rows[2]["status"] == "第一親を復元できず比較不能" → '\u7b2c\u4e00...3\u4e0d\u80fd' == '\u7b2c\u4e00...3\u4e0d\u80fd'
L1143 rows[2]["recorded_reason"]["status"] == "Gitに明記なし（件名のみ）" → 'Git\u306b\u6...e\u307f\uff09' == 'Git\u306b\u6...e\u307f\uff09'
L1151 json.loads(prior)[-1]["changes"] == [["QA-001", "廃止", "tests/test_original.py::test_save"]] → [['QA-001', '...::test_save']] == [['QA-001', '...::test_save']]
期待した例外 ValueError → 過去の固定ID再利用: QA-001
L1161 (out / "history.json").read_bytes() == prior → b'[\n  {\n   ...  }\n  }\n]\n' == b'[\n  {\n   ...  }\n  }\n]\n'
期待した例外 ValueError → 過去の固定ID再利用: QA-001
L1161 (out / "history.json").read_bytes() == prior → b'[\n  {\n   ...  }\n  }\n]\n' == b'[\n  {\n   ...  }\n  }\n]\n'
期待した例外 ValueError → 過去の固定ID再利用: QA-001
L1174 (out / "history.json").read_bytes() == prior → b'[\n  {\n   ...  }\n  }\n]\n' == b'[\n  {\n   ...  }\n  }\n]\n'
L1181 points["QA-001"][1] == "当時の検査先不明::test_save" → '\u5f53\u6642...0e::test_save' == '\u5f53\u6642...0e::test_save'
L1182 points["QA-002"][1] == "tests/test_original.py::test_unique" → 'tests/test_o...::test_unique' == 'tests/test_o...::test_unique'
L1183 "test_save" not in test_fingerprints(
        {
            "tests/test_a.py": "def test_save(): return 1",
            "tests/test_b.py": "def test_save(): return 2",
        },
        load=module,
    ) → 'test_save' not in {}
期待した例外 ValueError → 当時の固定IDが重複しています: QA-001
L1200 catalog_blob(blob) is None → None is None
期待した例外 ValueError → 過去の固定ID再利用: QA-010
```
