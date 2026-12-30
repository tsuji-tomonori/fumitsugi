# 実部品の座標・文言番号だけを許可し、操作不能な明暗の例に対象と隣を残して、危険属性や不可視の部品を拒否する。

検査項目 `tests/architecture/test_guide_pages.py::test_guide_components`

[要求と受入条件](../objectives.md) ・ [追試一覧](../assurance.md) ・ [操作ガイド](../quickstart.md)

#### 実行コマンド

```sh
python -m pytest -p packages.tools.testing.obligation_runtime --cov=packages --cov-branch --cov-report=json:build/coverage.json --junitxml=build/evidence/tests.xml
```

#### 実行した検査式・期待値と観測結果

```text
L57 pages.PAGES == {f"{key}-{mode}" for key in guide_images.IDS for mode in ("light", "dark")} → {'100-access-...h-light', ...} == {'100-access-...h-light', ...}
L59 "検索" in palette["labels"] and "data:" not in palette["labels"] → ('検索' in ['', '\u3000', '\u3000ピボットに連動', '\u3000例外は段落', '\u3000担当\u3000', '\u3000段落', ...] and 'data:' not in ['', '\u3000', '\u3000ピボットに連動', '\u3000例外は段落', '\u3000担当\u3000', '\u3000段落', ...])
L60 "brand-fill" in {color[0] for color in palette["colors"]} → 'brand-fill' in {'ai-fill', 'ai-ink', 'ai-on', 'brand-fill', 'brand-ink', 'brand-on', ...}
L66 html.count(" id=") == html.count(" active") == 1 → 1 == 1
L67 '<main id="preview" inert' in html and 'class="text mask"' in html → ('<main id="preview" inert' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n' and 'class="text mask"' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy
L68 "pointer-events:none" in html and "3px solid #b42318" in html → ('pointer-events:none' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n' and '3px solid #b42318' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" con
L69 "default-src 'none'; base-uri 'none'; form-action 'none'" in html → "default-src 'none'; base-uri 'none'; form-action 'none'" in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n'
L70 all(
            s not in html
            for s in ("<script", "<input", "<form", "<a ", "href=", "src=", "url(", "onclick", "tabindex")
        ) → True
L74 hashes[stem + "-original.png"] in html and hashes[stem + "-marked.png"] in html → ('7c1191fbd7bb39b3aeb4444f4f8d8e5663ac4bcef6a1c9db3eefcbc6b29328ec' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n' and '58d7ecd105f5de28c3bfaadc2bc7186d564db97c18f0ceb6661159cae661f3c6' in '<!doctype htm
L75 f"color-scheme:{stem.split('-')[1]}" in html and palette["labels"][1] in html → ('color-scheme:dark' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n' and '\u3000' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul.
L66 html.count(" id=") == html.count(" active") == 1 → 1 == 1
L67 '<main id="preview" inert' in html and 'class="text mask"' in html → ('<main id="preview" inert' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n' and 'class="text mask"' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy
L68 "pointer-events:none" in html and "3px solid #b42318" in html → ('pointer-events:none' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n' and '3px solid #b42318' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" con
L69 "default-src 'none'; base-uri 'none'; form-action 'none'" in html → "default-src 'none'; base-uri 'none'; form-action 'none'" in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n'
L70 all(
            s not in html
            for s in ("<script", "<input", "<form", "<a ", "href=", "src=", "url(", "onclick", "tabindex")
        ) → True
L74 hashes[stem + "-original.png"] in html and hashes[stem + "-marked.png"] in html → ('95fae14a02ddfd78f9f153a9a2a93aeb87fd6ce1a4cf4a5d5fefb126342230a3' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n' and '08d19eb1674671bade4ca206a1d53b8969d3511d80612e7f05f5df555ef679a3' in '<!doctype htm
L75 f"color-scheme:{stem.split('-')[1]}" in html and palette["labels"][1] in html → ('color-scheme:light' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n' and '\u3000' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul
L76 "--surface:#fff;" in content["search-light"] and "--surface:#182424;" in content["search-dark"] → ('--surface:#fff;' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="defaul...dth:180px;height:30px;border-radius:0px;font-size:12px;font-weight:400;line-height:30px"></div></main></body></html>\n' and '--surface:#182424;' in '<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" conten
期待した例外 ValueError → 操作例の部品数が不正です。
期待した例外 ValueError → 操作例の部品数が不正です。
期待した例外 ValueError → 操作例の部品数が不正です。
期待した例外 ValueError → 操作対象または周辺部品の欠落・重複があります。
期待した例外 ValueError → 操作対象または周辺部品の欠落・重複があります。
期待した例外 ValueError → 操作対象または周辺部品の欠落・重複があります。
期待した例外 ValueError → 操作例の部品に未許可の属性があります。
期待した例外 ValueError → 操作例の部品に未許可の属性があります。
期待した例外 ValueError → 操作例の部品に未許可の属性があります。
期待した例外 ValueError → 操作例の部品に未許可の属性があります。
期待した例外 ValueError → 操作例の部品に未許可の属性があります。
期待した例外 ValueError → 操作例の部品に未許可の属性があります。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例の部品が画面外か許可範囲外です。
期待した例外 ValueError → 操作例に必要な配色・定型文がありません。
```
