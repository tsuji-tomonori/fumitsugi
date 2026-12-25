const assert = require("node:assert/strict");

module.exports = async function documentGuard(browser, portal, guideCapture) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP"});
  browser.coveragePhase?.(context,"document-route");
  try {
    const api=async (path,method="GET",data)=>{
      const response=await context.request.fetch(new URL("api/"+path,portal).href,{
        method,data,headers:{Authorization:"Bearer browser-fixture"},
      });
      assert.ok(response.ok(),path);
      return response.json();
    };
    const group=await api("groups","POST",{
      name:"文書入力条件の確認用プロジェクト",kind:"プロジェクト",leaders:["browser-user"],members:[],
    });
    const initial=await api("documents","POST",{project:group.id});
    const page=await context.newPage();
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    const overflow=Array(33).fill("admin").join("\n");
    const controls=page.getByText(/^文書の公開条件・閲覧範囲　/);
    const button=name=>page.getByRole("button",{name,exact:true});
    const writes=[];
    page.on("request",req=>{
      if (req.method()!=="GET" && new URL(req.url()).pathname.startsWith("/api/documents")) {
        writes.push([req.method(),new URL(req.url()).pathname,req.postDataJSON()]);
      }
    });
    async function reject(control, action) {
      await action.click();
      await control.and(page.locator("[aria-invalid=true]")).waitFor();
      assert.equal(await control.inputValue(),overflow,"[document-guard-retains-route]");
      assert.ok(await control.evaluate(el=>el===document.activeElement),"[document-guard-focus]");
      assert.deepEqual(writes,[],"[document-guard-no-write]");
      await page.locator("#validation").getByText("32段以内にしてください（1行に1段）。",{exact:true}).waitFor();
    }
    const edit=new URL("#/workspace/"+initial.id,portal).href;
    await page.goto(edit);
    await controls.click();
    const step=page.locator("#step-order");
    await step.fill(overflow);
    await reject(step,button("条件を更新"));
    await step.fill("admin");
    const update=page.waitForResponse(r=>r.request().method()==="PUT" &&
      new URL(r.url()).pathname==="/api/documents/"+initial.id+"/settings");
    await button("条件を更新").click();
    const saved=await update;
    assert.equal(saved.status(),200);
    assert.equal(writes.length,1);
    assert.deepEqual(writes[0][2].steps,["admin"]);
    assert.deepEqual((await saved.json()).steps,["admin"]);
    await page.waitForURL(new URL("#/workspace",portal).href);
    await page.goto(edit);
    await controls.click();
    assert.equal(await step.inputValue(),"admin");

    writes.length=0;
    await page.goto(new URL("#/workspace",portal).href);
    await page.locator("details.create > summary").click();
    await page.locator("#project").selectOption(group.id);
    await controls.click();
    const access=page.locator("#access-order");
    await access.fill(overflow);
    await controls.click();
    assert.equal(await access.isVisible(),false);
    await page.getByLabel("ファイルを選択",{exact:true}).setInputFiles(
      {name:"合成文書.md",mimeType:"text/markdown",buffer:Buffer.from("# 合成文書\n\n取り込み内容。\n")}
    );
    await reject(access,button("取り込んで編集"));
    assert.equal(await page.getByLabel("選択中のファイル").locator("li").count(),1);
    if(guideCapture) await guideCapture(page,"100-document-create-guard",access);
    await access.fill("admin");
    const create=page.waitForResponse(r=>r.request().method()==="POST" && new URL(r.url()).pathname==="/api/documents");
    await button("取り込んで編集").click();
    assert.equal((await create).status(),201);
    await page.locator("#body").waitFor();
    assert.match(await page.locator("#body").inputValue(),/取り込み内容/);
    assert.equal(writes.length,1);
    assert.equal(writes[0][2].project,group.id);
    assert.deepEqual(writes[0][2].access_steps,["admin"]);
    await module.exports.createRecovery(browser,portal,guideCapture);
  } finally {
    await context.close();
  }
};

