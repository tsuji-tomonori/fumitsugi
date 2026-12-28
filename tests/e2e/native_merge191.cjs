const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");

async function pixels(page,locator,rgb){
  const png=await locator.screenshot({animations:"disabled"});
  return page.evaluate(async ({base64,rgb})=>{
    const bytes=Uint8Array.from(atob(base64),c=>c.charCodeAt(0));
    const image=await createImageBitmap(new Blob([bytes],{type:"image/png"}));
    const canvas=document.createElement("canvas");canvas.width=image.width;canvas.height=image.height;
    const ctx=canvas.getContext("2d");ctx.drawImage(image,0,0);
    let count=0;const data=ctx.getImageData(0,0,image.width,image.height).data;
    for(let i=0;i<data.length;i+=4)if(data[i]===rgb[0]&&data[i+1]===rgb[1]&&data[i+2]===rgb[2]&&data[i+3]===255)count++;
    return {count,width:image.width,height:image.height};
  },{base64:png.toString("base64"),rgb});
}
module.exports=async function nativeMerge191(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,headers,data})}
    async function api(resource,method="GET",data,headers=owner){const res=await request(resource,method,data,headers);assert.ok(res.ok(),resource+" "+res.status()+" "+await res.text());return res.json()}
    const groupData={kind:"プロジェクト",name:"結合191 "+width,leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true},writer),resource="documents/"+doc.id,id=doc.id+"/merge";
    const gray={line:"dotted",width:1,color:"#808080"},navy={line:"solid",width:3,color:"#223366"};
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:5},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:5},(_,i)=>({id:"c"+(i+1)})),
      data_tables:[{id:"sort",name:"並べ替え対象",range:{first_row:"r1",last_row:"r3",first_column:"c1",last_column:"c1"},filters:[]}],
      cells:[
        {row:"r1",column:"c1",input:{kind:"text",value:"分類"}},{row:"r2",column:"c1",input:{kind:"text",value:"B"}},{row:"r3",column:"c1",input:{kind:"text",value:"A"}},
        {row:"r1",column:"c2",input:{kind:"blank",value:null},style:{borders:{bottom:navy}}},{row:"r2",column:"c2",input:{kind:"text",value:"表題"},style:{alignment:"right",borders:{right:gray}}},
        {row:"r2",column:"c3",input:{kind:"text",value:"001"},style:{borders:{bottom:gray}}},{row:"r2",column:"c4",input:{kind:"blank",value:null},style:{borders:{right:navy}}},
        {row:"r3",column:"c4",input:{kind:"text",value:"=1+2"},style:{borders:{right:navy,bottom:navy}}},{row:"r2",column:"c5",input:{kind:"text",value:"隣"}}
      ]
    }]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"結合191 "+width,sections,spreadsheet:book},writer);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage();page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    async function select(r,c,tr,tc){await click(r,c);if(mobile){await button("タッチ範囲の終点を選択").tap();await click(tr,tc)}else await cell(tr,tc).click({modifiers:["Shift"]})}
    await select(1,1,2,3);await dialog.getByText("セルの結合・解除",{exact:true}).click();await page.locator("#grid-merge-center").check();
    await button("結合する").click();
    const prompt=page.locator("#grid-merge-confirm");
    assert.ok(await prompt.isVisible());assert.equal(await page.evaluate(()=>document.activeElement.id),"grid-merge-cancel");
    assert.match(await prompt.innerText(),/C2 text: 001/);assert.match(await prompt.innerText(),/D3 text: =1\+2/);
    if(width===1280) await capture(page,"native-merge-confirm",prompt);
    else await capture(page,"native-merge-confirm-320",prompt);
    await button("結合を取消").click();assert.match(await cell(1,2).innerText(),/001/);assert.match(await cell(2,3).innerText(),/=1\+2/);
    await button("結合する").click();await button("左上だけ残して結合").click();
    const merged=cell(1,1);
    assert.equal(await merged.getAttribute("rowspan"),"2");assert.equal(await merged.getAttribute("colspan"),"3");
    assert.match(await merged.getAttribute("aria-label"),/B2:D3/);assert.equal(await cell(1,2).count(),0);assert.equal(await cell(2,3).count(),0);
    assert.equal(await merged.evaluate(el=>getComputedStyle(el).textAlign),"center");
    const perimeter=()=>merged.evaluate(el=>getComputedStyle(el).backgroundImage);
    assert.match(await perimeter(),/%23223366/);assert.doesNotMatch(await perimeter(),/%23808080/);
    if(width===1280) await capture(page,"native-merged-grid",merged);
    else await capture(page,"native-merged-grid-320",merged);
    await button("行列・セルの操作を元に戻す").click();assert.equal(await cell(1,2).innerText(),"001");assert.equal(await cell(2,3).innerText(),"=1+2");
    await button("表計算の操作をやり直す").click();
    await click(1,1);await page.keyboard.press("ArrowRight");assert.match(await page.locator("#grid-message").innerText(),/E2/);
    await select(1,4,2,4);await button("結合する").click();assert.equal(await cell(1,4).getAttribute("rowspan"),"2");
    await select(0,2,3,2);await button("結合する").click();assert.match(await page.locator("#grid-message").innerText(),/重複|結合/);
    assert.equal(await merged.getAttribute("colspan"),"3");
    await click(1,1);
    await dialog.getByText("罫線",{exact:true}).click();await page.locator("#grid-border-placement").selectOption("bottom");await page.locator("#grid-border-line").selectOption("solid");await page.locator("#grid-border-width").fill("4");await button("赤").click();await button("選択範囲に罫線を適用").click();
    assert.match(await perimeter(),/%23d03030/);
    if(!mobile){const px=await pixels(page,merged,[208,48,48]);assert.ok(px.count>5,"実際の結合外周に赤線");}
    await button("結合を解除").click();
    assert.equal(await cell(1,2).innerText(),"");assert.equal(await cell(2,3).innerText(),"");
    assert.equal(await cell(1,1).evaluate(el=>getComputedStyle(el).borderRightStyle),"dotted");
    assert.equal(await cell(2,3).evaluate(el=>getComputedStyle(el).borderBottomColor),"rgb(208, 48, 48)");
    await button("行列・セルの操作を元に戻す").click();assert.equal(await merged.getAttribute("colspan"),"3");
    // 分断を生じる範囲操作は、実操作に先立つ対象番地付きの拒否で何も変更しない。
    await click(1,1);
    await dialog.getByText("コピー・連続入力・検索置換",{exact:true}).click();
    await page.locator("#grid-paste-text").fill("分断");
    await button("TSVを値として貼り付け").click();
    assert.match(await page.locator("#grid-message").innerText(),/B2:D3/,"[merge191-merge-reject-split-paste]");
    assert.equal(await merged.innerText(),"表題");
    await button("範囲を切り取り").click();
    assert.match(await page.locator("#grid-message").innerText(),/B2:D3/);
    await dialog.getByText("行の操作",{exact:true}).click();
    await button("行を後へ移動").click();
    assert.match(await page.locator("#grid-message").innerText(),/B2:D3/,"[merge191-merge-reject-split-move]");
    await dialog.getByText("明細テーブル・並べ替え・絞り込み",{exact:true}).click();
    await page.locator("#grid-table-select").selectOption("sort");
    await page.locator("#grid-table-sort-col-1").selectOption("c1");
    await page.locator("#grid-table-sort-kind-1").selectOption("text");
    await button("並べ替えを適用").click();
    assert.match(await page.locator("#grid-message").innerText(),/B2:D3/,"[merge191-merge-reject-split-sort]");
    assert.deepEqual([await cell(1,0).innerText(),await cell(2,0).innerText()],["B","A"]);
    assert.equal(await merged.getAttribute("colspan"),"3");

    // 真の管理数式を含む領域を作り、明示確定以外の経路で式が消えないことを確認。
    async function write(r,c,text,kind,displayed){
      await click(r,c);await button("セルを編集").click();
      await page.locator("#grid-value").fill(text);await page.locator("#grid-value-kind").selectOption(kind);
      await button("セル入力を確定").click();
      await page.waitForFunction(({r,c,displayed})=>document.querySelector('[data-grid-row="'+r+'"][data-grid-column="'+c+'"]')?.innerText===displayed,{r,c,displayed},{timeout:5000});
    }
    await write(3,0,"10","number","10");await write(3,1,"=2+3","formula","5");await write(4,0,"7","number","7");
    await write(4,4,"=SUM(A4:B5)","formula","22");
    const aligned=await cell(3,0).evaluate(el=>getComputedStyle(el).textAlign);
    await select(3,0,4,1);
    await page.locator("#grid-merge-mode").selectOption("rectangle");
    await page.locator("#grid-merge-center").uncheck();
    await button("結合する").click();
    assert.match(await prompt.innerText(),/B4 formula: =2\+3/,"[merge191-managed-formula-preview]");
    assert.match(await prompt.innerText(),/A5 number: 7/);
    assert.equal(await page.evaluate(()=>document.activeElement.id),"grid-merge-cancel");
    if(width===1280) await capture(page,"native-merge-formula-confirm",prompt);
    else await capture(page,"native-merge-formula-confirm-320",prompt);
    await button("結合を取消").click();
    assert.equal(await cell(3,1).innerText(),"5");
    assert.equal(await cell(4,4).innerText(),"22","[merge191-managed-default-cancel]");
    if(width===1280) await capture(page,"native-merge-formula-cancel",cell(4,4));
    else await capture(page,"native-merge-formula-cancel-320",cell(4,4));
    // A preview is bound to the current options and selection, not merely to the lost cells.
    // Change and return, cancel, and bypassed change events must leave the real formula and total intact.
    const mergeMode=page.locator("#grid-merge-mode"),mergeCenter=page.locator("#grid-merge-center");
    const startMerge=async()=>{await select(3,0,4,1);await button("結合する").click();assert.ok(await prompt.isVisible())};
    const unchanged=async()=>{
      assert.equal(await cell(3,1).innerText(),"5");
      assert.equal(await cell(4,0).innerText(),"7");
      assert.equal(await cell(4,4).innerText(),"22");
      assert.equal(await cell(3,0).evaluate(el=>getComputedStyle(el).textAlign),aligned);
      assert.equal(await cell(3,0).getAttribute("rowspan"),"1");
      assert.equal(await cell(3,0).getAttribute("colspan"),"1");
    };
    for(const mode of ["rows","columns"]){
      await startMerge();await mergeMode.selectOption(mode);
      assert.ok(!(await prompt.isVisible()),"[merge191-mode-change-invalidates]");
      await mergeMode.selectOption("rectangle");assert.ok(!(await prompt.isVisible()));
      await unchanged();
    }
    await startMerge();await mergeCenter.check();assert.ok(!(await prompt.isVisible()),"[merge191-center-change-invalidates]");
    await mergeCenter.uncheck();assert.ok(!(await prompt.isVisible()));await unchanged();
    await startMerge();await click(4,4);assert.ok(!(await prompt.isVisible()),"[merge191-range-change-invalidates]");
    await select(3,0,4,1);assert.ok(!(await prompt.isVisible()));await unchanged();
    // Force the live controls to differ without dispatching change: confirmation itself must still fail closed.
    for(const [control,property,value,reset] of [[mergeMode,"value","rows","rectangle"],[mergeCenter,"checked",true,false]]){
      await startMerge();
      await control.evaluate((el,[property,value])=>{el[property]=value},[property,value]);
      await button("左上だけ残して結合").click();
      assert.ok(!(await prompt.isVisible()));
      assert.match(await page.locator("#grid-message").innerText(),/再度確認/,"[merge191-stale-live-rejected]");
      await control.evaluate((el,[property,reset])=>{el[property]=reset},[property,reset]);
      await unchanged();
    }
    await startMerge();await button("結合を取消").click();assert.ok(!(await prompt.isVisible()));await unchanged();
    await click(3,1);assert.equal(await page.locator("#grid-formula-text").inputValue(),"=2+3");
    await startMerge();await button("左上だけ残して結合").click();
    assert.equal(await cell(3,0).getAttribute("rowspan"),"2");assert.equal(await cell(3,0).getAttribute("colspan"),"2");
    assert.equal(await cell(3,0).evaluate(el=>getComputedStyle(el).textAlign),aligned);
    assert.equal(await cell(4,4).innerText(),"10","[merge191-managed-range-once]");
    if(width===1280) await capture(page,"native-merge-formula-recalculated",cell(4,4));
    else await capture(page,"native-merge-formula-recalculated-320",cell(4,4));
    await button("行列・セルの操作を元に戻す").click();
    assert.equal(await cell(3,1).innerText(),"5");await click(3,1);
    assert.equal(await page.locator("#grid-formula-text").inputValue(),"=2+3","[merge191-managed-undo-restores]");
    assert.equal(await cell(4,4).innerText(),"22");
    const formulaBar=dialog.getByText("数式バー",{exact:true});
    await formulaBar.click();
    assert.equal(await page.locator("#grid-formula-text").inputValue(),"=2+3");
    if(width===1280) await capture(page,"native-merge-formula-undo",page.locator("#grid-formula-text"));
    else await capture(page,"native-merge-formula-undo-320",page.locator("#grid-formula-text"));
    await formulaBar.click();
    await button("表計算の操作をやり直す").click();
    await write(3,0,"12","number","12");
    await click(3,0);await button("結合を解除").click();
    assert.equal(await cell(3,0).innerText(),"12");
    assert.equal(await cell(3,1).innerText(),"");assert.equal(await cell(4,0).innerText(),"");
    assert.equal(await cell(4,4).innerText(),"12","[merge191-managed-current-unmerge]");
    if(!mobile){
      await select(3,0,4,1);await page.locator("#grid-merge-mode").selectOption("rows");await button("結合する").click();
      assert.equal(await cell(3,0).getAttribute("colspan"),"2");assert.equal(await cell(4,0).getAttribute("colspan"),"2");
      await button("行列・セルの操作を元に戻す").click();
      await select(3,0,4,1);await page.locator("#grid-merge-mode").selectOption("columns");await button("結合する").click();
      assert.equal(await cell(3,0).getAttribute("rowspan"),"2");assert.equal(await cell(3,1).getAttribute("rowspan"),"2","[merge191-merge-row-column-modes]");
      await button("行列・セルの操作を元に戻す").click();
      assert.equal(await cell(4,4).innerText(),"12");
    }
    for(const [mode,column] of [["rows",0],["columns",2]]){
      await select(3,column,4,column+1);
      await mergeMode.selectOption(mode);
      await button("結合する").click();
      assert.equal(await prompt.isVisible(),false);
    }
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    const inline=page.locator('#rich-body [data-inline-row="1"][data-inline-column="1"]');
    assert.equal(await inline.getAttribute("colspan"),"3");assert.equal(await inline.getAttribute("rowspan"),"2");
    await page.locator("#preview").click();const preview=page.locator('#preview-content [data-inline-row="1"][data-inline-column="1"]');
    await preview.waitFor();assert.equal(await preview.getAttribute("colspan"),"3");
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
    await button("下書きを保存").click();assert.equal((await pending).status(),200);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft,saved=draft.spreadsheet.tables[0].sheets[0];
    const ranges=saved.merges.map(m=>[m.first_row,m.first_column,m.last_row,m.last_column].join(":")).sort();
    assert.deepEqual(ranges,[
      "r2:c2:r3:c4","r2:c5:r3:c5","r4:c1:r4:c2","r4:c3:r5:c3","r4:c4:r5:c4","r5:c1:r5:c2"
    ],"[merge191-row-column-draft]");
    assert.deepEqual(saved.cells.find(c=>c.row==="r2"&&c.column==="c2").style.borders.right,gray);
    assert.equal(saved.cells.find(c=>c.row==="r2"&&c.column==="c3").input.kind,"blank");
    const total=saved.cells.find(c=>c.row==="r5"&&c.column==="c5");
    assert.deepEqual(total.result,{kind:"number",value:12});
    assert.equal(total.formula,"=SUM(A4:B5)");
    const discarded=saved.cells.find(c=>c.row==="r4"&&c.column==="c2");
    assert.equal(discarded.input.kind,"blank");assert.ok(!discarded.formula&&!discarded.result);
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("merge-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();assert.equal(await inline.getAttribute("colspan"),"3");
    for(const [r,c,axis] of [[3,0,"colspan"],[4,0,"colspan"],[3,2,"rowspan"],[3,3,"rowspan"]]){
      const anchor=page.locator(`#rich-body [data-inline-row="${r}"][data-inline-column="${c}"]`);
      assert.equal(await anchor.getAttribute(axis),"2","[merge191-row-column-reopen]");
    }
    await button("表を拡大表示").click();await click(1,1);await dialog.getByText("セルの結合・解除",{exact:true}).click();await button("結合を解除").click();
    page.once("dialog",prompt=>{assert.match(prompt.message(),/未保存の表編集/);return prompt.accept()});
    await button("表の編集を取消").click();assert.equal(await inline.getAttribute("colspan"),"3");
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth));
    if(!mobile){
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
      await button("即時公開する").click();assert.equal((await published).status(),201);
      assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,draft.spreadsheet);
      const reader=await context.newPage();await reader.goto(origin+"#/documents/"+doc.id);
      const rendered=reader.locator('.native-table [data-native-row="1"][data-native-column="1"]');
      await rendered.waitFor({timeout:60000});assert.equal(await rendered.getAttribute("colspan"),"3");assert.match(await rendered.getAttribute("aria-label"),/B2:D3.*表題/,"[merge191-merge-aria-published]");
      assert.equal(await rendered.getAttribute("rowspan"),"2");
      const publishedTotal=reader.locator('.native-table [data-native-row="4"][data-native-column="4"]');
      assert.equal(await publishedTotal.innerText(),"12");
      await reader.emulateMedia({media:"print"});assert.match(await rendered.evaluate(el=>getComputedStyle(el).backgroundImage),/%23d03030/);await coverage.checkpoint("merge-"+width+"-reader",reader);await reader.close();
      await page.goto(origin+"#/workspace/"+doc.id);await body.waitFor();await button("整形編集").click();await button("表を拡大表示").click();
      await click(1,1);await dialog.getByText("セルの結合・解除",{exact:true}).click();await button("結合を解除").click();await button("本文へ反映して戻る").click();
      const unsaved=JSON.parse(await page.locator("#native-book").inputValue());await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
      const rejected=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await rejected).status(),403);
      assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),unsaved);
      const ownerView=await api(resource+"?workspace=true");
      const originalRequest={expected:ownerView.settings.sequence,title:"初版復元 191",sections:initial.sections,spreadsheet:initial.spreadsheet};
      const downgrade=await request(resource+"/revisions","POST",originalRequest);
      assert.equal(downgrade.status(),409);assert.match(await downgrade.text(),/計算済みシートを旧形式へ戻せません/);
      assert.deepEqual((await api(resource)).spreadsheet,draft.spreadsheet);
      // 元の内容・書式を保持しながら、管理計算の互換床だけ維持する。
      const compatible=structuredClone(initial.spreadsheet);
      for(const table of compatible.tables)for(const sheet of table.sheets)sheet.calculation_version=1;
      const restored=await api(resource+"/revisions","POST",{...originalRequest,spreadsheet:compatible});
      assert.notEqual(restored.published,first.published);
      assert.deepEqual((await api(resource)).spreadsheet,compatible,"[merge191-compatible-original-restore]");
    }
    await coverage.checkpoint("merge-"+width+"-final",page);
    return "merge-"+width;
  }finally{await context.close()}
};
