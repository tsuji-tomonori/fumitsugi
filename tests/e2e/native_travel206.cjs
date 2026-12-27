const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const fixtures=require("./native_travel_fixture.json");

function expected(input,revised=false){
  const rows=input.rows.map((row,i)=>[row[0],row[1],revised&&i===2?input.revisedQuantity:row[2],row[3]]);
  const amounts=rows.map(row=>row[2]*row[3]),departments={},months={},cross={};
  for(let i=0;i<rows.length;i++){const [dep,month]=rows[i],amount=amounts[i];departments[dep]=(departments[dep]||0)+amount;months[month]=(months[month]||0)+amount;cross[dep+"/"+month]=(cross[dep+"/"+month]||0)+amount}
  return {rows,amounts,departments,months,cross,total:amounts.reduce((a,b)=>a+b,0)};
}
function sheetValues(book,exp){
  const sheet=book.tables[0].sheets[0],cell=(r,c)=>sheet.cells.find(x=>x.row===sheet.rows[r].id&&x.column===sheet.columns[c].id),formulas=[],amounts=[];
  for(let i=0;i<3;i++){
    const row=i+1;for(let c=0;c<4;c++)assert.equal(cell(row,c).input.value,exp.rows[i][c]);
    assert.equal(cell(row,4).formula,"=C"+(row+1)+"*D"+(row+1));assert.equal(cell(row,4).result.value,exp.amounts[i]);formulas.push(cell(row,4).formula);amounts.push(cell(row,4).result.value);
  }
  assert.equal(sheet.merges.length,1);const merge=sheet.merges[0];assert.equal(merge.first_row,sheet.rows[10].id);assert.equal(merge.last_row,sheet.rows[10].id);assert.equal(merge.first_column,sheet.columns[0].id);assert.equal(merge.last_column,sheet.columns[4].id);
  assert.equal(cell(10,0).input.value,"旅費明細の表題");
  const pivot=sheet.pivot_views[0];assert.deepEqual(pivot.source,{first_row:sheet.rows[0].id,last_row:sheet.rows[3].id,first_column:sheet.columns[0].id,last_column:sheet.columns[4].id});
  assert.equal(pivot.rows[0].column,sheet.columns[0].id);assert.equal(pivot.columns[0].column,sheet.columns[1].id);assert.equal(pivot.values[0].column,sheet.columns[4].id);assert.equal(pivot.values[0].aggregate,"sum");
  assert.equal(book.chart_views[0].pivot,pivot.id);
  return {formulas,amounts,sourceRange:"A1:E4",mergedCaption:"A11:E11"};
}
const FIRST_TRACE=new Set(["markdown-convert","borders","merge-title","formula-copy","pivot-preview","chart-preview","personal-draft","initial-published"]);
module.exports=async function nativeTravel206(browser,origin,input,external,errors,capture=async()=>{},traceSegment=null){
  const width=input.width,mobile=width!==1280;
  const createContext=()=>browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  assert.ok(traceSegment===null||["before","after"].includes(traceSegment),"invalid travel trace segment");
  let context=await createContext();
  try{
    await coverage.route(context,origin,external,traceSegment!=="after");
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"},reviewer={Authorization:"Bearer review-fixture"},reader={Authorization:"Bearer reader-fixture"};
    async function req(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,data,headers})}
    async function api(resource,method="GET",data,headers=owner){const r=await req(resource,method,data,headers);assert.ok(r.ok(),resource+" "+r.status()+" "+await r.text());return r.json()}
    const groupData={kind:"プロジェクト",name:"旅費206 "+input.id,leaders:["reviewer"],members:["writer"]};
    const group=await api("groups","POST",groupData),doc=await api("documents","POST",{project:group.id,steps:["project_leader"]},writer);
    const resource="documents/"+doc.id,title="旅費明細206 "+input.id,tail="## 別のMarkdown文書\n|分類|説明|\n|---|---|\n|既存|残す|\n添付: [旅費添付.txt](旅費添付.txt)";
    const source="## 旅費\n旅費の計算\n|部署|月|数量|単価|金額|\n|---|---|---:|---:|---:|\n"+input.rows.map(r=>"|"+r.join("|")+"||").join("\n")+"\n|旅費明細の表題|||||\n"+tail;
    const attachment=Buffer.from("旅費原本 "+input.id),before=expected(input),after=expected(input,true),stages=[];
    let page;
    async function actor(token,url){const p=await context.newPage();p.on("pageerror",e=>errors.push(e.message));p.on("console",m=>{if(m.type()==="error")console.error(input.id,m.text())});await p.addInitScript(t=>localStorage.setItem("access",t),token);await p.goto(origin+url);return p}
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=()=>page.locator("#body"),book=()=>page.locator("#native-book").inputValue().then(JSON.parse);
    const dialog=()=>page.locator("#native-grid-dialog"),grid=()=>page.locator("#grid-scroll"),cell=(r,c)=>grid().locator('[data-grid-row="'+r+'"][data-grid-column="'+c+'"]');
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    async function select(r,c,tr,tc){await click(r,c);if(mobile){await button("タッチ範囲の終点を選択").tap();await click(tr,tc)}else await cell(tr,tc).click({modifiers:["Shift"]})}
    const capturedBeforeAction=new Set(["markdown-convert","pivot-preview","chart-preview","reject-diff","approve-diff","pivot-search"]);
    const checkpoint=name=>{
      if(traceSegment!==null&&FIRST_TRACE.has(name)!==(traceSegment==="before"))return;
      return coverage.checkpoint("travel-"+input.id+"-"+name,page);
    };
    async function take(name,selector){
      stages.push(name);console.error("travel",input.id,name);await capture(name,page,selector);
      if(!capturedBeforeAction.has(name))await checkpoint(name);
    }
    async function openDetails(name,root=dialog()){const summary=root.getByText(name,{exact:true});if(!await summary.evaluate(el=>el.closest("details").open))await summary.click()}
    async function saveDraft(){const sent=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await sent).status(),200);return (await api(resource+"/personal-draft","GET",undefined,writer)).draft}
    async function submit(){await button("公開申請へ").click();const sent=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");await button("申請する").click();const response=await sent;assert.equal(response.status(),201,await response.text());return response.json()}
    async function decide(accept,check=false){
      page=await actor("review-fixture","#/workspace/"+doc.id);
      const btn=button(accept?"この版を承認":"差し戻す");await btn.waitFor({timeout:60000});
      if(check){const region=page.getByRole("region",{name:"公開承認の差分"});await region.waitFor();assert.match(await region.innerText(),/セル|集計|グラフ/);await take(accept?"approve-diff":"reject-diff",'[aria-label="公開承認の差分"]')}
      if(!accept)await page.locator("#vote-reason").fill("根拠明細を再確認してください");
      const sent=page.waitForResponse(r=>r.url().endsWith("/votes")&&r.request().method()==="POST");await btn.click();const response=await sent;assert.equal(response.status(),200);const result=await response.json();if(check)await checkpoint(accept?"approve-diff":"reject-diff");await page.close();return result;
    }
    async function border(r,c,side,scope=cell(r,c)){return scope.evaluate((el,side)=>{const s=getComputedStyle(el);return [s.getPropertyValue("border-"+side+"-style"),s.getPropertyValue("border-"+side+"-width"),s.getPropertyValue("border-"+side+"-color")]},side)}
    const navy=["double","3px","rgb(34, 51, 102)"],gray=["dotted","1px","rgb(128, 128, 128)"],captionNavy={kind:"svg-double",color:"#223366",outer:6,mask:4,inner:2};
    async function captionBorder(scope){
      const svg=decodeURIComponent(await scope.evaluate(el=>getComputedStyle(el).backgroundImage));
      assert.match(svg,/<mask id="merged-edge-[0-9]+">/);
      const paths=[...svg.matchAll(/stroke="(#[0-9a-f]+|black)" stroke-width="([0-9.]+)"/g)];
      const color=paths.find(p=>p[1]!=="black")?.[1],widths=paths.filter(p=>p[1]===color).map(p=>Number(p[2])),mask=paths.find(p=>p[1]==="black");
      return {kind:"svg-double",color,outer:Math.max(...widths),mask:Number(mask?.[2]),inner:Math.min(...widths)};
    }
    const p=key=>page.locator("#grid-pivot-"+key),c=key=>page.locator("#native-chart-"+key);
    page=await actor("editor-fixture","#/workspace/"+doc.id);await body().fill(source,{timeout:60000});await page.locator("#title").fill(title);
    await page.locator("#files").setInputFiles({name:"旅費添付.txt",mimeType:"text/plain",buffer:attachment});
    await page.locator("#native-tools summary").click();await button("変換候補を更新").click();assert.equal(await page.locator("#native-candidate option").count(),2);
    await page.locator("#native-candidate").selectOption("0");await page.locator("#native-name").fill("旅費明細");await page.locator("#native-numeric").fill("3,4");
    await button("表計算に変換").click();await take("markdown-convert","#native-confirm-preview");await button("変換を確定").click();await checkpoint("markdown-convert");
    assert.ok((await body().inputValue()).includes(tail));assert.equal((await book()).tables.length,1);
    const tableId=(await book()).tables[0].id;
    await button("整形編集").click();await button("表を拡大表示").click();
    // Reserve output rows before the title and before adding merges or calculated dependencies.
    await click(4,0);await openDetails("行の操作");for(let i=0;i<6;i++)await button("行を挿入").click();
    assert.equal(await cell(10,0).innerText(),"旅費明細の表題");
    await select(0,0,3,4);await openDetails("罫線");
    async function apply(mode,kind,color,n){await page.locator("#grid-border-placement").selectOption(mode);await page.locator("#grid-border-line").selectOption(kind);await page.locator("#grid-border-width").fill(String(n));await button(color).click();await button("選択範囲に罫線を適用").click()}
    await apply("outer","double","紺",3);await apply("vertical","dotted","灰",1);await apply("horizontal","dotted","灰",1);
    assert.deepEqual(await border(0,0,"top"),navy);assert.deepEqual(await border(1,0,"right"),gray);
    await take("borders","#grid-scroll");
    await select(10,0,10,4);await openDetails("セルの結合・解除");await page.locator("#grid-merge-center").check();await button("結合する").click();
    if(await button("左上だけ残して結合").isVisible())await button("左上だけ残して結合").click();
    assert.equal(await cell(10,0).getAttribute("colspan"),"5");await apply("outer","double","紺",3);assert.deepEqual(await captionBorder(cell(10,0)),captionNavy);await take("merge-title","#grid-scroll");
    await click(1,4);await openDetails("数式バー");const bar=()=>page.locator("#grid-formula-text");await bar().fill("=C2*D2");await button("数式を確定").click();
    await openDetails("コピー・連続入力・検索置換");await page.locator("#grid-fill-count").fill("2");await button("選択範囲から連続入力").click();
    for(let i=0;i<3;i++){await click(i+1,4);assert.equal(await cell(i+1,4).innerText(),String(before.amounts[i]));assert.equal(await bar().inputValue(),"=C"+(i+2)+"*D"+(i+2))}
    await take("formula-copy","#grid-formula-status");
    await select(0,0,3,4);await openDetails("ピボットテーブル");await button("集計元を指定").click();
    await p("destination").fill("A6");await p("row-0").selectOption("c1");await p("column-0").selectOption("c2");await p("value-0").selectOption("c5");await p("aggregate-0").selectOption("sum");
    await button("集計を更新・プレビュー").click();const preview=p("preview");
    function checkMatrix(matrix,exp){
      assert.equal(matrix.length,4);const headers=matrix[0],rows=matrix.slice(1);assert.equal(headers.length,Object.keys(exp.months).length+2);
      assert.equal(headers[0],"行項目");assert.match(headers.at(-1),/^総計 \/ 合計/);
      const months=headers.slice(1,-1).map(text=>{const m=/^([^ ]+) \/ 合計/.exec(text);assert.ok(m,text);return m[1]});assert.deepEqual([...months].sort(),Object.keys(exp.months).sort());
      for(const [dep,amount] of Object.entries(exp.departments)){const row=rows.find(line=>line[0]===dep);assert.ok(row);assert.deepEqual(row.slice(1,-1),months.map(m=>Object.hasOwn(exp.cross,dep+"/"+m)?String(exp.cross[dep+"/"+m]):"該当なし"));assert.equal(row.at(-1),String(amount))}
      const total=rows.find(line=>line[0]==="総計");assert.deepEqual(total.slice(1,-1),months.map(m=>String(exp.months[m])));assert.equal(total.at(-1),String(exp.total));
    }
    async function checkPivot(exp,scope=preview){
      const matrix=[await scope.locator("thead th").allTextContents(),...await scope.locator("tbody tr").evaluateAll(rows=>rows.map(row=>[row.cells[0].textContent,...Array.from(row.querySelectorAll("summary")).map(n=>n.textContent)]))];checkMatrix(matrix,exp);return matrix;
    }
    await checkPivot(before);await take("pivot-preview","#grid-pivot-preview");await button("集計を反映").click();const pivotId=await p("existing").inputValue();assert.ok(pivotId);await checkpoint("pivot-preview");
    await button("本文へ反映して戻る").click();await button("Markdown原文").click();
    await body().evaluate(el=>{const cursor=el.value.indexOf("\n## 別のMarkdown文書");el.setSelectionRange(cursor,cursor)});
    if(!await c("source").isVisible())await page.locator("#native-chart-controls summary").click();
    await c("source").selectOption("pivot:"+pivotId);await button("参照する項目を更新").click();await c("category").selectOption("p:label");
    const seriesOptions=await c("series-0").locator("option").evaluateAll(els=>els.map(el=>el.value));const totalField=seriesOptions.find(v=>v.startsWith("p:総計"));assert.ok(totalField,seriesOptions);await c("series-0").selectOption(totalField);
    await c("name-0").fill("部署金額");await c("title").fill("部署別旅費");await c("alt").fill("部署別の旅費合計");await c("unit").fill("円");
    await button("グラフをプレビュー").click();const graph=c("preview");
    async function chartValues(scope,exp){const values=await scope.locator("[data-chart-mark]").evaluateAll(els=>els.map(el=>el.getAttribute("aria-label")||""));for(const amount of Object.values(exp.departments))assert.ok(values.some(t=>t.endsWith(": "+amount+" 円")||t.endsWith(": "+amount)),values);assert.equal(values.length,Object.keys(exp.departments).length);return values}
    await chartValues(graph,before);await take("chart-preview","#native-chart-preview");await button("グラフを本文へ反映").click();const chartId=await c("existing").inputValue();assert.ok(chartId);await checkpoint("chart-preview");
    const firstDraft=await saveDraft();const firstStored=sheetValues(firstDraft.spreadsheet,before);assert.equal(firstDraft.spreadsheet.tables[0].id,tableId);
    assert.ok(firstDraft.text.includes(tail));assert.equal(firstDraft.attachments.find(a=>a.name==="旅費添付.txt").data,attachment.toString("base64"));
    await page.waitForFunction(()=>document.querySelector("#operation-status")?.textContent.includes("下書きを保存しました"));
    await take("personal-draft","#operation-status");const firstSubmit=await submit();await page.close();
    const firstApproval=await decide(true),oldVersion=firstApproval.published;assert.equal(oldVersion,firstSubmit.draft);
    const original=await api(resource,"GET",undefined,reader);assert.equal(original.id,oldVersion);assert.deepEqual(original.spreadsheet,firstDraft.spreadsheet);
    async function readerView(exp,revision,shot){
      page=await actor("reader-fixture","#/documents/"+doc.id);const table=page.locator(".reader-section .native-table").first(),chart=page.locator('[data-chart-id="'+chartId+'"]');await table.waitFor({timeout:60000});
      async function numeric(target,expected){
        assert.equal(await target.innerText(),String(expected));
        assert.equal(await target.getAttribute("data-native-number-nowrap"),"true");
        const observed=await target.evaluate(el=>{
          const text=document.createTreeWalker(el,NodeFilter.SHOW_TEXT).nextNode(),range=document.createRange();
          range.selectNodeContents(text);
          return {lines:new Set([...range.getClientRects()].filter(r=>r.width&&r.height).map(r=>Math.round(r.top))).size,wrap:getComputedStyle(el).whiteSpace,label:el.getAttribute("aria-label")};
        });
        assert.equal(observed.lines,1);assert.equal(observed.wrap,"nowrap");assert.ok(observed.label.endsWith(" "+expected));
        console.log("QA192-travel",JSON.stringify({case:input.id,width,shot,expected,...observed}));
      }
      for(let i=0;i<3;i++)await numeric(table.locator('[data-native-row="'+(i+1)+'"][data-native-column="4"]'),exp.amounts[i]);
      await numeric(table.locator('[data-native-row="8"][data-native-column="3"]'),exp.total);
      const top=table.locator('[data-native-row="0"][data-native-column="0"]'),inside=table.locator('[data-native-row="1"][data-native-column="0"]');
      const caption=table.locator('[data-native-row="10"][data-native-column="0"]'),drawnBorders={navy:await border(0,0,"top",top),gray:await border(1,0,"right",inside),caption:await captionBorder(caption)};assert.deepEqual(drawnBorders,{navy,gray,caption:captionNavy});
      assert.equal(await caption.getAttribute("colspan"),"5");
      const marks=await chartValues(chart,exp),pivotMatrix=[];for(let r=5;r<=8;r++){const line=[];for(let c=0;c<4;c++)line.push(await table.locator('[data-native-row="'+r+'"][data-native-column="'+c+'"]').innerText());pivotMatrix.push(line)}checkMatrix(pivotMatrix,exp);
      assert.equal((await api(resource,"GET",undefined,reader)).id,revision);
      if(shot){
        const selectors={
          "initial-published":'.reader-section .native-table [data-native-row="0"][data-native-column="0"]',
          "pending-old":'.reader-section .native-table [data-native-row="8"][data-native-column="3"]',
          "rejected-old":'[data-chart-id="'+chartId+'"]',
          "updated-published":'.reader-section .native-table [data-native-row="3"][data-native-column="4"]'
        };
        const selector=selectors[shot];assert.ok(selector,shot);
        await page.locator(selector).evaluate(el=>el.scrollIntoView({block:"center",inline:"center"}));
        await take(shot,selector);
      }
      return {drawnBorders,marks,pivotMatrix,revision};
    }
    const oldDraw=await readerView(before,oldVersion,"initial-published");await page.close();
    // Both independent trace segments still exercise and assert the entire business journey.
    // Only the selected half installs instrumentation; continue across the real published DB state.
    if(traceSegment!==null){
      await context.close();context=await createContext();
      await coverage.route(context,origin,external,traceSegment==="after");
      const boundary=await api(resource,"GET",undefined,reader);
      assert.equal(boundary.id,oldVersion);assert.deepEqual(boundary.spreadsheet,original.spreadsheet);
    }
    page=await actor("editor-fixture","#/workspace/"+doc.id);await body().waitFor({timeout:60000});await button("整形編集").click();await button("表を拡大表示").click();
    await click(3,2);await button("セルを編集").click();const value=page.locator("#grid-value");await value.fill(String(input.revisedQuantity));await button("セル入力を確定").click();
    assert.equal(await cell(3,4).innerText(),String(after.amounts[2]));
    // Real horizontal scroll and focus on a cell outside the narrow visible span.
    await grid().evaluate(el=>{el.scrollLeft=el.scrollWidth});await click(3,4);assert.equal(await cell(3,4).getAttribute("tabindex"),"0");assert.equal(await cell(3,4).evaluate(el=>el===document.activeElement),true);
    const horizontal=await grid().evaluate(el=>({scroll:el.scrollLeft,content:el.scrollWidth,viewport:el.clientWidth}));if(mobile){assert.ok(horizontal.content>horizontal.viewport);assert.ok(horizontal.scroll>0)}
    if(mobile){
      await click(10,0);await button("セルを編集").click();const cdp=await context.newCDPSession(page);await cdp.send("Input.imeSetComposition",{text:"仮",selectionStart:1,selectionEnd:1});await value.press("Enter");assert.equal(await value.isVisible(),true);await cdp.send("Input.imeSetComposition",{text:"",selectionStart:0,selectionEnd:0});await button("セル入力を取消").click();assert.equal(await cell(10,0).innerText(),"旅費明細の表題");await take("touch-ime","#grid-scroll");
    }else await take("pc-focus","#grid-scroll");
    await button("本文へ反映して戻る").click();const updatedDraft=await saveDraft();const newStored=sheetValues(updatedDraft.spreadsheet,after);assert.equal(updatedDraft.spreadsheet.tables[0].id,tableId);
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,original.spreadsheet);
    const pending=await submit();await page.close();
    const pendingDraw=await readerView(before,oldVersion,"pending-old");await page.close();
    const rejected=await decide(false,true);assert.equal(rejected.published,oldVersion);
    const rejectedDraw=await readerView(before,oldVersion,"rejected-old");await page.close();
    page=await actor("editor-fixture","#/workspace/"+doc.id);await body().waitFor({timeout:60000});
    // Personal draft is owner-scoped; resubmit the same corrected content through the actual form.
    if(await button("自分の作業を読み込む").isVisible())await button("自分の作業を読み込む").click();
    assert.ok((await book()).tables[0].id===tableId);assert.equal(sheetValues(await book(),after).amounts[2],after.amounts[2]);
    const submitted=await submit();await page.close();assert.notEqual(submitted.draft,pending.draft);
    const approved=await decide(true,true),newVersion=approved.published;assert.equal(newVersion,submitted.draft);
    const latest=await api(resource,"GET",undefined,reader);assert.equal(latest.id,newVersion);assert.deepEqual(latest.spreadsheet,updatedDraft.spreadsheet);
    const newDraw=await readerView(after,newVersion,"updated-published");
    // Search result comes from the current published object, then AI citation opens exact version and cell.
    const searchResponse=page.waitForResponse(r=>r.url().endsWith("/api/search")&&r.request().method()==="POST"&&r.request().postDataJSON().query===title);await page.locator("#screen-search").fill(title);const search=await (await searchResponse).json();const searchHit=search.find(x=>x.document===doc.id&&x.revision===newVersion);assert.ok(searchHit,JSON.stringify(search));await page.locator("#suggestions").getByRole("option").filter({hasText:title}).waitFor();await take("search-current","#suggestions");await page.locator("#screen-search").press("Escape");
    const panel=page.locator("#reader-panel-ai");
    async function ask(query){
      if(mobile){if(!await page.locator("#reader-drawer").isVisible())await button("AIを開く").tap()}
      else if(!await panel.evaluate(el=>el.open))await panel.locator("summary").click();
      const ai=page.waitForResponse(r=>r.url().endsWith("/api/answers")&&r.request().method()==="POST");
      await panel.getByRole("textbox",{name:"質問を入力"}).fill(query);
      await panel.getByRole("button",{name:"質問する",exact:true}).click();
      const answer=await (await ai).json();
      await panel.locator(".reader-turn").last().getByText(query,{exact:true}).waitFor();
      return answer;
    }
    const answer=await ask("旅費明細 E4 金額");
    const citation=answer.citations.find(c=>c.revision===newVersion&&c.native?.table===tableId&&c.native?.kind==="cell"&&c.native?.row===3&&c.native?.column===4);assert.ok(citation,JSON.stringify(answer));
    await panel.locator(".reader-turn").last().getByRole("button",{name:"引用した版と節を開く",exact:true}).nth(answer.citations.indexOf(citation)).click();const mark=page.locator("[data-native-citation]");await mark.waitFor();assert.equal(await mark.getAttribute("data-native-row"),"3");assert.equal(await mark.getAttribute("data-native-column"),"4");assert.equal(await mark.innerText(),String(after.amounts[2]));assert.equal(await mark.getAttribute("data-native-number-nowrap"),"true");
    const selected=await mark.evaluate(el=>{
      const range=document.createRange(),text=document.createTreeWalker(el,NodeFilter.SHOW_TEXT).nextNode();
      range.selectNodeContents(text);const rects=[...range.getClientRects()].filter(r=>r.width&&r.height);
      const s=getSelection();s.removeAllRanges();s.addRange(range);const value=s.toString();s.removeAllRanges();
      return {value,lines:new Set(rects.map(r=>Math.round(r.top))).size};
    });
    assert.deepEqual(selected,{value:String(after.amounts[2]),lines:1});
    console.log("QA192-citation",JSON.stringify({case:input.id,width,...selected}));
    await take("exact-citation","[data-native-citation]");
    const totalQuery="ピボット 行総計 列総計 D9 金額 "+after.total;
    async function openTotal(hit,link){
      assert.equal(hit.document,doc.id);assert.equal(hit.revision,newVersion);
      assert.equal(hit.native.table,tableId);assert.equal(hit.native.kind,"pivot");
      assert.equal(hit.native.range,"D9");assert.equal(hit.native.source_range,"A1:E4");
      assert.equal(hit.native.row,8);assert.equal(hit.native.column,3);
      await link.click();
      const totalCell=page.locator('[data-native-citation][data-native-row="8"][data-native-column="3"]');
      await totalCell.waitFor();await page.waitForFunction(()=>document.activeElement?.hasAttribute("data-native-citation"));
      assert.equal(await totalCell.evaluate(el=>el===document.activeElement),true);
      assert.equal(await mark.count(),1);
      assert.equal(new URLSearchParams(new URL(page.url()).hash.split("?")[1]).get("revision"),newVersion);
      const value=await totalCell.innerText();assert.equal(value,String(after.total));
      return {document:hit.document,revision:hit.revision,row:hit.native.row,column:hit.native.column,value:Number(value)};
    }
    const totals=await ask(totalQuery);
    const aggregateCitation=await openTotal(totals.citations[0],panel.locator(".reader-turn").last().getByRole("button",{name:"引用した版と節を開く",exact:true}).first());
    await take("pivot-citation","[data-native-citation]");
    await page.goto(origin+"#/documents");
    await page.locator("#search").fill(totalQuery);
    const results=page.waitForResponse(r=>r.url().endsWith("/api/search")&&r.request().method()==="POST"&&r.request().postDataJSON().query===totalQuery);
    await button("検索").click();
    const totalHit=(await (await results).json()).find(x=>x.document===doc.id);
    const resultPanel='div.panel:has(strong:text-is("'+title+'")):has(.quote)';
    const item=page.locator(resultPanel);
    const excerpt=await item.locator(".quote").innerText();
    assert.equal(excerpt,totalHit.text);assert.ok(excerpt.includes(String(after.total)));assert.doesNotMatch(excerpt,/text:/);
    await take("pivot-search",resultPanel+" .quote");
    const aggregateSearch=await openTotal(totalHit,item.locator("xpath=following-sibling::button[1]").filter({hasText:"引用箇所を開く"}));
    await checkpoint("pivot-search");await page.close();
    page=await actor("editor-fixture","#/workspace/"+doc.id);await button("公開履歴を確認").waitFor({timeout:60000});await button("公開履歴を確認").click();const histories=button("この公開版の内容を確認");await histories.last().click();
    const archive=page.locator('[data-archive-revision="'+oldVersion+'"]');await archive.waitFor();assert.equal(await archive.locator('[data-native-row="3"][data-native-column="4"]').innerText(),String(before.amounts[2]));assert.match(await archive.innerText(),new RegExp(String(before.total)));
    const archived=await api(resource+"/versions/"+oldVersion,"GET",undefined,writer);assert.deepEqual(archived.spreadsheet,original.spreadsheet);const archiveStored=sheetValues(archived.spreadsheet,before);await take("old-archive",'[data-archive-revision="'+oldVersion+'"]');await page.close();
    assert.equal((await req(resource+"?revision="+oldVersion,"GET",undefined,reader)).status(),404);
    assert.equal((await req(resource+"/versions/"+oldVersion,"GET",undefined,reader)).status(),403);
    // Immediate-publication branch created separately, with an independent publication event.
    const instant=await api("documents","POST",{project:group.id},writer),instantPath="documents/"+instant.id;
    page=await actor("editor-fixture","#/workspace/"+instant.id);await body().fill("## 即時公開\n|項目|金額|\n|---|---:|\n|旅費|"+after.total+"|",{timeout:60000});await page.locator("#title").fill("即時公開206 "+input.id);
    await page.locator("#native-tools summary").click();await button("変換候補を更新").click();await page.locator("#native-candidate").selectOption("0");await page.locator("#native-name").fill("即時公開表");await page.locator("#native-numeric").fill("2");await button("表計算に変換").click();await button("変換を確定").click();
    await button("公開へ").click();const direct=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");await button("即時公開する").click();const directResponse=await direct;assert.equal(directResponse.status(),201);const immediate=await directResponse.json();
    const directBook=(await api(instantPath,"GET",undefined,reader)).spreadsheet;const directValue=directBook.tables[0].sheets[0].cells.find(el=>el.row==="r2"&&el.column==="c2").input.value;assert.equal(directValue,after.total);
    await page.close();
    page=await actor("reader-fixture","#/documents/"+instant.id);const instantCell=page.locator('.native-table [data-native-row="1"][data-native-column="1"]');await instantCell.waitFor({timeout:60000});assert.equal(await instantCell.innerText(),String(after.total));await take("immediate-published",".reader-section");await page.close();
    // A permission change blocks current evidence, stale revision, publication and source read.
    const viewers=await api("groups","POST",{kind:"部署",name:"閲覧限定206 "+input.id,leaders:["reviewer"],members:[]});
    await api(resource+"/settings","PUT",{project:group.id,steps:["project_leader"],viewers:[viewers.id],expected:approved.sequence},reviewer);
    assert.equal((await api("answers","POST",{query:"旅費明細 E4 金額",document:doc.id},reader)).status,"根拠不足");
    const revokedReader=(await req(resource+"?revision="+newVersion,"GET",undefined,reader)).status();assert.equal(revokedReader,404);
    await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});const revokedEditor=(await req(resource+"/versions/"+oldVersion,"GET",undefined,writer)).status();assert.equal(revokedEditor,403);
    return {case:"travel-"+input.id,width,document:doc.id,touchEmulated:mobile,physicalDevice:false,stages,horizontal,oldVersion,newVersion,old:before,new:after,firstStored,newStored,archiveStored,oldDraw,pendingDraw,rejectedDraw,newDraw,search:{document:searchHit.document,revision:searchHit.revision},citation:{document:citation.document,revision:citation.revision,row:citation.native.row,column:citation.native.column},aggregateCitation,aggregateSearch,immediate:{revision:immediate.published,total:directValue},revoked:{reader:revokedReader,editor:revokedEditor}};
  }finally{await context.close()}
};
module.exports.fixtures=fixtures;
