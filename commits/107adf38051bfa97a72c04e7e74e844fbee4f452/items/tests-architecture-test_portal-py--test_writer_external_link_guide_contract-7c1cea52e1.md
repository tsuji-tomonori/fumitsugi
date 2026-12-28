# 安全リンクを実際の執筆操作から同じ公開版へ保存し、案内の画面・役割・試験の欠落を拒否する。

検査項目 `tests/architecture/test_portal.py::test_writer_external_link_guide_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2791 entry.count('require("./flows/editor_external_link166.cjs")(browser,portal,captureOn)') == 1 → 1 == 1
L2792 "assert.deepEqual(writerLinks,[1280,390])" in entry → 'assert.deepEqual(writerLinks,[1280,390])' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L2793 all(
        marker in source
        for marker in (
            "[writer-link-reject-preserves]",
            "[writer-link-rich-raw]",
            "[writer-link-reloaded]",
            "[writer-link-publication]",
            "[writer-link-no-automatic-fetch]",
            'page.waitForEvent("dialog")',
            'activate(button("リンク"))',
            "await page.reload()",
        )
    ) → True
L2807 followups[shot] == ["執筆する人", "編集・承認", "#/workspace", "UI-053"] → ['執筆する人', '編集...ce', 'UI-053'] == ['執筆する人', '編集...ce', 'UI-053']
L2808 shot in manifest["user"]["UI-053"]["guide"] → '166-writer-link-reloaded-pc' in ['demo-rich-edit-pc', '100-rich-ime-cancel', '100-rich-structure-tools', '100-rich-table-row', '100-rich-raw-preserved', '166-writer-link-reloaded-pc', ...]
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-pc
L2807 followups[shot] == ["執筆する人", "編集・承認", "#/workspace", "UI-053"] → ['執筆する人', '編集...ce', 'UI-053'] == ['執筆する人', '編集...ce', 'UI-053']
L2808 shot in manifest["user"]["UI-053"]["guide"] → '166-writer-link-reloaded-mobile' in ['demo-rich-edit-pc', '100-rich-ime-cancel', '100-rich-structure-tools', '100-rich-table-row', '100-rich-raw-preserved', '166-writer-link-reloaded-pc', ...]
期待した例外 ValueError → 利用者操作の案内・画面・条件別追試が不足または不一致です。166-writer-link-reloaded-mobile
```
