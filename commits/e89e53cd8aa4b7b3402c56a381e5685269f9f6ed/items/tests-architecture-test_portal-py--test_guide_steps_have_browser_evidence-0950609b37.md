# 各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。

検査項目 `tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L98 len(keys) == len(set(keys)) → 11 == 11
L100 key in screens and f'capture("{key}",' in script → ('search' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("search",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close
L100 key in screens and f'capture("{key}",' in script → ('question' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("question",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.c
L100 key in screens and f'capture("{key}",' in script → ('access-pending' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("access-pending",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    awa
L100 key in screens and f'capture("{key}",' in script → ('inquiry' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("inquiry",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.clo
L100 key in screens and f'capture("{key}",' in script → ('title' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("title",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close()
L100 key in screens and f'capture("{key}",' in script → ('preview' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("preview",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.clo
L100 key in screens and f'capture("{key}",' in script → ('notices' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("notices",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.clo
L100 key in screens and f'capture("{key}",' in script → ('approval' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("approval",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.c
L100 key in screens and f'capture("{key}",' in script → ('access-vote' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("access-vote",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await bro
L100 key in screens and f'capture("{key}",' in script → ('metadata' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("metadata",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.c
L100 key in screens and f'capture("{key}",' in script → ('group' in {'metadata': '管理者が業務分類の公開範囲を保存すると設定一覧に反映される。', 'access-pending': '閲覧申請者は承認待ちの段階と担当を確認できる。', 'access-approved': '承認後の閲覧申請には承認担当と処理者が表示される。', 'publication-list': '執筆者は編集一覧で改訂版の承認段階数と現在の担当を確認できる。', ...} and 'capture("group",' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close()
```
