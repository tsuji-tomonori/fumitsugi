const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeEvidence200(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280,context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try {
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"},reviewer={Authorization:"Bearer review-fixture"},reader={Authorization:"Bearer reader-fixture"};
    async function req(path,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+path,{method,data,headers})}
    async function api(path,method="GET",data,headers=owner){const r=await req(path,method,data,headers);assert.ok(r.ok(),path+" "+r.status()+" "+await r.text());return r.json()}
    const group=await api("groups","POST",{kind:"プロジェクト",name:"表の根拠200 "+width,leaders:["reviewer"],members:["writer"]});
    const makeDoc=()=>api("documents","POST",{project:group.id,steps:["project_leader"]},writer);
    const doc=await makeDoc(),other=await makeDoc(),resource="documents/"+doc.id,title="北支店表200 "+width;
    function payload(d,amount,label){
      const id=d.id+"/table",chart=d.id+"/chart",range={first_row:"r1",last_row:"r2",first_column:"c1",last_column:"c2"};
      const sheet={id:"sheet",name:"明細",rows:Array.from({length:8},(_,i)=>({id:"r"+(i+1),hidden:i===7})),columns:[{id:"c1"},{id:"c2"},{id:"c3",hidden:true}],calculation_version:1,cells:[
        {row:"r1",column:"c1",input:{kind:"text",value:"件数"}},
        {row:"r1",column:"c2",input:{kind:"text",value:"支給額"}},
        {row:"r2",column:"c1",input:{kind:"number",value:amount/1000}},
        {row:"r2",column:"c2",input:{kind:"blank",value:null},formula:"=A2*1000",result:{kind:"number",value:amount},style:{number_format:"currency:JPY:0"}},
        {row:"r2",column:"c3",input:{kind:"text",value:"秘密列888888"}},
        {row:"r8",column:"c1",input:{kind:"text",value:"秘密行999999"}}
      ],pivot_views:[{id:"pivot",source:range,destination:{row:"r4",column:"c1"},rows:[{column:"c1",group:"value",direction:"asc"}],columns:[],values:[{column:"c2",aggregate:"sum",ratio:"none"}],scope:"all",row_depth:1,column_depth:0}]};
      return {title:label,expected:d.sequence,sections:[{heading:"根拠",text:"<!--表計算:"+id+"-->\n<!--グラフ:"+chart+"-->"}],spreadsheet:{format_version:1,document:d.id,tables:[{id,name:"旅費明細",sheets:[sheet]}],placements:[{table:id,section:1}],chart_views:[{id:chart,table:id,sheet:"sheet",range,kind:"bar",category:"c1",series:[{field:"c2",name:"金額",color:"#2458b8"}],title:"月別",alt:"合成金額",unit:"円"}],chart_placements:[{chart,section:1}]}};
    }
    const submit=(d,amount,label)=>api("documents/"+d.id+"/revisions","POST",payload(d,amount,label),writer);
    const approve=d=>api("documents/"+d.id+"/votes","POST",{revision:d.draft,expected:d.sequence,accept:true},reviewer);
    const current=await approve(await submit(doc,3500,title)),second=await approve(await submit(other,8000,"南支店表200 "+width));
    const pending=await submit(current,4000,title);
    const page=await context.newPage();page.on("pageerror",e=>errors.push(e.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","reader-fixture"));await page.goto(origin+"#document/"+doc.id);
    const panel=page.locator("#reader-panel-ai");
    async function openPanel(){if(mobile){const button=page.getByRole("button",{name:"AIを開く",exact:true});if(!await page.locator("#reader-drawer").isVisible())await button.tap()}else if(!await panel.evaluate(el=>el.open)){await panel.locator("summary").click()}}
    async function ask(q){
      await openPanel();const response=page.waitForResponse(r=>r.url().endsWith("/api/answers")&&r.request().method()==="POST");
      await panel.getByRole("textbox",{name:"質問を入力"}).fill(q);await panel.getByRole("button",{name:"質問する",exact:true}).click();
      const res=await response;assert.equal(res.status(),200);const answer=await res.json();
      const last=panel.locator(".reader-turn").last();await last.getByText(q,{exact:true}).waitFor();return answer;
    }
    async function cite(expected,kind,ref){
      await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).last().click();
      const mark=page.locator("[data-native-citation]");await page.waitForFunction(({text,kind,ref})=>Array.from(document.querySelectorAll("[data-native-citation]")).some(n=>n.innerText.trim()===text&&n===document.activeElement&&(kind==="chart"?n.closest("figure")?.dataset.chartId===ref.target:n.dataset.nativeRow===String(ref.row)&&n.dataset.nativeColumn===String(ref.column))),{text:expected,kind,ref});assert.equal(await mark.count(),1);
      assert.equal((await mark.innerText()).trim(),expected);
      assert.equal(await mark.evaluate(e=>e===document.activeElement),true);
      if(kind==="cell"){assert.equal(await mark.getAttribute("data-native-row"),"1");assert.equal(await mark.getAttribute("data-native-column"),"1")}
      if(kind==="chart")assert.equal(await mark.locator("xpath=ancestor::figure").getAttribute("data-chart-id"),doc.id+"/chart");
      assert.match(new URL(page.url()).hash,new RegExp("revision="+current.published+"&section=1$"));
    }
    await page.getByRole("heading",{name:title,exact:true,level:1}).waitFor({timeout:60000});
    const cell=await ask("支給額 B2");assert.equal(cell.citations[0].revision,current.published);assert.equal(cell.citations[0].native.table,doc.id+"/table");assert.match(cell.answer,/¥3,500/);await cite("¥3,500","cell",cell.citations[0].native);
    await coverage.checkpoint("evidence-"+width+"-cell",page);
    if(width===1280) await capture(page,"native-evidence-cell",page.locator("[data-native-citation]")); else await capture(page,"native-evidence-cell-320",page.locator("[data-native-citation]"));
    const chart=await ask("月別 金額");assert.equal(chart.citations[0].native.kind,"chart");assert.equal(chart.citations[0].native.source_range,"A1:B2");await cite("3500","chart",chart.citations[0].native);
    await coverage.checkpoint("evidence-"+width+"-chart",page);
    if(width===1280) await capture(page,"native-evidence-chart",page.locator("[data-native-citation]")); else await capture(page,"native-evidence-chart-320",page.locator("[data-native-citation]"));
    const pivot=await ask("ピボット 行総計 支給額");assert.equal(pivot.citations[0].native.kind,"pivot");await cite("3500","pivot",pivot.citations[0].native);
    if(width===1280) await capture(page,"native-evidence-pivot",page.locator("[data-native-citation]")); else await capture(page,"native-evidence-pivot-320",page.locator("[data-native-citation]"));
    await openPanel();assert.equal(await panel.locator(".reader-turn").count(),3);assert.match(await panel.innerText(),/¥3,500/);
    await coverage.checkpoint("evidence-"+width+"-pivot",page);
    if(width===1280) await capture(page,"native-evidence-conversation",panel.locator(".reader-turn").last()); else await capture(page,"native-evidence-conversation-320",panel.locator(".reader-turn").last());
    assert.equal((await api("answers","POST",{query:"秘密列888888",document:doc.id},reader)).status,"根拠不足");
    assert.equal((await api("answers","POST",{query:"秘密行999999",document:doc.id},reader)).status,"根拠不足");
    const hidden=await ask("秘密列888888");assert.equal(hidden.status,"根拠不足");assert.deepEqual(hidden.citations,[]);
    const hiddenResult=panel.locator(".reader-turn").last().getByRole("heading",{name:"根拠不足",exact:true});await hiddenResult.waitFor();
    if(width===1280) await capture(page,"native-evidence-hidden",hiddenResult); else await capture(page,"native-evidence-hidden-320",hiddenResult);
    const global=await api("answers","POST",{query:"支給額 B2"},reader);assert.equal(global.status,"根拠不足");
    const otherAnswer=await api("answers","POST",{query:"支給額 B2",document:other.id},reader);assert.equal(otherAnswer.citations[0].revision,second.published);assert.match(otherAnswer.answer,/¥8,000/);
    // 旧引用クリックは新しい版への自動振替も残存スニペットも許可しない。
    const updated=await approve(pending);
    const oldRequest=page.waitForResponse(r=>r.url().includes("/api/"+resource+"?")&&new URL(r.url()).searchParams.get("revision")===current.published);
    await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).first().click();assert.equal((await oldRequest).status(),404);
    await page.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true}).waitFor();
    assert.equal(await page.getByText("¥3,500",{exact:true}).count(),0);
    assert.equal(await page.locator("[data-native-citation]").count(),0);
    await coverage.checkpoint("evidence-"+width+"-stale",page);
    if(width===1280) await capture(page,"native-evidence-stale",page.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true})); else await capture(page,"native-evidence-stale-320",page.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true}));
    const latest=await api("answers","POST",{query:"支給額 B2",document:doc.id},reader);assert.equal(latest.citations[0].revision,updated.published);assert.match(latest.answer,/¥4,000/);
    // 最新版が閲覧可能な間に実画面で引用を得て、剥奪後は同じ画面の引用操作が拒否されることを確認する。
    await page.goto(origin+"#document/"+doc.id);
    await page.getByRole("heading",{name:title,exact:true,level:1}).waitFor({timeout:60000});
    const valid=await ask("支給額 B2");assert.equal(valid.citations[0].revision,updated.published);assert.match(valid.answer,/¥4,000/);
    const validTurn=panel.locator(".reader-turn").last();
    await validTurn.getByRole("button",{name:"引用した版と節を開く",exact:true}).waitFor();
    if(width===1280) await capture(page,"native-evidence-latest",validTurn); else await capture(page,"native-evidence-latest-320",validTurn);
    const viewers=await api("groups","POST",{kind:"部署",name:"限定閲覧200 "+width,leaders:["reviewer"],members:[]});
    await api(resource+"/settings","PUT",{project:group.id,steps:["project_leader"],viewers:[viewers.id],expected:updated.sequence},reviewer);
    assert.equal((await api("answers","POST",{query:"支給額 B2",document:doc.id},reader)).status,"根拠不足");
    assert.equal((await req(resource+"?revision="+updated.published,"GET",undefined,reader)).status(),404);
    const revokedRead=page.waitForResponse(r=>r.url().includes("/api/"+resource+"?")&&new URL(r.url()).searchParams.get("revision")===updated.published);
    await validTurn.getByRole("button",{name:"引用した版と節を開く",exact:true}).click();
    assert.equal((await revokedRead).status(),404);
    await page.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true}).waitFor();
    assert.equal(await page.getByText("¥4,000",{exact:true}).count(),0);
    assert.equal(await page.locator("[data-native-citation]").count(),0);
    await coverage.checkpoint("evidence-"+width+"-revoked",page);
    if(width===1280) await capture(page,"native-evidence-revoked",page.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true})); else await capture(page,"native-evidence-revoked-320",page.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true}));
    await page.close();return "evidence-"+width;
  }finally{await context.close()}
};
