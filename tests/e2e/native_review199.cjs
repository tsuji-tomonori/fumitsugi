const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeReview199(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"},reviewer={Authorization:"Bearer review-fixture"},reader={Authorization:"Bearer reader-fixture"};
    async function request(path,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+path,{method,data,headers})}
    async function api(path,method="GET",data,headers=owner){const res=await request(path,method,data,headers);assert.ok(res.ok(),path+" "+res.status()+" "+await res.text());return res.json()}
    async function actor(token,url){const page=await context.newPage();page.on("pageerror",e=>errors.push(e.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});await page.addInitScript(t=>localStorage.setItem("access",t),token);await page.goto(origin+url);return page}
    const groupData={kind:"プロジェクト",name:"表承認199 "+width,leaders:["reviewer"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,steps:["project_leader"]},writer),resource="documents/"+doc.id,id=doc.id+"/review";
    const details={id:"details",name:"金額明細",range:{first_row:"r1",last_row:"r2",first_column:"c1",last_column:"c2"},filters:[]};
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"帳票",sheets:[{id:"sheet",name:"明細",rows:Array.from({length:6},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:6},(_,i)=>({id:"c"+(i+1)})),calculation_version:1,data_tables:[details],cells:[
      {row:"r1",column:"c1",input:{kind:"text",value:"件数"}},
      {row:"r1",column:"c2",input:{kind:"text",value:"金額"}},
      {row:"r2",column:"c1",input:{kind:"number",value:2}},
      {row:"r2",column:"c2",input:{kind:"blank",value:null},formula:"=A2*1000",result:{kind:"number",value:2000}}
    ]}]}]};
    const sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n後"}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title:"表承認199 "+width,sections,spreadsheet:book},writer);
    const published=await api(resource+"/votes","POST",{revision:first.draft,expected:first.sequence,accept:true},reviewer);
    const previous=await api(resource,"GET",undefined,reader);
    assert.equal(previous.id,published.published);
    assert.deepEqual(previous.spreadsheet.tables[0].sheets[0].data_tables,[details]);
    let page=await actor("editor-fixture","#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=()=>page.locator("#body");
    await body().waitFor({timeout:60000});
    const original=await body().inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    let dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll"),bar=page.locator("#grid-formula-text");
    await dialog.getByText("数式バー",{exact:true}).click();
    async function formula(r,c,expr){const cell=grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);if(mobile)await cell.tap();else await cell.click();await bar.fill(expr);await button("数式を確定").click()}
    await formula(1,1,"=A2*500+A2*500");await formula(1,2,"=NOW()");await formula(1,3,"=1/0");
    // 実承認を経る同じB2に罫線を設定し、拒否・再申請後の版にもそのまま残す。
    const bordered=grid.locator('[data-grid-row="1"][data-grid-column="1"]');
    if(mobile)await bordered.tap();else await bordered.click();
    await dialog.getByText("罫線",{exact:true}).click();
    await page.locator("#grid-border-placement").selectOption("bottom");
    await page.locator("#grid-border-line").selectOption("dashed");
    await page.locator("#grid-border-width").fill("4");
    await page.locator("#grid-border-color").fill("#13579b");
    await button("選択範囲に罫線を適用").click();
    assert.deepEqual(await bordered.evaluate(el=>{const st=getComputedStyle(el);return [st.borderBottomStyle,st.borderBottomWidth,st.borderBottomColor]}),["dashed","4px","rgb(19, 87, 155)"]);
    const borderSpec={line:"dashed",width:4,color:"#13579b"};
    const storedBorder=spreadsheet=>spreadsheet.tables[0].sheets[0].cells.find(c=>c.row==="r2"&&c.column==="c2").style?.borders?.bottom;

    if(width===1280) await capture(page,"native-review-cell-error",grid.locator('[data-grid-row="1"][data-grid-column="3"]')); else await capture(page,"native-review-cell-error-320",grid.locator('[data-grid-row="1"][data-grid-column="3"]'));
    await button("本文へ反映して戻る").click();assert.equal(await body().inputValue(),original);
    async function saveDraft(){const response=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await response).status(),200);return(await api(resource+"/personal-draft","GET",undefined,writer)).draft}
    const erroneous=await saveDraft();
    await button("公開申請へ").click();const refused=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");await button("申請する").click();assert.equal((await refused).status(),422);
    assert.match(await (await refused).text(),/#DIV\/0!/);
    assert.deepEqual((await api(resource+"/personal-draft","GET",undefined,writer)).draft.spreadsheet,erroneous.spreadsheet);
    assert.equal((await api(resource,"GET",undefined,reader)).id,published.published);
    assert.equal(await body().inputValue(),original);assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),erroneous.spreadsheet);
    await page.locator("#operation-status").waitFor({state:"visible"});assert.match(await page.locator("#operation-status").innerText(),/#DIV\/0!/);
    if(width===1280) await capture(page,"native-review-publish-refused",page.locator("#operation-status")); else await capture(page,"native-review-publish-refused-320",page.locator("#operation-status"));
    if(!await button("表を拡大表示").isVisible())await button("整形編集").click();
    await button("表を拡大表示").click();if(!await bar.isVisible())await dialog.getByText("数式バー",{exact:true}).click();await formula(1,3,"=0");
    if(width===1280) await capture(page,"native-review-corrected",grid.locator('[data-grid-row="1"][data-grid-column="3"]')); else await capture(page,"native-review-corrected-320",grid.locator('[data-grid-row="1"][data-grid-column="3"]'));
    await button("本文へ反映して戻る").click();
    const corrected=await saveDraft();
    assert.deepEqual(storedBorder(corrected.spreadsheet),borderSpec,"[border190-approved-draft]");
    await button("公開申請へ").click();const requestSubmit=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");await button("申請する").click();assert.equal((await requestSubmit).status(),201);
    const submitted=await (await requestSubmit).json();await coverage.checkpoint("review-"+width+"-submitted",page);await page.close();
    assert.equal((await api(resource,"GET",undefined,reader)).id,published.published);
    page=await actor("review-fixture","#/workspace/"+doc.id);
    const compare=page.getByRole("region",{name:"公開承認の差分"});await compare.waitFor({timeout:60000});
    const changed=compare.locator('[data-native-change="セル"]').filter({hasText:/B2/});await changed.locator("summary").click();
    assert.match(await changed.locator('[data-native-change-side="before"]').innerText(),/=A2\*1000/);
    assert.match(await changed.locator('[data-native-change-side="after"]').innerText(),/=A2\*500\+A2\*500/);
    assert.match(await changed.locator('[data-native-change-side="before"]').innerText(),/2000/);assert.match(await changed.locator('[data-native-change-side="after"]').innerText(),/2000/);
    assert.match(await compare.innerText(),/計算時点/);
    assert.doesNotMatch(await changed.locator('[data-native-change-side="before"]').innerText(),/#13579b/);
    const afterBorder=await changed.locator('[data-native-change-side="after"]').innerText();
    assert.match(afterBorder,/#13579b/);assert.match(afterBorder,/dashed/);assert.match(afterBorder,/"width"\s*:\s*4/,"[border190-approval-diff]");
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),"[border190-review-no-page-overflow]");
    for(const side of ["before","after"]){
      const pre=changed.locator('[data-native-change-side="'+side+'"]');
      assert.ok(await pre.evaluate(el=>el.scrollWidth<=el.clientWidth+1),"差分原文が横にはみ出さない");
    }
    if(width===1280) await capture(page,"native-review-formula-difference",changed); else await capture(page,"native-review-formula-difference-320",changed);
    const clock=compare.locator("details").filter({hasText:/計算時点/}).first(); await clock.locator("summary").scrollIntoViewIfNeeded();
    await clock.locator("summary").click();
    if(width===1280) await capture(page,"native-review-clock",clock); else await capture(page,"native-review-clock-320",clock);
    await page.locator("#vote-reason").fill("式を再確認しました");
    if(width===1280) await capture(page,"native-review-reject",page.locator("#vote-reason")); else await capture(page,"native-review-reject-320",page.locator("#vote-reason"));
    assert.equal(await page.locator("#vote-reason").inputValue(),"式を再確認しました");
    const reject=button("差し戻す");
    await reject.scrollIntoViewIfNeeded();
    assert.ok(await reject.evaluate(el=>{const r=el.getBoundingClientRect();return document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)?.closest("button")===el}),"差戻し操作の実到達");
    let [decision]=await Promise.all([page.waitForResponse(r=>r.url().endsWith("/votes")&&r.request().method()==="POST"),reject.click()]);
    assert.equal(decision.status(),200);
    const rejected=await (await decision).json();assert.equal((await api(resource,"GET",undefined,reader)).id,previous.id);await coverage.checkpoint("review-"+width+"-rejected",page);await page.close();
    const again=await api(resource+"/revisions","POST",{expected:rejected.sequence,title:"確定版",sections,spreadsheet:corrected.spreadsheet},writer);
    page=await actor("review-fixture","#/workspace/"+doc.id);await button("この版を承認").waitFor({timeout:60000});
    if(width===1280) await capture(page,"native-review-approve",button("この版を承認")); else await capture(page,"native-review-approve-320",button("この版を承認"));
    decision=page.waitForResponse(r=>r.url().endsWith("/votes")&&r.request().method()==="POST");await button("この版を承認").click();assert.equal((await decision).status(),200);await coverage.checkpoint("review-"+width+"-approved",page);await page.close();
    const finalPublished=await api(resource,"GET",undefined,reader);
    assert.deepEqual(finalPublished.spreadsheet,corrected.spreadsheet);
    assert.deepEqual(storedBorder(finalPublished.spreadsheet),borderSpec);
    const publishedPage=await actor("reader-fixture","#/documents/"+doc.id);
    const publishedCell=publishedPage.locator('.native-table [data-native-row="1"][data-native-column="1"]');
    await publishedCell.waitFor({timeout:60000});
    const actions="明細テーブル・並べ替え・絞り込み";
    const choices='[id$="-view-sort-col-1"],[id$="-view-filter-column"]';
    assert.deepEqual(finalPublished.spreadsheet.tables[0].sheets[0].data_tables,[details]);
    assert.equal(await publishedPage.getByText(actions,{exact:true}).count(),1);
    assert.equal(await publishedPage.locator(choices).count(),2,"[named-table-current-controls]");
    const visibleBorder=()=>publishedCell.evaluate(el=>{const st=getComputedStyle(el);return [st.borderBottomStyle,st.borderBottomWidth,st.borderBottomColor]});
    assert.deepEqual(await visibleBorder(),["dashed","4px","rgb(19, 87, 155)"]);
    await publishedPage.emulateMedia({media:"print"});
    assert.deepEqual(await visibleBorder(),["dashed","4px","rgb(19, 87, 155)"],"[border190-approved-print]");
    await publishedPage.close();
    assert.equal((await request(resource+"?revision="+previous.id,"GET",undefined,reader)).status(),404);
    assert.equal((await request(resource+"/versions/"+previous.id,"GET",undefined,reader)).status(),403);
    page=await actor("editor-fixture","#/workspace/"+doc.id);
    await button("公開履歴を確認").waitFor({timeout:60000});await button("公開履歴を確認").click();
    const history=button("この公開版の内容を確認");await history.last().waitFor();assert.equal(await history.count(),2);await history.last().click();
    const archive=page.locator('[data-archive-revision="'+previous.id+'"]');await archive.waitFor();assert.equal(await archive.locator('[data-native-row="1"][data-native-column="1"]').innerText(),"2000");
    assert.equal(await archive.locator("[data-formula-clock]").count(),0);
    assert.equal(await archive.getByText(actions,{exact:true}).count(),0);
    assert.equal(await archive.locator(choices).count(),0,"[named-table-archive-readonly]");
    if(width===1280) await capture(page,"native-review-archive",archive.locator('[data-native-row="1"][data-native-column="1"]')); else await capture(page,"native-review-archive-320",archive.locator('[data-native-row="1"][data-native-column="1"]'));
    assert.deepEqual((await api(resource+"/versions/"+previous.id,"GET",undefined,writer)).spreadsheet,previous.spreadsheet);
    await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
    assert.equal((await request(resource+"/versions/"+previous.id,"GET",undefined,writer)).status(),403);
    assert.equal((await request(resource+"/versions/"+submitted.draft,"GET",undefined,reviewer)).status(),404);
    await coverage.checkpoint("review-"+width+"-archive",page);
    return "review-"+width;
  }finally{await context.close()}
};
