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
    const rows=Array(image.height).fill(0);
    for(let i=0;i<data.length;i+=4)if(data[i]===rgb[0]&&data[i+1]===rgb[1]&&data[i+2]===rgb[2]&&data[i+3]===255){ count++;rows[Math.floor(i/4/image.width)]++; }
    const bands=[];
    for(let y=0;y<rows.length;y++){
      if(rows[y]<image.width*0.4)continue;
      if(bands.length&&bands.at(-1)[1]===y-1)bands.at(-1)[1]=y;
      else bands.push([y,y]);
    }
    return {count,width:image.width,height:image.height,bands};
  },{base64:png.toString("base64"),rgb});
}
module.exports=async function nativeBorders190(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,headers,data})}
    async function api(resource,method="GET",data,headers=owner){const res=await request(resource,method,data,headers);assert.ok(res.ok(),resource+" "+res.status()+" "+await res.text());return res.json()}
    const groupData={kind:"プロジェクト",name:"罫線190 "+width,leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true},writer),resource="documents/"+doc.id,id=doc.id+"/borders";
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:5},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:5},(_,i)=>({id:"c"+(i+1)})),
      cells:[{row:"r3",column:"c3",input:{kind:"text",value:"001"},style:{background:"#eeffee"}},{row:"r5",column:"c5",input:{kind:"text",value:"範囲外"}}]
    }]}]};
    const sections=[{heading:"帳票",text:"明細の前\n<!--表計算:"+id+"-->\n明細の後"}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"罫線190 "+width,sections,spreadsheet:book},writer);
    assert.ok(first.published);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage();
    page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=name=>page.getByRole("button",{name,exact:true}), body=page.locator("#body");
    await body.waitFor({timeout:60000});
    const original=await body.inputValue();
    await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll");
    const cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    await click(1,1);
    if(mobile){await button("タッチ範囲の終点を選択").tap();await click(3,3)}else{await cell(3,3).click({modifiers:["Shift"]})}
    assert.match(await page.locator("#grid-message").innerText(),/B2:D4/);
    await dialog.getByText("罫線",{exact:true}).click();
    const line=page.locator("#grid-border-line"),placement=page.locator("#grid-border-placement"),size=page.locator("#grid-border-width");
    async function apply(mode,kind,color,n){
      await placement.selectOption(mode);await line.selectOption(kind);await size.fill(String(n));await button(color).click();await button("選択範囲に罫線を適用").click();
    }
    async function edge(r,c,side){return cell(r,c).evaluate((el,side)=>{const s=getComputedStyle(el);return [s.getPropertyValue("border-"+side+"-style"),s.getPropertyValue("border-"+side+"-width"),s.getPropertyValue("border-"+side+"-color")]},side)}
    const badWrites=[],borderBook=await page.locator("#native-book").inputValue(),oldEdge=await edge(1,1,"bottom");
    page.on("request",r=>{if(r.url().startsWith(origin+"api/")&&r.method()!=="GET")badWrites.push(r.url())});
    assert.equal(await size.getAttribute("aria-required"),"true");
    for(const raw of ["","0","7","1.5"]){
      await size.fill(raw);await button("選択範囲に罫線を適用").click();
      assert.match(await page.locator("#grid-message").innerText(),/線幅は1〜6px/);
      assert.equal(await size.inputValue(),raw);assert.equal(await size.getAttribute("aria-invalid"),"true");
      assert.equal(await size.evaluate(e=>document.activeElement===e),true,"[border-width-focus]");
      assert.deepEqual(await edge(1,1,"bottom"),oldEdge);assert.equal(await page.locator("#native-book").inputValue(),borderBook);assert.deepEqual(badWrites,[]);
    }
    await placement.selectOption("none");assert.equal(await size.getAttribute("aria-required"),"false");
    await placement.selectOption("top");await size.fill("1");assert.equal(await size.getAttribute("aria-invalid"),null);assert.deepEqual(await edge(1,1,"bottom"),oldEdge);
    if(width===1280){
      // 未確定の見本・任意RGB・プリセットは選択された表を変えない。
      await line.selectOption("dashed");
      const sample=page.locator("#grid-border-sample");
      for(const [name,n] of [["細",1],["中",2],["太",4]]){
        await button(name).click();
        assert.equal(await size.inputValue(),String(n));
        assert.equal(await sample.evaluate(el=>getComputedStyle(el).borderBottomWidth),n+"px");
      }
      await size.fill("6");
      await page.locator("#grid-border-color").fill("#13579b");
      assert.deepEqual(await sample.evaluate(el=>{const s=getComputedStyle(el);return[s.borderBottomStyle,s.borderBottomWidth,s.borderBottomColor]}),["dashed","6px","rgb(19, 87, 155)"],"[border190-custom-preview]");
      assert.equal((await edge(0,1,"bottom"))[1],"0px","見本は表に未反映");
      // 上・左・右・格子を実際に切り替える。範囲外の辺には及ばない。
      await apply("top","solid","黒",1);
      assert.deepEqual(await edge(0,1,"bottom"),["solid","1px","rgb(17, 17, 17)"]);
      assert.equal((await edge(0,0,"bottom"))[1],"0px");
      await apply("left","solid","黒",1);
      assert.equal((await edge(1,0,"right"))[1],"1px");
      await apply("right","solid","黒",1);
      assert.equal((await edge(1,3,"right"))[1],"1px");
      await apply("grid","dashed","灰",2);
      assert.equal((await edge(1,1,"bottom"))[1],"2px");
      assert.equal((await edge(1,1,"right"))[1],"2px");
      assert.equal((await edge(1,2,"left"))[1],"0px");
      assert.equal((await edge(0,0,"bottom"))[1],"0px","[border190-edge-options]");
      await apply("none","solid","黒",1);
      for(const [r,c,side] of [[0,1,"bottom"],[1,0,"right"],[1,3,"right"],[1,1,"bottom"],[1,1,"right"]])
        assert.equal((await edge(r,c,side))[1],"0px","[border190-clear-grid]");
    }
    await apply("outer","double","紺",2);
    assert.match(await page.locator("#grid-border-hint").innerText(),/3px/);
    assert.deepEqual(await edge(0,1,"bottom"),["double","3px","rgb(34, 51, 102)"]);
    assert.equal((await edge(1,1,"top"))[1],"0px");
    await apply("vertical","dotted","灰",1);await apply("horizontal","dotted","灰",1);
    assert.deepEqual(await edge(1,1,"right"),["dotted","1px","rgb(128, 128, 128)"]);
    assert.equal((await edge(1,2,"left"))[1],"0px");
    await click(2,2);await apply("bottom","dashed","赤",4);
    assert.deepEqual(await edge(2,2,"bottom"),["dashed","4px","rgb(208, 48, 48)"]);
    assert.equal((await edge(3,2,"top"))[1],"0px");
    const pen=page.locator("#grid-pen-mode");
    await pen.selectOption("eraser");
    const neighbor=cell(3,2);await neighbor.scrollIntoViewIfNeeded();
    const bounds=await neighbor.boundingBox();assert.ok(bounds);
    if(mobile)await neighbor.tap({position:{x:bounds.width/2,y:3}});
    else await neighbor.click({position:{x:bounds.width/2,y:3}});
    assert.equal((await edge(2,2,"bottom"))[1],"0px","隣の上辺から同じ境界を消す");
    await pen.selectOption("select");await button("行列・セルの操作を元に戻す").click();
    assert.deepEqual(await edge(2,2,"bottom"),["dashed","4px","rgb(208, 48, 48)"]);
    await button("表計算の操作をやり直す").click();assert.equal((await edge(2,2,"bottom"))[1],"0px");
    await button("行列・セルの操作を元に戻す").click();
    // 実ポインタで縦の二辺を連続してなぞる。交差する横辺は変えない。
    await line.selectOption("solid");await button("黒").click();await size.fill("3");await pen.selectOption("pen");
    const upper=cell(1,2), lower=cell(2,2);
    await upper.scrollIntoViewIfNeeded();await lower.scrollIntoViewIfNeeded();
    // 狭幅の固定行見出しで左辺が覆われている場合、実際に触れられる位置へ表内だけをスクロールする。
    await grid.evaluate(el=>{
      const target=el.querySelector('[data-grid-row="1"][data-grid-column="2"]');
      const header=target.closest("tr").querySelector('[role="rowheader"]');
      const overlap=header.getBoundingClientRect().right+12-target.getBoundingClientRect().left;
      if(overlap>0)el.scrollLeft-=Math.ceil(overlap);
    });
    const up=await upper.boundingBox(), low=await lower.boundingBox();
    assert.ok(up&&low);
    const start={x:up.x+3,y:up.y+up.height/2}, end={x:low.x+3,y:low.y+low.height/2};
    for(const [i,point] of [start,end].entries()){
      const hit=await page.evaluate(({x,y})=>{const el=document.elementFromPoint(x,y);const c=el?.closest('[data-grid-row][data-grid-column]');return {cell:c?[c.dataset.gridRow,c.dataset.gridColumn]:null,target:el?.tagName,viewport:[innerWidth,innerHeight],scroll:[document.querySelector("#grid-scroll").scrollLeft,document.querySelector("#grid-scroll").scrollTop]};},point);
      assert.deepEqual(hit.cell,[String(i+1),"2"],JSON.stringify({point,hit,up,low}));
    }
    if(mobile){
      await grid.evaluate(el=>{window.borderPointerEvents=[];for(const type of ["pointerdown","pointermove","pointerup","pointercancel"])el.addEventListener(type,e=>window.borderPointerEvents.push({type:e.type,x:e.clientX,y:e.clientY,pointerType:e.pointerType,trusted:e.isTrusted}));});
      const input=await context.newCDPSession(page);
      await input.send("Input.dispatchTouchEvent",{type:"touchStart",touchPoints:[start]});
      for(let i=1;i<=6;i++)await input.send("Input.dispatchTouchEvent",{type:"touchMove",touchPoints:[{x:start.x+(end.x-start.x)*i/6,y:start.y+(end.y-start.y)*i/6}]});
      await input.send("Input.dispatchTouchEvent",{type:"touchEnd",touchPoints:[]});await input.detach();
      try{await page.waitForFunction(()=>getComputedStyle(document.querySelector('[data-grid-row="1"][data-grid-column="1"]')).borderRightColor==="rgb(17, 17, 17)",{},{timeout:3000});}
      catch(error){console.error("TOUCH-STROKE",JSON.stringify(await page.evaluate(()=>window.borderPointerEvents)));throw error;}
      const events=await page.evaluate(()=>window.borderPointerEvents);
      for(const type of ["pointerdown","pointermove","pointerup"])
        assert.ok(events.some(e=>e.type===type&&e.pointerType==="touch"&&e.trusted),JSON.stringify(events));
      assert.ok(!events.some(e=>e.type==="pointercancel"),JSON.stringify(events));
    }else{
      await page.mouse.move(start.x,start.y);await page.mouse.down();
      await page.mouse.move(end.x,end.y,{steps:12});await page.mouse.up();
    }
    const verticalBlack=["solid","3px","rgb(17, 17, 17)"], gray=["dotted","1px","rgb(128, 128, 128)"];
    assert.deepEqual(await edge(1,1,"right"),verticalBlack);
    assert.deepEqual(await edge(2,1,"right"),verticalBlack);
    assert.deepEqual(await edge(1,2,"bottom"),gray,"[border190-stroke-crossing-edge]");
    await pen.selectOption("select");
    await button("行列・セルの操作を元に戻す").click();
    assert.deepEqual(await edge(1,1,"right"),gray);
    assert.deepEqual(await edge(2,1,"right"),gray,"[border190-stroke-single-undo]");
    await button("表計算の操作をやり直す").click();
    assert.deepEqual(await edge(1,1,"right"),verticalBlack);
    assert.deepEqual(await edge(2,1,"right"),verticalBlack);
    await button("行列・セルの操作を元に戻す").click();
    if(!mobile){
      // 同じ操作中に直角に曲がっても、意図した縦辺と横辺だけに確定する。
      await pen.selectOption("pen");
      const box=await cell(1,2).boundingBox();assert.ok(box);
      await page.mouse.move(box.x+3,box.y+box.height/2);await page.mouse.down();
      await page.mouse.move(box.x+3,box.y+box.height-3,{steps:5});
      await page.mouse.move(box.x+box.width/2,box.y+box.height-3,{steps:6});await page.mouse.up();
      assert.deepEqual(await edge(1,1,"right"),verticalBlack);
      assert.deepEqual(await edge(1,2,"bottom"),verticalBlack);
      assert.deepEqual(await edge(2,1,"right"),gray);
      assert.deepEqual(await edge(1,1,"bottom"),gray,"[border190-stroke-turn]");
      await pen.selectOption("select");await button("行列・セルの操作を元に戻す").click();
      assert.deepEqual(await edge(1,1,"right"),gray);assert.deepEqual(await edge(1,2,"bottom"),gray);
    }
    // ペンで一辺だけを変更する。選択範囲の全体には広げない。
    await line.selectOption("solid");await button("黒").click();await size.fill("3");await pen.selectOption("pen");
    const penCell=cell(1,2);await penCell.scrollIntoViewIfNeeded();const pb=await penCell.boundingBox();
    if(mobile)await penCell.tap({position:{x:3,y:pb.height/2}});else await penCell.click({position:{x:3,y:pb.height/2}});
    assert.deepEqual(await edge(1,1,"right"),["solid","3px","rgb(17, 17, 17)"]);
    assert.deepEqual(await edge(2,1,"right"),["dotted","1px","rgb(128, 128, 128)"]);
    if(width===1280) await capture(page,"native-border-pen",cell(1,1));
    else await capture(page,"native-border-pen-320",cell(1,1));
    await pen.selectOption("select");await button("行列・セルの操作を元に戻す").click();
    assert.deepEqual(await edge(1,1,"right"),["dotted","1px","rgb(128, 128, 128)"]);
    await click(2,2);await apply("diagonal_down","dotted","紺",2);await apply("diagonal_up","double","赤",4);
    assert.match(await cell(2,2).evaluate(el=>getComputedStyle(el).backgroundImage),/data:image\/svg/);
    assert.equal(await cell(2,2).evaluate(el=>getComputedStyle(el).backgroundColor),"rgb(238, 255, 238)");
    await page.locator("#grid-show-guides").uncheck();
    assert.equal(await cell(2,2).evaluate(el=>getComputedStyle(el).boxShadow),"none");
    const q=await pixels(page,cell(0,1),[34,51,102]);assert.ok(q.count>5,"画像に紺の実罫線");
    function doubleBands(p){
      assert.equal(p.bands.length,2,JSON.stringify(p));
      assert.ok(p.bands[1][0]-p.bands[0][1]>=2,JSON.stringify(p));
      assert.ok(p.height-1-p.bands[1][1]<=2,JSON.stringify(p));
      assert.ok(p.height-1-p.bands[0][0]<=6,"[border190-pixel-double-location] "+JSON.stringify(p));
    }
    doubleBands(q);
    if(width===1280) await capture(page,"native-border-diagonal",cell(2,2));
    else await capture(page,"native-border-diagonal-320",cell(2,2));
    if(!mobile){
      await page.evaluate(()=>document.body.style.zoom="1.25");
      const scaled=await pixels(page,cell(0,1),[34,51,102]);
      assert.ok(scaled.count>5&&scaled.width>q.width,"倍率を変えた実描画に紺線が残る");
      doubleBands(scaled);
      await page.evaluate(()=>document.body.style.removeProperty("zoom"));
    }
    await page.emulateMedia({media:"print"});assert.equal(await cell(2,2).evaluate(el=>getComputedStyle(el).boxShadow),"none");
    assert.deepEqual(await edge(2,2,"bottom"),["dashed","4px","rgb(208, 48, 48)"]);await page.emulateMedia({media:"screen"});
    await button("本文へ反映して戻る").click();
    assert.equal(await body.inputValue(),original);
    const inline=page.locator('#rich-body [data-inline-row="2"][data-inline-column="2"]');
    assert.equal(await inline.evaluate(el=>getComputedStyle(el).borderBottomStyle),"dashed");
    assert.match(await inline.evaluate(el=>getComputedStyle(el).backgroundImage),/data:image\/svg/);
    await page.locator("#preview").click();
    const preview=page.locator('#preview-content [data-inline-row="2"][data-inline-column="2"]');
    await preview.waitFor();assert.equal(await preview.evaluate(el=>getComputedStyle(el).borderBottomWidth),"4px");
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
    await button("下書きを保存").click();assert.equal((await pending).status(),200);assert.deepEqual(badWrites,[origin+"api/"+resource+"/personal-draft"]);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;
    const saved=draft.spreadsheet.tables[0].sheets[0], c=saved.cells.find(c=>c.row==="r3"&&c.column==="c3");
    assert.equal(c.input.value,"001");assert.equal(c.style.background,"#eeffee");
    assert.deepEqual(c.style.borders.bottom,{line:"dashed",width:4,color:"#d03030"});
    assert.deepEqual(c.style.borders.diagonal_up,{line:"double",width:4,color:"#d03030"});
    const at=(r,c)=>saved.cells.find(cell=>cell.row==="r"+(r+1)&&cell.column==="c"+(c+1));
    const stored=(r,c,side)=>at(r,c)?.style?.borders?.[side];
    for(let r=0;r<5;r++)for(let c=0;c<5;c++){
      if(r<4)assert.ok(!stored(r,c,"bottom")||!stored(r+1,c,"top"));
      if(c<4)assert.ok(!stored(r,c,"right")||!stored(r,c+1,"left"));
    }
    assert.deepEqual(at(4,4),initial.spreadsheet.tables[0].sheets[0].cells.find(c=>c.row==="r5"&&c.column==="c5"),"[border190-unselected-readback]");
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("border-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();
    assert.equal(await inline.evaluate(el=>getComputedStyle(el).borderBottomWidth),"4px");
    await button("表を拡大表示").click();
    await click(2,2);await dialog.getByText("罫線",{exact:true}).click();await apply("none","solid","黒",1);
    const afterErase=await edge(2,2,"bottom"),cancelWrites=[];
    const observeCancel=r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))cancelWrites.push(r.url())};
    page.on("request",observeCancel);
    page.once("dialog",prompt=>{assert.match(prompt.message(),/未保存の表編集/);return prompt.dismiss()});
    await button("表の編集を取消").click();
    assert.equal(await dialog.isVisible(),true,"[grid-dirty-cancel-kept]");assert.deepEqual(await edge(2,2,"bottom"),afterErase);
    page.once("dialog",prompt=>{assert.match(prompt.message(),/未保存の表編集/);return prompt.dismiss()});
    await page.keyboard.press("Escape");assert.equal(await dialog.isVisible(),true);assert.deepEqual(await edge(2,2,"bottom"),afterErase);
    page.once("dialog",prompt=>{assert.match(prompt.message(),/未保存の表編集/);return prompt.accept()});
    await button("表の編集を取消").click();assert.equal(await dialog.isVisible(),false);
    assert.deepEqual(cancelWrites,[],"[grid-dirty-cancel-no-write]");page.off("request",observeCancel);
    assert.deepEqual((await api(resource+"/personal-draft","GET",undefined,writer)).draft.spreadsheet,draft.spreadsheet);
    assert.equal(await inline.evaluate(el=>getComputedStyle(el).borderBottomWidth),"4px");
    if(!mobile){
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
      await button("即時公開する").click();assert.equal((await published).status(),201);
      const latest=await api(resource,"GET",undefined,writer);assert.deepEqual(latest.spreadsheet,draft.spreadsheet);
      const reader=await context.newPage();await reader.goto(origin+"#/documents/"+doc.id);
      const rendered=reader.locator('.native-table [data-native-row="2"][data-native-column="2"]');
      await rendered.waitFor({timeout:60000});assert.equal(await rendered.evaluate(el=>getComputedStyle(el).borderBottomWidth),"4px");
      await capture(reader,"native-border-reader",rendered);
      await reader.emulateMedia({media:"print"});assert.equal(await rendered.evaluate(el=>getComputedStyle(el).borderBottomStyle),"dashed");
      await coverage.checkpoint("border-"+width+"-reader",reader);await reader.close();
      await page.goto(origin+"#/workspace/"+doc.id);await body.waitFor();await button("整形編集").click();await button("表を拡大表示").click();
      await click(2,2);await dialog.getByText("罫線",{exact:true}).click();await apply("bottom","solid","黒",1);await button("本文へ反映して戻る").click();
      const unsaved=JSON.parse(await page.locator("#native-book").inputValue());
      await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
      const rejected=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");
      await button("下書きを保存").click();assert.equal((await rejected).status(),403);
      assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),unsaved);
      assert.equal((await request(resource,"GET",undefined,writer)).status(),404);
      const ownerView=await api(resource+"?workspace=true");
      const restored=await api(resource+"/revisions","POST",{expected:ownerView.settings.sequence,title:"初版復元 190",sections:initial.sections,spreadsheet:initial.spreadsheet});
      assert.notEqual(restored.published,first.published);
      assert.deepEqual((await api(resource)).spreadsheet,initial.spreadsheet);
    }
    await coverage.checkpoint("border-"+width+"-final",page);
    return "border-"+width;
  }finally{await context.close()}
};
