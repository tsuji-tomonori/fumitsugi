# 開発規則・配備画像・隔離復元の証跡を実ファイル、同版の指紋と独立した欠測・改変例で検査する。

検査項目 `tests/architecture/test_expanded_unit88.py::test_assurance_image_recovery_independent_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L5543 report.count("DEV-") == len(assurance.RULES) → 12 == 12
L5544 "Leanの規程判定" in report and "有限モデルと実装再生" in report and "形式保証の対象外" in report → ('Leanの規程判定' in "# 開発規則と検証の範囲\n\n| ID | 範囲 | 目的 | 正負対照 | 実測 |\n|---|---|---|---|---|\n| DEV-001 | API・要求 | 公開操作と要件の対応を保つ | [QA-0](item... `uv run --locked --all-groups pytest -q 'tests/architecture/test_quality_gates.py::test_masked_http_trace[case]'`\n\n" and '有限モデルと実装再生' in "# 開発規則と検証の範囲\n\n| ID | 範囲 | 目的 | 正負対照 | 実測 |\n|---|---|---|---|---|\n| DEV-001 | API・要求 | 公開操作と要件の対応を保つ | [QA-0](item... `
L5545 "独立条件 QA-0" in report and "[case]" in report and "items/0.md" in report → ('独立条件 QA-0' in "# 開発規則と検証の範囲\n\n| ID | 範囲 | 目的 | 正負対照 | 実測 |\n|---|---|---|---|---|\n| DEV-001 | API・要求 | 公開操作と要件の対応を保つ | [QA-0](item... `uv run --locked --all-groups pytest -q 'tests/architecture/test_quality_gates.py::test_masked_http_trace[case]'`\n\n" and '[case]' in "# 開発規則と検証の範囲\n\n| ID | 範囲 | 目的 | 正負対照 | 実測 |\n|---|---|---|---|---|\n| DEV-001 | API・要求 | 公開操作と要件の対応を保つ | [QA-0](item... `uv r
期待した例外 ValueError → 開発規則が未実行または未達: QA-0
期待した例外 ValueError → 開発規則が未実行または未達: QA-0
期待した例外 ValueError → 規則の参照不正: DEV-001
期待した例外 ValueError → 規則の参照不正: DEV-001
期待した例外 ValueError → 規則の参照不正: DEV-001
期待した例外 ValueError → 受入条件の掲載漏れです。
期待した例外 ValueError → 規則と理由のない抑止: 1
期待した例外 ValueError → 手順の画像が不足しているか、余分な画像があります。
期待した例外 ValueError → 手順の画像が不足しているか、余分な画像があります。
期待した例外 ValueError → 手順・テーマ・枠の異なる画像が重複しています。
期待した例外 ValueError → 原画と赤枠の画像寸法が一致しません。one-light-original.png: (9, 8) != (10, 8)
期待した例外 ValueError → PNG形式ではありません: one-light-marked.png
期待した例外 ValueError → PNG形式ではありません: one-light-marked.png
期待した例外 ValueError → PNG形式ではありません: one-light-marked.png
期待した例外 ValueError → PNG形式の画像寸法が不正です: one-light-marked.png
期待した例外 ValueError → 実画面の画像がありません。one-light-marked.png
L5603 guide_images.manifest(directory) == expected → {'one-light-m...cca243c96feb'} == {'one-light-o...6179850460b1'}
期待した例外 ValueError → 手順の画像が不足しているか、余分な画像があります。
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5635 guide_images.verify_public(directory, "https://example.invalid/", sha) == {
        "sha": sha,
        "images": expected,
    } → {'sha': 'ffff...ca243c96feb'}} == {'sha': 'ffff...179850460b1'}}
L5639 set(observed) == names → {'one-light-m...original.png'} == {'one-light-m...original.png'}
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
期待した例外 ValueError → 配備画像が一致しません: one-light-marked.png
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
期待した例外 ValueError → 配備画像が一致しません: one-light-marked.png
L5661 {p.name: sha256(p.read_bytes()).hexdigest() for p in destination.iterdir()} == expected → {'145-return-...c08c14c', ...} == {'100-access-...b50e9ee', ...}
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5624 (
            timeout == 25
            and url.startswith("https://example.invalid/guide-images/")
            and url.endswith(f"?sha={sha}")
        ) → (25 == 25 and True and True)
L5666 json.loads(capsys.readouterr().out) == {"sha": sha, "images": expected} → {'images': {'...ffffffffffff'} == {'sha': 'ffff...50e9ee', ...}}
L5705 source["sha"] in rendered and "合成RPO" in rendered and "本番のRPO・RTOは未確定" in rendered → ('c50bfd653ac477b50b61c669a58daf3d5205d640' in '#### 隔離復旧の局所実測（OPS-050）\n- 対象コミット：`c50bfd653ac477b50b61c669a58daf3d5205d640`、合成構成/復元点指紋：`bbbbbbbbbbbbbbbbbbbbbbbbbbbb...で照合、失効後の全拒否で物理DB・本文原本を変更しない\n- 実演習未実施：AWS IAM実行、DSQL実機、S3実機、SQS実機、実災害時の独立した失効台帳・RPO/RTO\n- 本番のRPO・RTOは未確定。合成結果から推定しない。' and '合成RPO' in '#### 隔離復旧の局所実測（OPS-050）\n- 対象コミット：`c50bfd653ac477b50b61c669a58daf3d5205d640`、合成構成/復元点指紋：`bbbbbbb
L5706 recovery_evidence.render({}, "other") == [] → [] == []
期待した例外 ValueError → 隔離復旧の証跡が別の受入条件に登録されています。
期待した例外 ValueError → 隔離復旧の実測証跡が欠落または重複しています。
期待した例外 ValueError → 隔離復旧の実測証跡が欠落または重複しています。
期待した例外 ValueError → 隔離復旧の検査式が未実行です。
期待した例外 ValueError → 復旧の単調時計とRPO/RTOが不一致です。
期待した例外 ValueError → 復元と構成を照合する検査式がありません。
```
