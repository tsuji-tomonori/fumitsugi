# 各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。

検査項目 `tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L596 len(keys) == len(set(keys)) → 155 == 155
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-stopped-session' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(267296, 267342), match='guideCapture(first.page,"100-stopped-session",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-unconfirmed' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(488085, 488139), match='guideCapture(second,"100-profile-contact-unconfir>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-open' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(486179, 486226), match='guideCapture(second,"100-profile-contact-open",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-catalog-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(721876, 721921), match='guideCapture(page,"100-catalog-page-bounded",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-deadline-ambiguity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(216888, 216936), match='guideCapture(questions,"100-deadline-ambiguity",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-candidate-boundary' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(216075, 216123), match='guideCapture(questions,"100-candidate-boundary",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-fallback-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(214904, 214952), match='guideCapture(questions,"100-fallback-grounding",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-semantic-search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(213715, 213757), match='guideCapture(search,"100-semantic-search",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-descendant-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(223073, 223122), match='guideCapture(outside,"100-descendant-visibility",>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inherited-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(226090, 226136), match='guideCapture(pending,"100-inherited-approval",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-account-switch' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(102691, 102732), match='captureOn(secondTab,"100-account-switch",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-guide-index' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(111664, 111690), match='capture("100-guide-index",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-pagination-last' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(723036, 723076), match='guideCapture(page,"100-pagination-last",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-drawer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(955777, 955824), match='guideCapture(page,"100-reader-deadline-drawer",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-inline' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(961811, 961858), match='guideCapture(page,"100-reader-deadline-inline",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-midread' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(22365, 22407), match='guideCapture(viewer,"100-revoked-midread",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(23753, 23796), match='guideCapture(viewer,"100-revoked-citation",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-share-link' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(145213, 145238), match='capture("100-share-link",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(466176, 466214), match='guideCapture(page,"100-profile-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-public-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(146730, 146766), match='capture("100-public-question-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(808848, 808894), match='guideCapture(page,"100-reader-question-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(142408, 142438), match='capture("100-metadata-filter",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-cover-desktop' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(825041, 825079), match='guideCapture(page,"145-cover-desktop",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-reader-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(546535, 546575), match='guideCapture(state,"110-reader-current",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-nav-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(108270, 108296), match='capture("100-nav-current",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-attachment-unavailable' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(708534, 708581), match='guideCapture(page,"145-attachment-unavailable",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('109-notice-tab-read' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(553818, 553863), match='guideCapture(companion,"109-notice-tab-read",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-reader-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(507222, 507250), match='capture("94-reader-revoked",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-after-revocation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(507867, 507897), match='capture("94-after-revocation",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-notice-outsider' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(513190, 513219), match='capture("94-notice-outsider",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-current-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(504349, 504379), match='capture("94-current-citation",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(197828, 197866), match='guideCapture(page,"157-quote-list-pc",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(197700, 197742), match='guideCapture(page,"157-quote-list-mobile",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(198210, 198249), match='guideCapture(page,"157-quote-table-pc",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(198080, 198123), match='guideCapture(page,"157-quote-table-mobile",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(198565, 198608), match='guideCapture(page,"157-quote-ambiguous-pc",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(198427, 198474), match='guideCapture(page,"157-quote-ambiguous-mobile",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(198950, 198988), match='guideCapture(page,"157-quote-code-pc",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(198822, 198864), match='guideCapture(page,"157-quote-code-mobile",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(199346, 199390), match='guideCapture(page,"157-quote-blockquote-pc",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(199206, 199254), match='guideCapture(page,"157-quote-blockquote-mobile",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(199753, 199797), match='guideCapture(page,"157-quote-attachment-pc",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(199613, 199661), match='guideCapture(page,"157-quote-attachment-mobile",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(190756, 190801), match='guideCapture(page,"160-external-citation-pc",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(190618, 190667), match='guideCapture(page,"160-external-citation-mobile",>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-header-search-ime' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(111612, 111644), match='capture("145-header-search-ime",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-list-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(890774, 890808), match='capture("115-list-search-invalid",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-header-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(892308, 892344), match='capture("115-header-search-invalid",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-space-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(142031, 142058), match='capture("100-space-filter",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(106973, 106990), match='capture("search",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('question' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(146818, 146837), match='capture("question",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-answer-insufficient' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(508751, 508785), match='capture("100-answer-insufficient",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-pending' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(159432, 159457), match='capture("access-pending",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-access-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(159208, 159238), match='capture("94-access-withdrawn",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-favorites' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(168219, 168242), match='capture("94-favorites",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-notice-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(168996, 169023), match='capture("100-notice-retry",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-profile-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(170013, 170040), match='capture("94-profile-saved",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('inquiry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(162325, 162343), match='capture("inquiry",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(209604, 209651), match='guideCapture(page,"100-workspace-page-bounded",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-return' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(209933, 209979), match='guideCapture(page,"100-workspace-page-return",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-uncertain' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(675551, 675592), match='guideCapture(page,"100-create-uncertain",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-known-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(676726, 676769), match='guideCapture(page,"100-create-known-retry",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-recovery-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(681673, 681725), match='guideCapture(writePage,"100-create-recovery-denie>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-ime-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(853093, 853133), match='guideCapture(page,"100-rich-ime-cancel",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-structure-tools' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(854945, 854990), match='guideCapture(page,"100-rich-structure-tools",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-row' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(857289, 857328), match='guideCapture(page,"100-rich-table-row",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(182499, 182547), match='guideCapture(page,"166-writer-link-reloaded-pc",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(182352, 182404), match='guideCapture(page,"166-writer-link-reloaded-mobil>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-raw-preserved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(858788, 858831), match='guideCapture(page,"100-rich-raw-preserved",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-title-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(250497, 250535), match='capture(page,"115-rule-title-invalid",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-file-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(332355, 332394), match='capture(page,"115-editor-file-invalid",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-section-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(330899, 330941), match='capture(page,"115-editor-section-invalid",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-edit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(297732, 297769), match='captureOn(page,"105-graph-edit-1280",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-dictionary-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(218535, 218578), match='guideCapture(editor,"100-dictionary-scope",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-conditional-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(227750, 227795), match='guideCapture(edit,"100-conditional-approval",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-body-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(235998, 236044), match='guideCapture(editor,"100-revision-body-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-legacy-revision' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(235141, 235183), match='guideCapture(editor,"100-legacy-revision",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-changed-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(537767, 537805), match='guideCapture(page,"100-changed-scope",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-reason-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(649550, 649596), match='guideCapture(page,"100-revision-reason-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(46563, 46602), match='guideCapture(page,"100-intake-preview",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(44032, 44073), match='guideCapture(page,"100-intake-duplicate",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-missing' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(41376, 41415), match='guideCapture(page,"100-intake-missing",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-document-create-guard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(671304, 671350), match='guideCapture(page,"100-document-create-guard",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-personal-draft-byte-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(534579, 534629), match='guideCapture(page,"100-personal-draft-byte-limit">)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-title-validation-description' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(135410, 135453), match='capture("100-title-validation-description",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-change' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(845510, 845552), match='guideCapture(page,"100-rich-table-change",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-publish-confirm' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(140946, 140976), match='capture("100-publish-confirm",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-self-approval-blocked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(157632, 157668), match='capture("100-self-approval-blocked",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-paused' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(532157, 532200), match='guideCapture(page,"110-publication-paused",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-controls' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(531203, 531248), match='guideCapture(page,"110-publication-controls",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('demo-rich-edit-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(845932, 845970), match='guideCapture(page,"demo-rich-edit-pc",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-first-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(520803, 520832), match='capture("94-first-withdrawn",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-personal-files' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(511233, 511261), match='capture("94-personal-files",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-owner-published' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(517832, 517861), match='capture("94-owner-published",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-route-trial-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(354622, 354660), match='captureOn(page,"105-route-trial-1280",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-viewers' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(339409, 339446), match='capture(page,"115-selection-viewers",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-auto-values' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(339510, 339551), match='capture(page,"115-selection-auto-values",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(339612, 339650), match='capture(page,"115-selection-metadata",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('title' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(137809, 137825), match='capture("title",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(140090, 140108), match='capture("preview",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('notices' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(141698, 141716), match='capture("notices",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-pending-first' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(204990, 205038), match='guideCapture(page,"100-workspace-pending-first",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-graph-remaining-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(270563, 270612), match='guideCapture(page,"100-graph-remaining-approver",>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rights-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(245190, 245230), match='capture(page,"115-review-rights-denied",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-old-source-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(242033, 242077), match='capture(page,"115-review-old-source-denied",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-replay-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(886510, 886540), match='capture("115-replay-rejected",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(884053, 884083), match='capture("115-review-rejected",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-progress-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(301498, 301539), match='captureOn(page,"105-graph-progress-1280",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-access-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(302948, 302987), match='captureOn(page,"105-graph-access-1280",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reassigned-reviewer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(224939, 224989), match='guideCapture(reviewPage,"100-reassigned-reviewer">)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-field-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(222101, 222149), match='guideCapture(managerPage,"100-field-visibility",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-removed-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(238238, 238282), match='guideCapture(pending,"100-removed-approver",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(231198, 231241), match='guideCapture(stale,"100-revision-conflict",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-three-valued' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(888491, 888518), match='capture("100-three-valued",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-replayed-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(887253, 887286), match='capture("100-replayed-grounding",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-review-diff' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(768668, 768701), match='captureOn(page,"100-review-diff",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rule-discard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(877561, 877588), match='capture("100-rule-discard",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-return-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(481509, 481553), match='guideCapture(page,"100-access-return-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(163036, 163065), match='capture("100-access-revoked",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-task-board' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(166674, 166699), match='capture("100-task-board",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-leader-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(516531, 516560), match='capture("94-leader-conflict",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-return-reason-limit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(773092, 773138), match='captureOn(page,"145-return-reason-limit-1280",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-checks-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(879798, 879834), match='capture("115-rule-checks-duplicate",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-quote-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(883095, 883130), match='capture("115-review-quote-invalid",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(157899, 157918), match='capture("approval",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-vote' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(160417, 160439), match='capture("access-vote",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-rule-approved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(164698, 164725), match='capture("94-rule-approved",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metrics-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(210289, 210334), match='guideCapture(page,"100-metrics-page-bounded",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(791966, 792015), match='guideCapture(revoked.page,"100-activity-revoked",>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-org' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(789965, 790002), match='guideCapture(page,"100-activity-org",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-trace-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(323169, 323212), match='capture(page,"115-dashboard-trace-invalid",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-period-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(321890, 321934), match='capture(page,"115-dashboard-period-invalid",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-snapshot' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(589480, 589519), match='guideCapture(page,"100-audit-snapshot",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-usage-after-move' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(172583, 172628), match='captureOn(auditorPage,"100-usage-after-move",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-export' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(613866, 613903), match='guideCapture(page,"100-audit-export",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-self' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(789873, 789911), match='guideCapture(page,"100-activity-self",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-metadata-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(253256, 253290), match='capture(page,"115-metadata-retry",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-org-parent' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(308378, 308408), match='capture(page,"115-org-parent",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-suspension-impact' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(264576, 264622), match='guideCapture(operator,"100-suspension-impact",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-roster-identity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(123461, 123491), match='capture("100-roster-identity",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-bulletin-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(472201, 472240), match='guideCapture(page,"100-bulletin-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(738729, 738767), match='guideCapture(page,"100-inquiry-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-key-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(114039, 114072), match='capture("100-metadata-key-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-label-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(115083, 115118), match='capture("100-metadata-label-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-policy-order-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(154342, 154375), match='capture("100-policy-order-limit",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-group-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(496933, 496970), match='guideCapture(page,"100-group-cancel",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-org-destination-required' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(124996, 125035), match='capture("100-org-destination-required",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-role-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(129046, 129082), match='captureOn(roleTab,"94-role-revoked",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-transfer-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(522981, 523009), match='capture("94-transfer-saved",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-invite-accepted' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(905771, 905800), match='capture("94-invite-accepted",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-invite-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(900629, 900658), match='capture("115-invite-invalid",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-response' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(167138, 167169), match='capture("100-inquiry-response",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(116043, 116062), match='capture("metadata",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('group' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(122067, 122083), match='capture("group",'>)
L598 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('org-transfer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(127084, 127107), match='capture("org-transfer",'>)
L604 "監査用の開始日・終了日" in instruction → '監査用の開始日・終了日' in '開始日と終了日を指定して「文書横断で集計」を押します。監査記録は「所属組織の監査を出力」を開き、監査用の開始日・終了日と文書IDなどを指定して「監査記録を検索」を押します。検索結果を確認して「監査記録を出力」を押します。取得したaudit.jsonには同じ検索時点の許可範囲の全記録だけが含まれます。'
L605 instruction.index("「監査記録を検索」") < instruction.index("「監査記録を出力」") → 71 < 95
L606 "同じ検索時点" in instruction → '同じ検索時点' in '開始日と終了日を指定して「文書横断で集計」を押します。監査記録は「所属組織の監査を出力」を開き、監査用の開始日・終了日と文書IDなどを指定して「監査記録を検索」を押します。検索結果を確認して「監査記録を出力」を押します。取得したaudit.jsonには同じ検索時点の許可範囲の全記録だけが含まれます。'
L609 'require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn)' in portal → 'require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L610 helper.index('"監査記録を検索"') < helper.index('page.waitForEvent("download")') → 2287 < 2878
L611 all(
        marker in helper
        for marker in (
            "[usage-audit-search-required]",
            "[usage-audit-export-snapshot]",
            "[usage-audit-export-all-pages]",
            "[usage-audit-export-file]",
        )
    ) → True
```
