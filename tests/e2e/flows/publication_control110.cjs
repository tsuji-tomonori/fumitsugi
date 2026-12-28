const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function publicationControl(browser, portal, evidence, guideCapture) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const captures=[];
  for(const width of [390,1280]) {
    const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:900}});
    const newcomer=await browser.newContext({locale:"ja-JP",viewport:{width,height:900}});
    const writer="editor-fixture", reader="reader-fixture", stranger="second-login-fixture";
    try {
      const newcomerPage=await newcomer.newPage();
      async function api(resource, token, status, method="GET", data) {
        const url=new URL("api/"+resource,portal).href;
        if(token===stranger) {
          const observed=await newcomerPage.evaluate(async ({url,method,data})=>{
            const response=await fetch(url,{
              method,body:data?JSON.stringify(data):undefined,credentials:"same-origin",
              headers:{Authorization:"Bearer "+localStorage.getItem("access"),"Content-Type":"application/json"},
            });
            return {status:response.status,body:await response.json()};
          },{url,method,data});
          assert.equal(observed.status,status,method+" "+resource);
          return observed.body;
        }
        const result=await context.request.fetch(url,{method,data,headers:{Authorization:"Bearer "+token}});
        assert.equal(result.status(),status,method+" "+resource);
        return result.json();
      }
      const audience=await api("groups","browser-fixture",201,"POST",{
        kind:"部署",name:"合成・公開範囲 "+width,leaders:["browser-user"],members:["reader","second-reader","writer","reviewer"],
      });
      const team=await api("groups","browser-fixture",201,"POST",{
        kind:"プロジェクト",name:"合成・公開と受付 "+width,leaders:["writer","reviewer"],viewers:[audience.id],
      });
      const doc=await api("documents",writer,201,"POST",{
        project:team.id,steps:[],access_steps:["project_leader"],
      });
      const resource="documents/"+doc.id, edit=new URL("#/workspace/"+doc.id,portal).href;
      const versions=[];
      let sequence=doc.sequence;
      for (const [title,reason] of [["合成・公開前の基準","初版の記録"],["合成・承認済みの文書","最新版の記録"]]) {
        const v=await api(resource+"/revisions",writer,201,"POST",{
          expected:sequence,title,reason,expected_route:[],sections:[{heading:"確認",text:"合成・対象の文書。"}],
        });
        assert.ok(v.published && !v.draft);
        versions.push(v.published);
        sequence=v.sequence;
      }
      const receipt=await api(resource+"/access-requests",reader,201,"POST");
      await api("access-requests/"+receipt.id+"/votes","review-fixture",200,"POST",{
        expected:receipt.generation,accept:true,
      });
      const privateTitle="合成・履歴に出さない個人下書き";
      await api(resource+"/personal-draft",writer,200,"PUT",{
        expected:sequence,generation:0,title:privateTitle,text:"## メモ\n未提出の合成データ。",
      });
      assert.equal((await api(resource,reader,200)).id,versions[1]);
      const history=await api(resource+"/versions",writer,200);
      assert.deepEqual(history.map(row=>[row.id,row.current]),[[versions[1],true],[versions[0],false]]);

      await newcomer.addCookies([{name:"fixture_second_account",value:"1",url:portal}]);
      await newcomerPage.goto(portal);
      await newcomerPage.getByRole("button",{name:"社内アカウントでログイン",exact:true}).click();
      await newcomerPage.getByRole("heading",{name:"文書",exact:true}).waitFor();
      assert.equal((await api("me",stranger,200)).subject,"second-reader");
      await context.addInitScript(({origin,token})=>{
        if(window.top===window && location.origin===origin) localStorage.setItem("access",token);
      },{origin:new URL(portal).origin,token:writer});
      const page=await context.newPage();
      const button=name=>page.getByRole("button",{name,exact:true});
      const writes=[];
      const actionPath="/api/"+resource+"/publication";
      page.on("request",req=>{
        if(req.method()==="POST"&&new URL(req.url()).pathname===actionPath) writes.push(req.postDataJSON().action);
      });
      async function opened() {
        await page.goto(edit);
        await button("公開履歴を確認").waitFor();
      }
      const impacts={
        "受付停止":["新しい閲覧申請だけ","引き続き閲覧"],
        "受付再開":["新しい閲覧申請","自動では付与されません"],
        "掲載停止":["添付は閲覧できなく","個別の閲覧承認は失効"],
        "再公開":["現在の公開範囲","失効した閲覧承認は戻りません"],
      };
      async function control(action, confirm=true) {
        const before=(await api(resource+"?workspace=true",writer,200)).settings;
        const dialogSeen=page.waitForEvent("dialog").then(async dialog=>{
          const message=dialog.message();
          if(confirm) await dialog.accept(); else await dialog.dismiss();
          return message;
        });
        const response=confirm&&page.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource+"/publication"&&
          r.request().method()==="POST");
        await button(action).press("Enter");
        const message=await dialogSeen;
        assert.ok(message.startsWith(action+"を確定しますか？")&&impacts[action].every(phrase=>message.includes(phrase)),
          "[publication-intent] 停止や再開の前に閲覧への影響を区別する");
        if (response) {
          const sent=await response;assert.equal(sent.status(),200);
          assert.equal(sent.request().headers().authorization,"Bearer "+writer);
          assert.deepEqual(sent.request().postDataJSON(),{action,expected:before.sequence},"[manual-publication-action-receipt]");
          const result=await sent.json();
          const now=(await api(resource+"?workspace=true",writer,200)).settings;
          assert.deepEqual([result.sequence,now.sequence,now.published],[before.sequence+1,before.sequence+1,before.published]);
          await page.getByText(action+"を反映しました。",{exact:true}).waitFor();
        }
      }
      async function checkHistory(paused) {
        const badge=page.getByRole("complementary",{name:"承認状況"}).locator(".badge");
        const expected=paused?"公開済み（掲載停止中）":"公開済み";
        assert.equal(await badge.innerText(),expected,"[publication-paused-badge] 承認結果と現在の掲載状態を区別する");
        await button("公開履歴を確認").press("Enter");
        const entries=page.locator("article p").filter({hasText:/^第\d+版/});
        await entries.nth(1).waitFor();
        const rows=await entries.allInnerTexts();
        assert.equal(rows.length,2);
        assert.match(rows[0],paused ? /掲載停止中.*合成・承認済みの文書.*最新版の記録/
          : /現行.*合成・承認済みの文書.*最新版の記録/,"[publication-history-state] 再公開対象と現行版の違い");
        assert.match(rows[1],/公開履歴.*合成・公開前の基準.*初版の記録/);
        assert.doesNotMatch(rows[1],/掲載停止中|現行/);
        assert.equal(await page.locator("article").getByText(privateTitle,{exact:false}).count(),0);
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      }
      await opened();
      await stopClearance(page,button);
      assert.deepEqual(writes,[],"[publication-stop-no-write]");
      await checkHistory(false);
      if(evidence&&width===390) {
        await mkdir(evidence,{recursive:true});
        if(guideCapture) await guideCapture(page,"110-publication-controls",button("受付停止"));
        else {
          await page.screenshot({path:join(evidence,"110-publication-controls.png"),fullPage:true,animations:"disabled"});
          captures.push("110-publication-controls");
        }
      }
      await control("掲載停止",false);
      assert.deepEqual(writes,[],"[publication-cancel] 確認を取り消すと更新しない");
      await button("掲載停止").waitFor();
      await control("受付停止");
      assert.equal((await api(resource,reader,200)).id,versions[1],
        "[intake-close-keeps-access] 受付を止めても承認済みの閲覧は続く");
      await api(resource+"/access-requests",stranger,409,"POST");
      await opened();
      await button("受付再開").waitFor();
      await checkHistory(false);
      await control("掲載停止");
      await api(resource,reader,404);
      await opened();
      await button("受付再開").waitFor();
      await checkHistory(true);
      if(evidence&&width===390) {
        if(guideCapture) await guideCapture(page,"110-publication-paused",button("再公開"));
        else {
          await page.screenshot({path:join(evidence,"110-publication-paused.png"),fullPage:true,animations:"disabled"});
          captures.push("110-publication-paused");
        }
      }
      await control("再公開");
      await api(resource,reader,404);
      await api(resource+"/access-requests",stranger,409,"POST");
      await opened();
      await checkHistory(false);
      await control("受付再開");
      const renewed=await api(resource+"/access-requests",reader,201,"POST");
      assert.equal(renewed.status,"承認待ち");
      assert.deepEqual(writes,["受付停止","掲載停止","再公開","受付再開"]);
      const approve=async request=>api("access-requests/"+request.id+"/votes","review-fixture",200,"POST",{
        expected:request.generation,accept:true,
      });
      await approve(renewed);
      const narrow=await api("groups","browser-fixture",201,"POST",{
        kind:"プロジェクト",name:"合成・文書の閲覧班 "+width,leaders:["writer"],members:["reader","reviewer"],
      });
      await page.goto(edit);
      await page.reload();
      const title="合成・受付手順の改訂 "+width;
      const reason="受付時刻の変更";
      await page.locator("#title").fill(title);
      const draftBody = page.locator("#body");
      await page.locator("#revision-reason").fill(reason);
      const draftPuts=[];
      const watchDraft = req=>{
        if(req.method()==="PUT" && new URL(req.url()).pathname==="/api/"+resource+"/personal-draft")
          draftPuts.push(req.postDataJSON());
      };
      page.on("request",watchDraft);
      const tooLong = "## 手順\n"+"字".repeat(16666);
      assert.ok(tooLong.length<50000 && Buffer.byteLength(tooLong,"utf8")>50000);
      await draftBody.fill(tooLong);
      await button("下書きを保存").click();
      await page.getByRole("alert").filter({hasText:"下書きの本文は50 KB以内にしてください。"}).waitFor({
        timeout:5000,
      }).catch(cause=>{
        throw new Error("[personal-draft-byte-limit] 下書きの本文上限を送信前に案内する。送信数: "+draftPuts.length,{cause});
      });
      assert.equal(await draftBody.inputValue(),tooLong);
      assert.ok(await draftBody.evaluate(el=>document.activeElement===el));
      assert.equal(await page.locator("#title").inputValue(),title);
      assert.equal(await page.locator("#revision-reason").inputValue(),reason);
      assert.deepEqual(draftPuts,[],"[personal-draft-before-request]");
      if(guideCapture && width===1280) await guideCapture(page,"100-personal-draft-byte-limit",page.getByRole("alert").filter({hasText:"下書きの本文は50 KB以内にしてください。"}));
      const corrected="## 手順\n合成・午前の受付。";
      await draftBody.fill(corrected);
      const previousDraft=(await api(resource+"/personal-draft",writer,200)).draft;
      const previousSettings=(await api(resource+"?workspace=true",writer,200)).settings;
      const personal=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource+"/personal-draft"&&
        r.request().method()==="PUT");
      await button("下書きを保存").click();
      const savedDraft=await personal;assert.equal(savedDraft.status(),200);
      assert.equal(savedDraft.request().headers().authorization,"Bearer "+writer);
      const sentDraft=savedDraft.request().postDataJSON();
      assert.deepEqual([sentDraft.title,sentDraft.text,sentDraft.reason,sentDraft.expected,sentDraft.generation],[title,corrected,reason,previousSettings.sequence,previousDraft.generation],"[manual-personal-draft-receipt]");
      await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
      page.off("request",watchDraft);
      assert.deepEqual(draftPuts.map(data=>data.text),[corrected]);
      const stored = (await api(resource+"/personal-draft",writer,200)).draft;
      assert.equal(stored.text,corrected);
      assert.equal(stored.reason,reason);
      assert.equal(stored.generation,previousDraft.generation+1);
      assert.deepEqual(await savedDraft.json(),stored);
      assert.equal((await api(resource,reader,200)).id,versions[1]);
      assert.deepEqual((await api(resource+"/versions",writer,200)).map(row=>row.id),[versions[1],versions[0]]);
      await button("公開へ").click();
      const dialog=page.getByRole("dialog",{name:"公開内容を確認",exact:true});
      await dialog.getByText("この文書は承認なしで公開し、閲覧できる人にすぐ反映します。",{exact:true}).waitFor();
      const revision=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource+"/revisions"&&
        r.request().method()==="POST");
      await dialog.getByRole("button",{name:"即時公開する",exact:true}).click();
      const released=await revision;
      assert.equal(released.status(),201);
      const current=await released.json();
      assert.ok(current.published && !versions.includes(current.published) && !current.draft);
      assert.equal((await api(resource,reader,200)).id,current.published,
        "[revision-keeps-grant] 通常の改訂で承認済みの閲覧が継続する");
      await page.getByText("公開しました。",{exact:true}).waitFor();
      await opened();
      await button("公開履歴を確認").press("Enter");
      await page.getByText(/現行.*合成・受付手順の改訂.*受付時刻の変更/).waitFor();
      await page.getByText(/公開履歴.*合成・承認済みの文書.*最新版の記録/).waitFor();
      await page.getByText(/通常の改訂では閲覧権を維持.*閲覧範囲変更後は再承認/).waitFor();
      if(evidence&&width===390) {
        await page.screenshot({path:join(evidence,"110-revision-grant.png"),fullPage:true,animations:"disabled"});
        captures.push("110-revision-grant");
      }
      await page.locator("summary").filter({hasText:"文書の公開条件・閲覧範囲"}).click();
      await page.locator("#viewers").selectOption([narrow.id]);
      const settings=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/"+resource+"/settings"&&
        r.request().method()==="PUT");
      await button("条件を更新").click();
      const update=await settings;
      assert.equal(update.status(),200);
      assert.equal(update.request().headers().authorization,"Bearer "+writer);
      const requested=update.request().postDataJSON();
      assert.deepEqual([requested.project,requested.expected,requested.viewers,requested.steps,requested.access_steps],[team.id,current.sequence,[narrow.id],[],["project_leader"]],"[manual-scope-settings-receipt]");
      const configured=(await api(resource+"?workspace=true",writer,200)).settings;
      assert.deepEqual(configured.viewers,[narrow.id]);
      if(guideCapture && width===1280) {
        // 更新完了後の一覧から同じ文書を開き直し、保存された範囲を画面で確かめる。
        await page.waitForURL(new URL("#/workspace",portal).href);
        const item=page.getByRole("link",{name:title,exact:true});
        await require("./paged_entry141.cjs")(page,item);
        await item.click();
        await page.locator("#document-settings > summary").click();
        const viewers=page.locator("#viewers");
        await viewers.waitFor({state:"visible"});
        assert.deepEqual(await viewers.evaluate(el=>Array.from(el.selectedOptions).map(o=>o.value)),[narrow.id]);
        await guideCapture(page,"100-changed-scope",viewers);
      }
      assert.equal(configured.published,current.published);
      assert.deepEqual(configured.access_steps,["project_leader"]);
      assert.deepEqual(configured.steps,[]);
      await api(resource,reader,404);
      const again=await api(resource+"/access-requests",reader,201,"POST");
      assert.equal(again.status,"承認待ち",
        "[scope-needs-approval] 変更後も範囲内の読者が改めて承認を受ける");
      assert.ok(again.generation>renewed.generation);
      await api(resource,reader,404);
      await approve(again);
      await require("./reader_publication110.cjs")(browser, portal, width, team, api, evidence, captures, guideCapture);
      assert.equal((await api(resource,reader,200)).id,current.published);
    } finally {
      await Promise.all([context.close(),newcomer.close()]);
    }
  }
  return captures;
};

