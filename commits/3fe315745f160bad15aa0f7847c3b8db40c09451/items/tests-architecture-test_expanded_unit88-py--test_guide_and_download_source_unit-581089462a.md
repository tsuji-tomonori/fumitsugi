# ブラウザー取得の限定再試行と案内観測範囲の実計測で、別資材・不正通信・未観測を成功から除く。

検査項目 `tests/architecture/test_expanded_unit88.py::test_guide_and_download_source_unit`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L6263 browser_download.requested_archive(label, url) → True
L6264 browser_download.requested_archive(
        shell, url.replace("chromium-linux", "chromium-headless-shell-linux")
    ) → True
L6267 browser_download.requested_archive(
        ffmpeg, "https://cdn.playwright.dev/builds/ffmpeg/1011/ffmpeg-linux.zip"
    ) → True
L6278 not browser_download.requested_archive(name, address) → not False
L6278 not browser_download.requested_archive(name, address) → not False
L6278 not browser_download.requested_archive(name, address) → not False
L6278 not browser_download.requested_archive(name, address) → not False
L6278 not browser_download.requested_archive(name, address) → not False
L6278 not browser_download.requested_archive(name, address) → not False
L6287 browser_download.network_error(error, url) → True
L6287 browser_download.network_error(error, url) → True
L6287 browser_download.network_error(error, url) → True
L6287 browser_download.network_error(error, url) → True
L6287 browser_download.network_error(error, url) → True
L6287 browser_download.network_error(error, url) → True
L6296 not browser_download.network_error(error, url) → not False
L6296 not browser_download.network_error(error, url) → not False
L6296 not browser_download.network_error(error, url) → not False
L6296 not browser_download.network_error(error, url) → not False
L6296 not browser_download.network_error(error, url) → not False
L6296 not browser_download.network_error(error, url) → not False
L6303 browser_download.retryable_download(failure) → True
L6304 browser_download.retryable_download(
        "\n".join((start, finished, f"Downloading {label} from {url}", error, final))
    ) → True
L6316 not browser_download.retryable_download(malformed) → not False
L6316 not browser_download.retryable_download(malformed) → not False
L6316 not browser_download.retryable_download(malformed) → not False
L6316 not browser_download.retryable_download(malformed) → not False
L6316 not browser_download.retryable_download(malformed) → not False
L6316 not browser_download.retryable_download(malformed) → not False
L6316 not browser_download.retryable_download(malformed) → not False
期待した例外 ValueError → Chromiumの取得コマンドが一致しません。
期待した例外 ValueError → Chromiumの取得コマンドが一致しません。
期待した例外 ValueError → Chromiumの取得コマンドが一致しません。
期待した例外 ValueError → Chromiumの取得コマンドが一致しません。
期待した例外 OSError → fixture-only
L6333 recorded["error"] == "OSError" and recorded["status"] == "取得失敗" and recorded["stage"] == "OS依存" → ('OSError' == 'OSError'
L6334 recorded["attempts"][0]["result"] == "実行失敗" and recorded["attempts"][0]["exit"] is None → ('\u5b9f\u884c\u5931\u6557' == '\u5b9f\u884c\u5931\u6557'
期待した例外 ValueError → 空の観測点は計測できません。
期待した例外 ValueError → Nodeの実行範囲記録が不正です。
期待した例外 ValueError → Nodeの実行範囲記録が不正です。
L6362 guide_range_probe.covered_sources(directory, root, [valid.name]) == {valid.name: [[(0, 6, 1, True)]]} → {'run.cjs': [...6, 1, True)]]} == {'run.cjs': [...6, 1, True)]]}
L6369 "登録観測点 2件／通常案内 2条件" in report and "| portal | 1 | 0 | 0 | 0 |" in report → ('登録観測点 2件／通常案内 2条件' in '[Node実行範囲の明細](guide-node-ranges.json)\nNodeの実行範囲。assert式の評価結果や業務条件の合否、ブラウザー内部、物理端末の保証とは区別します。\n登録観測点 2件／通常案内 2条件。次の表は... ---: | ---: |\n| portal | 1 | 0 | 0 | 0 |\n| intake | 0 | 0 | 0 | 1 |\n\n条件別内訳：全実行範囲あり 1件、一部実行範囲あり 0件、未実行範囲 0件、未計測 1件' and '| portal | 1 | 0 | 0 | 0 |' in '[Node実行範囲の明細](guide-node-ranges.json)\nNodeの実行範囲。assert式の評価結果や業務条件の合否、ブラウザー内部、物理端末の保証とは区別します。\n登録観
L6370 "未計測 1件" in report and "実行範囲だけの集計" in report → ('未計測 1件' in '[Node実行範囲の明細](guide-node-ranges.json)\nNodeの実行範囲。assert式の評価結果や業務条件の合否、ブラウザー内部、物理端末の保証とは区別します。\n登録観測点 2件／通常案内 2条件。次の表は... ---: | ---: |\n| portal | 1 | 0 | 0 | 0 |\n| intake | 0 | 0 | 0 | 1 |\n\n条件別内訳：全実行範囲あり 1件、一部実行範囲あり 0件、未実行範囲 0件、未計測 1件' and '実行範囲だけの集計' in '[Node実行範囲の明細](guide-node-ranges.json)\nNodeの実行範囲。assert式の評価結果や業務条件の合否、ブラウザー内部、物理端末の保証とは区別します。\n登録観測点 2件／通常案内 2条件。次の表は... ---: 
```
