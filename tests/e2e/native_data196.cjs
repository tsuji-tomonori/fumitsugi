const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeData196(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,headers,data})}
    async function api(resource,method="GET",data,headers=owner){const res=await request(resource,method,data,headers);assert.ok(res.ok(),resource+" "+res.status()+" "+await res.text());return res.json()}
    const groupData={kind:"プロジェクト",name:"明細196 "+width,leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true},writer),resource="documents/"+doc.id,id=doc.id+"/data";
    const cells=["部署","商品","日付","単価","金額"].map((value,i)=>({row:"r1",column:"c"+(i+1),input:{kind:"text",value}}));
    for(const [i,dep,product,day,price] of [[2,"営業","A","2024-02-29",1000],[3,"総務","C","2024-03-01",3000],[4,"営業","B","2024-01-01",2500]]){
      for(const [col,kind,value] of [[1,"text",dep],[2,"text",product],[3,"date",day],[4,"number",price]])cells.push({row:"r"+i,column:"c"+col,input:{kind,value}});
      cells.push({row:"r"+i,column:"c5",input:{kind:"blank",value:null},formula:"=D"+i+"*1",result:{kind:"number",value:price}});
    }
    for(const [c,formula] of [[4,"=SUM(E2:E4)"],[5,"=SUBTOTAL(9,E2:E4)"],[6,"=SUBTOTAL(109,E2:E4)"]])cells.push({row:"r6",column:"c"+c,input:{kind:"blank",value:null},formula,result:{kind:"number",value:6500}});
    // 型と既存明示書式の境界を明細範囲外の合成セルに置く。明細の集計値は不変。
    for(const [col,kind,value,style] of [
      [1,"number",999999999999,{wrap:true}],
      [2,"number",888888888888,{orientation:"vertical"}],
      [3,"number",777777777777,{orientation:"rotated"}],
      [4,"text","12345678901234567890",{}],
      [5,"number",4567890123456,{}],
      [6,"number",1234567890123,{}],
    ])cells.push({row:"r7",column:"c"+col,input:{kind,value},style});
    cells.push({row:"r8",column:"c1",input:{kind:"number",value:666666666666},style:{wrap:false}});
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{
      id:"sheet",name:"明細",rows:Array.from({length:8},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:6},(_,i)=>({id:"c"+(i+1)})),calculation_version:1,cells
    }]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"}];
    await api(resource+"/revisions","POST",{expected:doc.sequence,title:"明細196 "+width,sections,spreadsheet:book},writer);
    const initial=await api(resource,"GET",undefined,writer);
    const page=await context.newPage();page.on("pageerror",err=>errors.push(err.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    async function select(r,c,tr,tc){await click(r,c);if(mobile){await button("タッチ範囲の終点を選択").tap();await click(tr,tc)}else await cell(tr,tc).click({modifiers:["Shift"]})}
    await select(0,0,3,4);await dialog.getByText("明細テーブル・並べ替え・絞り込み",{exact:true}).click();
    const nameField=page.locator("#grid-table-name"),nameStatus=page.locator("#grid-table-status"),nameLabel=page.locator('label[for="grid-table-name"] .required');
    assert.ok(await nameLabel.isVisible(),"[named-table-required-marker]");
    assert.equal(await nameField.evaluate(el=>el.getAttribute("aria-required")==="true"&&!el.required&&el.dataset.maxNameCharacters==="200"&&!el.hasAttribute("maxlength")),true);
    const writesBeforeName=[];const observeName=r=>{if(r.url().includes("/api/")&&r.method()!=="GET")writesBeforeName.push(r.url())};
    page.on("request",observeName);
    for(const invalid of ["","  ","😀".repeat(201)]){
      await nameField.fill(invalid);await button("選択範囲をテーブル化").click();
      assert.match(await nameStatus.innerText(),/1〜200文字/);
      assert.equal(await nameField.getAttribute("aria-invalid"),"true");
      assert.equal(await nameField.evaluate(el=>document.activeElement===el),true);
      assert.equal(await nameField.inputValue(),invalid,"[named-table-name-kept]");
      assert.equal(await page.locator("#grid-table-select option").count(),0);
      assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
      assert.equal((await api(resource+"/personal-draft","GET",undefined,writer)).draft,null);
      assert.deepEqual(writesBeforeName,[],"[named-table-name-no-write]");
    }
    await button("表の編集を取消").click();
    assert.equal(await dialog.isVisible(),false);
    assert.deepEqual(writesBeforeName,[],"[named-table-cancel-no-write]");
    assert.equal(await body.inputValue(),original);
    await button("表を拡大表示").click();
    const dataDetails=dialog.getByText("明細テーブル・並べ替え・絞り込み",{exact:true}).locator("..");
    if(!await dataDetails.evaluate(el=>el.open))await dataDetails.locator("summary").click();
    assert.equal(await nameField.inputValue(),"");
    assert.equal(await nameField.getAttribute("aria-invalid"),null);
    await select(0,0,3,4);
    const validName="部門明細"+"😀".repeat(196);
    assert.equal(Array.from(validName).length,200);
    await nameField.fill(validName);assert.equal(await nameField.getAttribute("aria-invalid"),null);
    await button("選択範囲をテーブル化").click();
    assert.deepEqual(writesBeforeName,[]);page.off("request",observeName);
    const named=page.locator("#grid-table-select"),tableId=await named.inputValue();assert.ok(tableId);
    assert.match(await page.locator("#grid-table-counts").innerText(),/3 \/ 全 3/);
    const filterCol=page.locator("#grid-table-filter-column"),filterMode=page.locator("#grid-table-filter-mode");
    const filterWrites=[],observeFilter=r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))filterWrites.push(r.url())};
    page.on("request",observeFilter);
    const filterText=page.locator("#grid-table-filter-text"),filterLow=page.locator("#grid-table-filter-low"),filterHigh=page.locator("#grid-table-filter-high");
    const countText=()=>page.locator("#grid-table-counts").innerText();
    const filterInvalid=async(field,value,message)=>{
      const before=await countText();await field.fill(value);await button("絞り込みを適用").click();
      await page.locator("#grid-table-status").filter({hasText:message}).waitFor();
      assert.equal(await field.getAttribute("aria-invalid"),"true");assert.equal(await field.evaluate(e=>document.activeElement===e),true,"[named-filter-field-focus]");
      assert.equal(await field.inputValue(),value);assert.equal(await countText(),before);assert.deepEqual(filterWrites,[]);
    };
    await filterCol.selectOption("c1");await filterMode.selectOption("contains");
    assert.equal(await filterText.getAttribute("aria-required"),"true");assert.equal(await page.locator("#grid-table-filter-text-required").isVisible(),true);
    await filterInvalid(filterText,"","部分一致の文字列");await filterInvalid(filterText,"あ".repeat(8001),"部分一致の文字列");
    await filterMode.selectOption("values");assert.equal(await filterText.getAttribute("aria-required"),null);assert.equal(await filterText.getAttribute("aria-invalid"),null);
    await filterCol.selectOption("c1");await filterMode.selectOption("values");
    await page.locator("#grid-table-filter-values").getByRole("checkbox",{name:/text: 営業/}).check();await button("絞り込みを適用").click();
    assert.equal(await cell(2,0).count(),0);assert.equal(await cell(5,3).innerText(),"6500");assert.equal(await cell(5,4).innerText(),"3500");assert.equal(await cell(5,5).innerText(),"3500");
    assert.match(await page.locator("#grid-table-counts").innerText(),/2 \/ 全 3/);
    if(mobile)await capture(page,"native-data-filter-count-320",page.locator("#grid-table-counts"));else await capture(page,"native-data-filter-count",page.locator("#grid-table-counts"));
    await click(1,0);await dialog.getByText("行の操作",{exact:true}).click();await button("行を非表示").click();
    assert.equal(await cell(1,0).count(),0);assert.equal(await cell(5,4).innerText(),"3500");assert.equal(await cell(5,5).innerText(),"2500");
    if(mobile)await capture(page,"native-data-subtotal-hidden-320",cell(5,5));else await capture(page,"native-data-subtotal-hidden",cell(5,5));
    await button("行を再表示").click();assert.equal(await cell(5,5).innerText(),"3500");
    await filterCol.selectOption("c4");await filterMode.selectOption("number");
    assert.equal(await page.locator("#grid-table-filter-bounds-required").isVisible(),true);
    await filterLow.fill("");await filterHigh.fill("");await filterInvalid(filterLow,"","下限または上限");
    await filterInvalid(filterLow,"invalid","数値範囲");await filterLow.fill("2000");await filterInvalid(filterHigh,"1000","下限を上限以下");await filterHigh.fill("");
    await page.locator("#grid-table-filter-low").fill("2000");await button("絞り込みを適用").click();
    assert.equal(await filterLow.getAttribute("aria-invalid"),null);assert.equal(await filterHigh.getAttribute("aria-invalid"),null);
    assert.match(await page.locator("#grid-table-counts").innerText(),/1 \/ 全 3/);assert.equal(await cell(5,4).innerText(),"2500");
    await button("この列の絞り込みを解除").click();assert.equal(await cell(5,4).innerText(),"3500");await button("すべての絞り込みを解除").click();assert.equal(await cell(5,4).innerText(),"6500");
    const firstSort=page.locator("#grid-table-sort-col-1"),secondSort=page.locator("#grid-table-sort-col-2"),firstKind=page.locator("#grid-table-sort-kind-1");
    const beforeSort=await grid.locator("[data-grid-row][data-grid-column]").allTextContents();
    assert.equal(await page.locator("#grid-table-sort-required .required").isVisible(),true);
    await button("並べ替えを適用").click();assert.equal(await firstSort.getAttribute("aria-invalid"),"true");assert.equal(await firstSort.evaluate(e=>document.activeElement===e),true);
    await firstSort.selectOption("c5");await secondSort.selectOption("c5");await button("並べ替えを適用").click();
    assert.equal(await secondSort.getAttribute("aria-invalid"),"true");assert.equal(await secondSort.evaluate(e=>document.activeElement===e),true);
    await secondSort.selectOption("");await firstKind.selectOption("text");await button("並べ替えを適用").click();
    assert.match(await page.locator("#grid-table-status").innerText(),/型が並べ替え指定/);assert.equal(await firstKind.getAttribute("aria-invalid"),"true");assert.equal(await firstKind.evaluate(e=>document.activeElement===e),true,"[named-sort-field-focus]");
    assert.deepEqual(await grid.locator("[data-grid-row][data-grid-column]").allTextContents(),beforeSort);assert.deepEqual(filterWrites,[]);
    await page.locator("#grid-table-sort-col-1").selectOption("c5");await page.locator("#grid-table-sort-kind-1").selectOption("number");await button("並べ替えを適用").click();
    assert.equal(await firstKind.getAttribute("aria-invalid"),null);
    assert.deepEqual([await cell(1,1).innerText(),await cell(2,1).innerText(),await cell(3,1).innerText()],["A","B","C"]);
    assert.equal(await cell(5,3).innerText(),"6500");await click(2,4);await dialog.getByText("数式バー",{exact:true}).click();assert.equal(await page.locator("#grid-formula-text").inputValue(),"=D3*1");
    await page.locator("#grid-table-sort-col-1").selectOption("c1");await page.locator("#grid-table-sort-kind-1").selectOption("text");await page.locator("#grid-table-sort-col-2").selectOption("c3");await page.locator("#grid-table-sort-kind-2").selectOption("date");
    await button("並べ替えを適用").click();assert.deepEqual([await cell(1,1).innerText(),await cell(2,1).innerText(),await cell(3,1).innerText()],["B","A","C"]);
    if(mobile)await capture(page,"native-data-multisort-320",cell(1,1));else await capture(page,"native-data-multisort",cell(1,1));
    await click(3,4);await dialog.getByText("文字・表示書式",{exact:true}).click();await page.locator("#grid-format-bold").selectOption("True");await button("選択範囲に文字・表示書式を適用").click();
    await button("明細行を追記").click();assert.match(await page.locator("#grid-table-counts").innerText(),/4 \/ 全 4/);assert.equal(await cell(4,4).innerText(),"0");assert.equal(await cell(4,4).evaluate(el=>getComputedStyle(el).fontWeight),"700");
    await click(4,3);await button("セルを編集").click();await page.locator("#grid-value-kind").selectOption("number");await page.locator("#grid-value").fill("4000");await button("セル入力を確定").click();assert.equal(await cell(4,4).innerText(),"4000");
    if(mobile)await capture(page,"native-data-append-formula-320",cell(4,4));else await capture(page,"native-data-append-formula",cell(4,4));
    await click(0,1);await button("セルを編集").click();await page.locator("#grid-value").fill("部署");await button("セル入力を確定").click();assert.match(await page.locator("#grid-message").innerText(),/列名/);assert.equal(await page.locator("#grid-cell-editor").isVisible(),true);
    assert.equal(await page.locator("#grid-value").getAttribute("aria-invalid"),"true");assert.equal(await page.locator("#grid-value").evaluate(e=>document.activeElement===e),true,"[named-header-value-focus]");
    if(mobile)await capture(page,"native-data-duplicate-header-320",page.locator("#grid-message"));else await capture(page,"native-data-duplicate-header",page.locator("#grid-message"));
    await button("セル入力を取消").click();assert.equal(await cell(0,1).innerText(),"商品");
    await filterCol.selectOption("c1");await filterMode.selectOption("contains");await page.locator("#grid-table-filter-text").fill("営");await button("絞り込みを適用").click();
    assert.match(await page.locator("#grid-table-counts").innerText(),/2 \/ 全 4/);assert.equal(await cell(6,4).innerText(),"3500");
    assert.deepEqual(filterWrites,[]);page.off("request",observeFilter);
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    const pending=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await pending).status(),200);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft,saved=draft.spreadsheet.tables[0].sheets[0];
    assert.equal(saved.data_tables[0].id,tableId);assert.equal(saved.data_tables[0].name,validName,"[named-table-name-200-saved]");assert.equal(saved.data_tables[0].filters[0].text,"営");assert.ok(saved.cells.some(c=>c.formula==="=D5*1"&&c.result.value===4000));
    assert.deepEqual((await api(resource,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    await coverage.checkpoint("data-"+width+"-edited",page);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();
    const inline=page.locator('#rich-body [data-inline-row="6"][data-inline-column="4"]');assert.equal(await inline.innerText(),"3500");assert.equal((await api(resource+"/personal-draft","GET",undefined,writer)).draft.spreadsheet.tables[0].sheets[0].data_tables[0].name,validName,"[named-table-name-reopened]");
    if(mobile)await capture(page,"native-data-reopened-draft-320",inline);else await capture(page,"native-data-reopened-draft",inline);
    {
      await button("公開へ").click();const published=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");
      await button("即時公開する").click();assert.equal((await published).status(),201);
      const publicBook=(await api(resource,"GET",undefined,writer)).spreadsheet;assert.deepEqual(publicBook,draft.spreadsheet);
      const reader=await context.newPage(),writes=[];reader.on("request",r=>{if(r.url().includes("/api/documents/")&&r.method()!=="GET")writes.push(r.url())});
      await reader.goto(origin+"#/documents/"+doc.id);const shown=reader.locator('.native-table [data-native-row="6"][data-native-column="4"]');
      async function numericReader(){
        const wrap=reader.locator(".native-table td").filter({hasText:/^999999999999$/});
        const explicitNoWrap=reader.locator(".native-table td").filter({hasText:/^666666666666$/});
        const vertical=reader.locator(".native-table td").filter({hasText:/^888888888888$/});
        const rotated=reader.locator(".native-table td").filter({hasText:/^777777777777$/});
        const literal=reader.locator(".native-table td").filter({hasText:/^12345678901234567890$/});
        const wide=reader.locator(".native-table td").filter({hasText:/^1234567890123$/});
        for(const target of [wrap,explicitNoWrap,vertical,rotated,literal])assert.equal(await target.getAttribute("data-native-number-nowrap"),"false");
        assert.equal(await wrap.evaluate(el=>getComputedStyle(el).whiteSpace),"pre-wrap");
        assert.equal(await explicitNoWrap.evaluate(el=>getComputedStyle(el).whiteSpace),"pre");
        assert.equal(await vertical.evaluate(el=>getComputedStyle(el).writingMode),"vertical-rl");
        assert.equal(await rotated.evaluate(el=>getComputedStyle(el).textOrientation),"sideways");
        assert.equal(await wide.getAttribute("data-native-number-nowrap"),"true");
        await wide.scrollIntoViewIfNeeded();
        const result=await wide.evaluate(el=>{
          const wrapper=el.closest(".native-table"),style=getComputedStyle(el);
          wrapper.scrollLeft=wrapper.scrollWidth;
          const walker=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),text=walker.nextNode(),range=document.createRange();
          range.selectNodeContents(text);
          const rects=[...range.getClientRects()].filter(r=>r.width&&r.height);
          const lines=new Set(rects.map(r=>Math.round(r.top))).size;
          const selection=getSelection();selection.removeAllRanges();selection.addRange(range);
          const selected=selection.toString();selection.removeAllRanges();
          const clip=wrapper.getBoundingClientRect(),visible=rects.length>0&&rects.every(r=>r.left>=clip.left-1&&r.right<=clip.right+1&&r.top>=-1&&r.bottom<=innerHeight+1);
          const receipt={lines,selected,whiteSpace:style.whiteSpace,wrap:style.overflowWrap,userSelect:style.userSelect,scroll:wrapper.scrollLeft,content:wrapper.scrollWidth,viewport:wrapper.clientWidth,visible,pageWidth:document.documentElement.scrollWidth,windowWidth:innerWidth};
          wrapper.scrollLeft=0;return receipt;
        });
        assert.equal(result.lines,1);assert.equal(result.selected,"1234567890123");
        assert.equal(result.whiteSpace,"nowrap");assert.equal(result.wrap,"normal");assert.notEqual(result.userSelect,"none");
        assert.ok(result.visible);assert.ok(result.pageWidth<=result.windowWidth+1);
        if(mobile){assert.ok(result.content>result.viewport);assert.ok(result.scroll>0);}
        console.log("QA192-reader",JSON.stringify({width,...result}));
      }
      await shown.waitFor({timeout:60000});assert.equal(await shown.innerText(),"3500");
      await numericReader();
      await reader.getByText("明細テーブル・並べ替え・絞り込み",{exact:true}).click();await reader.getByRole("button",{name:"すべての絞り込みを解除",exact:true}).click();assert.equal(await shown.innerText(),"6500");await numericReader();
      if(mobile)await capture(reader,"native-data-reader-clear-filter-320",shown);else await capture(reader,"native-data-reader-clear-filter",shown);
      const readerFilterCol=reader.locator('[id$="-view-filter-column"]'),readerFilterMode=reader.locator('[id$="-view-filter-mode"]'),readerFilterText=reader.locator('[id$="-view-filter-text"]');
      await readerFilterCol.selectOption("c1");await readerFilterMode.selectOption("contains");await readerFilterText.fill("");
      await reader.getByRole("button",{name:"絞り込みを適用",exact:true}).click();
      assert.equal(await readerFilterText.getAttribute("aria-invalid"),"true");assert.equal(await readerFilterText.evaluate(e=>document.activeElement===e),true,"[reader-filter-field-focus]");
      assert.equal(await shown.innerText(),"6500");assert.deepEqual(writes,[]);
      await readerFilterText.fill("営");await reader.getByRole("button",{name:"絞り込みを適用",exact:true}).click();assert.equal(await shown.innerText(),"3500");assert.equal(await readerFilterText.getAttribute("aria-invalid"),null);
      await reader.getByRole("button",{name:"すべての絞り込みを解除",exact:true}).click();assert.equal(await shown.innerText(),"6500");
      const readerControls=reader.locator('[id$="-view-sort-col-1"]');await readerControls.selectOption("c5");await reader.locator('[id$="-view-sort-kind-1"]').selectOption("number");await reader.locator('[id$="-view-sort-dir-1"]').selectOption("desc");await reader.getByRole("button",{name:"並べ替えを適用",exact:true}).click();
      assert.equal(await reader.locator('.native-table [data-native-row="1"][data-native-column="4"]').innerText(),"4000");await numericReader();
      if(mobile)await capture(reader,"native-data-reader-sort-320",reader.locator('.native-table [data-native-row="1"][data-native-column="4"]'));else await capture(reader,"native-data-reader-sort",reader.locator('.native-table [data-native-row="1"][data-native-column="4"]'));
      assert.deepEqual(writes,[]);assert.deepEqual((await api(resource)).spreadsheet,publicBook);await coverage.checkpoint("data-"+width+"-reader",reader);await reader.reload();await shown.waitFor({timeout:60000});await reader.waitForLoadState("networkidle",{timeout:15000});assert.equal(await shown.innerText(),"3500");
      if(mobile)await capture(reader,"native-data-reader-restored-320",shown);else await capture(reader,"native-data-reader-restored",shown);
      await coverage.checkpoint("data-"+width+"-reader-reloaded",reader);await reader.close();
    }
    await coverage.checkpoint("data-"+width+"-final",page);
    return "data-table-"+width;
  }finally{await context.close()}
};
