# 既存リンクは入れ子にせず、変更・拒否・取消・履歴・保存と公開同一性を実際の編集導線で照合する。

検査項目 `tests/architecture/test_portal.py::test_existing_writer_link_edit_contract`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L2855 source.count(anchor) == 1 → 1 == 1
L2856 ["portal", str(path), anchor] in manifest["user"]["UI-053"]["followups"] → ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-updated]'] in [['portal', 'tests/e2e/flows/editor_structure145.cjs', '[rich-ime-cancel-preserves]'], ['portal', 'tests/e2e/flows/edi...ter-link-reloaded]'], ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-updated]'], ...]
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053: tests/e2e/flows/editor_external_link166.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053
L2855 source.count(anchor) == 1 → 1 == 1
L2856 ["portal", str(path), anchor] in manifest["user"]["UI-053"]["followups"] → ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-boundary]'] in [['portal', 'tests/e2e/flows/editor_structure145.cjs', '[rich-ime-cancel-preserves]'], ['portal', 'tests/e2e/flows/edi...ter-link-reloaded]'], ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-updated]'], ...]
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053: tests/e2e/flows/editor_external_link166.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053
L2855 source.count(anchor) == 1 → 1 == 1
L2856 ["portal", str(path), anchor] in manifest["user"]["UI-053"]["followups"] → ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-two]'] in [['portal', 'tests/e2e/flows/editor_structure145.cjs', '[rich-ime-cancel-preserves]'], ['portal', 'tests/e2e/flows/edi...ter-link-reloaded]'], ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-updated]'], ...]
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053: tests/e2e/flows/editor_external_link166.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053
L2855 source.count(anchor) == 1 → 1 == 1
L2856 ["portal", str(path), anchor] in manifest["user"]["UI-053"]["followups"] → ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-history]'] in [['portal', 'tests/e2e/flows/editor_structure145.cjs', '[rich-ime-cancel-preserves]'], ['portal', 'tests/e2e/flows/edi...ter-link-reloaded]'], ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-updated]'], ...]
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053: tests/e2e/flows/editor_external_link166.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053
L2855 source.count(anchor) == 1 → 1 == 1
L2856 ["portal", str(path), anchor] in manifest["user"]["UI-053"]["followups"] → ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-no-write]'] in [['portal', 'tests/e2e/flows/editor_structure145.cjs', '[rich-ime-cancel-preserves]'], ['portal', 'tests/e2e/flows/edi...ter-link-reloaded]'], ['portal', 'tests/e2e/flows/editor_external_link166.cjs', '[writer-existing-link-updated]'], ...]
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053: tests/e2e/flows/editor_external_link166.cjs
期待した例外 ValueError → 条件固有の操作・観測点が不足しています。UI-053
L2865 source.count("[writer-existing-link-single]") == 1 → 1 == 1
L2866 "await link(null)" in source and 'await link("javascript:alert")' in source → ('await link(null)' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function editorExternal166(browser,origin,guideCa...width);\n      }finally{await context.close()}\n    }\n    return observations;\n  }finally{await setup.close()}\n};\n' and 'await link("javascript:alert")' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function editorExternal166(
L2867 'await activate(button("元に戻す"))' in source and 'await activate(button("やり直す"))' in source → ('await activate(button("元に戻す"))' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function editorExternal166(browser,origin,guideCa...width);\n      }finally{await context.close()}\n    }\n    return observations;\n  }finally{await setup.close()}\n};\n' and 'await activate(button("やり直す"))' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function edit
L2868 "assert.equal(savedResponse.request().postDataJSON().text,revised)" in source → 'assert.equal(savedResponse.request().postDataJSON().text,revised)' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function editorExternal166(browser,origin,guideCa...width);\n      }finally{await context.close()}\n    }\n    return observations;\n  }finally{await setup.close()}\n};\n'
L2869 'assert.deepEqual(view.sections,expected,"[writer-link-publication]")' in source → 'assert.deepEqual(view.sections,expected,"[writer-link-publication]")' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function editorExternal166(browser,origin,guideCa...width);\n      }finally{await context.close()}\n    }\n    return observations;\n  }finally{await setup.close()}\n};\n'
L2870 'assert.equal(await linkView.getAttribute("href"),revisedHref)' in source → 'assert.equal(await linkView.getAttribute("href"),revisedHref)' in 'const assert=require("node:assert/strict");\n\nmodule.exports=async function editorExternal166(browser,origin,guideCa...width);\n      }finally{await context.close()}\n    }\n    return observations;\n  }finally{await setup.close()}\n};\n'
L2871 "既存リンクの中で" in guides["166-writer-link-reloaded-pc"][2] → '既存リンクの中で' in '整形編集で文字を選び、「リンク」を押して安全なHTTP・HTTPSのリンク先を指定します。既存リンクの中で「リンク」を押すと、リンク先全体を変更できます。別のリンクや本文をまたぐ範囲は変更できません。「下書きを保存」し、「自分の作業を読み込む」で再度開いてリンクと原文が保持されることを確認できます。（PC）'
L2872 "別のリンクや本文をまたぐ" in guides["166-writer-link-reloaded-mobile"][2] → '別のリンクや本文をまたぐ' in '整形編集で文字を選び、「リンク」を押して安全なHTTP・HTTPSのリンク先を指定します。既存リンクの中で「リンク」を押すと、リンク先全体を変更できます。別のリンクや本文をまたぐ範囲は変更できません。「下書きを保存」し、「自分の作業を読み込む」で再度開いてリンクと原文が保持されることを確認できます。（スマートフォン）'
```
