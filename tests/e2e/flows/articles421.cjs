const assert = require("node:assert/strict");
const steps = require("../guide_followups.json");
const source = require("../condition_guide_map.json");

async function activeRoutes(page) {
  const [me, groups, catalog] = await page.evaluate(async () => {
    const headers = {Authorization:"Bearer "+localStorage.getItem("access"),"X-Test-Screen":"fixture"};
    return Promise.all(["me","groups","catalog"].map(async path=>{
      const result = await fetch("/api/"+path,{headers});
      if (!result.ok) throw Error(path+" "+result.status);
      return result.json();
    }));
  });
  const member=groups.some(g=>g.kind==="プロジェクト" && g.is_member);
  const paths=new Map(Object.values(steps).map(([,name,path])=>[name,path]));
  if(!member) paths.delete("レビュー");
  if(!member && !catalog.work) paths.delete("編集・承認");
  if(!me.auditor && !catalog.metrics) paths.delete("閲覧状況");
  if(!me.admin) paths.delete("メタデータ・承認設定");
  const allowed = new Set(Object.keys(steps).filter(key=>{
    const [role,name]=steps[key];
    return paths.has(name) && (role!=="監査担当" || me.auditor || me.admin) &&
      (role!=="管理者" || me.admin) && (role!=="執筆する人" || paths.has("編集・承認"));
  }));
  return {paths,allowed};
}

