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
      cells:[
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
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    const inline=page.locator('#rich-body [data-inline-row="1"][data-inline-column="1"]');
    assert.equal(await inline.getAttribute("colspan"),"3");assert.equal(await inline.getAttribute("rowspan"),"2");
    await page.locator("#preview").click();const preview=page.locator('#preview-content [data-inline-row="1"][data-inline-column="1"]');
    await preview.waitFor();assert.equal(await preview.getAttribute("colspan"),"3");
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
    await button("下書きを保存").click();assert.equal((await pending).status(),200);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft,saved=draft.spreadsheet.tables[0].sheets[0];
    assert.equal(saved.merges.length,2);assert.deepEqual(saved.cells.find(c=>c.row==="r2"&&c.column==="c2").style.borders.right,gray);
    assert.equal(saved.cells.find(c=>c.row==="r2"&&c.column==="c3").input.kind,"blank");
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("merge-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();assert.equal(await inline.getAttribute("colspan"),"3");
    await button("表を拡大表示").click();await click(1,1);await dialog.getByText("セルの結合・解除",{exact:true}).click();await button("結合を解除").click();
    await button("表の編集を取消").click();assert.equal(await inline.getAttribute("colspan"),"3");
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth));
    if(!mobile){
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
      await button("即時公開する").click();assert.equal((await published).status(),201);
      assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,draft.spreadsheet);
      const reader=await context.newPage();await reader.goto(origin+"#/documents/"+doc.id);
      const rendered=reader.locator('.native-table [data-native-row="1"][data-native-column="1"]');
      await rendered.waitFor({timeout:60000});assert.equal(await rendered.getAttribute("colspan"),"3");assert.match(await rendered.getAttribute("aria-label"),/B2:D3/);
      await reader.emulateMedia({media:"print"});assert.match(await rendered.evaluate(el=>getComputedStyle(el).backgroundImage),/%23d03030/);await coverage.checkpoint("merge-"+width+"-reader",reader);await reader.close();
      await page.goto(origin+"#/workspace/"+doc.id);await body.waitFor();await button("整形編集").click();await button("表を拡大表示").click();
      await click(1,1);await dialog.getByText("セルの結合・解除",{exact:true}).click();await button("結合を解除").click();await button("本文へ反映して戻る").click();
      const unsaved=JSON.parse(await page.locator("#native-book").inputValue());await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
      const rejected=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await rejected).status(),403);
      assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),unsaved);
      const ownerView=await api(resource+"?workspace=true"),restored=await api(resource+"/revisions","POST",{expected:ownerView.settings.sequence,title:"初版復元 191",sections:initial.sections,spreadsheet:initial.spreadsheet});
      assert.notEqual(restored.published,first.published);assert.deepEqual((await api(resource)).spreadsheet,initial.spreadsheet);
    }
    await coverage.checkpoint("merge-"+width+"-final",page);
    return "merge-"+width;
  }finally{await context.close()}
};
