const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");

module.exports = async function publicationConfirmation(browser, origin) {
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  try{
    async function api(resource,status,{token="browser-fixture",method="GET",data}={}) {
      const reply=await fixture.request.fetch(new URL("api/"+resource,origin).href,{
        headers:{Authorization:"Bearer "+token},method,data,
      });
      assert.equal(reply.status(),status,resource);
      return reply.json();
    }
    const finalReviewer="reviewer"+"A".repeat(64);
    const project=await api("groups",201,{method:"POST",data:{
      kind:"プロジェクト",name:"公開確認の合成スペース",leaders:["browser-user"],members:["writer","reviewer",finalReviewer],
    }});
    for(const width of [1280,390]){
      const approval=width===390;
      const token=approval?"editor-fixture":"browser-fixture";
      const actor=await browser.newContext({locale:"ja-JP",hasTouch:approval,isMobile:approval,
        viewport:{width,height:approval?844:900}});
      try {
        const doc=await api("documents",201,{token,method:"POST",data:{project:project.id}});
        const resource="documents/"+doc.id;
        const old=await api(resource+"/revisions",201,{token,method:"POST",data:{
          expected:doc.sequence,title:"公開中のガイド",sections:[{heading:"概要",text:"従来の公開本文。"}],
        }});
        const steps=approval?["person/reviewer","person/browser-user","person/"+finalReviewer]:[];
        if(approval) await api(resource+"/settings",200,{token,method:"PUT",data:{
          expected:old.sequence,project:project.id,steps,
        }});
        const view=await api(resource+"?workspace=true",200,{token});
        const number=view.settings.sequence+1;
        assert.deepEqual(view.publication_route,steps);
        assert.deepEqual(view.publication_plan,approval?["reviewer","browser-user",finalReviewer]:[]);

        const page=await actor.newPage();
        await page.addInitScript(value=>localStorage.setItem("access",value),token);
        await page.goto(new URL("#/workspace/"+doc.id,origin).href);
        const activate=target=>approval?target.tap():target.click();
        const button=name=>page.getByRole("button",{name,exact:true});
        const title="公開前の合成下書き "+width;
        const text="## 概要\n次の公開に向けた合成本文。";
        await page.locator("#title").fill(title);
        await page.locator("#body").fill(text);
        await activate(button("下書きを保存"));
        await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
        const stored=(await api(resource+"/personal-draft",200,{token})).draft;
        assert.equal(stored.text,text);
        const dialog=page.getByRole("dialog",{name:"公開内容を確認",exact:true});
        const opener=button(approval?"公開申請へ":"公開へ");
        const cancel=dialog.getByRole("button",{name:"キャンセル",exact:true});
        const confirm=dialog.getByRole("button",{name:approval?"申請する":"即時公開する",exact:true});
        async function screenshot(stage){
          const directory=process.env.FUMITSUGI_PUBLICATION_STEPS_DIR;
          if(!directory)return;
          await fs.mkdir(directory,{recursive:true});
          await page.screenshot({path:path.join(directory,width+"-"+stage+".png"),fullPage:true,animations:"disabled"});
        }
        let requests=0, proceed=false, unblock;
        const hold=new Promise(resolve=>{unblock=resolve;});
        const target=new URL("api/"+resource+"/revisions",origin).pathname;
        await page.route(url=>url.pathname===target,async route=>{
          ++requests;
          await hold;
          if(proceed) await route.continue();
          else await route.abort();
        });
        try{
          await activate(opener);
          await dialog.getByText("対象：第"+number+"版",{exact:true}).waitFor();
          assert.equal(await dialog.locator("#submission-title").innerText(),title);
          assert.ok(await confirm.evaluate(el=>{
            const rect=el.getBoundingClientRect();
            return rect.top>=0 && rect.bottom<=innerHeight;
          }));
          assert.deepEqual(await dialog.getByRole("listitem").allTextContents(),view.publication_plan);
          assert.ok(await dialog.evaluate(el=>el.scrollWidth<=el.clientWidth),
            "[publication-route-width] 承認経路を横スクロールせずに確認できる");
          if(!approval)
            await dialog.getByText("この文書は承認なしで公開し、閲覧できる人にすぐ反映します。",{exact:true}).waitFor();
          await screenshot("01-confirm");
          await activate(cancel);
          await dialog.waitFor({state:"hidden"});
          assert.equal(requests,0);
          assert.deepEqual((await api(resource+"/personal-draft",200,{token})).draft,stored);
          assert.equal((await api(resource,200,{token:"reader-fixture"})).id,old.published);
          await screenshot("02-canceled");

          await activate(opener);
          await page.keyboard.press("Escape");
          await dialog.waitFor({state:"hidden"});
          assert.equal(requests,0);
          assert.equal(await page.locator("#title").inputValue(),title);
          assert.equal(await page.locator("#body").inputValue(),text);
          assert.deepEqual((await api(resource+"/personal-draft",200,{token})).draft,stored);

          await activate(opener);
          const started=page.waitForRequest(r=>new URL(r.url()).pathname===target&&r.method()==="POST");
          await activate(confirm);
          const request=(await started).postDataJSON();
          assert.deepEqual(request.expected_route,steps);
          assert.equal(request.expected,view.settings.sequence);
          assert.equal(request.title,title);
          assert.deepEqual(request.sections,[{heading:"概要",text:"次の公開に向けた合成本文。"}]);
          await screenshot("03-in-flight");
          assert.equal(await dialog.isVisible(),true,width+"px: 送信中も確認画面を閉じない");
          const status=dialog.getByRole("status");
          await status.waitFor();
          assert.equal(await status.innerText(),approval?"公開申請中…":"即時公開中…");
          assert.equal(await status.evaluate(el=>document.activeElement===el),true);
          assert.equal(await dialog.locator('button[aria-busy="true"]').isDisabled(),true);
          assert.equal(await cancel.isDisabled(),true);
          await page.keyboard.press("Escape");
          assert.equal(await dialog.isVisible(),true,"処理中のEscは取り消しに見せない");
          assert.equal(requests,1);
          assert.equal((await api(resource,200,{token:"reader-fixture"})).id,old.published);
          const response=page.waitForResponse(r=>new URL(r.url()).pathname===target&&r.request().method()==="POST");
          proceed=true;
          unblock();
          const reply=await response;
          assert.equal(reply.status(),201);
          const result=await reply.json();
          assert.equal(result.sequence,number);
          assert.equal(requests,1);
          await page.getByText(approval?"公開申請しました。":"公開しました。",{exact:true}).waitFor();
          await dialog.waitFor({state:"hidden"});
          const reader=await api(resource,200,{token:"reader-fixture"});
          if(approval){
            assert.ok(result.draft && result.draft!==old.published);
            assert.equal(reader.id,old.published);
            assert.equal(reader.title,"公開中のガイド");
          }else{
            assert.equal(reader.id,result.published);
            assert.notEqual(reader.id,old.published);
            assert.equal(reader.title,title);
          }
          await screenshot("04-completed");
        }finally{unblock();}
      }finally{await actor.close();}
    }
  }finally{await fixture.close();}
};
