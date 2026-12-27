# 各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。

検査項目 `tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1083 len(keys) == len(set(keys)) → 159 == 159
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-stopped-session' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(319606, 319652), match='guideCapture(first.page,"100-stopped-session",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-unconfirmed' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(595428, 595482), match='guideCapture(second,"100-profile-contact-unconfir>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-open' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(593522, 593569), match='guideCapture(second,"100-profile-contact-open",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-catalog-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(829848, 829893), match='guideCapture(page,"100-catalog-page-bounded",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-deadline-ambiguity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(269198, 269246), match='guideCapture(questions,"100-deadline-ambiguity",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-candidate-boundary' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(268385, 268433), match='guideCapture(questions,"100-candidate-boundary",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-fallback-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(267214, 267262), match='guideCapture(questions,"100-fallback-grounding",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-semantic-search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(266025, 266067), match='guideCapture(search,"100-semantic-search",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-descendant-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(275383, 275432), match='guideCapture(outside,"100-descendant-visibility",>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inherited-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(278400, 278446), match='guideCapture(pending,"100-inherited-approval",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-account-switch' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(132129, 132170), match='captureOn(secondTab,"100-account-switch",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-guide-index' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(141102, 141128), match='capture("100-guide-index",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-pagination-last' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(831008, 831048), match='guideCapture(page,"100-pagination-last",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-drawer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1184945, 1184992), match='guideCapture(page,"100-reader-deadline-drawer",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-inline' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1198323, 1198370), match='guideCapture(page,"100-reader-deadline-inline",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-midread' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(37528, 37570), match='guideCapture(viewer,"100-revoked-midread",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(39452, 39500), match='guideCapture(staleViewer,"100-revoked-citation",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-share-link' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(174651, 174676), match='capture("100-share-link",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(573519, 573557), match='guideCapture(page,"100-profile-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-public-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(176168, 176204), match='capture("100-public-question-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(929845, 929891), match='guideCapture(page,"100-reader-question-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(171846, 171876), match='capture("100-metadata-filter",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-cover-desktop' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(946673, 946711), match='guideCapture(page,"145-cover-desktop",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-reader-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(654315, 654355), match='guideCapture(state,"110-reader-current",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-nav-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(137708, 137734), match='capture("100-nav-current",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-attachment-unavailable' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(816506, 816553), match='guideCapture(page,"145-attachment-unavailable",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('109-notice-tab-read' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(661598, 661643), match='guideCapture(companion,"109-notice-tab-read",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-reader-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(614565, 614593), match='capture("94-reader-revoked",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-after-revocation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(615210, 615240), match='capture("94-after-revocation",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-notice-outsider' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(620533, 620562), match='capture("94-notice-outsider",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-current-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(611692, 611722), match='capture("94-current-citation",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(250087, 250125), match='guideCapture(page,"157-quote-list-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(249959, 250001), match='guideCapture(page,"157-quote-list-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(250469, 250508), match='guideCapture(page,"157-quote-table-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(250339, 250382), match='guideCapture(page,"157-quote-table-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(250824, 250867), match='guideCapture(page,"157-quote-ambiguous-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(250686, 250733), match='guideCapture(page,"157-quote-ambiguous-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(251209, 251247), match='guideCapture(page,"157-quote-code-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(251081, 251123), match='guideCapture(page,"157-quote-code-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(251605, 251649), match='guideCapture(page,"157-quote-blockquote-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(251465, 251513), match='guideCapture(page,"157-quote-blockquote-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(252012, 252056), match='guideCapture(page,"157-quote-attachment-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(251872, 251920), match='guideCapture(page,"157-quote-attachment-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(240867, 240912), match='guideCapture(page,"160-external-citation-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(240729, 240778), match='guideCapture(page,"160-external-citation-mobile",>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-reader-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(219811, 219855), match='capture(page,"196-formatted-link-reader-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-reader-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(219702, 219750), match='capture(page,"196-formatted-link-reader-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-header-search-ime' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(141050, 141082), match='capture("145-header-search-ime",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-list-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1012406, 1012440), match='capture("115-list-search-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-header-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1013940, 1013976), match='capture("115-header-search-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-space-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(171469, 171496), match='capture("100-space-filter",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(136411, 136428), match='capture("search",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('question' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(176256, 176275), match='capture("question",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-answer-insufficient' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(616094, 616128), match='capture("100-answer-insufficient",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-pending' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(188870, 188895), match='capture("access-pending",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-access-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(188646, 188676), match='capture("94-access-withdrawn",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-favorites' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(197657, 197680), match='capture("94-favorites",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-notice-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(198434, 198461), match='capture("100-notice-retry",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-profile-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(199451, 199478), match='capture("94-profile-saved",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('inquiry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(191763, 191781), match='capture("inquiry",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(261914, 261961), match='guideCapture(page,"100-workspace-page-bounded",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-return' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(262243, 262289), match='guideCapture(page,"100-workspace-page-return",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-uncertain' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(783523, 783564), match='guideCapture(page,"100-create-uncertain",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-known-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(784698, 784741), match='guideCapture(page,"100-create-known-retry",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-recovery-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(789645, 789697), match='guideCapture(writePage,"100-create-recovery-denie>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-ime-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(974725, 974765), match='guideCapture(page,"100-rich-ime-cancel",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-structure-tools' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(976577, 976622), match='guideCapture(page,"100-rich-structure-tools",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-row' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(978921, 978960), match='guideCapture(page,"100-rich-table-row",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(232905, 232953), match='guideCapture(page,"166-writer-link-reloaded-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(232758, 232810), match='guideCapture(page,"166-writer-link-reloaded-mobil>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-writer-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(214604, 214650), match='capture(writer,"196-formatted-link-writer-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-writer-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(214492, 214542), match='capture(writer,"196-formatted-link-writer-mobile">)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-raw-preserved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(980420, 980463), match='guideCapture(page,"100-rich-raw-preserved",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-title-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(302807, 302845), match='capture(page,"115-rule-title-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-file-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(391575, 391614), match='capture(page,"115-editor-file-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-section-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(390119, 390161), match='capture(page,"115-editor-section-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-edit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(356952, 356989), match='captureOn(page,"105-graph-edit-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-dictionary-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(270845, 270888), match='guideCapture(editor,"100-dictionary-scope",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-conditional-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(280060, 280105), match='guideCapture(edit,"100-conditional-approval",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-body-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(288308, 288354), match='guideCapture(editor,"100-revision-body-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-legacy-revision' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(287451, 287493), match='guideCapture(editor,"100-legacy-revision",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-changed-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(645547, 645585), match='guideCapture(page,"100-changed-scope",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-reason-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(757522, 757568), match='guideCapture(page,"100-revision-reason-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(62594, 62633), match='guideCapture(page,"100-intake-preview",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(60063, 60104), match='guideCapture(page,"100-intake-duplicate",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-missing' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(57407, 57446), match='guideCapture(page,"100-intake-missing",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-document-create-guard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(779276, 779322), match='guideCapture(page,"100-document-create-guard",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-personal-draft-byte-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(642359, 642409), match='guideCapture(page,"100-personal-draft-byte-limit">)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-title-validation-description' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(164848, 164891), match='capture("100-title-validation-description",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-change' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(967142, 967184), match='guideCapture(page,"100-rich-table-change",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-publish-confirm' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(170384, 170414), match='capture("100-publish-confirm",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-self-approval-blocked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(187070, 187106), match='capture("100-self-approval-blocked",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-paused' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(639937, 639980), match='guideCapture(page,"110-publication-paused",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-controls' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(638983, 639028), match='guideCapture(page,"110-publication-controls",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('demo-rich-edit-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(967564, 967602), match='guideCapture(page,"demo-rich-edit-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-first-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(628146, 628175), match='capture("94-first-withdrawn",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-personal-files' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(618576, 618604), match='capture("94-personal-files",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-owner-published' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(625175, 625204), match='capture("94-owner-published",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-route-trial-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(413842, 413880), match='captureOn(page,"105-route-trial-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-viewers' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(398629, 398666), match='capture(page,"115-selection-viewers",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-auto-values' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(398730, 398771), match='capture(page,"115-selection-auto-values",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(398832, 398870), match='capture(page,"115-selection-metadata",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('title' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(167247, 167263), match='capture("title",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(169528, 169546), match='capture("preview",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('notices' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(171136, 171154), match='capture("notices",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-pending-first' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(257300, 257348), match='guideCapture(page,"100-workspace-pending-first",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-graph-remaining-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(322873, 322922), match='guideCapture(page,"100-graph-remaining-approver",>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rights-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(297500, 297540), match='capture(page,"115-review-rights-denied",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-old-source-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(294343, 294387), match='capture(page,"115-review-old-source-denied",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-replay-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1008142, 1008172), match='capture("115-replay-rejected",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1005685, 1005715), match='capture("115-review-rejected",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-progress-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(360718, 360759), match='captureOn(page,"105-graph-progress-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-access-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(362168, 362207), match='captureOn(page,"105-graph-access-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reassigned-reviewer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(277249, 277299), match='guideCapture(reviewPage,"100-reassigned-reviewer">)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-field-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(274411, 274459), match='guideCapture(managerPage,"100-field-visibility",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-removed-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(290548, 290592), match='guideCapture(pending,"100-removed-approver",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(283508, 283551), match='guideCapture(stale,"100-revision-conflict",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-three-valued' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1010123, 1010150), match='capture("100-three-valued",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-replayed-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1008885, 1008918), match='capture("100-replayed-grounding",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-review-diff' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(876640, 876673), match='captureOn(page,"100-review-diff",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rule-discard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(999193, 999220), match='capture("100-rule-discard",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-return-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(588852, 588896), match='guideCapture(page,"100-access-return-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(192474, 192503), match='capture("100-access-revoked",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-task-board' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(196112, 196137), match='capture("100-task-board",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-leader-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(623874, 623903), match='capture("94-leader-conflict",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-return-reason-limit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(881064, 881110), match='captureOn(page,"145-return-reason-limit-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-checks-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1001430, 1001466), match='capture("115-rule-checks-duplicate",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-quote-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1004727, 1004762), match='capture("115-review-quote-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(187337, 187356), match='capture("approval",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-vote' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(189855, 189877), match='capture("access-vote",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-rule-approved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(194136, 194163), match='capture("94-rule-approved",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metrics-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(262599, 262644), match='guideCapture(page,"100-metrics-page-bounded",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(899938, 899987), match='guideCapture(revoked.page,"100-activity-revoked",>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-org' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(897937, 897974), match='guideCapture(page,"100-activity-org",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-trace-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(382389, 382432), match='capture(page,"115-dashboard-trace-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-period-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(381110, 381154), match='capture(page,"115-dashboard-period-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-snapshot' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(697260, 697299), match='guideCapture(page,"100-audit-snapshot",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-usage-after-move' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(202089, 202134), match='captureOn(auditorPage,"100-usage-after-move",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-export' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(721646, 721683), match='guideCapture(page,"100-audit-export",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-self' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(897845, 897883), match='guideCapture(page,"100-activity-self",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-metadata-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(305566, 305600), match='capture(page,"115-metadata-retry",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-org-parent' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(367598, 367628), match='capture(page,"115-org-parent",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-suspension-impact' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(316886, 316932), match='guideCapture(operator,"100-suspension-impact",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-roster-identity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(152899, 152929), match='capture("100-roster-identity",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-bulletin-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(579544, 579583), match='guideCapture(page,"100-bulletin-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(846701, 846739), match='guideCapture(page,"100-inquiry-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-key-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(143477, 143510), match='capture("100-metadata-key-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-label-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(144521, 144556), match='capture("100-metadata-label-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-policy-order-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(183780, 183813), match='capture("100-policy-order-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-group-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(604276, 604313), match='guideCapture(page,"100-group-cancel",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-org-destination-required' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(154434, 154473), match='capture("100-org-destination-required",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-role-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(158484, 158520), match='captureOn(roleTab,"94-role-revoked",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-transfer-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(630673, 630701), match='capture("94-transfer-saved",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-invite-accepted' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1027403, 1027432), match='capture("94-invite-accepted",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-invite-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1022261, 1022290), match='capture("115-invite-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-response' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(196576, 196607), match='capture("100-inquiry-response",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(145481, 145500), match='capture("metadata",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('group' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(151505, 151521), match='capture("group",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('org-transfer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(156522, 156545), match='capture("org-transfer",'>)
L1091 "監査用の開始日・終了日" in instruction → '監査用の開始日・終了日' in '開始日と終了日を指定して「文書横断で集計」を押します。監査記録は「所属組織の監査を出力」を開き、監査用の開始日・終了日と文書IDなどを指定して「監査記録を検索」を押します。検索結果を確認して「監査記録を出力」を押します。取得したaudit.jsonには同じ検索時点の許可範囲の全記録だけが含まれます。'
L1092 instruction.index("「監査記録を検索」") < instruction.index("「監査記録を出力」") → 71 < 95
L1093 "同じ検索時点" in instruction → '同じ検索時点' in '開始日と終了日を指定して「文書横断で集計」を押します。監査記録は「所属組織の監査を出力」を開き、監査用の開始日・終了日と文書IDなどを指定して「監査記録を検索」を押します。検索結果を確認して「監査記録を出力」を押します。取得したaudit.jsonには同じ検索時点の許可範囲の全記録だけが含まれます。'
L1096 'require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn)' in portal → 'require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1097 helper.index('"監査記録を検索"') < helper.index('page.waitForEvent("download")') → 2287 < 2878
L1098 all(
        marker in helper
        for marker in (
            "[usage-audit-search-required]",
            "[usage-audit-export-snapshot]",
            "[usage-audit-export-all-pages]",
            "[usage-audit-export-file]",
        )
    ) → True
```
