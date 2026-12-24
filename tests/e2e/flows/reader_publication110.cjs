const assert = require("node:assert/strict");
const {join} = require("node:path");

module.exports = async function readerPublication(browser, portal, width, team, api, evidence, captures, guideCapture) {
  const reader="reader-fixture", writer="editor-fixture", reviewer="review-fixture";
  const ctx=await browser.newContext({locale:"ja-JP",viewport:{width,height:900}});
  try {
    const doc=await api("documents",writer,201,"POST",{
      project:team.id,steps:["project_leader"],access_steps:["project_leader"],
    });
    const resource="documents/"+doc.id;
    const state=await ctx.newPage();
    await state.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
    const location=new URL("#/"+resource,portal).href;
    const badge=state.locator(".reader-metadata > small").first();
    const reason="合成・審査専用";
    const submit=(expected,title)=>api(resource+"/revisions",writer,201,"POST",{
      expected,title,reason,sections:[{heading:"確認",text:"合成・本文 "+title}],
      attachments:[{name:"manual.txt",data:Buffer.from(title).toString("base64")}],
    });
    const approve=pending=>api(resource+"/votes",reviewer,200,"POST",{
      expected:pending.sequence,revision:pending.draft,accept:true,
    });
    async function grant() {
      const request=await api(resource+"/access-requests",reader,201,"POST");
      return api("access-requests/"+request.id+"/votes",reviewer,200,"POST",{
        expected:request.generation,accept:true,
      });
    }
    async function attachment(id, expected) {
      const file=await ctx.request.get(new URL("api/"+resource+"/attachments/manual.txt?revision="+id,portal).href,
        {headers:{Authorization:"Bearer "+reader}});
      assert.equal(file.status(),expected ? 200 : 404);
      if(expected) assert.equal(await file.text(),expected);
      else assert.deepEqual(Object.keys(await file.json()),["detail"]);
    }
    async function visible(id,title) {
      const result=await api(resource,reader,200);
      assert.equal(result.id,id);
      assert.match(result.published_on,/^\d{4}-\d\d-\d\d$/);
      for(const field of ["reason","steps","votes","settings","comparison_base","current_release","draft"]) {
        assert.ok(!Object.hasOwn(result,field),"[reader-public-fields] "+field);
      }
      if(state.url()===location) await state.reload(); else await state.goto(location);
      await state.getByRole("heading",{level:1,name:title,exact:true}).waitFor();
      assert.equal(await badge.innerText(),"第"+result.number+"版 · 現行 · 公開日 "+result.published_on+"（日本時間）");
      assert.doesNotMatch(await state.locator("body").innerText(),/合成・審査専用|公開履歴を確認|改訂理由/);
      assert.ok(await state.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      await attachment(id,title);
    }
    async function denied(id) {
      await api(resource,reader,404);
      await attachment(id);
      await state.reload();
      await state.getByText("文書が見つかりません。",{exact:true}).first().waitFor();
      assert.equal(await badge.count(),0);
    }
    const first=await submit(doc.sequence,"合成・受付の手順");
    await api(resource,reader,404);
    await attachment(first.draft);
    const initial=await approve(first);
    await api(resource,reader,404);
    await grant();
    await api(resource+"/versions",reader,403);
    await api(resource+"?workspace=true",reader,403);
    await visible(initial.published,"合成・受付の手順");
    const next=await submit(initial.sequence,"合成・受付と確認の手順");
    assert.equal((await api(resource+"?workspace=true",reviewer,200)).reason,reason);
    await visible(initial.published,"合成・受付の手順");
    await attachment(next.draft);
    const released=await approve(next);
    await visible(released.published,"合成・受付と確認の手順");
    await api(resource+"?revision="+initial.published,reader,404);
    await attachment(initial.published);
    assert.ok(!(await state.locator("body").innerText()).includes("合成・受付の手順"));
    if(evidence&&width===390) {
      if(guideCapture) await guideCapture(state,"110-reader-current",badge);
      else {
        await state.screenshot({path:join(evidence,"110-reader-current.png"),fullPage:true,animations:"disabled"});
        captures.push("110-reader-current");
      }
    }
    const stop=await api(resource+"/publication",writer,200,"POST",{action:"掲載停止",expected:released.sequence});
    await denied(released.published);
    await api(resource+"/publication",writer,200,"POST",{action:"再公開",expected:stop.sequence});
    await denied(released.published);
    const renewed=await grant();
    await visible(released.published,"合成・受付と確認の手順");
    await api("access-requests/"+renewed.id+"/revocation",reviewer,200,"POST",{expected:renewed.generation});
    await denied(released.published);
  } finally {
    await ctx.close();
  }
};
