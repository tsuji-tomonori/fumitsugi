# 全明暗の案内原画・赤枠は対象の外周に新たな不透明赤画素がある場合だけ採用し、別部位の変化・既存赤色・透明色・寸法不一致を拒否する。管理数式結合の4操作も両幅の実画像定義に結ぶ。

検査項目 `tests/architecture/test_portal.py::test_guide_target_red_pixels`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L3008 ids <= set(row["images"]) → {'native-merge-formula-cancel', 'native-merge-formula-cancel-320', 'native-merge-formula-confirm', 'native-merge-formula-confirm-320', 'native-merge-formula-recalculated', 'native-merge-formula-recalculated-320', ...} <= {'native-merge-confirm', 'native-merge-confirm-320', 'native-merge-formula-cancel', 'native-merge-formula-cancel-320', 'native-merge-formula-confirm', 'native-merge-formula-confir
L3009 {
        f"{image}-{mode}-{kind}.png"
        for image in ids
        for mode in ("light", "dark")
        for kind in ("original", "marked")
    } <= names() → {'native-merge-formula-cancel-320-dark-marked.png', 'native-merge-formula-cancel-320-dark-original.png', 'native-merge...ght-original.png', 'native-merge-formula-cancel-dark-marked.png', 'native-merge-formula-cancel-dark-original.png', ...} <= {'emphasis-convert-1280-dark-marked.png', 'emphasis-convert-1280-dark-original.png', 'emphasis-convert-1280-light-mark...onvert-1280-light-original.png', 'e
```
