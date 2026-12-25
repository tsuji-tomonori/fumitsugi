const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const {execFileSync} = require("node:child_process");

module.exports = async function operationTrace(browser, origin) {
  assert.equal(new URL(origin).hostname, "127.0.0.1");
  const report = "build/evidence/browser.jsonl";
  const python = process.env.FUMITSUGI_BROWSER_PYTHON ||
    path.resolve(process.env.VIRTUAL_ENV || ".venv", "bin/python");
  const fixture = await browser.newContext();
  const context = await browser.newContext();
  try {
    async function api(resource, status, method="GET", data, token="editor-fixture") {
      const reply = await fixture.request.fetch(new URL("api/"+resource, origin).href, {
        method, data, headers:{Authorization:"Bearer "+token,"X-Test-Screen":"fixture"},
      });
      assert.equal(reply.status(),status,resource);
      return reply.json();
    }
    const project = await api("groups",201,"POST",{
      kind:"プロジェクト",name:"画面通信照合99の合成スペース",leaders:["browser-user"],members:["writer","reviewer"],
    },"browser-fixture");
    await context.addInitScript(() => {
      localStorage.setItem("access","editor-fixture");
      const original = window.fetch.bind(window);
      window.fetch = (input, init) => {
        const url = new URL(input instanceof Request ? input.url : input, location.href);
        if (url.origin !== location.origin || !url.pathname.startsWith("/api/")) return original(input,init);
        const headers = new Headers(init?.headers ?? (input instanceof Request ? input.headers : {}));
        const screen = (location.hash.match(/^#\/([a-z-]+)/)||[])[1] || "initial";
        headers.set("X-Test-Screen",screen);
        if (sessionStorage.getItem("trace99")) headers.set("X-Test-Action",sessionStorage.getItem("trace99"));
        return original(input,{...init,headers});
      };
    });
    const page = await context.newPage();
    let document;
    const button = name => page.getByRole("button",{name,exact:true});
    const dbState = () => JSON.parse(execFileSync(python,["-m","tests.e2e.operation_snapshot99",document],{encoding:"utf8"}));
    const readDoc = () => api("documents/"+document,200,"GET",undefined,"reader-fixture");
    // Request and response events must refer to the same Playwright Request. A failure or duplicate cannot look like success.
    async function action(name, perform, verify) {
      const requests = new Map();
      const isApi = req => new URL(req.url()).origin === new URL(origin).origin && new URL(req.url()).pathname.startsWith("/api/");
      const started = req => { if(isApi(req)) requests.set(req,null); };
      const received = res => {
        const req = res.request();
        if(requests.has(req)) requests.set(req,res.status());
      };
      await page.evaluate(name => sessionStorage.setItem("trace99",name),name);
      page.on("request",started);
      page.on("response",received);
      try {
        await perform();
        await page.waitForLoadState("networkidle");
        const rows = [...requests].map(([req,status]) => {
          assert.equal(typeof status,"number","応答未確認");
          assert.equal(req.headers()["x-test-action"],name,"操作区間が一致");
          const p = new URL(req.url());
          const normalized = p.pathname.replace(new RegExp("(^/api/documents/)"+document+"(?=/|$)"),"$1{key}");
          assert.ok(/^\/api\/(me|groups|catalog|documents(?:\/\{key\}(?:\/personal-draft|\/revisions)?)?)$/.test(normalized), "未登録の操作通信");
          let query=p.search.slice(1);
          if(p.searchParams.has("document")){
            assert.equal(p.searchParams.get("document"),document,"対象の作業版だけを取得する");
            assert.equal(query,"workspace=true&document="+document);
            query="workspace=true&document={key}";
          }
          assert.ok(["","catalog=true","workspace=true","workspace=true&document={key}","view=workspace&number=1"].includes(query),"未登録の照会条件");
          return [req.method(),normalized,status,query];
        });
        // Compare all browser requests, not just POSTs. Server-side report repeats the comparison independently.
        const auto = [["GET","/api/me",200,"catalog=true"],["GET","/api/groups",200,""],["GET","/api/catalog",200,""]];
        const one = ["GET","/api/documents",200,"workspace=true&document={key}"];
        const doc = "/api/documents/{key}", draft = doc+"/personal-draft";
        const expected = {
          create:[...auto,one,["POST","/api/documents",201,""],["GET",draft,200,""]],
          open:[...auto,one,["GET","/api/me",200,""],["GET",doc,200,"workspace=true"],["GET",draft,200,""]],
          preview:[],cancel:[],draft:[["PUT",draft,200,""]],
          submit:[...auto,["GET","/api/catalog",200,"view=workspace&number=1"],["POST",doc+"/revisions",201,""]],
        };
        assert.deepEqual(rows.map(row=>JSON.stringify(row)).sort(),expected[name].map(row=>JSON.stringify(row)).sort(),name);
        await verify();
        fs.mkdirSync(path.dirname(report),{recursive:true});
        const checked = dbState();
        const state = [checked.doc.sequence,checked.draft?.generation ?? 0,checked.revs.length,
          Boolean(checked.doc.published),Boolean(checked.doc.draft)];
        fs.appendFileSync(report,JSON.stringify({action:name,requests:rows,storage_checked:true,state})+"\n");
      } finally {
        page.off("request",started);
        page.off("response",received);
        await page.evaluate(() => sessionStorage.removeItem("trace99"));
      }
    }
    await page.goto(new URL("#/workspace",origin).href);
    await page.getByText("文書を作成",{exact:true}).click();
    await page.locator("#project").selectOption(project.id);
    await page.waitForLoadState("networkidle");
    await action("create",async()=>{
      const reply = page.waitForResponse(r=>r.request().method()==="POST" && new URL(r.url()).pathname==="/api/documents");
      await button("執筆を始める").click();
      const response = await reply;
      assert.equal(response.status(),201);
      const created = await response.json();
      assert.equal(created.project,project.id);
      document = created.id;
      await page.locator("#title").waitFor();
    },()=>{
      const state = dbState();
      assert.equal(state.doc.sequence,1);
      assert.equal(state.doc.published,null);
      assert.equal(state.doc.draft,null);
      assert.equal(state.doc.project,project.id);
      assert.equal(state.draft,null);
      assert.deepEqual(state.revs,[]);
    });

    // Seed a previously published revision and a review-enabled route outside the measured UI action windows.
    const resource = "documents/"+document;
    const old = await api(resource+"/revisions",201,"POST",{
      expected:1,title:"照合99旧版",sections:[{heading:"概要",text:"旧版の合成本文"}],
    });
    assert.ok(old.published);
    const settings = await api(resource+"/settings",200,"PUT",{
      expected:old.sequence,project:project.id,steps:["person/reviewer"],
    });
    const baseline = dbState();
    assert.equal(baseline.doc.published,old.published);
    await action("open",async()=>{
      await page.reload();
      await page.locator("#title").waitFor();
      assert.equal(await page.locator("#title").inputValue(),"照合99旧版");
    },()=>{
      const after = dbState();
      assert.deepEqual(after,baseline);
    });
    const title = "照合99個人下書き";
    const body = "## 概要\n公開前の合成本文";
    await page.locator("#title").fill(title);
    await page.locator("#body").fill(body);
    await action("preview",async()=>{
      await page.locator("#preview").click();
      await page.locator("#preview-content").getByText("公開前の合成本文",{exact:true}).waitFor();
    },()=>assert.deepEqual(dbState(),baseline));
    const dialog = page.getByRole("dialog",{name:"公開内容を確認",exact:true});
    await action("cancel",async()=>{
      await button("公開申請へ").click();
      await dialog.waitFor();
      await dialog.getByRole("button",{name:"キャンセル",exact:true}).click();
      await dialog.waitFor({state:"hidden"});
      assert.equal(await page.locator("#title").inputValue(),title);
      assert.equal(await page.locator("#body").inputValue(),body);
    },()=>assert.deepEqual(dbState(),baseline));
    const attachment = Buffer.from("画面通信の合成添付");
    await page.locator("#files").setInputFiles({name:"trace99.txt",mimeType:"text/plain",buffer:attachment});
    await action("draft",async()=>{
      await button("下書きを保存").click();
      await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
    },()=>{
      const state = dbState();
      assert.deepEqual(state.doc,baseline.doc); // logical state, not physical row version
      assert.ok(state.doc_version>baseline.doc_version);
      assert.equal(state.draft.generation,1);
      assert.equal(state.draft.expected,settings.sequence);
      assert.equal(state.draft.text,body);
      assert.equal(state.files.length,1);
      assert.equal(state.files[0].data,attachment.toString("base64"));
      assert.equal(state.files[0].name,"trace99.txt");
      assert.deepEqual(state.revs,baseline.revs);
    });
    const drafted = dbState();
    assert.equal((await readDoc()).id,old.published);
    await action("submit",async()=>{
      await button("公開申請へ").click();
      await dialog.waitFor();
      await dialog.getByRole("button",{name:"申請する",exact:true}).click();
      await page.getByText("公開申請しました。",{exact:true}).waitFor();
    },async()=>{
      const state = dbState();
      assert.equal(state.doc.sequence,settings.sequence+1);
      assert.equal(state.doc.published,old.published);
      assert.ok(state.doc.draft && state.doc.draft!==old.published);
      assert.equal(state.doc.latest,state.doc.draft);
      assert.deepEqual(state.draft,drafted.draft);
      assert.deepEqual(state.files,drafted.files);
      assert.equal(state.revs.length,drafted.revs.length+1);
      for(const rev of drafted.revs) assert.deepEqual(state.revs.find(row=>row.record.id===rev.record.id),rev);
      const pending = state.revs.find(row=>row.record.id===state.doc.draft);
      assert.equal(pending.record.document,document);
      assert.equal(pending.record.status,"承認待ち");
      assert.deepEqual(pending.record.steps,["person/reviewer"]);
      assert.deepEqual(pending.body.sections,[{heading:"概要",text:"公開前の合成本文"}]);
      assert.deepEqual(pending.body.attachments,[{name:"trace99.txt",data:attachment.toString("base64")}]);
      assert.equal((await readDoc()).id,old.published);
    });
  } finally {
    await context.close();
    await fixture.close();
  }
};
