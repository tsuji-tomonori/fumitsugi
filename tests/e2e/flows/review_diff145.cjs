const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const {questionFlow} = require("./reader145.cjs");

// Compare an independently named revision from the real task link instead of re-running the demo's approval.
module.exports = async function reviewDiff(browser, portal, captureOn) {
  assert.equal(new URL(portal).hostname, "127.0.0.1");
  const fixture = await browser.newContext();
  try {
    async function api(resource, status, token = "browser-fixture", method = "GET", data) {
      const reply = await fixture.request.fetch(new URL("api/" + resource, portal).href, {
        method, data, headers: {Authorization: "Bearer " + token},
      });
      assert.equal(reply.status(), status, resource);
      return reply.json();
    }
    const project = await api("groups", 201, "browser-fixture", "POST", {
      kind:"プロジェクト", name:"合成・設備保全", leaders:["browser-user"], members:["writer","reviewer"],
    });
    const directory = process.env.FUMITSUGI_REVIEW_DIFF_DIR;
    if (directory) await fs.mkdir(directory, {recursive:true});
    const comparisons = [];
    for (const width of [1280, 390]) {
      const title = "設備点検結果の提出案内 " + width;
      const steps = ["person/reviewer","person/browser-user"];
      const doc = await api("documents", 201, "editor-fixture", "POST", {project:project.id});
      const resource = "documents/" + doc.id;
      const deadline = number => "設備点検の結果は、完了後" + number + "営業日以内に保全担当へ提出してください。";
      const symbol = value => "点検担当を示す記号は " + value + " です。";
      const contents = (due, icon, supplemental) => [
        {heading:"提出期日", text:deadline(due)},
        {heading:"記号の凡例", text:symbol(icon)},
        {heading:"補足", text:supplemental.join("\n")},
      ];
      const first = contents(8,"🧑‍🔧",["一時手順","二重登録の注意"]);
      const second = contents(2,"🧑‍🚒",["新規の手続き","保管場所の記録"]);
      async function revise(expected, sections, expected_route) {
        return api(resource+"/revisions",201,"editor-fixture","POST",{expected,title,sections,expected_route});
      }
      const base = await revise(doc.sequence, first, []);
      const configured = await api(resource+"/settings",200,"editor-fixture","PUT",{
        expected:base.sequence, project:project.id, steps,
      });
      const proposal = await revise(configured.sequence, second, steps);
      assert.notEqual(base.published, proposal.draft);
      await api(resource+"/votes",200,"review-fixture","POST",{
        expected:proposal.sequence, revision:proposal.draft, accept:true,
      });
      const context = await browser.newContext({
        locale:"ja-JP", viewport:{width,height:width===390?844:900},
        hasTouch:width===390, isMobile:width===390,
      });
      try {
        const page = await context.newPage();
        await page.addInitScript(token=>localStorage.setItem("access",token),"browser-fixture");
        await page.goto(new URL("#/activity-history?board="+encodeURIComponent("公開承認")+"&pending=1",portal).href);
        const pending = page.getByRole("link",{name:title,exact:true});
        await pending.waitFor();
        await pending.press("Enter");
        const comparison = page.getByRole("region",{name:"公開承認の差分"});
        const status = page.getByRole("complementary",{name:"承認状況"});
        const proposalView=await api(resource+"?workspace=true&revision="+proposal.draft,200);
        assert.deepEqual([proposalView.publication_comparison.base,proposalView.publication_comparison.proposed],
          [base.published,proposal.draft]);
        await comparison.getByText(
          "現行 第"+proposalView.publication_comparison.base_number+"版 → 申請 第"+proposalView.number+"版",
          {exact:true}).waitFor();
        await status.getByText("公開承認 ／ 現在の担当：browser-user ／ 承認または差戻し",{exact:true}).waitFor();
        assert.deepEqual(await status.getByRole("row").nth(1).getByRole("cell").allTextContents(),
          ["1","reviewer","承認済み","reviewer"]);
        assert.deepEqual(await status.getByRole("row").nth(2).getByRole("cell").allTextContents(),
          ["2","browser-user","承認待ち","—"]);
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
        async function screenshot(stage) {
          if (directory) await page.screenshot({path:path.join(directory,width+"-"+stage+".png"),fullPage:true,animations:"disabled"});
        }
        await screenshot("01-review");
        if(captureOn && width===1280) await captureOn(page,"100-review-diff",comparison);
        await page.emulateMedia({forcedColors:"active"});
        assert.equal(await page.evaluate(()=>matchMedia("(forced-colors: active)").matches),true);
        assert.equal(await comparison.getByRole("heading",{name:"− 削除",exact:true}).count(),3);
        assert.equal(await comparison.getByRole("heading",{name:"＋ 追加",exact:true}).count(),3);
        const observed=await comparison.locator(".publication-change").evaluateAll(blocks => blocks.map(block=>
          Array.from(block.children, side=>Array.from(side.querySelectorAll("p"),p=>({
            text:p.textContent, changed:Array.from(p.querySelectorAll("del,ins"),mark=>
              [mark.localName,mark.textContent,getComputedStyle(mark).textDecorationLine]),
          })))
        ));
        comparisons.push({width,observed,first,second});
        await screenshot("02-forced-colors");
        await page.emulateMedia({forcedColors:"none"});
        const oldPublished=await api(resource,200,"reader-fixture");
        assert.equal(oldPublished.id,base.published);
        assert.deepEqual(oldPublished.sections,first);

        const rejection=status.getByRole("button",{name:"差し戻す",exact:true});
        const reason=status.getByRole("textbox",{name:"差戻し理由",exact:true});
        const reasonError=status.locator("#validation-for-vote-reason");
        await require("./publication_return_cancel115.cjs")(page,reason,async()=>{
          const view=await api(resource+"?workspace=true&revision="+proposal.draft,200);
          const published=await api(resource,200,"reader-fixture");
          return {id:view.id,settings:view.settings,progress:view.progress,decision:view.decision,published};
        },"/api/"+resource+"/votes");
        let submissions=0;
        page.on("request",req=>{ if(req.method()==="POST" && new URL(req.url()).pathname==="/api/"+resource+"/votes") submissions++; });
        assert.equal(await reason.getAttribute("maxlength"),null);
        assert.equal(await reason.getAttribute("data-max-characters"),"200","[review-return-reason-bound]");
        assert.equal(await reasonError.isHidden(),true);
        async function rejectInvalid(blank) {
          await reason.fill(blank);
          await rejection.press("Enter");
          await reasonError.waitFor({state:"visible"});
          assert.equal(await reasonError.textContent(),"差し戻し理由を入力してください。");
          assert.equal(await reason.getAttribute("aria-invalid"),"true");
          assert.equal(await reason.getAttribute("aria-describedby"),"validation-for-vote-reason");
          assert.equal(await reason.evaluate(el=>document.activeElement===el),true);
          assert.equal(await reason.inputValue(),blank);
          assert.equal(submissions,0);
        }
        for (const blank of ["","  "]) await rejectInvalid(blank);
        if (captureOn) {
          const theme=page.getByLabel("表示モード",{exact:true});
          const previous=await theme.inputValue();
          for (const mode of ["light","dark"]) {
            await theme.selectOption(mode);
            await page.locator("html[data-mode="+mode+"]").waitFor();
            await rejectInvalid("");
            await captureOn(page,"115-publication-return-empty-"+width+"-"+mode,reasonError);
          }
          await theme.selectOption(previous);
          await page.locator("html[data-mode="+previous+"]").waitFor();
          await rejectInvalid("");
        }
        const excessive="確".repeat(201);
        await reason.fill("");
        await reason.focus();
        await page.keyboard.insertText(excessive);
        assert.equal(await reason.inputValue(),excessive,"[review-return-reason-keeps-text]");
        await rejection.press("Enter");
        await reasonError.waitFor({state:"visible"});
        assert.equal(await reasonError.textContent(),"200文字以内で入力してください。");
        assert.equal(await reason.getAttribute("aria-invalid"),"true");
        assert.equal(await reason.getAttribute("aria-describedby"),"validation-for-vote-reason");
        assert.ok(await reason.evaluate(el=>el===document.activeElement));
        assert.equal(await reason.inputValue(),excessive);
        assert.equal(submissions,0,"[review-return-reason-before-request]");
        const stillPending=await api(resource,200,"reader-fixture");
        assert.equal(stillPending.id,oldPublished.id);
        if (captureOn) {
          if(width===1280) await captureOn(page,"145-return-reason-limit-1280",reasonError);
          else await captureOn(page,"145-return-reason-limit-390",reasonError);
        }
        const note="添付の計測値と一致する締切を確認してください。";
        await reason.fill(note);
        await reasonError.waitFor({state:"hidden"});
        assert.equal(await reason.getAttribute("aria-invalid"),null);
        assert.equal(await reason.getAttribute("aria-describedby"),null);
        // 通信失敗は差戻し確定ではない。理由・旧公開版・承認待ちを保って再試行できる。
        const votePath="/api/"+resource+"/votes";
        await page.route(url=>url.pathname===votePath,route=>route.fulfill({
          status:503,json:{detail:"差戻しの一時的な障害です。"},
        }),{times:1});
        const rejected=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname===votePath);
        await rejection.press("Enter");
        assert.equal((await rejected).status(),503,"[return-reason-unavailable]");
        await page.getByRole("alert").filter({hasText:"差戻しの一時的な障害です。"}).waitFor();
        assert.equal(await reason.inputValue(),note,"[return-reason-retained]");
        assert.equal(await rejection.isEnabled(),true);
        assert.equal(submissions,1);
        const afterFailure=await api(resource,200,"reader-fixture");
        assert.equal(afterFailure.id,base.published);
        assert.deepEqual(afterFailure.sections,first);
        const awaiting=await api(resource+"?workspace=true&revision="+proposal.draft,200);
        assert.equal(awaiting.settings.sequence,proposalView.settings.sequence);
        assert.equal(awaiting.progress.status,proposalView.progress.status);
        const received=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname===votePath);
        await rejection.press("Enter");
        const response=await received;
        assert.equal(response.status(),200);
        assert.deepEqual(response.request().postDataJSON(),{
          revision:proposal.draft, accept:false, expected:proposalView.settings.sequence, reason:note,
        });
        assert.equal(submissions,2,"[return-reason-retry-once]");
        const stillPublished=await api(resource,200,"reader-fixture");
        assert.equal(stillPublished.id,base.published);
        assert.deepEqual(stillPublished.sections,first);
        await page.close();
        const reader = await context.newPage();
        await reader.addInitScript(token=>localStorage.setItem("access",token),"reader-fixture");
        await reader.goto(new URL("#document/"+doc.id,portal).href);
        await reader.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
        await questionFlow(reader,{
          question:"設備点検の結果はいつ提出しますか？", answer:deadline(8), title,
          version:base.published, section:1, document:doc.id,
        });
        const citation = reader.locator("#read-section-1 mark").getByText(deadline(8),{exact:true});
        assert.equal(await reader.getByText(deadline(2),{exact:true}).count(),0,
          "[returned-citation-old-version] 差し戻した版の締切を表示しない");
        if (captureOn) await captureOn(reader,"145-returned-citation-"+width,citation);
        await reader.close();
        const writer = await context.newPage();
        await writer.addInitScript(token=>localStorage.setItem("access",token),"editor-fixture");
        await writer.goto(new URL("#/workspace/"+doc.id+"?revision="+proposal.draft,portal).href);
        const result=writer.getByRole("complementary",{name:"承認状況"});
        await result.getByText("差戻し理由　"+note,{exact:true}).waitFor();
        assert.equal(await writer.getByRole("region",{name:"公開承認の差分"}).count(),0);
        if (directory) await writer.screenshot({path:path.join(directory,width+"-03-returned-to-author.png"),fullPage:true,animations:"disabled"});
      } finally {
        await context.close();
      }
    }
    for (const {width,observed,first,second} of comparisons) {
      function marked(text, action, changed=text) {
        return {text,changed:[[action,changed,action==="del"?"line-through":"underline"]]};
      }
      const expected=[
        [[marked(first[0].text,"del","8")],[marked(second[0].text,"ins","2")]],
        [[marked(first[1].text,"del","🧑‍🔧")],[marked(second[1].text,"ins","🧑‍🚒")]],
        [first[2].text.split("\n").map(line=>marked(line,"del")),second[2].text.split("\n").map(line=>marked(line,"ins"))],
      ];
      assert.deepEqual(observed,expected,width+"px：改訂部分だけを示し、対応のない複数行は改訂行全体を示す");
    }
  } finally {
    await fixture.close();
  }
};