// PUB-048 / #116: 公開履歴から Tab で両方の停止操作に移る。ここでは確定しない。
async function stopClearance(page,button) {
  const viewport=page.viewportSize();
  const theme=page.getByLabel("表示モード");
  const previous=await theme.inputValue();
  const prompts=[];
  const dismiss=async dialog=>{prompts.push(dialog.type());await dialog.dismiss();};
  page.on("dialog",dismiss);
  try {
    for(const width of viewport.width===390?[320,390]:[768,1280]) {
      await page.setViewportSize({width,height:844});
      for(const mode of ["light","dark"]) {
        await theme.selectOption(mode);
        assert.equal(await page.locator("html").getAttribute("data-mode"),mode);
        await actionKinds(page,button,"[publication-action-kinds] "+width+" "+mode);
        await button("公開履歴を確認").press("Tab");
        for(const name of ["掲載停止","受付停止"]) {
          if(name==="受付停止") await page.keyboard.press("Tab");
          const state=await button(name).evaluate(el=>{
            const box=el.getBoundingClientRect();
            const style=getComputedStyle(el);
            const ring=parseFloat(style.outlineWidth)+parseFloat(style.outlineOffset);
            const gaps=[...el.closest("article").querySelectorAll("button,a,summary,input,select,textarea")]
              .filter(other=>other!==el && other.getClientRects().length)
              .map(other=>{
                const r=other.getBoundingClientRect();
                return Math.max(box.left-r.right,r.left-box.right,box.top-r.bottom,r.top-box.bottom);
              });
            return {danger:el.matches("button.danger:not(.primary):enabled"),focus:el.matches(":focus-visible"),
              hit:el.contains(document.elementFromPoint(box.x+box.width/2,box.y+box.height/2)),
              fits:document.documentElement.scrollWidth<=innerWidth,
              edge:Math.min(box.left,box.top,innerWidth-box.right,innerHeight-box.bottom),
              ring,gap:Math.min(...gaps)};
          });
          assert.ok(state.danger && state.focus && state.hit && state.fits && state.ring>0 &&
            state.gap>state.ring && state.edge>=state.ring,
            "[publication-stop-clearance] "+width+" "+mode+" "+name+" "+JSON.stringify(state));
        }
      }
    }
    assert.deepEqual(prompts,[],"[publication-stop-no-confirm]");
  } finally {
    page.off("dialog",dismiss);
    await page.setViewportSize(viewport);
    await theme.selectOption(previous);
  }
}


