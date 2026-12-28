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
        ) → ('100-stopped-session' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(321547, 321593), match='guideCapture(first.page,"100-stopped-session",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-unconfirmed' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(597369, 597423), match='guideCapture(second,"100-profile-contact-unconfir>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-open' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(595463, 595510), match='guideCapture(second,"100-profile-contact-open",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-catalog-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(831789, 831834), match='guideCapture(page,"100-catalog-page-bounded",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-deadline-ambiguity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(271139, 271187), match='guideCapture(questions,"100-deadline-ambiguity",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-candidate-boundary' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(270326, 270374), match='guideCapture(questions,"100-candidate-boundary",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-fallback-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(269155, 269203), match='guideCapture(questions,"100-fallback-grounding",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-semantic-search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(267966, 268008), match='guideCapture(search,"100-semantic-search",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-descendant-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(277324, 277373), match='guideCapture(outside,"100-descendant-visibility",>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inherited-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(280341, 280387), match='guideCapture(pending,"100-inherited-approval",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-account-switch' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(134070, 134111), match='captureOn(secondTab,"100-account-switch",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-guide-index' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(143043, 143069), match='capture("100-guide-index",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-pagination-last' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(832949, 832989), match='guideCapture(page,"100-pagination-last",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-drawer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1188827, 1188874), match='guideCapture(page,"100-reader-deadline-drawer",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-inline' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1202205, 1202252), match='guideCapture(page,"100-reader-deadline-inline",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-midread' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(39469, 39511), match='guideCapture(viewer,"100-revoked-midread",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(41393, 41441), match='guideCapture(staleViewer,"100-revoked-citation",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-share-link' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(176592, 176617), match='capture("100-share-link",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(575460, 575498), match='guideCapture(page,"100-profile-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-public-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(178109, 178145), match='capture("100-public-question-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(931786, 931832), match='guideCapture(page,"100-reader-question-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(173787, 173817), match='capture("100-metadata-filter",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-cover-desktop' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(948614, 948652), match='guideCapture(page,"145-cover-desktop",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-reader-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(656256, 656296), match='guideCapture(state,"110-reader-current",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-nav-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(139649, 139675), match='capture("100-nav-current",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-attachment-unavailable' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(818447, 818494), match='guideCapture(page,"145-attachment-unavailable",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('109-notice-tab-read' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(663539, 663584), match='guideCapture(companion,"109-notice-tab-read",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-reader-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(616506, 616534), match='capture("94-reader-revoked",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-after-revocation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(617151, 617181), match='capture("94-after-revocation",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-notice-outsider' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(622474, 622503), match='capture("94-notice-outsider",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-current-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(613633, 613663), match='capture("94-current-citation",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(252028, 252066), match='guideCapture(page,"157-quote-list-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(251900, 251942), match='guideCapture(page,"157-quote-list-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(252410, 252449), match='guideCapture(page,"157-quote-table-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(252280, 252323), match='guideCapture(page,"157-quote-table-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(252765, 252808), match='guideCapture(page,"157-quote-ambiguous-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(252627, 252674), match='guideCapture(page,"157-quote-ambiguous-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(253150, 253188), match='guideCapture(page,"157-quote-code-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(253022, 253064), match='guideCapture(page,"157-quote-code-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(253546, 253590), match='guideCapture(page,"157-quote-blockquote-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(253406, 253454), match='guideCapture(page,"157-quote-blockquote-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(253953, 253997), match='guideCapture(page,"157-quote-attachment-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(253813, 253861), match='guideCapture(page,"157-quote-attachment-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(242808, 242853), match='guideCapture(page,"160-external-citation-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(242670, 242719), match='guideCapture(page,"160-external-citation-mobile",>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-reader-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(221752, 221796), match='capture(page,"196-formatted-link-reader-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-reader-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(221643, 221691), match='capture(page,"196-formatted-link-reader-mobile",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-header-search-ime' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(142991, 143023), match='capture("145-header-search-ime",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-list-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1014347, 1014381), match='capture("115-list-search-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-header-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1015881, 1015917), match='capture("115-header-search-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-space-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(173410, 173437), match='capture("100-space-filter",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(138352, 138369), match='capture("search",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('question' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(178197, 178216), match='capture("question",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-answer-insufficient' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(618035, 618069), match='capture("100-answer-insufficient",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-pending' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(190811, 190836), match='capture("access-pending",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-access-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(190587, 190617), match='capture("94-access-withdrawn",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-favorites' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(199598, 199621), match='capture("94-favorites",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-notice-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(200375, 200402), match='capture("100-notice-retry",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-profile-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(201392, 201419), match='capture("94-profile-saved",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('inquiry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(193704, 193722), match='capture("inquiry",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(263855, 263902), match='guideCapture(page,"100-workspace-page-bounded",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-return' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(264184, 264230), match='guideCapture(page,"100-workspace-page-return",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-uncertain' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(785464, 785505), match='guideCapture(page,"100-create-uncertain",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-known-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(786639, 786682), match='guideCapture(page,"100-create-known-retry",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-recovery-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(791586, 791638), match='guideCapture(writePage,"100-create-recovery-denie>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-ime-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(976666, 976706), match='guideCapture(page,"100-rich-ime-cancel",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-structure-tools' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(978518, 978563), match='guideCapture(page,"100-rich-structure-tools",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-row' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(980862, 980901), match='guideCapture(page,"100-rich-table-row",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(234846, 234894), match='guideCapture(page,"166-writer-link-reloaded-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(234699, 234751), match='guideCapture(page,"166-writer-link-reloaded-mobil>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-writer-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(216545, 216591), match='capture(writer,"196-formatted-link-writer-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-writer-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(216433, 216483), match='capture(writer,"196-formatted-link-writer-mobile">)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-raw-preserved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(982361, 982404), match='guideCapture(page,"100-rich-raw-preserved",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-title-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(304748, 304786), match='capture(page,"115-rule-title-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-file-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(393516, 393555), match='capture(page,"115-editor-file-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-section-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(392060, 392102), match='capture(page,"115-editor-section-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-edit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(358893, 358930), match='captureOn(page,"105-graph-edit-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-dictionary-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(272786, 272829), match='guideCapture(editor,"100-dictionary-scope",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-conditional-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(282001, 282046), match='guideCapture(edit,"100-conditional-approval",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-body-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(290249, 290295), match='guideCapture(editor,"100-revision-body-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-legacy-revision' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(289392, 289434), match='guideCapture(editor,"100-legacy-revision",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-changed-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(647488, 647526), match='guideCapture(page,"100-changed-scope",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-reason-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(759463, 759509), match='guideCapture(page,"100-revision-reason-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(64535, 64574), match='guideCapture(page,"100-intake-preview",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(62004, 62045), match='guideCapture(page,"100-intake-duplicate",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-missing' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(59348, 59387), match='guideCapture(page,"100-intake-missing",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-document-create-guard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(781217, 781263), match='guideCapture(page,"100-document-create-guard",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-personal-draft-byte-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(644300, 644350), match='guideCapture(page,"100-personal-draft-byte-limit">)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-title-validation-description' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(166789, 166832), match='capture("100-title-validation-description",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-change' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(969083, 969125), match='guideCapture(page,"100-rich-table-change",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-publish-confirm' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(172325, 172355), match='capture("100-publish-confirm",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-self-approval-blocked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(189011, 189047), match='capture("100-self-approval-blocked",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-paused' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(641878, 641921), match='guideCapture(page,"110-publication-paused",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-controls' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(640924, 640969), match='guideCapture(page,"110-publication-controls",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('demo-rich-edit-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(969505, 969543), match='guideCapture(page,"demo-rich-edit-pc",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-first-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(630087, 630116), match='capture("94-first-withdrawn",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-personal-files' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(620517, 620545), match='capture("94-personal-files",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-owner-published' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(627116, 627145), match='capture("94-owner-published",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-route-trial-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(415783, 415821), match='captureOn(page,"105-route-trial-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-viewers' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(400570, 400607), match='capture(page,"115-selection-viewers",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-auto-values' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(400671, 400712), match='capture(page,"115-selection-auto-values",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(400773, 400811), match='capture(page,"115-selection-metadata",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('title' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(169188, 169204), match='capture("title",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(171469, 171487), match='capture("preview",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('notices' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(173077, 173095), match='capture("notices",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-pending-first' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(259241, 259289), match='guideCapture(page,"100-workspace-pending-first",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-graph-remaining-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(324814, 324863), match='guideCapture(page,"100-graph-remaining-approver",>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rights-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(299441, 299481), match='capture(page,"115-review-rights-denied",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-old-source-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(296284, 296328), match='capture(page,"115-review-old-source-denied",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-replay-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1010083, 1010113), match='capture("115-replay-rejected",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1007626, 1007656), match='capture("115-review-rejected",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-progress-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(362659, 362700), match='captureOn(page,"105-graph-progress-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-access-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(364109, 364148), match='captureOn(page,"105-graph-access-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reassigned-reviewer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(279190, 279240), match='guideCapture(reviewPage,"100-reassigned-reviewer">)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-field-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(276352, 276400), match='guideCapture(managerPage,"100-field-visibility",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-removed-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(292489, 292533), match='guideCapture(pending,"100-removed-approver",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(285449, 285492), match='guideCapture(stale,"100-revision-conflict",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-three-valued' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1012064, 1012091), match='capture("100-three-valued",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-replayed-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1010826, 1010859), match='capture("100-replayed-grounding",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-review-diff' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(878581, 878614), match='captureOn(page,"100-review-diff",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rule-discard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1001134, 1001161), match='capture("100-rule-discard",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-return-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(590793, 590837), match='guideCapture(page,"100-access-return-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(194415, 194444), match='capture("100-access-revoked",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-task-board' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(198053, 198078), match='capture("100-task-board",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-leader-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(625815, 625844), match='capture("94-leader-conflict",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-return-reason-limit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(883005, 883051), match='captureOn(page,"145-return-reason-limit-1280",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-checks-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1003371, 1003407), match='capture("115-rule-checks-duplicate",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-quote-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1006668, 1006703), match='capture("115-review-quote-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(189278, 189297), match='capture("approval",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-vote' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(191796, 191818), match='capture("access-vote",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-rule-approved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(196077, 196104), match='capture("94-rule-approved",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metrics-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(264540, 264585), match='guideCapture(page,"100-metrics-page-bounded",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(901879, 901928), match='guideCapture(revoked.page,"100-activity-revoked",>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-org' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(899878, 899915), match='guideCapture(page,"100-activity-org",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-trace-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(384330, 384373), match='capture(page,"115-dashboard-trace-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-period-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(383051, 383095), match='capture(page,"115-dashboard-period-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-snapshot' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(699201, 699240), match='guideCapture(page,"100-audit-snapshot",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-usage-after-move' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(204030, 204075), match='captureOn(auditorPage,"100-usage-after-move",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-export' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(723587, 723624), match='guideCapture(page,"100-audit-export",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-self' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(899786, 899824), match='guideCapture(page,"100-activity-self",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-metadata-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(307507, 307541), match='capture(page,"115-metadata-retry",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-org-parent' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(369539, 369569), match='capture(page,"115-org-parent",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-suspension-impact' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(318827, 318873), match='guideCapture(operator,"100-suspension-impact",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-roster-identity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(154840, 154870), match='capture("100-roster-identity",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-bulletin-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(581485, 581524), match='guideCapture(page,"100-bulletin-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(848642, 848680), match='guideCapture(page,"100-inquiry-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-key-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(145418, 145451), match='capture("100-metadata-key-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-label-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(146462, 146497), match='capture("100-metadata-label-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-policy-order-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(185721, 185754), match='capture("100-policy-order-limit",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-group-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(606217, 606254), match='guideCapture(page,"100-group-cancel",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-org-destination-required' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(156375, 156414), match='capture("100-org-destination-required",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-role-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(160425, 160461), match='captureOn(roleTab,"94-role-revoked",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-transfer-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(632614, 632642), match='capture("94-transfer-saved",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-invite-accepted' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1029344, 1029373), match='capture("94-invite-accepted",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-invite-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1024202, 1024231), match='capture("115-invite-invalid",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-response' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(198517, 198548), match='capture("100-inquiry-response",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(147422, 147441), match='capture("metadata",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('group' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(153446, 153462), match='capture("group",'>)
L1085 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('org-transfer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(158463, 158486), match='capture("org-transfer",'>)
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
