const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
module.exports=async function nativeRules201(browser,origin,width,external,errors,capture=async()=>{}){
  const mobile=width!==1280,context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"},reviewer={Authorization:"Bearer review-fixture"},reader={Authorization:"Bearer reader-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,data,headers})}
    async function api(resource,method="GET",data,headers=owner){const r=await request(resource,method,data,headers);assert.ok(r.ok(),resource+" "+r.status()+" "+await r.text());return r.json()}
    const groupData={kind:"プロジェクト",name:"入力規則201 "+width,leaders:["reviewer"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,steps:["project_leader"]},writer),resource="documents/"+doc.id,id=doc.id+"/rules";
    const title="入力規則201 "+width,sections=[{heading:"予算表",text:"前\n<!--表計算:"+id+"-->\n後"}];
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"予算",sheets:[{id:"sheet",name:"予算表",rows:Array.from({length:3},(_,i)=>({id:"r"+(i+1)})),columns:Array.from({length:4},(_,i)=>({id:"c"+(i+1)})),calculation_version:1,cells:[
      {row:"r1",column:"c1",input:{kind:"number",value:1}},
      {row:"r1",column:"c2",input:{kind:"blank",value:null},formula:"=A1*2",result:{kind:"number",value:2}},
      {row:"r1",column:"c3",input:{kind:"number",value:120},style:{background:"#112233",foreground:"#ffffff"}}
    ]}]}]};
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title,sections,spreadsheet:book},writer);
    const initialDoc=await api(resource+"/votes","POST",{revision:first.draft,expected:first.sequence,accept:true},reviewer);
    const old=await api(resource,"GET",undefined,reader);
    const page=await context.newPage();page.on("pageerror",e=>errors.push(e.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    const original=await body.inputValue();await button("整形編集").click();await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`),msg=page.locator("#grid-message");
    const rule=k=>page.locator("#grid-rule-"+k),setRule=()=>button("選択範囲に規則を設定").click();
    const click=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();
    async function select(r,c,tr,tc){await click(r,c);if(mobile){await button("タッチ範囲の終点を選択").tap();await click(tr,tc)}else await cell(tr,tc).click({modifiers:["Shift"]})}
    async function edit(value,kind="number",rejected=false,label="A1"){await button("セルを編集").click();await page.locator("#grid-value-kind").selectOption(kind);await page.locator("#grid-value").fill(value);await button("セル入力を確定").click();if(rejected){assert.equal(await page.locator("#grid-cell-editor").isVisible(),true);assert.match(await msg.innerText(),new RegExp(label));assert.equal(await page.locator("#grid-value").inputValue(),value);assert.equal(await page.locator("#grid-value").getAttribute("aria-invalid"),"true");assert.equal(await page.locator("#grid-value").evaluate(e=>document.activeElement===e),true,"[native-rule-value-focus]");if(label==="A1"&&value==="0"){if(width===1280) await capture(page,"native-rules-reject",msg); else await capture(page,"native-rules-reject-320",msg);}await button("セル入力を取消").click()}else assert.equal(await page.locator("#grid-cell-editor").isVisible(),false,await msg.innerText())}
    await click(0,0);await dialog.getByText("入力規則・条件書式・セル保護",{exact:true}).click();
    const noWrites=[];page.on("request",r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))noWrites.push(r.url())});
    async function required(key){assert.equal(await page.locator(`label[for="grid-rule-${key}"] .required`).isVisible(),true,"[rule-conditional-required]");assert.equal(await rule(key).getAttribute("aria-required"),"true");assert.equal(await rule(key).getAttribute("required"),null)}
    async function rejectField(key,message){const value=await rule(key).inputValue(),count=await rule("existing").locator("option").count(),raw=await page.locator("#native-book").inputValue();await setRule();await msg.filter({hasText:message}).waitFor();assert.equal(await rule(key).inputValue(),value);assert.equal(await rule(key).getAttribute("aria-invalid"),"true");assert.equal(await rule(key).evaluate(e=>document.activeElement===e),true,"[rule-conditional-focus]");assert.equal(await rule("existing").locator("option").count(),count);assert.equal(await page.locator("#native-book").inputValue(),raw);assert.deepEqual(noWrites,[])}
    await rule("validation-kind").selectOption("list");await required("choices");await rule("choices").fill("");await rejectField("choices","選択肢");
    await rule("validation-kind").selectOption("integer");assert.equal(await rule("choices").getAttribute("aria-required"),null);assert.equal(await rule("choices").getAttribute("aria-invalid"),null);
    await required("minimum");await required("maximum");await rule("minimum").fill("");await rule("maximum").fill("99");await rejectField("minimum","文字の値");
    await rule("minimum").fill("1");await rule("maximum").fill("0");await rejectField("maximum","下限と上限");
    await rule("maximum").fill("99");
    await rule("minimum").fill("1.5");await rejectField("minimum","整数の下限・上限");
    await rule("minimum").fill("1");await rule("maximum").fill("1.5");await rejectField("maximum","整数の下限・上限");
    await rule("validation-kind").selectOption("length");
    await rule("minimum").fill("-1");await rule("maximum").fill("99");await rejectField("minimum","文字数の範囲");
    await rule("minimum").fill("1");await rule("maximum").fill("8001");await rejectField("maximum","文字数の範囲");
    await rule("validation-kind").selectOption("integer");await rule("minimum").fill("1");
    await rule("maximum").fill("99");await rule("allow-blank").uncheck();
    if(width===1280) await capture(page,"native-rules-integer",rule("bound-fields")); else await capture(page,"native-rules-integer-320",rule("bound-fields"));
    await setRule();
    assert.equal(await rule("existing").locator("option").count(),2);
    await edit("0","number",true);assert.equal(await cell(0,0).innerText(),"1");
    await edit("1");await edit("99");await edit("100","number",true);await edit("","number",true);
    assert.equal(await cell(0,0).innerText(),"99");assert.equal(await cell(0,1).innerText(),"198");
    await click(1,0);await rule("existing").selectOption("");await rule("validation-kind").selectOption("integer");await rule("minimum").fill("1");await rule("maximum").fill("99");await rule("allow-blank").uncheck();await rule("mode").selectOption("warn");await setRule();const warnRule=await rule("existing").inputValue();
    await edit("100");assert.match(await msg.innerText(),/A2 警告/);assert.equal(await cell(1,0).innerText(),"100");
    if(width===1280) await capture(page,"native-rules-warn",msg); else await capture(page,"native-rules-warn-320",msg);
    await coverage.checkpoint("rules-"+width+"-warn",page);

    // 全入力制限の設定と一組ずつの成功・拒否を実画面で確認する。
    async function addValidation(r,c,kind,configure,accepted,invalid,inputKind,label){
      await click(r,c);await rule("existing").selectOption("");await rule("validation-kind").selectOption(kind);
      await rule("allow-blank").check();await rule("mode").selectOption("reject");await configure();
      if(kind==="number"){if(width===1280) await capture(page,"native-rules-number",rule("bound-fields")); else await capture(page,"native-rules-number-320",rule("bound-fields"));} else if(kind==="date"){if(width===1280) await capture(page,"native-rules-date",rule("bound-fields")); else await capture(page,"native-rules-date-320",rule("bound-fields"));} else if(kind==="length"){if(width===1280) await capture(page,"native-rules-length",rule("bound-fields")); else await capture(page,"native-rules-length-320",rule("bound-fields"));} else if(kind==="formula"){if(width===1280) await capture(page,"native-rules-formula",rule("validation-formula")); else await capture(page,"native-rules-formula-320",rule("validation-formula"));} else if(kind==="list"){if(width===1280) await capture(page,"native-rules-list",rule("choices")); else await capture(page,"native-rules-list-320",rule("choices"));}
      await setRule();
      await edit(accepted,inputKind);await edit(invalid,inputKind,true,label);
    }
    const numericBounds=async(a,b)=>{await rule("minimum").fill(a);await rule("maximum").fill(b)};
    await addValidation(1,1,"number",()=>numericBounds("0.5","2.5"),"0.75","3","number","B2");
    await addValidation(1,2,"date",()=>numericBounds("2026-01-01","2026-12-31"),"2026-06-01","2027-01-01","date","C2");
    await addValidation(1,3,"length",()=>numericBounds("1","2"),"😀😀","😀😀😀","text","D2");
    await addValidation(2,0,"formula",async()=>{
      const field=rule("validation-formula"),large="="+"1".repeat(2000),oldOptions=await rule("existing").locator("option").count(),oldCell=await cell(2,0).innerText();
      await required("validation-formula");await field.fill("");await rejectField("validation-formula","2,000文字");
      await field.fill(large);await setRule();assert.equal(await field.getAttribute("aria-invalid"),"true");assert.match(await msg.innerText(),/2,000文字/);assert.equal(await field.inputValue(),large);assert.equal(await rule("existing").locator("option").count(),oldOptions);assert.equal(await cell(2,0).innerText(),oldCell);assert.equal(noWrites.length,0);
      await field.fill("=A3>0"+" ".repeat(1995));assert.equal((await field.inputValue()).length,2000);
    },"1","0","number","A3");
    await addValidation(2,1,"list",async()=>{
      await rule("choice-kind").selectOption("text");const field=rule("choices"),large=Array.from({length:101},(_,i)=>"候補"+i).join("\n"),oldOptions=await rule("existing").locator("option").count(),oldCell=await cell(2,1).innerText();
      await required("choices");await field.fill(large);await setRule();assert.equal(await field.getAttribute("aria-invalid"),"true");assert.match(await msg.innerText(),/100件/);assert.equal(await field.inputValue(),large);assert.equal(await rule("existing").locator("option").count(),oldOptions);assert.equal(await cell(2,1).innerText(),oldCell);assert.equal(noWrites.length,0);
      await field.fill(["赤","青",...Array.from({length:98},(_,i)=>"候補"+i)].join("\n"));
    },"赤","緑","text","B3");
    // 型付き候補は入力文字列と数値・真偽値・時刻の意味を混同せず、再選択・保存・公開後にも同じ内容を保つ。
    const listRule=await rule("existing").inputValue();assert.ok(listRule);
    const choicesField=rule("choices"),choiceCount=await rule("existing").locator("option").count();
    await rule("choice-kind").selectOption("number");await choicesField.fill("12x");await rejectField("choices","値の型");
    await rule("choice-kind").selectOption("boolean");await choicesField.fill("invalid");await rejectField("choices","真偽値");
    await choicesField.fill("True\nFalse");await setRule();await edit("True","boolean");assert.equal(await cell(2,1).innerText(),"True");
    await rule("existing").selectOption(listRule);await rule("choice-kind").selectOption("mixed");
    for(const [invalid,error] of [
      [{kind:"number",value:12},"配列"],
      [[{kind:"number"}],"項目"],
      [[{kind:"number",value:1000000000000001}],"数値の保存範囲"],
      [[{kind:"number",value:"12.5"}],"選択肢の型"],
      [[{kind:"boolean",value:1}],"選択肢の型"],
      [[{kind:"date",value:"bad-date"}],"Invalid isoformat string"],
      [[{kind:"time",value:"bad-time"}],"Invalid isoformat string"],
      [[{kind:"datetime",value:"bad-datetime"}],"Invalid isoformat string"],
    ]){
      await choicesField.fill(JSON.stringify(invalid));await rejectField("choices",error);
      assert.equal(await rule("existing").inputValue(),listRule);assert.equal(await cell(2,1).innerText(),"True");
    }
    const mixedChoices=[
      {kind:"text",value:"赤"},{kind:"text",value:"青"},{kind:"number",value:12.5},{kind:"number",value:1000000000000000},
      {kind:"boolean",value:true},{kind:"boolean",value:false},{kind:"date",value:"2026-12-15"},
      {kind:"time",value:"09:30"},{kind:"datetime",value:"2026-12-15T09:30:45"},{kind:"text",value:"改行\nあり"},
      ...Array.from({length:90},(_,i)=>({kind:"text",value:"候補"+i})),
    ];
    await choicesField.fill(JSON.stringify(mixedChoices));await setRule();
    assert.equal(await rule("existing").inputValue(),listRule);assert.equal(await rule("existing").locator("option").count(),choiceCount);
    await rule("existing").selectOption(warnRule);await rule("existing").selectOption(listRule);
    assert.equal(await rule("choice-kind").inputValue(),"mixed","[rule-mixed-types-restored]");assert.deepEqual(JSON.parse(await choicesField.inputValue()),mixedChoices);
    await edit("12.5","number");assert.equal(await cell(2,1).innerText(),"12.5");await edit("12.5","text",true,"B3");
    await edit("1000000000000000","number");assert.equal(await cell(2,1).innerText(),"1000000000000000");
    await edit("False","boolean");assert.equal(await cell(2,1).innerText(),"False");await edit("False","text",true,"B3");
    await edit("2026-12-15","date");assert.equal(await cell(2,1).innerText(),"2026-12-15");
    await edit("09:30","time");assert.equal(await cell(2,1).innerText(),"09:30");
    await edit("2026-12-15T09:30:45","datetime");assert.equal(await cell(2,1).innerText(),"2026-12-15T09:30:45");
    await edit("改行\nあり","text");assert.equal(await cell(2,1).textContent(),"改行\nあり");
    await edit("赤","text");assert.equal(await cell(2,1).innerText(),"赤");assert.deepEqual(noWrites,[]);
    await coverage.checkpoint("rules-"+width+"-validation",page);

    await click(0,2);await rule("group").selectOption("format_rules");await rule("format-kind").selectOption("value");await rule("operator").selectOption("gt");await rule("value-kind").selectOption("number");await required("value");await rule("value").fill("");await rejectField("value","文字の値");await rule("value").fill("99");
    for(const key of ["foreground","background"]){
      for(const raw of ["#12345","red","#zzzzzz"]){await rule(key).fill(raw);await rejectField(key,"色は#RRGGBB");assert.equal(await rule(key).inputValue(),raw,"[rule-color-retained]")}
      await rule(key).fill("");
    }
    const beforeRuleStyle=await page.locator("#native-book").inputValue(),styleCount=await rule("existing").locator("option").count();
    await rule("icon").selectOption("");await rule("bar").uncheck();await setRule();await msg.filter({hasText:"適用する書式"}).waitFor();
    assert.equal(await rule("format-style").getAttribute("aria-invalid"),"true");assert.equal(await rule("format-style").evaluate(e=>document.activeElement===e),true,"[rule-format-group-focus]");assert.equal(await page.locator("#native-book").inputValue(),beforeRuleStyle);assert.equal(await rule("existing").locator("option").count(),styleCount);assert.deepEqual(noWrites,[]);
    await rule("background").fill("#ff0000");await rule("icon").selectOption("warning");await rule("bar").check();await setRule();
    assert.equal(await cell(0,2).evaluate(e=>getComputedStyle(e).backgroundColor),"rgb(255, 0, 0)");
    assert.equal(await cell(0,2).locator("[data-rule-icon]").count(),1);assert.equal(await cell(0,2).locator("[data-rule-bar]").getAttribute("aria-label"),"データバー 100%");
    if(width===1280) await capture(page,"native-rules-format-value",cell(0,2)); else await capture(page,"native-rules-format-value-320",cell(0,2));
    await edit("50");assert.equal(await cell(0,2).evaluate(e=>getComputedStyle(e).backgroundColor),"rgb(17, 34, 51)");assert.equal(await cell(0,2).locator("[data-rule-icon]").count(),0);
    if(width===1280) await capture(page,"native-rules-format-base",cell(0,2)); else await capture(page,"native-rules-format-base-320",cell(0,2));
    await edit("120");assert.equal(await cell(0,2).evaluate(e=>getComputedStyle(e).backgroundColor),"rgb(255, 0, 0)");

    await click(0,3);await edit("同一","text");await click(2,3);await edit("同一","text");await select(0,3,2,3);
    await rule("existing").selectOption("");await rule("format-kind").selectOption("duplicate");await rule("background").fill("#336699");await rule("icon").selectOption("");await rule("bar").uncheck();await setRule();
    assert.equal(await cell(0,3).evaluate(e=>getComputedStyle(e).backgroundColor),"rgb(51, 102, 153)");assert.equal(await cell(2,3).evaluate(e=>getComputedStyle(e).backgroundColor),"rgb(51, 102, 153)");
    if(width===1280) await capture(page,"native-rules-format-duplicate",cell(2,3)); else await capture(page,"native-rules-format-duplicate-320",cell(2,3));
    await click(2,2);await rule("existing").selectOption("");await rule("format-kind").selectOption("blank");await rule("icon").selectOption("dot");await setRule();
    assert.equal(await cell(2,2).locator("[data-rule-icon]").count(),1);
    if(width===1280) await capture(page,"native-rules-format-blank",cell(2,2)); else await capture(page,"native-rules-format-blank-320",cell(2,2));
    await click(0,2);await rule("existing").selectOption("");await rule("format-kind").selectOption("formula");await required("format-formula");await rule("format-formula").fill("");await rejectField("format-formula","2,000文字");await rule("format-formula").fill("=C1>100");await rule("background").fill("#00ff00");await setRule();
    assert.equal(await cell(0,2).evaluate(e=>getComputedStyle(e).backgroundColor),"rgb(0, 255, 0)");
    if(width===1280) await capture(page,"native-rules-format-formula",cell(0,2)); else await capture(page,"native-rules-format-formula-320",cell(0,2));
    await button("規則を上へ").click();await button("規則を上へ").click();await button("規則を上へ").click();
    assert.equal(await cell(0,2).evaluate(e=>getComputedStyle(e).backgroundColor),"rgb(255, 0, 0)");
    if(width===1280) await capture(page,"native-rules-format-order",rule("existing")); else await capture(page,"native-rules-format-order-320",rule("existing"));
    await coverage.checkpoint("rules-"+width+"-format",page);

    await click(0,1);await rule("group").selectOption("protections");await setRule();
    const lock=await rule("existing").inputValue();assert.ok(lock);assert.equal(await cell(0,1).getAttribute("aria-readonly"),"true");
    if(width===1280) await capture(page,"native-rules-locked",cell(0,1)); else await capture(page,"native-rules-locked-320",cell(0,1));
    await button("セルを編集").click();assert.match(await msg.innerText(),/保護/);assert.equal(await page.locator("#grid-cell-editor").isVisible(),false);
    await click(0,0);await dialog.getByText("コピー・連続入力・検索置換",{exact:true}).click();
    await page.locator("#grid-paste-text").fill("5\t30");await button("TSVを値として貼り付け").click();assert.match(await msg.innerText(),/保護/);
    if(width===1280) await capture(page,"native-rules-protected-paste",msg); else await capture(page,"native-rules-protected-paste-320",msg);
    assert.equal(await cell(0,0).innerText(),"99");assert.equal(await cell(0,1).innerText(),"198");
    await select(0,0,0,1);await button("選択セルを消去").click();assert.match(await msg.innerText(),/保護/);assert.equal(await cell(0,1).innerText(),"198");
    await page.locator("#grid-search-query").fill("A1*2");await page.locator("#grid-search-mode").selectOption("formulas");await button("セルを検索").click();
    await page.locator("#grid-replace-text").fill("A1*3");await button("検索結果を一括置換").click();await button("対象を置換する").click();
    assert.match(await msg.innerText(),/保護/);assert.equal(await cell(0,1).innerText(),"198");
    await coverage.checkpoint("rules-"+width+"-protected",page);
    // 未確定置換の確認状態が残るなら取消し、選択済みの保護を明示解除する。
    if(await button("置換を取消").isVisible())await button("置換を取消").click();
    await click(0,1);await rule("existing").selectOption(lock);await button("選択した規則を解除").click();assert.match(await rule("remove-message").innerText(),/保護セル/);
    if(width===1280) await capture(page,"native-rules-unlock-confirm",rule("remove-confirm")); else await capture(page,"native-rules-unlock-confirm-320",rule("remove-confirm"));await button("解除を取消").click();assert.equal(await cell(0,1).getAttribute("aria-readonly"),"true");await button("選択した規則を解除").click();await button("規則の解除を確定").click();assert.equal(await cell(0,1).getAttribute("aria-readonly"),"false");
    if(width===1280) await capture(page,"native-rules-unlocked",cell(0,1)); else await capture(page,"native-rules-unlocked-320",cell(0,1));
    await edit("=A1*3","formula");assert.equal(await cell(0,1).innerText(),"297");await setRule();assert.equal(await cell(0,1).getAttribute("aria-readonly"),"true");
    if(width===1280) await capture(page,"native-rules-relocked",cell(0,1)); else await capture(page,"native-rules-relocked-320",cell(0,1));
    await coverage.checkpoint("rules-"+width+"-unlocked",page);
    // 既存の違反を許す警告を拒否に変更した状態は、保存時に原本を保ったまま422。
    await click(1,0);await rule("group").selectOption("validation_rules");await rule("existing").selectOption(warnRule);await rule("mode").selectOption("reject");await setRule();
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    const badBook=JSON.parse(await page.locator("#native-book").inputValue());
    const refusal=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();const failed=await refusal;assert.equal(failed.status(),422,await failed.text());assert.match(await failed.text(),/A2/);
    assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),badBook);assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    await page.locator("#operation-status").waitFor({state:"visible"});assert.match(await page.locator("#operation-status").innerText(),/A2/);
    if(width===1280) await capture(page,"native-rules-save-refused",page.locator("#operation-status")); else await capture(page,"native-rules-save-refused-320",page.locator("#operation-status"));
    await coverage.checkpoint("rules-"+width+"-save-refused",page);
    if(!await button("表を拡大表示").isVisible())await button("整形編集").click();
    await button("表を拡大表示").click();await click(1,0);if(!await rule("group").isVisible())await dialog.getByText("入力規則・条件書式・セル保護",{exact:true}).click();
    await rule("group").selectOption("validation_rules");await rule("existing").selectOption(warnRule);await rule("mode").selectOption("warn");await setRule();
    await button("本文へ反映して戻る").click();assert.equal(await body.inputValue(),original);
    const saving=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT");await button("下書きを保存").click();assert.equal((await saving).status(),200);assert.deepEqual(noWrites,[origin+"api/"+resource+"/personal-draft",origin+"api/"+resource+"/personal-draft"]);
    const draft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft,sheet=draft.spreadsheet.tables[0].sheets[0];
    assert.deepEqual(sheet.validation_rules.find(rule=>rule.id===listRule).choices,mixedChoices,"[rule-mixed-types-saved]");
    assert.equal(sheet.validation_rules.find(rule=>rule.kind==="list").choices.length,100);assert.equal(sheet.validation_rules.find(rule=>rule.kind==="formula").formula,"=A3>0"+" ".repeat(1995),"[rule-formula-valid-limit]");
    assert.equal(sheet.validation_rules.length,7);assert.equal(sheet.format_rules.length,4);assert.equal(sheet.protections.length,1);assert.deepEqual(sheet.removed_rules,[lock]);
    assert.equal(sheet.cells.find(c=>c.row==="r1"&&c.column==="c3").style.background,"#112233");assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    await page.reload();await button("自分の作業を読み込む").click();await button("整形編集").click();
    const protectedInline=page.locator('#rich-body [data-inline-row="0"][data-inline-column="1"]');assert.equal(await protectedInline.getAttribute("aria-readonly"),"true");
    if(width===1280) await capture(page,"native-rules-reopened",protectedInline); else await capture(page,"native-rules-reopened-320",protectedInline);
    await button("公開申請へ").click();const submitted=page.waitForResponse(r=>r.url().endsWith("/revisions")&&r.request().method()==="POST");await button("申請する").click();
    const response=await submitted;assert.equal(response.status(),201,await response.text());const pending=await response.json();
    assert.equal((await api(resource,"GET",undefined,reader)).id,initialDoc.published);
    const approved=await api(resource+"/votes","POST",{revision:pending.draft,expected:pending.sequence,accept:true},reviewer);
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,draft.spreadsheet);
    await coverage.checkpoint("rules-"+width+"-submitted",page);
    await page.close();const reading=await context.newPage();reading.on("pageerror",e=>errors.push(e.message));
    await reading.addInitScript(()=>localStorage.setItem("access","reader-fixture"));await reading.goto(origin+"#document/"+doc.id);
    const published=reading.locator('.native-table [data-native-row="0"][data-native-column="2"]');await published.waitFor({timeout:60000});
    assert.equal(await published.evaluate(e=>getComputedStyle(e).backgroundColor),"rgb(255, 0, 0)");assert.equal(await published.locator("[data-rule-bar]").count(),1);
    assert.equal(await reading.getByRole("button",{name:"表を拡大表示",exact:true}).count(),0);
    assert.equal(await reading.locator('.native-table [data-native-row="0"][data-native-column="1"]').innerText(),"297");
    if(width===1280) await capture(reading,"native-rules-published",published); else await capture(reading,"native-rules-published-320",published);
    await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
    const rejected=await request(resource+"/revisions","POST",{expected:approved.sequence,title,sections,spreadsheet:draft.spreadsheet},writer);assert.equal(rejected.status(),403);
    assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,draft.spreadsheet);
    await coverage.checkpoint("rules-"+width+"-reader",reading);
    await reading.close();return "rules-"+width;
  }finally{await context.close()}
};
