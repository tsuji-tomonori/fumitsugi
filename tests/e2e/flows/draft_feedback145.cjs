const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");

module.exports = async function draftFeedback(browser, origin,guideCapture) {
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  const checks=[];
  try {
    async function api(resource, status, {token="browser-fixture",method="GET",data}={}) {
      const response=await fixture.request.fetch(new URL("api/"+resource,origin).href,{
        headers:{Authorization:"Bearer "+token},method,data,
      });
      assert.equal(response.status(),status,resource);
      return response.json();
    }
    const project=await api("groups",201,{method:"POST",data:{
      kind:"プロジェクト",name:"合成・文書作業",leaders:["browser-user"],members:["writer","reviewer"],
    }});
    const evidence=process.env.FUMITSUGI_DRAFT_FEEDBACK_DIR;
    if(evidence) await fs.mkdir(evidence,{recursive:true});
    for(const [width,height,steps] of [[1280,900,[]],[390,844,[]],[820,1180,["person/reviewer","person/browser-user"]]]) {
      const token="editor-fixture";
      const context=await browser.newContext({
        locale:"ja-JP",viewport:{width,height},hasTouch:width<1000,isMobile:width<1000,
      });
      const title="計測機器の返却手順 "+width;
      const original="貸出機器を使用後6日以内に返却します。";
      const text="## 返却期限\n**使用後4日以内**に倉庫へ返却します。\n- 計測器本体\n- 保護ケース";
      try {
        const doc=await api("documents",201,{token,method:"POST",data:{project:project.id}});
        const resource="documents/"+doc.id;
        const current=await api(resource+"/revisions",201,{token,method:"POST",data:{
          expected:doc.sequence,title,sections:[{heading:"返却期限",text:original}],expected_route:[],
        }});
        if(steps.length) await api(resource+"/settings",200,{token,method:"PUT",data:{
          project:project.id,steps,expected:current.sequence,
        }});
        const view=await api(resource+"?workspace=true",200,{token});
        const page=await context.newPage();
        page.setDefaultTimeout(30000);
        await page.addInitScript(value=>localStorage.setItem("access",value),token);
        await page.goto(new URL("#/workspace/"+doc.id,origin).href);
        const body=page.locator("#body");
        const button=name=>page.getByRole("button",{name,exact:true});
        await body.waitFor();
        await page.locator("#title").fill(title+"（改訂案）");
        await body.fill(text);
        const reason=page.locator("#revision-reason");
        const value=width===390 ? "あ".repeat(199)+"𠮷" : width===820 ? "   " : "棚卸し日程に合わせる";
        const intended=value.trim()||null;
        assert.ok(await reason.evaluate(el=>!el.required && el.dataset.maxCharacters==="200"));
        await reason.fill("");
        await reason.focus();
        await page.keyboard.insertText(value);
        assert.equal(await reason.inputValue(),value,"[draft-reason-input-preserved]");
        await page.locator("#preview").press("Enter");
        await page.locator("#preview-content strong").getByText("使用後4日以内",{exact:true}).waitFor();
        const preview=await page.locator("#preview").locator("..").innerText();
        const result={width,steps,preview};
        checks.push(result);
        const screenshot=async stage=>{
          if(evidence) await page.screenshot({path:path.join(evidence,width+"-"+stage+".png"),fullPage:true,animations:"disabled"});
        };
        await screenshot("01-preview");
        const endpoint="/api/"+resource+"/personal-draft";
        const revisions="/api/"+resource+"/revisions";
        const notice=page.locator("#operation-status");
        const save=page.locator("button").filter({hasText:/^下書きを保存/});
        const writes=[];
        page.on("request",request=>{
          const pathname=new URL(request.url()).pathname;
          if(["PUT","POST"].includes(request.method())&&[endpoint,revisions].includes(pathname))
            writes.push([request.method(),pathname]);
        });
        const oversized="い".repeat(200)+"𠮷";
        await reason.fill("");
        await reason.focus();
        await page.keyboard.insertText(oversized);
        await save.press("Enter");
        await page.getByText("200文字以内で入力してください。",{exact:true}).waitFor();
        await page.locator("#revision-reason[aria-invalid=true]:focus").waitFor();
        assert.equal(await reason.inputValue(),oversized);
        assert.deepEqual(writes,[],"[draft-reason-long-no-write]");
        if(guideCapture && width===390) await guideCapture(page,"100-revision-reason-limit",reason);
        await reason.fill("");
        await reason.focus();
        await page.keyboard.insertText(value);
        let releaseFailure;
        const stalled=new Promise(resolve=>releaseFailure=resolve);
        await page.route(url=>url.pathname===endpoint,async route=>{
          await stalled;
          await route.fulfill({status:503,json:{detail:"合成環境で保存先が応答しません。"}});
        },{times:1});
        try {
          const pending=page.waitForRequest(r=>r.method()==="PUT"&&new URL(r.url()).pathname===endpoint);
          await save.press("Enter");
          const request=await pending;
          assert.equal(request.postDataJSON().text,text);
          assert.equal(request.postDataJSON().reason,intended);
          assert.equal(await save.isDisabled(),true);
          assert.equal(await save.getAttribute("aria-busy"),"true");
          result.pending=await notice.textContent();
          await screenshot("02-saving");
        } finally {
          releaseFailure();
        }
        await page.getByRole("alert").getByText(/合成環境で保存先が応答しません。/).waitFor();
        result.failure=await notice.textContent();
        assert.equal(await body.inputValue(),text);
        assert.equal(await page.locator("#title").inputValue(),title+"（改訂案）");
        assert.equal(await reason.inputValue(),value);
        assert.equal(await save.isEnabled(),true);
        assert.equal((await api(resource+"/personal-draft",200,{token})).draft,null);
        assert.equal((await api(resource,200,{token:"reader-fixture"})).id,current.published);
        await screenshot("03-failure");
        const saved=page.waitForResponse(r=>r.request().method()==="PUT"&&new URL(r.url()).pathname===endpoint);
        await save.press("Enter");
        assert.equal((await saved).status(),200);
        await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
        assert.deepEqual(writes,[["PUT",endpoint],["PUT",endpoint]]);
        const stored=(await api(resource+"/personal-draft",200,{token})).draft;
        assert.equal(stored.text,text);
        assert.equal(stored.title,title+"（改訂案）");
        assert.equal(stored.reason,intended);
        await screenshot("04-saved");

        await page.reload();
        await button("自分の作業を読み込む").press("Enter");
        await page.waitForFunction(text=>document.querySelector("#body")?.value===text,text);
        assert.equal(await reason.inputValue(),intended||"");
        await button(steps.length?"公開申請へ":"公開へ").press("Enter");
        const dialog=page.getByRole("dialog",{name:"公開内容を確認",exact:true});
        await dialog.waitFor();
        if(steps.length) assert.deepEqual(await dialog.getByRole("listitem").allTextContents(),view.publication_plan);
        else await dialog.getByText("この文書は承認なしで公開し、閲覧できる人にすぐ反映します。",{exact:true}).waitFor();
        await screenshot("05-confirmation");
        await page.keyboard.press("Escape");
        await dialog.waitFor({state:"hidden"});
        assert.deepEqual(writes,[["PUT",endpoint],["PUT",endpoint]]);
        assert.deepEqual((await api(resource+"/personal-draft",200,{token})).draft,stored);
        const kept=(await api(resource,200,{token:"reader-fixture"}));
        assert.equal(kept.id,current.published);
        assert.equal(kept.sections[0].text,original);
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
      } finally {
        await context.close();
      }
    }
    const issues=[];
    for(const {width,steps,preview,pending,failure} of checks) {
      if(steps.length) {
        if(!/公開申請の承認経路/.test(preview)) issues.push([width,"経路の見出し",preview]);
      } else {
        if(!/「公開へ」から確定すると、承認なしですぐに公開されます。下書き保存では公開されません。/.test(preview))
          issues.push([width,"即時公開と下書きを区別",preview]);
      }
      if(pending!=="下書きを保存中…") issues.push([width,"保存中",pending]);
      if(!/^下書きの保存を確認できませんでした。入力内容はこの画面に残っています。/.test(failure))
        issues.push([width,"失敗",failure]);
    }
    assert.deepEqual(issues,[],"プレビューと下書き保存の表示で公開・保存中・失敗を区別");
  } finally {
    await fixture.close();
  }
};
