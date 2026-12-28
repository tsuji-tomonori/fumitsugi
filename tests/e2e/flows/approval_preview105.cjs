const assert = require("node:assert/strict");

module.exports = async function approvalPreview(browser, portal, captureOn) {
  assert.equal(new URL(portal).hostname, "127.0.0.1");
  const seed = await browser.newContext();
  try {
    async function api(path, method="GET", data) {
      const response = await seed.request.fetch(new URL("api/"+path, portal).href, {
        method, data, headers: {Authorization:"Bearer browser-fixture"},
      });
      assert.ok(response.ok(), path);
      return response.json();
    }
    const policy = await api("approval-policy");
    const project = await api("groups", "POST", {
      kind:"プロジェクト", name:"合成・承認経路試行", leaders:["browser-user"], members:["reviewer"],
    });
    const initial = await api("documents","POST",{project:project.id,steps:["person/reviewer"]});
    const resource = "documents/"+initial.id;
    const submitted = await api(resource+"/revisions","POST",{
      title:"合成・申請中の安全手順", expected:initial.sequence,
      sections:[{heading:"節",text:"承認経路の試験本文"}],
    });
    const saved = [...new Set([...policy.steps, "person/reviewer"])];
    const candidate = [...new Set([...policy.steps, project.id])];
    assert.notDeepEqual(saved,candidate);
    for (const width of [1280,390]) {
      const context = await browser.newContext({locale:"ja-JP",viewport:{width,height:900}});
      try {
        const page = await context.newPage();
        await page.addInitScript(() => localStorage.setItem("access","browser-fixture"));
        await page.goto(new URL("#/workspace/"+initial.id,portal).href);
        const settings = page.locator("#document-settings");
        await settings.locator("summary").press("Enter");
        const step = settings.locator("#step-order");
        assert.equal(await step.inputValue(),"person/reviewer");
        await step.fill(project.id);
        await page.getByText("承認経路の試行",{exact:true}).press("Enter");
        await page.locator("#approval-preview-applicant").waitFor();
        await require("./approval_preview_input115.cjs")(page,resource,()=>api(resource+"?workspace=true"));
        const result = page.locator("#approval-preview-result");
        const writes = [];
        const observe = request => {
          if (new URL(request.url()).pathname.startsWith("/api/") &&
              !["GET","HEAD","OPTIONS"].includes(request.method())) {
            writes.push([request.method(),new URL(request.url()).pathname]);
          }
        };
        page.on("request",observe);
        const planned = page.waitForResponse(response => response.request().method()==="POST" &&
          new URL(response.url()).pathname==="/api/"+resource+"/approval-preview");
        await page.getByRole("button",{name:"保存せず承認経路を試行",exact:true}).press("Enter");
        const response = await planned;
        assert.equal(response.status(),200);
        const shown = await response.json();
        assert.deepEqual(shown.saved.publication,saved);
        assert.deepEqual(shown.candidate.publication,candidate);
        assert.deepEqual(shown.pending_publication,{steps:saved,status:"承認待ち"});
        await result.getByText(/^次回申請（未保存の条件）・公開：/).waitFor();
        assert.match(await result.innerText(),/合成・承認経路試行のリーダー/);
        await result.getByText(/^進行中の公開申請（承認待ち）：/).waitFor();
        assert.ok((await result.innerText()).includes("reviewer"));
        assert.equal(await step.inputValue(),project.id);
        assert.deepEqual(writes,[["POST","/api/"+resource+"/approval-preview"]]);
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
        if (captureOn) {
          if(width===1280) await captureOn(page,"105-route-trial-1280",result);
          else await captureOn(page,"105-route-trial-390",result);
        }
        await step.fill("person/reviewer");
        assert.equal(await result.innerText(),"","[approval-preview-invalidated-on-edit]");
        await page.locator("#approval-preview-applicant").fill("reviewer");
        const otherTrial = page.waitForResponse(response => response.request().method()==="POST" &&
          new URL(response.url()).pathname==="/api/"+resource+"/approval-preview");
        await page.getByRole("button",{name:"保存せず承認経路を試行",exact:true}).press("Enter");
        const otherResponse = await otherTrial;
        assert.equal(otherResponse.status(),200);
        assert.equal((await otherResponse.json()).applicant,"reviewer");
        await result.getByText("進行中の公開申請：なし",{exact:true}).waitFor();
        assert.deepEqual(writes,[
          ["POST","/api/"+resource+"/approval-preview"],
          ["POST","/api/"+resource+"/approval-preview"],
        ]);
        page.off("request",observe);
        const persisted=await api(resource+"?workspace=true");
        assert.equal(persisted.settings.sequence,submitted.sequence);
        assert.equal(persisted.settings.draft,submitted.draft);
        assert.deepEqual(persisted.settings.steps,["person/reviewer"]);
      } finally {
        await context.close();
      }
    }
  } finally {
    await seed.close();
  }
};
