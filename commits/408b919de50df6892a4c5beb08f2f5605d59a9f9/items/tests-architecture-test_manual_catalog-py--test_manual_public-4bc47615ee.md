# 配備した画面の操作案内を再生成し、古い手順、違う配布物とHTMLへのフォールバックを拒否する。

検査項目 `tests/architecture/test_manual_catalog.py::test_manual_public`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L87 built["routes"]["操作ガイド"] == "guide" → 'guide' == 'guide'
L107 receipt["sha"] == sha and receipt["articles"] == len(built["articles"]) → ('555555555555...5555555555555' == '555555555555...5555555555555'
L108 receipt["routes"] == len(built["routes"]) and receipt["isolated"] == len(built["isolated"]) → (11 == 11 and 65 == 65)
L109 calls == [("https://example.invalid/manual.json?sha=" + sha, 25)] → [('https://ex...5555555', 25)] == [('https://ex...5555555', 25)]
期待した例外 ValueError → 配備した操作案内と同じ版の正本が一致しません。
期待した例外 ValueError → 配備した操作案内と同じ版の正本が一致しません。
期待した例外 ValueError → 操作案内が現在の受入・追試と異なります。
L117 (
        'python -m packages.tools.ci.manual_catalog packages/frontend/dist --portal "$portal" --sha "$GITHUB_SHA"'
        in Path(".github/workflows/deploy.yml").read_text()
    ) → 'python -m packages.tools.ci.manual_catalog packages/frontend/dist --portal "$portal" --sha "$GITHUB_SHA"' in 'name: Deploy to AWS\n\non:\n  push:\n    branches: [main]\n  workflow_dispatch:\n\npermissions: {}\n\njobs:\n  verify...・終了済み障害を照合\n        env:\n          GH_TOKEN: ${{ github.token }}\n        run: python -m packages.tools.ci.incident\n'
L121 'await require("./flows/articles421.cjs")(page,role)' in Path("tests/e2e/guide_check.cjs").read_text() → 'await require("./flows/articles421.cjs")(page,role)' in 'const fs=require("node:fs");\nconst assert=require("node:assert/strict");\nconst pngSignature=Buffer.from([137,80,78,...uideIds.length);\n  }finally{await browser.close();}\n})().catch(error=>{console.error(error);process.exitCode=1;});\n'
L123 all(
        name in check
        for name in [
            "[manual-screen-permissions]",
            "[manual-search-restored]",
            "page.goBack()",
            "page.keyboard.press",
            "390,1280",
            "/settings",
        ]
    ) → True
```
