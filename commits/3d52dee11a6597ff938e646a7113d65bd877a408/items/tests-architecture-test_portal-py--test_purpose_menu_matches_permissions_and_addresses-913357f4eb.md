# プロフィールは氏名欄から入力でき、未編集ならすぐに、編集後は破棄確認を経て保存せずに中止し、起点に戻る。狭幅の目的別ナビは Escape で画面を変えずに閉じてメニューボタンに戻る。許可された画面だけを表示し、一覧の先頭・近傍・節目・最後に移動できる。一覧に戻ると検索条件・ページ・位置・焦点を復元し、共有URLを維持する。検索解除で表示範囲を変えない。最後のページが消えたら条件を保って戻る。閲覧失効後に棚を再取得すると古い題名や件数を残さない。

検査項目 `tests/architecture/test_portal.py::test_purpose_menu_matches_permissions_and_addresses`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L1865 'await require("./flows/profile_cancel116.cjs")(page)' in script → 'await require("./flows/profile_cancel116.cjs")(page)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1866 'await require("./flows/navigation116.cjs")(page,capture)' in script → 'await require("./flows/navigation116.cjs")(page,capture)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1870 screens[f"116-nav-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1870 screens[f"116-nav-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1870 screens[f"116-nav-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1870 screens[f"116-nav-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1872 screens[f"116-role-nav-{role}-{state}-{mode}"].startswith("UI-003：") → True
L1874 f'await require("./flows/navigation116.cjs").{flow}(browser,portal,captureOn)' in script → 'await require("./flows/navigation116.cjs").accountRoles(browser,portal,captureOn)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1874 f'await require("./flows/navigation116.cjs").{flow}(browser,portal,captureOn)' in script → 'await require("./flows/navigation116.cjs").accountWorkRoles(browser,portal,captureOn)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1875 'await require("./flows/shared_palette116.cjs")(loginPage)' in script → 'await require("./flows/shared_palette116.cjs")(loginPage)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1876 'await require("./flows/background_layers116.cjs")(loginPage)' in script → 'await require("./flows/background_layers116.cjs")(loginPage)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1877 'await require("./flows/list_return112.cjs")(browser, portal,captureOn)' in script → 'await require("./flows/list_return112.cjs")(browser, portal,captureOn)' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1879 'await localLifecycle(browser,"http://127.0.0.1:"' in lifecycle → 'await localLifecycle(browser,"http://127.0.0.1:"' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {openSession} = require("./authe...工程「${stage}」${responseStatus}`); process.exitCode=1;\n  });\n}\nmodule.exports = {api, writeResult, localLifecycle};\n'
L1880 (
        'return await lifecycle(...users,name,native?null:require("./flows/revocation145.cjs"),checkpoint,guideCapture,native)'
        in lifecycle
    ) → 'return await lifecycle(...users,name,native?null:require("./flows/revocation145.cjs"),checkpoint,guideCapture,native)' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {openSession} = require("./authe...工程「${stage}」${responseStatus}`); process.exitCode=1;\n  });\n}\nmodule.exports = {api, writeResult, localLifecycle};\n'
L1884 'require("./lifecycle.cjs").localLifecycle(browser,origin,{native:true})' in script → 'require("./lifecycle.cjs").localLifecycle(browser,origin,{native:true})' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1885 'require("./native_travel_runner.cjs")' in script → 'require("./native_travel_runner.cjs")' in 'const { chromium } = require("playwright");\nconst fs = require("node:fs");\nconst comparison = require("./comparison...n  } finally {\n    await browser.close();\n  }\n})().catch(error => { console.error(error); process.exitCode=1; });\n'
L1886 "const latest=native && await reviseTravel(owner,approver,viewer,path,name,published)" in lifecycle → 'const latest=native && await reviseTravel(owner,approver,viewer,path,name,published)' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {openSession} = require("./authe...工程「${stage}」${responseStatus}`); process.exitCode=1;\n  });\n}\nmodule.exports = {api, writeResult, localLifecycle};\n'
L1887 "const saved=await checkTravel(viewer,path,first)" in lifecycle → 'const saved=await checkTravel(viewer,path,first)' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {openSession} = require("./authe...工程「${stage}」${responseStatus}`); process.exitCode=1;\n  });\n}\nmodule.exports = {api, writeResult, localLifecycle};\n'
L1888 "assert.deepEqual(pending.spreadsheet,saved)" in lifecycle → 'assert.deepEqual(pending.spreadsheet,saved)' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {openSession} = require("./authe...工程「${stage}」${responseStatus}`); process.exitCode=1;\n  });\n}\nmodule.exports = {api, writeResult, localLifecycle};\n'
L1889 "await checkTravel(viewer,path,current.published,true)" in lifecycle → 'await checkTravel(viewer,path,current.published,true)' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {openSession} = require("./authe...工程「${stage}」${responseStatus}`); process.exitCode=1;\n  });\n}\nmodule.exports = {api, writeResult, localLifecycle};\n'
L1890 "assert.deepEqual(old.spreadsheet,saved)" in lifecycle → 'assert.deepEqual(old.spreadsheet,saved)' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {openSession} = require("./authe...工程「${stage}」${responseStatus}`); process.exitCode=1;\n  });\n}\nmodule.exports = {api, writeResult, localLifecycle};\n'
L1891 'for(const id of [published.published,latest])await api(viewer,path+"?revision="+id,404)' in lifecycle → 'for(const id of [published.published,latest])await api(viewer,path+"?revision="+id,404)' in 'const assert = require("node:assert/strict");\nconst fs = require("node:fs");\nconst {openSession} = require("./authe...工程「${stage}」${responseStatus}`); process.exitCode=1;\n  });\n}\nmodule.exports = {api, writeResult, localLifecycle};\n'
L1895 set(choices) == {"文書を探す", "タスク", "組織・管理"} → {'タスク', '文書を探す', '組織・管理'} == {'タスク', '文書を探す', '組織・管理'}
L1896 choices["組織・管理"] == ["組織"] → ['組織'] == ['組織']
L1897 menu(reader, [], [{}], [])["編集・公開"] == ["編集・承認"] → ['編集・承認'] == ['編集・承認']
L1898 menu(reader, [{}], [], [])["編集・公開"] == ["編集・承認", "レビュー"] → ['編集・承認', 'レビュー'] == ['編集・承認', 'レビュー']
L1899 "閲覧状況" in menu(reader, [], [], [{"can_view_metrics": True}])["組織・管理"] → '閲覧状況' in ['組織', '閲覧状況']
L1901 {page for section in admin.values() for page in section} == set(PATHS) → {'メタデータ・承認設定'...歴', '文書', ...} == {'メタデータ・承認設定'...歴', '文書', ...}
L1903 decode(address(page)) == (page, "", {}) → ('文書', '', {}) == ('文書', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('質問', '', {}) == ('質問', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('操作ガイド', '', {}) == ('操作ガイド', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('編集・承認', '', {}) == ('編集・承認', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('レビュー', '', {}) == ('レビュー', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('閲覧申請', '', {}) == ('閲覧申請', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('公開通知', '', {}) == ('公開通知', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('操作履歴', '', {}) == ('操作履歴', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('組織', '', {}) == ('組織', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('閲覧状況', '', {}) == ('閲覧状況', '', {})
L1903 decode(address(page)) == (page, "", {}) → ('メタデータ・承認設定', '', {}) == ('メタデータ・承認設定', '', {})
L1905 decode(address("文書", **params)) == ("文書", "", params) → ('文書', '', {'...c', 'p': '2'}) == ('文書', '', {'...c', 'p': '2'})
L1907 address("文書", key) == "#document/" + key → '#document/aa...aaaaaaaaaaaaa' == '#document/aa...aaaaaaaaaaaaa'
L1908 decode(address("文書", key)) == ("文書", key, {}) → ('文書', 'aaaaa...aaaaaaaa', {}) == ('文書', 'aaaaa...aaaaaaaa', {})
```
