const assert=require("node:assert/strict");

module.exports=async function reviewAuthority(browser,portal,capture=async()=>{}){
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  const api=async(path,method="GET",data,status=200,actor="browser-fixture")=>{
    const res=await context.request.fetch(new URL("api/"+path,portal).href,{
      method,data,headers:{Authorization:"Bearer "+actor},
    });
    assert.equal(res.status(),status,path);
    return res.json();
  };
  const policy=await api("approval-policy");
  try {
    // この合成試験では公開更新そのものの確定を独立に作る。既存の全体設定は終了時に戻す。
    await api("approval-policy","PUT",{expected:policy.generation,steps:[],access_steps:[],auto_values:[]});
    const project=await api("groups","POST",{kind:"プロジェクト",name:"合成・規程の根拠確認",leaders:["browser-user","reviewer"]},201);
    const audience=await api("groups","POST",{kind:"部署",name:"合成・根拠閲覧者",leaders:["browser-user","reviewer"]},201);
    const doc=await api("documents","POST",{project:project.id,viewers:[audience.id]},201);
    const title="合成・旧根拠を更新する規程文書";
    const oldQuote="保全識別番号は旧版で照合する。";
    const newQuote="保全識別番号は最新版で照合する。";
    const revise=(sequence,text)=>api("documents/"+doc.id+"/revisions","POST",{
      expected:sequence,title,sections:[{heading:"保全識別番号",text}],
    },201);
    const old=await revise(doc.sequence,oldQuote);
    assert.ok(old.published);
    const rule=await api("rules","POST",{project:project.id,title:"合成・根拠更新の確認",checks:["保全識別番号"]},201);
    await api("rules/"+rule.id+"/approve","POST",{},200,"review-fixture");
    const page=await context.newPage();
    await page.addInitScript(()=>localStorage.setItem("access","review-fixture"));
    await page.goto(new URL("#/reviews",portal).href);
    await page.locator(".entry").filter({has:page.getByText(rule.title,{exact:true})}).getByRole("button",{name:"観点を確認",exact:true}).click();
    const source=page.locator("#source-0"),quote=page.locator("#quote-0"),truth=page.locator("#truth-0");
    const candidate=page.locator("[data-review-candidate]").filter({hasText:title});
    await candidate.locator("summary").click();
    await candidate.getByText(oldQuote,{exact:true}).waitFor();
    const option=()=>source.getByRole("option").filter({hasText:title+" · 第"});
    await source.selectOption(await option().getAttribute("value"));
    await truth.selectOption("yes");
    await quote.fill(oldQuote);
    const newVersion=await revise(old.sequence,newQuote);
    assert.notEqual(newVersion.published,old.published);
    const evalPath="/api/rules/"+rule.id+"/reviews";
    const evaluations=[];
    page.on("request",r=>{if(r.method()==="POST"&&new URL(r.url()).pathname===evalPath)evaluations.push(r.postDataJSON());});
    const rejected=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname===evalPath);
    await page.getByRole("button",{name:"判定を確定",exact:true}).click();
    assert.equal((await rejected).status(),404,"[review-old-source-denied]");
    await page.getByRole("alert").filter({hasText:"閲覧可能な公開版を指定してください。"}).waitFor();
    assert.equal(evaluations[0].facts[0].revision,old.published);
    assert.equal(await page.locator("[data-review-candidate]").count(),0,"[review-denied-source-removed]");
    assert.equal(await source.inputValue(),"");
    assert.deepEqual([await truth.inputValue(),await quote.inputValue()],["yes",oldQuote],"[review-denied-input-retained]");
    assert.equal(await page.locator("#review-result").count(),0);
    await capture(page,"115-review-old-source-denied",source);
    const refreshed=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/search");
    await page.getByRole("button",{name:"根拠の候補を再取得",exact:true}).click();
    const refreshedResponse=await refreshed;
    assert.equal(refreshedResponse.status(),200);
    const hits=await refreshedResponse.json();
    assert.ok(hits.some(h=>h.document===doc.id&&h.revision===newVersion.published));
    assert.ok(!hits.some(h=>h.revision===old.published));
    await option().waitFor({state:"attached"});
    await candidate.locator("summary").click();
    await candidate.getByText(newQuote,{exact:true}).waitFor();
    assert.equal(await candidate.getByText(oldQuote,{exact:true}).count(),0);
    assert.deepEqual([await source.inputValue(),await truth.inputValue(),await quote.inputValue()],["","yes",oldQuote]);
    assert.ok(await source.evaluate(el=>el.required)&&await quote.evaluate(el=>el.required));
    await source.selectOption(await option().getAttribute("value"));
    await quote.fill(newQuote);
    const corrected=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname===evalPath);
    await page.getByRole("button",{name:"判定を確定",exact:true}).click();
    const success=await corrected;
    assert.equal(success.status(),201);
    const result=await success.json();
    assert.equal(result.trace[0].evidence.revision,newVersion.published);
    assert.equal(evaluations.length,2,"[review-new-source-confirmed-once]");
    await page.locator("#review-result").getByText(newQuote,{exact:false}).waitFor();

    // 以前表示できた判定でも、根拠閲覧を失ったら再現できない。
    const replayForm=page.getByText("過去の判定を再現",{exact:true});
    await replayForm.click();
    await page.locator("#review-id").fill(result.id);
    const replayPath="/api/reviews/"+result.id;
    const firstRead=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname===replayPath);
    await page.getByRole("button",{name:"再現する",exact:true}).click();
    assert.equal((await firstRead).status(),200);
    await page.locator("#review-result").getByText(newQuote,{exact:false}).waitFor();
    const changedAudience=await api("groups/"+audience.id,"PUT",{
      expected:audience.generation,kind:audience.kind,name:audience.name,parent:audience.parent,leaders:["browser-user"],members:[],
    });
    assert.ok(!changedAudience.leaders.includes("reviewer"));
    await replayForm.click();
    const replayId=page.locator("#review-id");
    await replayId.fill(result.id);
    const denied=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname===replayPath);
    await page.getByRole("button",{name:"再現する",exact:true}).click();
    assert.equal((await denied).status(),404,"[replay-rights-loss-denied]");
    await page.getByRole("alert").filter({hasText:"根拠を閲覧できません。"}).waitFor();
    assert.equal(await page.locator("#review-result").count(),0,"[replay-denied-proof-removed]");
    assert.equal(await page.getByText(newQuote,{exact:false}).count(),0);
    assert.equal(await replayId.inputValue(),result.id,"[replay-denied-id-retained]");
    await capture(page,"115-review-rights-denied",replayId);
    const restoredAudience=await api("groups/"+audience.id,"PUT",{
      expected:changedAudience.generation,kind:audience.kind,name:audience.name,parent:audience.parent,leaders:audience.leaders,members:audience.members,
    });
    const recovered=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname===replayPath);
    await page.getByRole("button",{name:"再現する",exact:true}).click();
    const replayed=await recovered;
    assert.equal(replayed.status(),200,"[replay-rights-restored]");
    assert.deepEqual(await replayed.json(),result);
    await page.locator("#review-result").getByText(newQuote,{exact:false}).waitFor();

    // 版は変えず閲覧権だけを失わせた判定送信でも、古い候補の表示を除去する。
    await page.locator(".entry").filter({has:page.getByText(rule.title,{exact:true})}).getByRole("button",{name:"観点を確認",exact:true}).click();
    await option().waitFor({state:"attached"});
    await source.selectOption(await option().getAttribute("value"));
    await truth.selectOption("yes");
    await quote.fill(newQuote);
    const lostAgain=await api("groups/"+audience.id,"PUT",{
      expected:restoredAudience.generation,kind:audience.kind,name:audience.name,parent:audience.parent,leaders:["browser-user"],members:[],
    });
    try {
      const deniedEvaluate=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname===evalPath);
      await page.getByRole("button",{name:"判定を確定",exact:true}).click();
      assert.equal((await deniedEvaluate).status(),404,"[review-rights-loss-denied]");
      await page.getByRole("alert").filter({hasText:"閲覧可能な公開版を指定してください。"}).waitFor();
      assert.equal(await page.locator("[data-review-candidate]").count(),0);
      assert.equal(await source.inputValue(),"");
      assert.deepEqual([await truth.inputValue(),await quote.inputValue()],["yes",newQuote]);
      const filtered=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/search");
      await page.getByRole("button",{name:"根拠の候補を再取得",exact:true}).click();
      const filteredResponse=await filtered;
      assert.equal(filteredResponse.status(),200);
      assert.ok(!(await filteredResponse.json()).some(h=>h.document===doc.id));
      // 再描画完了後の候補に許可喪失した文書がないことを確認する。
      await page.waitForFunction(()=>!document.querySelector('button[aria-busy="true"]'));
      assert.equal(await option().count(),0,"[review-rights-loss-filtered]");
      assert.equal(await candidate.count(),0);
      assert.deepEqual([await source.inputValue(),await truth.inputValue(),await quote.inputValue()],["","yes",newQuote]);
      assert.equal(await page.locator("#review-result").count(),0);
    } finally {
      await api("groups/"+audience.id,"PUT",{
        expected:lostAgain.generation,kind:audience.kind,name:audience.name,parent:audience.parent,leaders:audience.leaders,members:audience.members,
      });
    }
  } finally {
    const current=await api("approval-policy");
    const {id,generation,...before}=policy;
    await api("approval-policy","PUT",{...before,expected:current.generation});
    await context.close();
  }
};