// UI-003: 同じ文書の主操作・入力の中止・公開停止を、確定せず見分けられること。
async function actionKinds(page,button,label) {
  const primary = page.getByRole("button",{name:/^(公開へ|公開申請へ)$/});
  const cancel = page.getByRole("link",{name:"入力を中止",exact:true});
  const danger = button("掲載停止");
  const style = target=>target.evaluate(el=>{
    const css = getComputedStyle(el), box = el.getBoundingClientRect();
    const ring = parseFloat(css.outlineWidth)+parseFloat(css.outlineOffset);
    return {
      foreground:css.color, background:css.backgroundColor, border:css.borderColor,
      focus:el.matches(":focus-visible") && ring>0 &&
        Math.min(box.left,box.top,innerWidth-box.right,innerHeight-box.bottom)>=ring &&
        el.contains(document.elementFromPoint(box.x+box.width/2,box.y+box.height/2)),
    };
  });
  await button("下書きを保存").press("Tab");
  const neutral = await style(cancel);
  await page.keyboard.press("Tab");
  const main = await style(primary);
  const stop = await style(danger);
  assert.equal(await primary.evaluate(el=>el.matches("button.primary:not(.danger):enabled")),true,label);
  assert.equal(await cancel.evaluate(el=>el.matches("a.cancel:not(.primary,.danger)[href]")),true,label);
  assert.equal(await danger.evaluate(el=>el.matches("button.danger:not(.primary):enabled")),true,label);
  assert.notEqual(main.background,stop.background,label);
  assert.notEqual(neutral.foreground,stop.foreground,label);
  assert.equal(stop.border,stop.foreground,label);
  assert.ok(main.focus && neutral.focus,label);
}
