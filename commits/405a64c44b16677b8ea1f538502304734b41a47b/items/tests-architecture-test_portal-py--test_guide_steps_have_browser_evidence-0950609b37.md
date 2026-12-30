# 各役割の操作案内には、ブラウザーで確認する画面と手順ごとの画像がある。

検査項目 `tests/architecture/test_portal.py::test_guide_steps_have_browser_evidence`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1094 len(keys) == len(set(keys)) → 172 == 172
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-reader-notice' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(490528, 490578), match='guideCapture(reporter,"100-inquiry-reader-notice">)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-reader-complete' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(491289, 491341), match='guideCapture(reporter,"100-inquiry-reader-complet>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-stopped-session' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(359181, 359227), match='guideCapture(first.page,"100-stopped-session",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-unconfirmed' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(671210, 671264), match='guideCapture(second,"100-profile-contact-unconfir>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-contact-open' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(669304, 669351), match='guideCapture(second,"100-profile-contact-open",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-catalog-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(907355, 907400), match='guideCapture(page,"100-catalog-page-bounded",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-deadline-ambiguity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(304048, 304096), match='guideCapture(questions,"100-deadline-ambiguity",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-candidate-boundary' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(303235, 303283), match='guideCapture(questions,"100-candidate-boundary",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-fallback-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(302064, 302112), match='guideCapture(questions,"100-fallback-grounding",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-semantic-search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(300723, 300765), match='guideCapture(search,"100-semantic-search",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-descendant-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(312885, 312934), match='guideCapture(outside,"100-descendant-visibility",>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inherited-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(315902, 315948), match='guideCapture(pending,"100-inherited-approval",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-account-switch' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(155545, 155586), match='captureOn(secondTab,"100-account-switch",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-guide-index' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(165511, 165537), match='capture("100-guide-index",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-pagination-last' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(908515, 908555), match='guideCapture(page,"100-pagination-last",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-drawer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1308919, 1308966), match='guideCapture(page,"100-reader-deadline-drawer",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-deadline-inline' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1322297, 1322344), match='guideCapture(page,"100-reader-deadline-inline",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-midread' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(45681, 45723), match='guideCapture(viewer,"100-revoked-midread",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revoked-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(47605, 47653), match='guideCapture(staleViewer,"100-revoked-citation",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-share-link' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(199203, 199228), match='capture("100-share-link",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-profile-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(649301, 649339), match='guideCapture(page,"100-profile-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-public-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(200720, 200756), match='capture("100-public-question-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reader-question-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1028436, 1028482), match='guideCapture(page,"100-reader-question-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(196398, 196428), match='capture("100-metadata-filter",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-cover-desktop' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1046046, 1046084), match='guideCapture(page,"145-cover-desktop",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-cover-reader-pin' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1052426, 1052465), match='capture(allowed,"100-cover-reader-pin",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-cover-reader-obsolete' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1053927, 1053969), match='capture(stale,"100-cover-reader-obsolete",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-reader-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(730957, 730997), match='guideCapture(state,"110-reader-current",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-nav-current' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(162117, 162143), match='capture("100-nav-current",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-attachment-unavailable' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(894013, 894060), match='guideCapture(page,"145-attachment-unavailable",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('109-notice-tab-read' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(738240, 738285), match='guideCapture(companion,"109-notice-tab-read",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-reader-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(691168, 691196), match='capture("94-reader-revoked",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-after-revocation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(691813, 691843), match='capture("94-after-revocation",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-notice-outsider' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(697136, 697165), match='capture("94-notice-outsider",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-current-citation' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(688295, 688325), match='capture("94-current-citation",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(284406, 284444), match='guideCapture(page,"157-quote-list-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-list-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(284278, 284320), match='guideCapture(page,"157-quote-list-mobile",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(284788, 284827), match='guideCapture(page,"157-quote-table-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-table-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(284658, 284701), match='guideCapture(page,"157-quote-table-mobile",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(285143, 285186), match='guideCapture(page,"157-quote-ambiguous-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-ambiguous-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(285005, 285052), match='guideCapture(page,"157-quote-ambiguous-mobile",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(285528, 285566), match='guideCapture(page,"157-quote-code-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-code-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(285400, 285442), match='guideCapture(page,"157-quote-code-mobile",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(285924, 285968), match='guideCapture(page,"157-quote-blockquote-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-blockquote-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(285784, 285832), match='guideCapture(page,"157-quote-blockquote-mobile",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(286331, 286375), match='guideCapture(page,"157-quote-attachment-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('157-quote-attachment-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(286191, 286239), match='guideCapture(page,"157-quote-attachment-mobile",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(274549, 274594), match='guideCapture(page,"160-external-citation-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('160-external-citation-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(274411, 274460), match='guideCapture(page,"160-external-citation-mobile",>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-reader-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(253493, 253537), match='capture(page,"196-formatted-link-reader-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-reader-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(253384, 253432), match='capture(page,"196-formatted-link-reader-mobile",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-header-search-ime' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(165459, 165491), match='capture("145-header-search-ime",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-list-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1120762, 1120796), match='capture("115-list-search-invalid",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-header-search-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1122296, 1122332), match='capture("115-header-search-invalid",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-space-filter' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(196021, 196048), match='capture("100-space-filter",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('search' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(160820, 160837), match='capture("search",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('question' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(200808, 200827), match='capture("question",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-answer-insufficient' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(692697, 692731), match='capture("100-answer-insufficient",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-pending' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(213422, 213447), match='capture("access-pending",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-access-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(213198, 213228), match='capture("94-access-withdrawn",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-favorites' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(222287, 222310), match='capture("94-favorites",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-notice-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(223064, 223091), match='capture("100-notice-retry",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-profile-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(224081, 224108), match='capture("94-profile-saved",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('inquiry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(216315, 216333), match='capture("inquiry",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('454-office-book' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(968953, 968989), match='guideCapture(page,"454-office-book",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('454-office-import' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(971011, 971049), match='guideCapture(page,"454-office-import",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('454-office-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(971727, 971767), match='guideCapture(page,"454-office-conflict",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('454-office-review' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(975172, 975210), match='guideCapture(page,"454-office-review",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('454-office-preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(972831, 972870), match='guideCapture(page,"454-office-preview",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(296233, 296280), match='guideCapture(page,"100-workspace-page-bounded",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-page-return' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(296562, 296608), match='guideCapture(page,"100-workspace-page-return",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-uncertain' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(861030, 861071), match='guideCapture(page,"100-create-uncertain",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-known-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(862205, 862248), match='guideCapture(page,"100-create-known-retry",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-create-recovery-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(867152, 867204), match='guideCapture(writePage,"100-create-recovery-denie>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-ime-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1083081, 1083121), match='guideCapture(page,"100-rich-ime-cancel",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-structure-tools' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1084933, 1084978), match='guideCapture(page,"100-rich-structure-tools",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-row' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1087277, 1087316), match='guideCapture(page,"100-rich-table-row",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(266587, 266635), match='guideCapture(page,"166-writer-link-reloaded-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('166-writer-link-reloaded-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(266440, 266492), match='guideCapture(page,"166-writer-link-reloaded-mobil>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-writer-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(248286, 248332), match='capture(writer,"196-formatted-link-writer-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('196-formatted-link-writer-mobile' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(248174, 248224), match='capture(writer,"196-formatted-link-writer-mobile">)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-raw-preserved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1088776, 1088819), match='guideCapture(page,"100-rich-raw-preserved",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-title-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(342382, 342420), match='capture(page,"115-rule-title-invalid",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-file-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(431515, 431554), match='capture(page,"115-editor-file-invalid",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-editor-section-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(430059, 430101), match='capture(page,"115-editor-section-invalid",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-edit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(396527, 396564), match='captureOn(page,"105-graph-edit-1280",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-dictionary-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(305834, 305877), match='guideCapture(editor,"100-dictionary-scope",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-conditional-approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(319423, 319468), match='guideCapture(edit,"100-conditional-approval",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-body-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(327883, 327929), match='guideCapture(editor,"100-revision-body-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-legacy-revision' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(327026, 327068), match='guideCapture(editor,"100-legacy-revision",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-changed-scope' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(722189, 722227), match='guideCapture(page,"100-changed-scope",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-reason-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(835029, 835075), match='guideCapture(page,"100-revision-reason-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(70878, 70917), match='guideCapture(page,"100-intake-preview",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-preview-imported-new' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(79405, 79457), match='guideCapture(page,"100-intake-preview-imported-ne>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-preview-retained-new' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(80989, 81041), match='guideCapture(page,"100-intake-preview-retained-ne>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(68216, 68257), match='guideCapture(page,"100-intake-duplicate",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-intake-missing' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(65560, 65599), match='guideCapture(page,"100-intake-missing",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-document-create-guard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(856783, 856829), match='guideCapture(page,"100-document-create-guard",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-personal-draft-byte-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(719001, 719051), match='guideCapture(page,"100-personal-draft-byte-limit">)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-title-validation-description' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(189316, 189359), match='capture("100-title-validation-description",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rich-table-change' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1075498, 1075540), match='guideCapture(page,"100-rich-table-change",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-publish-confirm' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(194936, 194966), match='capture("100-publish-confirm",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-self-approval-blocked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(211622, 211658), match='capture("100-self-approval-blocked",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-paused' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(716540, 716583), match='guideCapture(page,"110-publication-paused",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('110-publication-controls' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(715586, 715631), match='guideCapture(page,"110-publication-controls",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('demo-rich-edit-pc' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1075920, 1075958), match='guideCapture(page,"demo-rich-edit-pc",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-first-withdrawn' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(704749, 704778), match='capture("94-first-withdrawn",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-personal-files' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(695179, 695207), match='capture("94-personal-files",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-owner-published' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(701778, 701807), match='capture("94-owner-published",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-route-trial-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(453891, 453929), match='captureOn(page,"105-route-trial-1280",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-viewers' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(438569, 438606), match='capture(page,"115-selection-viewers",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-auto-values' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(438670, 438711), match='capture(page,"115-selection-auto-values",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-selection-metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(438772, 438810), match='capture(page,"115-selection-metadata",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('title' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(191715, 191731), match='capture("title",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('preview' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(194080, 194098), match='capture("preview",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('notices' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(195688, 195706), match='capture("notices",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-share-publication-task' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(237106, 237157), match='guideCapture(approver,"100-share-publication-task>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-share-access-task' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(238588, 238634), match='guideCapture(approver,"100-share-access-task",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-workspace-pending-first' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(291619, 291667), match='guideCapture(page,"100-workspace-pending-first",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-graph-remaining-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(362448, 362497), match='guideCapture(page,"100-graph-remaining-approver",>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rights-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(337075, 337115), match='capture(page,"115-review-rights-denied",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-old-source-denied' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(333918, 333962), match='capture(page,"115-review-old-source-denied",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-replay-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1116498, 1116528), match='capture("115-replay-rejected",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-rejected' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1114041, 1114071), match='capture("115-review-rejected",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-progress-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(400658, 400699), match='captureOn(page,"105-graph-progress-1280",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('105-graph-access-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(402108, 402147), match='captureOn(page,"105-graph-access-1280",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-reassigned-reviewer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(314751, 314801), match='guideCapture(reviewPage,"100-reassigned-reviewer">)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-field-visibility' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(311913, 311961), match='guideCapture(managerPage,"100-field-visibility",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-removed-approver' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(330123, 330167), match='guideCapture(pending,"100-removed-approver",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-revision-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(323083, 323126), match='guideCapture(stale,"100-revision-conflict",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-three-valued' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1118479, 1118506), match='capture("100-three-valued",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-replayed-grounding' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1117241, 1117274), match='capture("100-replayed-grounding",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-review-diff' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(954147, 954180), match='captureOn(page,"100-review-diff",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-rule-discard' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1107549, 1107576), match='capture("100-rule-discard",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-return-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(664634, 664678), match='guideCapture(page,"100-access-return-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-access-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(217104, 217133), match='capture("100-access-revoked",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-task-board' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(220742, 220767), match='capture("100-task-board",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-leader-conflict' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(700477, 700506), match='capture("94-leader-conflict",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('145-return-reason-limit-1280' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(958571, 958617), match='captureOn(page,"145-return-reason-limit-1280",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-rule-checks-duplicate' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1109786, 1109822), match='capture("115-rule-checks-duplicate",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-review-quote-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1113083, 1113118), match='capture("115-review-quote-invalid",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('approval' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(211889, 211908), match='capture("approval",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('access-vote' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(214407, 214429), match='capture("access-vote",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-rule-approved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(218766, 218793), match='capture("94-rule-approved",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metrics-page-bounded' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(296918, 296963), match='guideCapture(page,"100-metrics-page-bounded",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(998529, 998578), match='guideCapture(revoked.page,"100-activity-revoked",>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-org' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(996528, 996565), match='guideCapture(page,"100-activity-org",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-trace-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(422329, 422372), match='capture(page,"115-dashboard-trace-invalid",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-dashboard-period-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(421050, 421094), match='capture(page,"115-dashboard-period-invalid",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-snapshot' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(773902, 773941), match='guideCapture(page,"100-audit-snapshot",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-usage-after-move' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(226761, 226806), match='captureOn(auditorPage,"100-usage-after-move",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-audit-export' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(813045, 813082), match='guideCapture(page,"100-audit-export",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-activity-self' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(996436, 996474), match='guideCapture(page,"100-activity-self",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-metadata-retry' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(345141, 345175), match='capture(page,"115-metadata-retry",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-org-parent' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(407538, 407568), match='capture(page,"115-org-parent",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-suspension-impact' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(356461, 356507), match='guideCapture(operator,"100-suspension-impact",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-roster-identity' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(177308, 177338), match='capture("100-roster-identity",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-bulletin-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(655326, 655365), match='guideCapture(page,"100-bulletin-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(924208, 924246), match='guideCapture(page,"100-inquiry-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-key-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(167886, 167919), match='capture("100-metadata-key-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-metadata-label-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(168930, 168965), match='capture("100-metadata-label-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-policy-order-limit' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(208332, 208365), match='capture("100-policy-order-limit",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-group-cancel' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(680879, 680916), match='guideCapture(page,"100-group-cancel",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-org-destination-required' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(178843, 178882), match='capture("100-org-destination-required",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-role-revoked' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(182893, 182929), match='captureOn(roleTab,"94-role-revoked",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-transfer-saved' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(707276, 707304), match='capture("94-transfer-saved",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('94-invite-accepted' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1135759, 1135788), match='capture("94-invite-accepted",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('115-invite-invalid' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(1130617, 1130646), match='capture("115-invite-invalid",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('100-inquiry-response' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(221206, 221237), match='capture("100-inquiry-response",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('metadata' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(169890, 169909), match='capture("metadata",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('group' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(175914, 175930), match='capture("group",'>)
L1096 key in screens and re.search(
            r'(?:capture\((?:[^,\n]+,\s*)?|(?:captureOn|guideCapture)\([^,]+,\s*)"' + re.escape(key) + r'"\s*,',
            script,
        ) → ('org-transfer' in {'116-role-nav-reader-open-light': 'UI-003：閲覧者の文書一覧（390px・ライト）。目的別ナビを開いてTabで現在位置に移動する。', '116-role-nav-reader-closed-l...在位置に移動する。', '116-role-nav-reader-closed-dark': 'UI-003：閲覧者の文書一覧（390px・ダーク）。Escapeで現在の画面を維持してナビを閉じ、メニューボタンに焦点を戻す。', ...} and <re.Match object; span=(180931, 180954), match='capture("org-transfer",'>)
L1102 "監査用の開始日・終了日" in instruction → '監査用の開始日・終了日' in '開始日と終了日を指定して「文書横断で集計」を押します。監査記録は「所属組織の監査を出力」を開き、監査用の開始日・終了日と文書IDなどを指定して「監査記録を検索」を押します。検索結果を確認して「監査記録を出力」を押します。取得したaudit.jsonには同じ検索時点の許可範囲の全記録だけが含まれます。'
L1103 instruction.index("「監査記録を検索」") < instruction.index("「監査記録を出力」") → 71 < 95
L1104 "同じ検索時点" in instruction → '同じ検索時点' in '開始日と終了日を指定して「文書横断で集計」を押します。監査記録は「所属組織の監査を出力」を開き、監査用の開始日・終了日と文書IDなどを指定して「監査記録を検索」を押します。検索結果を確認して「監査記録を出力」を押します。取得したaudit.jsonには同じ検索時点の許可範囲の全記録だけが含まれます。'
L1107 'require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn)' in portal → 'require("./flows/usage126.cjs").auditExport(auditorPage,document,captureOn)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1108 helper.index('"監査記録を検索"') < helper.index('page.waitForEvent("download")') → 2287 < 3743
L1109 all(
        marker in helper
        for marker in (
            "[usage-audit-search-required]",
            "[usage-audit-all-columns]",
            "[usage-audit-viewport-restored]",
            "[usage-audit-export-snapshot]",
            "[usage-audit-export-all-pages]",
            "[usage-audit-export-file]",
        )
    ) → True
```
