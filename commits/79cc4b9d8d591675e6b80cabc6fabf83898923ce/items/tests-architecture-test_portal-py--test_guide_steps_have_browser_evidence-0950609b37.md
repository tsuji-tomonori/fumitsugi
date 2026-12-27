# 各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。

検査項目 `tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1085 len(keys) == len(set(keys)) → 155 == 155
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-stopped-session' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(272296, 272342), match='guideCapture(first.page,"100-stopped-session",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-unconfirmed' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(494615, 494669), match='guideCapture(second,"100-profile-contact-unconfir>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-open' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(492709, 492756), match='guideCapture(second,"100-profile-contact-open",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-catalog-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(728598, 728643), match='guideCapture(page,"100-catalog-page-bounded",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-deadline-ambiguity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(221888, 221936), match='guideCapture(questions,"100-deadline-ambiguity",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-candidate-boundary' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(221075, 221123), match='guideCapture(questions,"100-candidate-boundary",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-fallback-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(219904, 219952), match='guideCapture(questions,"100-fallback-grounding",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-semantic-search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(218715, 218757), match='guideCapture(search,"100-semantic-search",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-descendant-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(228073, 228122), match='guideCapture(outside,"100-descendant-visibility",>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inherited-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(231090, 231136), match='guideCapture(pending,"100-inherited-approval",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-account-switch' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(105424, 105465), match='captureOn(secondTab,"100-account-switch",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-guide-index' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(114397, 114423), match='capture("100-guide-index",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-pagination-last' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(729758, 729798), match='guideCapture(page,"100-pagination-last",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-drawer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(976769, 976816), match='guideCapture(page,"100-reader-deadline-drawer",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-inline' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(990147, 990194), match='guideCapture(page,"100-reader-deadline-inline",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-midread' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(22737, 22779), match='guideCapture(viewer,"100-revoked-midread",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(24661, 24709), match='guideCapture(staleViewer,"100-revoked-citation",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-share-link' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(147946, 147971), match='capture("100-share-link",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(472706, 472744), match='guideCapture(page,"100-profile-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-public-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(149463, 149499), match='capture("100-public-question-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(828595, 828641), match='guideCapture(page,"100-reader-question-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(145141, 145171), match='capture("100-metadata-filter",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-cover-desktop' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(845423, 845461), match='guideCapture(page,"145-cover-desktop",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-reader-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(553065, 553105), match='guideCapture(state,"110-reader-current",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-nav-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(111003, 111029), match='capture("100-nav-current",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-attachment-unavailable' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(715256, 715303), match='guideCapture(page,"145-attachment-unavailable",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('109-notice-tab-read' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(560348, 560393), match='guideCapture(companion,"109-notice-tab-read",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-reader-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(513752, 513780), match='capture("94-reader-revoked",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-after-revocation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(514397, 514427), match='capture("94-after-revocation",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-notice-outsider' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(519720, 519749), match='capture("94-notice-outsider",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-current-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(510879, 510909), match='capture("94-current-citation",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(202777, 202815), match='guideCapture(page,"157-quote-list-pc",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(202649, 202691), match='guideCapture(page,"157-quote-list-mobile",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(203159, 203198), match='guideCapture(page,"157-quote-table-pc",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(203029, 203072), match='guideCapture(page,"157-quote-table-mobile",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(203514, 203557), match='guideCapture(page,"157-quote-ambiguous-pc",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(203376, 203423), match='guideCapture(page,"157-quote-ambiguous-mobile",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(203899, 203937), match='guideCapture(page,"157-quote-code-pc",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(203771, 203813), match='guideCapture(page,"157-quote-code-mobile",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(204295, 204339), match='guideCapture(page,"157-quote-blockquote-pc",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(204155, 204203), match='guideCapture(page,"157-quote-blockquote-mobile",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(204702, 204746), match='guideCapture(page,"157-quote-attachment-pc",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(204562, 204610), match='guideCapture(page,"157-quote-attachment-mobile",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(193557, 193602), match='guideCapture(page,"160-external-citation-pc",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(193419, 193468), match='guideCapture(page,"160-external-citation-mobile",>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-header-search-ime' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(114345, 114377), match='capture("145-header-search-ime",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-list-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(911156, 911190), match='capture("115-list-search-invalid",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-header-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(912690, 912726), match='capture("115-header-search-invalid",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-space-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(144764, 144791), match='capture("100-space-filter",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(109706, 109723), match='capture("search",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('question' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(149551, 149570), match='capture("question",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-answer-insufficient' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(515281, 515315), match='capture("100-answer-insufficient",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-pending' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(162165, 162190), match='capture("access-pending",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-access-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(161941, 161971), match='capture("94-access-withdrawn",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-favorites' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(170952, 170975), match='capture("94-favorites",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-notice-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(171729, 171756), match='capture("100-notice-retry",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-profile-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(172746, 172773), match='capture("94-profile-saved",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('inquiry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(165058, 165076), match='capture("inquiry",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(214604, 214651), match='guideCapture(page,"100-workspace-page-bounded",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-return' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(214933, 214979), match='guideCapture(page,"100-workspace-page-return",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-uncertain' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(682273, 682314), match='guideCapture(page,"100-create-uncertain",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-known-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(683448, 683491), match='guideCapture(page,"100-create-known-retry",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-recovery-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(688395, 688447), match='guideCapture(writePage,"100-create-recovery-denie>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-ime-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(873475, 873515), match='guideCapture(page,"100-rich-ime-cancel",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-structure-tools' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(875327, 875372), match='guideCapture(page,"100-rich-structure-tools",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-row' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(877671, 877710), match='guideCapture(page,"100-rich-table-row",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(185300, 185348), match='guideCapture(page,"166-writer-link-reloaded-pc",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(185153, 185205), match='guideCapture(page,"166-writer-link-reloaded-mobil>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-raw-preserved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(879170, 879213), match='guideCapture(page,"100-rich-raw-preserved",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-title-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(255497, 255535), match='capture(page,"115-rule-title-invalid",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-file-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(337355, 337394), match='capture(page,"115-editor-file-invalid",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-section-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(335899, 335941), match='capture(page,"115-editor-section-invalid",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-edit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(302732, 302769), match='captureOn(page,"105-graph-edit-1280",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-dictionary-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(223535, 223578), match='guideCapture(editor,"100-dictionary-scope",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-conditional-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(232750, 232795), match='guideCapture(edit,"100-conditional-approval",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-body-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(240998, 241044), match='guideCapture(editor,"100-revision-body-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-legacy-revision' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(240141, 240183), match='guideCapture(editor,"100-legacy-revision",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-changed-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(544297, 544335), match='guideCapture(page,"100-changed-scope",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-reason-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(656272, 656318), match='guideCapture(page,"100-revision-reason-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(47803, 47842), match='guideCapture(page,"100-intake-preview",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(45272, 45313), match='guideCapture(page,"100-intake-duplicate",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-missing' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(42616, 42655), match='guideCapture(page,"100-intake-missing",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-document-create-guard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(678026, 678072), match='guideCapture(page,"100-document-create-guard",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-personal-draft-byte-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(541109, 541159), match='guideCapture(page,"100-personal-draft-byte-limit">)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-title-validation-description' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(138143, 138186), match='capture("100-title-validation-description",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-change' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(865892, 865934), match='guideCapture(page,"100-rich-table-change",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-publish-confirm' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(143679, 143709), match='capture("100-publish-confirm",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-self-approval-blocked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(160365, 160401), match='capture("100-self-approval-blocked",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-paused' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(538687, 538730), match='guideCapture(page,"110-publication-paused",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-controls' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(537733, 537778), match='guideCapture(page,"110-publication-controls",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('demo-rich-edit-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(866314, 866352), match='guideCapture(page,"demo-rich-edit-pc",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-first-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(527333, 527362), match='capture("94-first-withdrawn",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-personal-files' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(517763, 517791), match='capture("94-personal-files",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-owner-published' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(524362, 524391), match='capture("94-owner-published",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-route-trial-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(359622, 359660), match='captureOn(page,"105-route-trial-1280",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-viewers' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(344409, 344446), match='capture(page,"115-selection-viewers",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-auto-values' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(344510, 344551), match='capture(page,"115-selection-auto-values",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(344612, 344650), match='capture(page,"115-selection-metadata",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('title' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(140542, 140558), match='capture("title",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(142823, 142841), match='capture("preview",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('notices' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(144431, 144449), match='capture("notices",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-pending-first' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(209990, 210038), match='guideCapture(page,"100-workspace-pending-first",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-graph-remaining-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(275563, 275612), match='guideCapture(page,"100-graph-remaining-approver",>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rights-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(250190, 250230), match='capture(page,"115-review-rights-denied",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-old-source-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(247033, 247077), match='capture(page,"115-review-old-source-denied",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-replay-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(906892, 906922), match='capture("115-replay-rejected",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(904435, 904465), match='capture("115-review-rejected",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-progress-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(306498, 306539), match='captureOn(page,"105-graph-progress-1280",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-access-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(307948, 307987), match='captureOn(page,"105-graph-access-1280",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reassigned-reviewer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(229939, 229989), match='guideCapture(reviewPage,"100-reassigned-reviewer">)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-field-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(227101, 227149), match='guideCapture(managerPage,"100-field-visibility",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-removed-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(243238, 243282), match='guideCapture(pending,"100-removed-approver",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(236198, 236241), match='guideCapture(stale,"100-revision-conflict",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-three-valued' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(908873, 908900), match='capture("100-three-valued",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-replayed-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(907635, 907668), match='capture("100-replayed-grounding",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-review-diff' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(775390, 775423), match='captureOn(page,"100-review-diff",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rule-discard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(897943, 897970), match='capture("100-rule-discard",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-return-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(488039, 488083), match='guideCapture(page,"100-access-return-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(165769, 165798), match='capture("100-access-revoked",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-task-board' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(169407, 169432), match='capture("100-task-board",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-leader-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(523061, 523090), match='capture("94-leader-conflict",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-return-reason-limit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(779814, 779860), match='captureOn(page,"145-return-reason-limit-1280",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-checks-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(900180, 900216), match='capture("115-rule-checks-duplicate",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-quote-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(903477, 903512), match='capture("115-review-quote-invalid",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(160632, 160651), match='capture("approval",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-vote' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(163150, 163172), match='capture("access-vote",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-rule-approved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(167431, 167458), match='capture("94-rule-approved",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metrics-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(215289, 215334), match='guideCapture(page,"100-metrics-page-bounded",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(798688, 798737), match='guideCapture(revoked.page,"100-activity-revoked",>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-org' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(796687, 796724), match='guideCapture(page,"100-activity-org",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-trace-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(328169, 328212), match='capture(page,"115-dashboard-trace-invalid",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-period-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(326890, 326934), match='capture(page,"115-dashboard-period-invalid",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-snapshot' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(596010, 596049), match='guideCapture(page,"100-audit-snapshot",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-usage-after-move' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(175384, 175429), match='captureOn(auditorPage,"100-usage-after-move",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-export' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(620396, 620433), match='guideCapture(page,"100-audit-export",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-self' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(796595, 796633), match='guideCapture(page,"100-activity-self",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-metadata-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(258256, 258290), match='capture(page,"115-metadata-retry",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-org-parent' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(313378, 313408), match='capture(page,"115-org-parent",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-suspension-impact' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(269576, 269622), match='guideCapture(operator,"100-suspension-impact",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-roster-identity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(126194, 126224), match='capture("100-roster-identity",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-bulletin-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(478731, 478770), match='guideCapture(page,"100-bulletin-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(745451, 745489), match='guideCapture(page,"100-inquiry-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-key-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(116772, 116805), match='capture("100-metadata-key-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-label-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(117816, 117851), match='capture("100-metadata-label-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-policy-order-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(157075, 157108), match='capture("100-policy-order-limit",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-group-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(503463, 503500), match='guideCapture(page,"100-group-cancel",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-org-destination-required' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(127729, 127768), match='capture("100-org-destination-required",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-role-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(131779, 131815), match='captureOn(roleTab,"94-role-revoked",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-transfer-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(529511, 529539), match='capture("94-transfer-saved",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-invite-accepted' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(926153, 926182), match='capture("94-invite-accepted",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-invite-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(921011, 921040), match='capture("115-invite-invalid",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-response' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(169871, 169902), match='capture("100-inquiry-response",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(118776, 118795), match='capture("metadata",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('group' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(124800, 124816), match='capture("group",'>)
L1087 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('org-transfer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(129817, 129840), match='capture("org-transfer",'>)
L1093 "監査用の開始日・終了日" in instruction → '監査用の開始日・終了日' in '開始日と終了日を指定して「文書横断で集計」を押します。監査記録は「所属組織の監査を出力」を開き、監査用の開始日・終了日と文書IDなどを指定して「監査記録を検索」を押します。検索結果を確認して「監査記録を出力」を押します。取得したaudit.jsonには同じ検索時点の許可範囲の全記録だけが含まれます。'
L1094 instruction.index("「監査記録を検索」") < instruction.index("「監査記録を出力」") → 71 < 95
L1095 "同じ検索時点" in instruction → '同じ検索時点' in '開始日と終了日を指定して「文書横断で集計」を押します。監査記録は「所属組織の監査を出力」を開き、監査用の開始日・終了日と文書IDなどを指定して「監査記録を検索」を押します。検索結果を確認して「監査記録を出力」を押します。取得したaudit.jsonには同じ検索時点の許可範囲の全記録だけが含まれます。'
L1098 'require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn)' in portal → 'require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1099 helper.index('"監査記録を検索"') < helper.index('page.waitForEvent("download")') → 2287 < 2878
L1100 all(
        marker in helper
        for marker in (
            "[usage-audit-search-required]",
            "[usage-audit-export-snapshot]",
            "[usage-audit-export-all-pages]",
            "[usage-audit-export-file]",
        )
    ) → True
```