// 確定済み作成の画面取得失敗は、作成ではなく同じIDの取得を再試行する。
module.exports.createRecovery=async function createRecovery(browser,portal,guideCapture){
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  const owner="browser-fixture",writer="editor-fixture",reader="document-recovery-reader-fixture";
  async function api(path,method="GET",data,actor=owner,status=200){
    const r=await fixture.request.fetch(new URL("api/"+path,portal).href,{method,data,headers:{Authorization:"Bearer "+actor}});
    assert.equal(r.status(),status,await r.text());return r.json();
  }
  async function group(name,members=[]){
    return api("groups","POST",{kind:"プロジェクト",name,leaders:["browser-user"],members},owner,201);
  }
  const list=()=>api("documents?workspace=true");
  const contexts=[];
  async function pageOf(actor,phase){
    const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});contexts.push(context);
    browser.coveragePhase?.(context,phase);
    const page=await context.newPage();page.setDefaultTimeout(30000);
    await page.addInitScript(token=>localStorage.setItem("access",token),actor);
    await page.goto(new URL("#/workspace",portal).href);
    return {context,page};
  }
  const workspace=new URL("#/workspace",portal).href;
  const createButton=page=>page.getByRole("button",{name:"執筆を始める",exact:true});
  const waitText=(page,text)=>page.getByText(text,{exact:true}).waitFor();
  async function expectOutcome(page,button,text){
    // 同じ案内が続く場合も、今回の操作のbusy終了を観測してから入力を変える。
    await button.evaluate(el=>{
      window.createRecoveryCompleted=false;
      const observer=new MutationObserver(records=>{
        if(records.some(record=>record.oldValue==="true")&&!el.hasAttribute("aria-busy")){
          window.createRecoveryCompleted=true;observer.disconnect();
        }
      });
      observer.observe(el,{attributes:true,attributeFilter:["aria-busy"],attributeOldValue:true});
    });
    await button.click();
    await page.waitForFunction(()=>window.createRecoveryCompleted===true);
    await waitText(page,text);
  }
  const docGet=url=>url.pathname==="/api/documents"&&url.searchParams.get("workspace")==="true"&&/^[0-9a-f]{32}$/.test(url.searchParams.get("document")||"");
  const postDoc=r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/documents";
  try{
    const first=await group("作成復帰の合成プロジェクト1");
    const alternate=await group("作成復帰の合成プロジェクト2",["writer"]);
    const before=await list();
    const ownerContext=await pageOf(owner,"document-recovery-owner"),{page}=ownerContext;
    const button=createButton(page), project=page.locator("#project"), stages=page.locator("#step-order");
    await page.locator("details.create > summary").click();await project.selectOption(first.id);
    await page.getByText(/^文書の公開条件・閲覧範囲　/).click();
    await stages.fill("admin");
    const posts=[];page.on("request",r=>{if(r.method()==="POST"&&new URL(r.url()).pathname==="/api/documents")posts.push(r.postDataJSON());});
    const postUrl=new URL("api/documents",portal).href;
    await page.route(postUrl,route=>route.fulfill({status:503,json:{detail:"合成の作成受付障害です。"}}),{times:1});
    await expectOutcome(page,button,"文書作成の結果を確認できませんでした。作業版一覧をご確認ください。");
    assert.equal(await project.inputValue(),first.id);assert.equal(await stages.inputValue(),"admin");
    // 事前に合成503を返したのでこの試験でだけ未作成と確認できる。実際の5xx結果は不明。
    const afterFailure=await list();
    assert.equal(posts.length,1);assert.deepEqual(afterFailure,before,"[create-post-503-no-persist]");
    if(guideCapture)await guideCapture(page,"100-create-uncertain",page.getByText("文書作成の結果を確認できませんでした。作業版一覧をご確認ください。",{exact:true}));
    page.once("dialog",dialog=>dialog.dismiss());
    await expectOutcome(page,button,"文書作成の再実行を中止しました。入力内容を保持しています。");
    assert.equal(posts.length,1,"[create-uncertain-retry-cancel-no-post]");

    await page.route(docGet,route=>route.fulfill({status:503,json:{detail:"合成の取得障害です。"}}),{times:1});
    const committed=page.waitForResponse(r=>postDoc(r)&&r.status()===201);
    const unavailable=page.waitForResponse(r=>docGet(new URL(r.url()))&&r.status()===503);
    page.once("dialog",dialog=>dialog.accept());
    await button.click();const result=await (await committed).json();await unavailable;
    await waitText(page,"文書は作成済みです。同じ条件で文書を開き直してください。");
    assert.equal(await page.url(),workspace);
    assert.equal(await project.inputValue(),first.id);assert.equal(await stages.inputValue(),"admin");
    assert.equal(posts.length,2);assert.deepEqual(posts[0],posts[1]);
    const after=await list();
    assert.equal(after.length,before.length+1,"[create-known-commit-one-document]");
    assert.ok(after.some(d=>d.id===result.id));
    if(guideCapture)await guideCapture(page,"100-create-known-retry",button);
    await project.selectOption(alternate.id);
    await expectOutcome(page,button,"文書は作成済みです。元の条件で文書を開いてから設定を変更してください。");
    assert.equal(posts.length,2,"[create-changed-project-no-repeat]");
    await project.selectOption(first.id);await stages.fill("");
    await expectOutcome(page,button,"文書は作成済みです。元の条件で文書を開いてから設定を変更してください。");
    assert.equal(posts.length,2,"[create-changed-conditions-no-repeat]");
    await stages.fill("admin");
    const opened=page.waitForResponse(r=>docGet(new URL(r.url()))&&new URL(r.url()).searchParams.get("document")===result.id&&r.status()===200);
    await button.evaluate(el=>{el.click();el.click();});
    const loaded=await opened;assert.equal((await loaded.json())[0].id,result.id);
    await page.locator("#title").waitFor();assert.equal(posts.length,2,"[create-known-commit-retry-no-post]");
    const afterRetry=await list();assert.deepEqual(afterRetry,after,"[create-known-commit-retry-no-additional-document]");

    await page.goto(workspace);
    await page.locator("details.create > summary").click();await project.selectOption(alternate.id);
    const normal=page.waitForResponse(r=>postDoc(r)&&r.status()===201);
    await button.click();const normalDoc=await (await normal).json();await page.locator("#title").waitFor();
    assert.notEqual(normalDoc.id,result.id);assert.equal(posts.length,3);
    const afterNew=await list();assert.equal(afterNew.length,before.length+2,"[create-new-form-normal-once]");
    browser.coverageObservation?.(ownerContext.context,{
      failedDelta:afterFailure.length-before.length,committedDelta:after.length-before.length,
      retryDelta:afterRetry.length-after.length,newDelta:afterNew.length-afterRetry.length,posts:posts.length,
    });

    // 共有のreaderは他の操作試験で所属を得る。未所属専用の実本人・権限を事前照合する。
    const identity=await api("me?catalog=true","GET",undefined,reader);
    assert.deepEqual([identity.subject,identity.admin,identity.auditor],["document-recovery-outsider",false,false]);
    const memberships=(await api("groups","GET",undefined,reader)).filter(g=>g.kind==="プロジェクト"&&g.is_member);
    const permission=await api("catalog","GET",undefined,reader);
    const workspaceRows=await api("documents?workspace=true","GET",undefined,reader);
    assert.equal(memberships.length,0);assert.equal(permission.work,false);assert.deepEqual(workspaceRows,[]);
    // 未所属者は新規作成操作を表示せず、直接要求も拒否する。
    const unrelated=await pageOf(reader,"document-recovery-reader");
    await unrelated.page.locator(".workspace").waitFor();
    const deniedPage=unrelated.page.getByText("この画面を開く権限がないか、画面が見つかりません。",{exact:true});
    await deniedPage.waitFor();
    const readerControls=await createButton(unrelated.page).count();assert.equal(readerControls,0);
    const beforeForbidden=await list();
    const forbidden=await fixture.request.post(new URL("api/documents",portal).href,{
      data:{project:first.id},headers:{Authorization:"Bearer "+reader},
    });
    assert.equal(forbidden.status(),403,await forbidden.text());
    const afterForbidden=await list();assert.deepEqual(afterForbidden,beforeForbidden,"[create-forbidden-no-write]");
    browser.coverageObservation?.(unrelated.context,{
      createControls:readerControls,directStatus:forbidden.status(),documentDelta:afterForbidden.length-beforeForbidden.length,
      deniedPage:await deniedPage.isVisible(),projectMemberships:memberships.length,
      workspaceRows:workspaceRows.length,workAvailable:permission.work,admin:identity.admin,auditor:identity.auditor,
    });

    // 作成成功と文書取得の間に所属を失った場合は、同じ文書の取得も拒否される。
    const writing=await pageOf(writer,"document-recovery-writer"), writePage=writing.page;
    await writePage.locator("details.create > summary").click();
    await writePage.locator("#project").selectOption(alternate.id);
    const writerPosts=[];
    writePage.on("request",r=>{if(r.method()==="POST"&&new URL(r.url()).pathname==="/api/documents")writerPosts.push(r.postDataJSON());});
    await writePage.route(docGet,async route=>{
      await api("groups/"+alternate.id,"PUT",{
        expected:alternate.generation,kind:"プロジェクト",name:alternate.name,leaders:["browser-user"],members:[],
      },owner,200);
      await route.continue();
    },{times:1});
    const writerCreated=writePage.waitForResponse(r=>postDoc(r)&&r.status()===201);
    const writerDenied=writePage.waitForResponse(r=>docGet(new URL(r.url()))&&r.status()===200);
    await createButton(writePage).click();
    const ownDoc=await (await writerCreated).json();const denied=await writerDenied;
    const deniedRows=await denied.json();assert.deepEqual(deniedRows,[]);
    await waitText(writePage,"作成済みの文書を開けませんでした。");
    assert.equal(writePage.url(),workspace,"拒否後は開けない文書URLへ移動しない");
    assert.equal(await writePage.locator("#project").inputValue(),alternate.id);
    assert.equal(writerPosts.length,1,"[create-access-lost-no-repeat]");
    if(guideCapture)await guideCapture(writePage,"100-create-recovery-denied",writePage.getByText("作成済みの文書を開けませんでした。",{exact:true}));
    const afterWriter=await list();assert.equal(afterWriter.length,before.length+3);
    assert.ok(afterWriter.some(item=>item.id===ownDoc.id));
    const direct=await fixture.request.get(new URL("api/documents/"+ownDoc.id+"?workspace=true",portal).href,{
      headers:{Authorization:"Bearer "+writer},
    });
    assert.ok([403,404].includes(direct.status()));
    browser.coverageObservation?.(writing.context,{
      deniedRows:deniedRows.length,directStatus:direct.status(),posts:writerPosts.length,
      documentDelta:afterWriter.length-afterForbidden.length,retained:afterWriter.some(item=>item.id===ownDoc.id),
    });
  }finally{await Promise.all(contexts.map(c=>c.close()));await fixture.close();}
};