module.exports=async function verifyArticles(page,role) {
  const viewport=page.viewportSize();
  const {paths,allowed}=await activeRoutes(page);
  const index=page.locator("[data-manual-screen]");
  const listing=page.locator(".manual-list [data-article-id]");
  const expected=Object.keys(source.user).filter(id=>source.user[id].guide.some(key=>allowed.has(key))).sort();
  await index.first().waitFor();
  const screenLinks=await index.evaluateAll(links=>links.map(a=>[a.dataset.manualScreen,a.hash]));
  assert.equal(screenLinks.length,paths.size);
  assert.deepEqual(new Map(screenLinks),paths,"[manual-screen-permissions]");
  assert.deepEqual(await listing.evaluateAll(links=>links.map(a=>a.dataset.articleId).sort()),expected);
  assert.deepEqual(await page.locator("li[data-step]").evaluateAll(nodes=>nodes.map(n=>n.dataset.step).sort()),[...allowed].sort());
  const actualSteps=await page.locator("[data-procedure] [data-control]").evaluateAll(nodes=>nodes.map(n=>[
    n.closest("[data-procedure]").dataset.procedure,n.dataset.control,...Array.from(n.querySelectorAll("p"),p=>p.textContent)
  ]));
  const expectedSteps=Object.values(source.operations).filter(r=>allowed.has(r.guide)).map(r=>[r.guide,r.control,r.step,r.result]);
  assert.deepEqual(actualSteps.sort(),expectedSteps.sort(),"[manual-operation-controls]");
  const [id,key]={"管理者":["ACCESS-004","metadata"],"監査担当":["OPS-051","100-audit-export"],
    "閲覧する人":["KNOW-003","question"],"執筆する人":["UI-001","title"],"承認する人":["PUB-003","approval"]}[role];
  const [owner,title,path]=steps[key];
  assert.equal(owner,role);
  assert.ok(expected.includes(id));
  const field=page.getByLabel("操作や条件IDで記事を探す",{exact:true});
  const refresh=source.operations["notice-refresh334"];
  await field.fill(refresh.control);
  await field.press("Enter");
  const noticeID=steps[refresh.guide][3];
  await page.locator('.manual-list [data-article-id="'+noticeID+'"]').click();
  const operation=page.locator('#guide-'+noticeID+' [data-procedure="'+refresh.guide+'"]');
  await operation.waitFor();
  assert.deepEqual(await operation.locator("[data-control] p").allTextContents(),[refresh.step,refresh.result]);
  await page.getByRole("link",{name:"記事の一覧に戻る",exact:true}).click();
  await field.waitFor();
  assert.equal(await field.inputValue(),refresh.control,"[manual-operation-search]");
  await field.fill(id.toLowerCase());
  await field.press("Enter");
  await page.waitForURL(url=>url.hash.includes("term="+id.toLowerCase()));
  const hit=page.locator('.manual-list [data-article-id="'+id+'"]');
  await hit.waitFor();
  assert.equal(await listing.count(),1);
  await hit.focus();
  await page.keyboard.press("Enter");
  const article=page.locator("#guide-"+id);
  await article.waitFor();
  assert.equal(await page.locator(".manual-article").count(),1);
  assert.equal(await article.locator('[data-instruction="'+key+'"] > p').last().innerText(),source.manual_steps[key]);
  assert.ok((await article.locator(".manual-result").innerText()).trim());
  assert.ok(await article.locator("[data-article-id]").evaluateAll(links=>links.every(a=>a.hash.includes("article="))));
  for (const width of [390,1280]) {
    await page.setViewportSize({width,height:844});
    for (const mode of ["light","dark"]) {
      await page.getByLabel("表示モード").selectOption(mode);
      await article.locator(".guide-"+mode).waitFor();
      const preview=article.locator(".guide-"+mode+" .guide-preview");
      const path422="/guide-pages/"+key+"-"+mode+".html";
      assert.equal(await preview.locator("a").getAttribute("href"),path422);
      const frame=preview.locator("iframe");
      assert.equal(await frame.getAttribute("src"),path422+"#preview");
      assert.ok(await frame.evaluate(el=>el.inert&&el.tabIndex===-1&&el.getAttribute("sandbox")===""&&getComputedStyle(el).pointerEvents==="none"));
      await frame.scrollIntoViewIfNeeded();
      await frame.contentFrame().locator("main[inert][data-mode="+mode+"] .active").waitFor();
      assert.ok(await frame.contentFrame().locator(".active").evaluate(el=>{
        const rect=el.getBoundingClientRect();
        return rect.x>=-1&&rect.y>=-1&&rect.right<=innerWidth+1&&rect.bottom<=innerHeight+1;
      }));
      assert.equal(await article.evaluate(node=>node.scrollWidth<=node.clientWidth+1),true,id+" "+width+" "+mode);
      assert.equal(await article.locator("[data-manual-target]").getAttribute("href"),path);
    }
  }
  await page.setViewportSize(viewport);
  await article.getByRole("link",{name:title+"で操作する",exact:true}).click();
  await page.getByRole("heading",{level:1,name:title,exact:true}).waitFor();
  assert.equal(new URL(page.url()).hash,path);
  await page.goBack();
  await article.waitFor();
  await page.getByRole("link",{name:"記事の一覧に戻る",exact:true}).click();
  await hit.waitFor();
  assert.equal(await field.inputValue(),id.toLowerCase(),"[manual-search-restored]");
  if (role==="閲覧する人") {
    for (const hash of ["#/guide?article=ACCESS-004","#/guide?article=QA-000","#/settings"]) {
      await page.evaluate(route=>{location.hash=route;},hash);
      if(hash==="#/settings"){
        await page.getByText("この画面を開く権限がないか、画面が見つかりません。",{exact:true}).waitFor();
      }else{
        await page.getByText(/この記事を表示できません/).waitFor();
        assert.equal(await page.locator("[data-manual-target]").count(),0);
        assert.equal(await page.locator(".guide-preview, [href^=\"/guide-pages/\"]").count(),0);
        await page.getByRole("link",{name:"記事の一覧に戻る",exact:true}).click();
        await field.waitFor();
      }
    }
    await page.evaluate(()=>{location.hash="#/guide";});
  }else{
    await page.getByRole("link",{name:"検索条件を解除",exact:true}).click();
  }
  await page.waitForURL(url=>url.hash==="#/guide");
  await index.first().waitFor();
  assert.equal(await field.inputValue(),"");
  console.log("Manual article verified",role,id,expected.length,paths.size);
};
