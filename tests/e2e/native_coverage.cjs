// Native feature ON fixtures only. Ordinary browser tests follow the same local route guard.
const assert=require("node:assert/strict");
const fs=require("node:fs");
const enabled=Boolean(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT);
const receipts={};
const flagContexts=new WeakSet();
let harness,plan,distribution;

async function route(context,origin,external,measure=true){
  const allowed=new URL(origin).origin;
  if(enabled){
    harness ||= require("../../packages/tools/testing/frontend_browser_coverage.cjs");
    plan ||= harness.distributionPlan();
    distribution ||= harness.distributionFingerprint();
    const identity=await context.request.get(allowed+"/api/me",{headers:{Authorization:"Bearer browser-fixture"}});
    assert.equal(identity.status(),200);
    assert.equal((await identity.json()).native_spreadsheets,true,"native fixture flag must be ON");
    if(measure){
      flagContexts.add(context);
      return harness.isolate(context,true,external,allowed);
    }
  }
  await context.route("**/*",route=>{
    if(new URL(route.request().url()).origin===allowed)return route.continue();
    external.push(route.request().url());return route.abort();
  });
}

// Actual commit and refusal statements, after the field-specific input validation changes.
const formulaCommit='self.grid.write(text, kind="formula")';
const exportAckRejection='input_error(self.node("ack"), "プレビューの変換内容を確認し、同意してください。")';
const editAnchors={
  "base-editor":{"native_table_ui.py":[['text = replace_table(source(), candidate, table)',"Markdown表の変換"],['message("変換を取り消しました。本文を変更していません。")',"変換取消"],['save_state(text, data, remember=False)',"操作を戻す"]]},
  border:{"native_grid_ui.py":[['self.grid.borders(mode, self.pen_value() if mode != "none" else None)',"罫線の確定"]]},
  merge:{"native_grid_ui.py":[['self.grid.merge(mode, center, confirmed=True)',"結合の確定"]]},
  format:{"native_grid_ui.py":[['self.grid.format(self.format_patch())',"書式の確定"]]},
  batch:{"native_grid_ui.py":[['self.grid.paste_range(data, "values")',"TSVの値貼付"]]},
  formula:{"native_grid_ui.py":[[formulaCommit,"数式の確定"]]},
  data:{"native_data_ui.py":[['self.current_grid().sort_named(self.selected()["id"], keys, temporary=self.temporary)',"明細の並べ替え"],['self.current_grid().append_named(self.selected()["id"])',"明細行の追加"],['self.current_grid().filter_named(item["id"], cond, temporary=self.temporary)',"明細の絞り込み"]]},
  chart:{"native_chart_ui.py":[['self.status("グラフを反映しました。")',"グラフの確定"],['svg_node(node, "title", {}, label)',"SVG図形の描画"]],"spreadsheet_chart.py":[['return {"items": items, "series": chart["series"], "warnings": sorted(set(issues))}',"元データを集計"]]},
  pivot:{"native_pivot_ui.py":[["self.grid().save_pivot(config)","集計の確定"]],"spreadsheet_pivot.py":[["included.append(sheet[\"rows\"][r][\"id\"])","根拠明細の集計"]]},
  functions:{"native_grid_ui.py":[[formulaCommit,"関数の確定"]],"spreadsheet_functions.py":[['spec = FUNCTIONS[name]',"関数の評価"]]},
};
// draw_tableの通常セル値を描画する分岐。装飾文字列用helperのspanとは区別する。
const pivotSourceSheet='candidate["source_sheet"] = source["id"]';
const pivotChartRows='return field_ids, result["headers"], matrix';
const publicCellDraw="                                        t.span(text)";
const travelAnchors={"markdown-convert":{"native_table_ui.py":[["table = from_markdown(doc, name, candidate, numbers)","Markdown候補を作成"],["text = replace_table(source(), candidate, table)","変換を確定"]]},"borders":{"native_grid_ui.py":[["self.grid.borders(mode, self.pen_value() if mode != \"none\" else None)","罫線を確定"]]},"merge-title":{"native_merges.py":[["result.setdefault(\"merges\", []).append(record_for(result, rect))","結合セルを保存"]]},"formula-copy":{"native_grid_ui.py":[[formulaCommit,"式を確定"]],"native_grid.py":[["changed = native_batch.fill(self.sheet, self.bounds, direction, count, series)","相対参照の連続入力"]]},"pivot-preview":{"spreadsheet_pivot.py":[["included.append(sheet[\"rows\"][r][\"id\"])","根拠明細を集計"]],"native_pivot_ui.py":[["self.grid().save_pivot(config)","集計を保存"]]},"chart-preview":{"native_chart_ui.py":[["raw_chart(self.node(\"preview\"), self.book(), chart)","グラフの実プレビュー"],["self.save(text, result)","グラフを保存"]]},"personal-draft":{"pages/workspace.py":[["saved = await personal_request(settings[\"id\"], body)","個人下書きを実保存"]]},"initial-published":{"native_table_ui.py":[[publicCellDraw,"公開表の描画"]],"native_chart_ui.py":[["t.title(label, xmlns=SVG)","実グラフの描画"]]},"pc-focus":{"native_grid_ui.py":[["event.target.focus()","セル選択をフォーカス"],["self.grid.write(text, kind=kind)","変更した入力を確定"]]},"touch-ime":{"native_grid_ui.py":[["event.target.focus()","セルのタッチ選択"],["if self.composing or event.isComposing:","IME変換中の確定を回避"]]},"pending-old":{"native_table_ui.py":[[publicCellDraw,"公開表の描画"]],"native_chart_ui.py":[["t.title(label, xmlns=SVG)","実グラフの描画"]]},"reject-diff":{"components/publication_review.py":[["with t.details(data_native_change=change[\"kind\"]):","承認差分を描画"]],"pages/workspace.py":[["reason = None if accept else value(\"vote-reason\").strip()","差し戻し確定"]]},"rejected-old":{"native_table_ui.py":[[publicCellDraw,"公開表の描画"]],"native_chart_ui.py":[["t.title(label, xmlns=SVG)","実グラフの描画"]]},"approve-diff":{"components/publication_review.py":[["with t.details(data_native_change=change[\"kind\"]):","承認差分を描画"]],"pages/workspace.py":[["reason = None if accept else value(\"vote-reason\").strip()","承認確定"]]},"updated-published":{"native_table_ui.py":[[publicCellDraw,"公開表の描画"]],"native_chart_ui.py":[["t.title(label, xmlns=SVG)","実グラフの描画"]]},"search-current":{"components/shell.py":[["show_options(items + found, message)","公開版検索結果を実表示"]]},"exact-citation":{"actions/reader_ai.py":[["if not await visit(target, citation=True)","実引用版へ遷移"],["state[\"reader_native\"] = ref","引用セルを強調"]]},"pivot-citation":{"actions/reader_ai.py":[["state[\"reader_native\"] = ref","AIから総計を引用"]]},"pivot-search":{"components/ui.py":[["grouped.setdefault(hit[\"document\"], hit)","検索結果を文書別に表示"]],"actions/reader_ai.py":[["state[\"reader_native\"] = ref","検索から総計を引用"]]},"old-archive":{"pages/workspace.py":[["state[\"history_detail\"] = await request(\"documents/\" + key + \"/versions/\" + revision)","固定旧版履歴を取得"]]},"immediate-published":{"native_table_ui.py":[[publicCellDraw,"公開表の描画"]]}};
async function checkpoint(phase,page){
  if(!enabled)return;
  assert.ok(flagContexts.has(page.context()),"native ON identity was not observed for this context");
  assert.ok(!Object.hasOwn(receipts,phase),"duplicate native coverage checkpoint "+phase);
  const report=JSON.parse(await page.evaluate(()=>window.fumiCoverageReport()));
  let steps={};
  const family=phase.split("-")[0];
  if(phase==="base-editor")steps=editAnchors["base-editor"];
  else if(phase.endsWith("-edited"))steps=editAnchors[family]||{};
  else if(phase.startsWith("grid-input-bounds"))steps={"native_grid_ui.py":[["self.grid.structure(axis, action)","行列の境界操作"]]};
  else if(phase==="grid-paste-bounds-1280")steps={"native_grid_ui.py":[['self.grid.paste_range(data, "values")',"TSVの値貼付"]],"native_batch.py":[['raise ValueError("貼り付けるデータは100KB以内です。")',"容量超過を拒否"],['raise ValueError("貼り付ける行列数の上限です。")',"入力範囲超過を拒否"]]};
  else if(phase.startsWith("grid-"))steps={"native_grid_ui.py":[['self.grid.write(text, kind=kind)',"セル入力の確定"]]};
  else if(phase==="guide-gaps-editor")steps={"native_table_ui.py":[['save_state(*change_table(source(), current, str(element("native-existing").value), "delete"))',"表配置の削除"]]};
  else if(phase.startsWith("data-")&&phase.endsWith("-reader"))steps={"native_data_ui.py":[['self.current_grid().sort_named(self.selected()["id"], keys, temporary=self.temporary)',"閲覧時のみ並べ替え"]],"native_table_ui.py":[['body = append(target, "tbody")',"一時表示の再描画"]]};
  else if(phase.startsWith("pivot-")&&phase.endsWith("-source-restore"))steps={"native_grid_ui.py":[["self.grid.undo()","操作の復元"]]};
  else if(phase.startsWith("pivot-")&&phase.endsWith("-reader"))steps={"spreadsheet_data_table.py":[['item["filters"] = []',"閲覧時のみ絞り込み解除"]],"spreadsheet_pivot.py":[['included.append(sheet["rows"][r]["id"])',"根拠明細の集計"]]};
  else if(phase.startsWith("chart-")&&phase.endsWith("-reader"))steps={"native_data_ui.py":[['self.current_grid().filter_named(item["id"], cond, temporary=self.temporary)',"閲覧時のみ絞り込み"]],"native_chart_ui.py":[['svg_node(node, "title", {}, label)',"SVG図形の描画"]]};
  else if(phase.includes("-reader")||phase==="guide-managed-delete-readback")steps={"native_table_ui.py":[[publicCellDraw,"公開表の描画"]]};
  if(family==="review"){
    if(phase.endsWith("-submitted"))steps={"native_grid_ui.py":[[formulaCommit,"数式の確定"]],"pages/workspace.py":[['notify("公開申請中…" if state["view"].get("publication_plan") else "即時公開中…")',"公開申請の実行"]]};
    else if(phase.endsWith("-rejected")||phase.endsWith("-approved"))steps={"components/publication_review.py":[['with t.details(data_native_change=change["kind"]):',"表計算差分を確認"]],"pages/workspace.py":[['reason = None if accept else value("vote-reason").strip()',"承認・差戻し操作"]]};
    else if(phase.endsWith("-archive"))steps={"pages/workspace.py":[['state["history_detail"] = await request("documents/" + key + "/versions/" + revision)',"固定公開版履歴の実取得"]]};
  }
  if(family==="travel"){
    steps=travelAnchors[phase.split("-").slice(2).join("-")];assert.ok(steps,"unknown travel phase "+phase);
  }
  if(family==="perf"){
    if(phase.endsWith("-queue"))steps={"native_grid_ui.py":[["self.message(\"計算を中断しました。入力を保持しています。再試行できます。\")","計算中断時に入力保持"],["raise ValueError(\"計算前に入力が変わりました。新しい入力を保持しています。再試行してください。\")","旧入力の競合時に新入力保持"]]};
    if(phase.endsWith("-input"))steps={"native_grid_ui.py":[["self.grid.write(text, kind=kind)","実セル入力を確定"],["self.rendered_values[pos] = (element, item, derived)","更新値を既存DOMへ反映"]]};
    if(phase.endsWith("-derived"))steps={"native_grid_ui.py":[["self.chart_preview(node(\"grid-live-charts\"), self.grid.table)","更新グラフを実描画"]]};
    if(phase.endsWith("-retry"))steps={"pages/workspace.py":[["if candidate == {k: v for k, v in prior.items() if k not in (\"generation\", \"retry_id\")}:","同じ要求IDの再送"]]};
    if(phase.endsWith("-concurrent"))steps={"pages/workspace.py":[["notify(\"下書きは保存されました。保存中に変更した入力は未保存のままこの画面に保持しています。\")","保存応答中の次の変更を保持"]]};
  }
  if(family==="export"){
    if(phase.endsWith("-preview"))steps={"apis/session.py":[["options[\"cache\"] = \"no-store\"","公開版の再照会"]],"spreadsheet_export.py":[["rows, cols = visible_coords(sheet, bounds, columns)","非表示・未選択範囲を除外"]],"native_export_ui.py":[[exportAckRejection,"同意のない出力を拒否"]]};
    if(phase.endsWith("-formats"))steps={"spreadsheet_export.py":[["return stream.getvalue()","Excelの原本バイトを生成"],["return \"'\" + raw","CSV式注入を保護"],["return target.getvalue().encode(encoding, errors=\"strict\")","CSV文字コードを適用"]]};
    if(phase.endsWith("-print"))steps={"spreadsheet_export.py":[["body.insert(0, 0)","改ページの見出しを繰り返す"]],"native_export_ui.py":[["window.print()","実ブラウザー印刷を開始"]]};
    if(phase.endsWith("-chart"))steps={"spreadsheet_export.py":[["elt(root, \"title\", text=chart[\"title\"])","画像原本を生成"]],"native_export_ui.py":[["zip_.writestr(f\"chart-{i}.svg\", svg_bytes(chart))","実SVGのZIP格納"]]};
    if(phase.endsWith("-stale"))steps={"apis/session.py":[["options[\"cache\"] = \"no-store\"","旧版を再照会"]],"native_export_ui.py":[["self.status(str(exc) or \"取得できません。文書を開き直してください。\")","旧版の出力を拒否"]]};
    if(phase.endsWith("-revoked"))steps={"apis/session.py":[["options[\"cache\"] = \"no-store\"","失効時を再照会"]],"native_export_ui.py":[["self.status(str(exc) or \"取得できません。文書を開き直してください。\")","再読込後の出力を拒否"]]};
  }
  if(family==="import"){
    if(phase.endsWith("-corrupt"))steps={"native_import_ui.py":[["self.status(str(exc) or \"ファイルを解析できません。\")","破損ファイルの拒否"]]};
    if(phase.endsWith("-preview"))steps={"spreadsheet_import.py":[["return candidate(sheet, issues, blocked)","実Excelの値と損失の変換"]],"native_import_ui.py":[["self.node(\"preview\").textContent = \"\\n\".join(lines)","全セルの値をプレビュー"]]};
    if(phase.endsWith("-accepted"))steps={"spreadsheet_import.py":[["raise ValueError(\"未対応項目と値の変換を確認し、同意または中止してください。\")","未同意で変換を拒否"]],"native_import_ui.py":[["self.insert(table)","同意後に新しい表を挿入"]]};
    if(phase.endsWith("-csv-cancel"))steps={"spreadsheet_import.py":[["return candidate(sheet, issues)","CSVの型と値を確定"]],"native_import_ui.py":[["self.status(\"取り込みを取り消しました。本文と添付は変更していません。\")","取消時の原本保持"]]};
    if(phase.endsWith("-submitted"))steps={"native_table_ui.py":[["check_workbook_size(placed)","取込表の容量上限"]],"pages/workspace.py":[["notify(\"公開申請中…\" if state[\"view\"].get(\"publication_plan\") else \"即時公開中…\")","公開申請を実行"]]};
    if(phase.endsWith("-reader"))steps={"native_table_ui.py":[["with t.div(classes=\"table-scroll native-table\", tabindex=\"0\", data_native_table=table[\"id\"]):","承認済み表の表示"]]};
  }
  if(family==="sheets"){
    if(phase.endsWith("-add"))steps={"native_grid.py":[["self.replace_layout(layout_engine.add(self.table, identifier, name, rows, columns), identifier)","シートを追加"]],"spreadsheet_layout.py":[["changed.update(layout_version=1, initial_sheet=changed[\"sheets\"][0][\"id\"])","シート配置を初期化"]]};
    if(phase.endsWith("-reference"))steps={"native_grid_ui.py":[["text = engine.qualified_address(source[\"name\"], target, True)","名前付き範囲参照"]],"spreadsheet_workbook.py":[["return calc.evaluate((\"range\", formula.address(r1, c1), formula.address(r2, c2)))","別シートの範囲を評価"]],"native_grid.py":[["changed = layout_engine.rename(self.table, identifier, name)","改名した数式参照を更新"]]};
    if(phase.endsWith("-layout"))steps={"native_grid_ui.py":[["self.grid.sheet_hide(not self.grid.sheet.get(\"hidden\"))","シートを表示・非表示"],["self.grid.sheet_delete(self.chart_refs(self.grid.table[\"id\"], self.sheet_removal))","削除確認の実操作"]],"native_grid.py":[["self.replace_layout(layout_engine.initial(self.table, identifier), identifier)","初期表示シートを選択"]]};
    if(phase.endsWith("-pivot"))steps={"native_pivot_ui.py":[["raise ValueError(\"集計元シートの範囲を確認してください。\")","範囲外の参照を拒否"],[pivotSourceSheet,"別シートを集計元に設定"],["self.grid().save_pivot(config)","集計定義を確定"]]};
    if(phase.endsWith("-chart"))steps={"spreadsheet_chart.py":[[pivotChartRows,"異なるシートのピボットを描画"],['rect = data.table(sheet, chart["named"])["range"] if chart.get("named") else chart["range"]',"名前付き明細をグラフへ接続"]],"native_chart_ui.py":[["append(parent, \"h4\", chart[\"title\"])","グラフの実値を取得"],["self.save(text, result)","グラフを本文に確定"]]};
    if(phase.endsWith("-recalc"))steps={"native_grid.py":[["raise ValueError(\"集計元のシートは参照するピボットを変更してから削除してください。\")","参照中のシート削除を拒否"]],"spreadsheet_workbook.py":[["calc.cells[pos][\"result\"] = results[pos]","別シートの式を再計算"]]};
    if(phase.endsWith("-submitted"))steps={"pages/workspace.py":[["notify(\"公開申請中…\" if state[\"view\"].get(\"publication_plan\") else \"即時公開中…\")","全シート版を公開申請"]],"native_inline_ui.py":[["tabs = append(block, \"div\", aria_label=\"表のシートタブ\",","本文内シート切替を描画"]]};
    if(phase.endsWith("-reader"))steps={"native_table_ui.py":[["pane.hidden = str(pane.getAttribute(\"data-reader-sheet-view\")) != identifier","公開版シート切替"]]};
  }
  if(family==="rules"){
    if(phase.endsWith("-validation"))steps={"native_grid.py":[["rule_engine.check_edit(self.sheet, sheet, attempted)","違反候補の検査"]],"spreadsheet_rules.py":[["changed.add(data.cell_address(rm[r], cm[c]))","実入力位置を照合"]]};
    if(phase.endsWith("-warn"))steps={"native_rule_ui.py":[["saved = self.grid().rule_set(group, config, current)","入力規則を設定"]],"spreadsheet_rules.py":[["return \"、\".join(","警告の表示文生成"]]};
    if(phase.endsWith("-format"))steps={"native_grid_ui.py":[["append_decorations(cell, overlay.get((ar, ac), {}), add)","条件書式の描画"]],"spreadsheet_rules.py":[["target[\"bar\"] = round(abs(value[\"value\"]) * 100 / maximum, 2) if maximum else 0","データバーの算定"]]};
    if(phase.endsWith("-protected"))steps={"native_grid.py":[["raise ValueError(\"保護セルを含む操作は実行できません。解除してから操作してください。\")","保護セルを含む操作を拒否"]]};
    if(phase.endsWith("-unlocked"))steps={"native_rule_ui.py":[["self.grid().rule_remove(self.group(), text(\"existing\"))","明示的な解除操作"]],"native_grid.py":[["target.setdefault(\"removed_rules\", []).append(identifier)","解除履歴を保存"]]};
    if(phase.endsWith("-save-refused"))steps={"pages/workspace.py":[['saved = await request("documents/" + key + "/personal-draft", "PUT", body)',"作業版の保存要求"]],"apis/session.py":[['message = (await response.json())["detail"]',"保存時の応答を確認"]]};
    if(phase.endsWith("-submitted"))steps={"native_inline_ui.py":[["overlay = rule_engine.appearance(sheet)","作業版の規則を再描画"]],"pages/workspace.py":[["notify(\"公開申請中…\" if state[\"view\"].get(\"publication_plan\") else \"即時公開中…\")","公開申請の実行"]]};
    if(phase.endsWith("-reader"))steps={"native_table_ui.py":[["draw_decorations(overlay.get((ar, ac), {}))","公開版の条件書式描画"]],"spreadsheet_rules.py":[["target[\"bar\"] = round(abs(value[\"value\"]) * 100 / maximum, 2) if maximum else 0","公開版のデータバー算定"]]};
  }
  if(family==="evidence"){
    if(phase.endsWith("-cell"))steps={"actions/reader_ai.py":[['state["reader_native"] = ref',"セル根拠の引用"]],"spreadsheet_display.py":[['result = {"JPY": "¥", "USD": "$", "EUR": "€", "GBP": "£"}[parts[1]] + result',"通貨書式を適用"]],"native_table_ui.py":[[publicCellDraw,"セルの描画"]]};
    else if(phase.endsWith("-chart"))steps={"actions/reader_ai.py":[['state["reader_native"] = ref',"グラフ根拠の引用"]],"native_chart_ui.py":[['t.td("欠測" if value is None else str(value), **quote)',"系列値の描画"]]};
    else if(phase.endsWith("-pivot"))steps={"actions/reader_ai.py":[['state["reader_native"] = ref',"集計根拠の引用"]],"spreadsheet_pivot.py":[['included.append(sheet["rows"][r]["id"])',"根拠明細の集計"]]};
    else if(phase.endsWith("-stale")||phase.endsWith("-revoked"))steps={"actions/reader_ai.py":[['state.update(message="引用した版を参照できません。別の版への切り替えは行いません。", error=True)',"旧版引用を拒否"]],"runtime/reader_state.py":[['turn.update(result=None, unavailable=True)',"失効スニペットを消去"]]};
  }
  const required=["app.py","apis/session.py","components/ui.py",...((family==="review"&&(phase.endsWith("-rejected")||phase.endsWith("-approved"))||family==="travel"&&phase.endsWith("-diff"))?[]:["native_table_ui.py"]),...Object.keys(steps)];
  harness.checkedReport(report,plan,[...new Set(required)]);
  receipts[phase]={
    trace_schema:2,sha:harness.sha,distribution,workflow:"native-spreadsheet",
    scope:"native-on / "+phase,standard_build_unchanged:true,external_browser_requests:0,
    source_inventory:plan,excluded:harness.excluded,
    production_gate:"not evaluated",feature_flag:"on-for-fixture",feature_flag_observed:true,
    ...harness.traceReceipt(report,plan,steps),
  };
}
function finish(stage,observations){
  if(!enabled)return;
  assert.ok(Object.keys(receipts).length>0);
  assert.equal(harness.distributionFingerprint(),distribution);
  assert.equal(observations.externalRequests,0);
  assert.equal(observations.pageErrors,0);
  const browser=observations.browser.replace(/^Chromium /,"");
  for(const receipt of Object.values(receipts))receipt.browser=browser;
  fs.writeFileSync(process.env.FUMITSUGI_NATIVE_COVERAGE_OUTPUT,JSON.stringify({
    stage,observations,receipts,
  },null,2)+"\n",{flag:"wx"});
}
module.exports={route,checkpoint,finish};
