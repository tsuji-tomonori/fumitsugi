const assert = require("node:assert/strict");
const {execFileSync} = require("node:child_process");
const fs = require("node:fs/promises");
const {submitPublication} = require("./publication145.cjs");

module.exports = async function edges({portal,context,switchActor,currentPage,capture,python}) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const owner = "editor-fixture", lead = "reader-fixture";
  async function api(path, token, data) {
    const reply = await context.request.fetch(portal+"api/"+path,{
      method:data?"POST":"GET",data,headers:{Authorization:"Bearer "+token},
    });
    assert.equal(reply.status(),data?201:200,path);
    return reply.json();
  }
  async function identity(subject) {
    const who = await currentPage().evaluate(async ()=>{
      const response = await fetch("/api/me",{headers:{Authorization:"Bearer "+localStorage.getItem("access")}});
      return response.json();
    });
    assert.deepEqual([who.subject,who.admin,who.auditor],[subject,false,false]);
  }

  // QA-029: 同じ非管理者リーダーが、同じ承認待ちの版を二つのタブで開く。
  const team = await api("groups",owner,{kind:"プロジェクト",name:"競合検証の班",leaders:["writer","reader"]});
  const doc = await api("documents",owner,{project:team.id,steps:[team.id]});
  const path = "documents/"+doc.id;
  const draft = await api(path+"/revisions",owner,{
    expected:doc.sequence,title:"題名",sections:[{heading:"項目",text:"本文"}],
  });
  assert.ok(draft.draft && !draft.published);
  const workspace = portal+"#/workspace/"+doc.id+"?revision="+draft.draft;
  await switchActor(lead,workspace);
  const stale = currentPage();
  await identity("reader");
  const assigned = (await api("groups",lead)).find(g=>g.id===team.id);
  assert.ok(assigned.leaders.includes("reader"));
  const approve = page=>page.getByRole("button",{name:"この版を承認",exact:true});
  const vote = page=>page.waitForResponse(r=>r.url()===portal+"api/"+path+"/votes" && r.request().method()==="POST");
  await approve(stale).waitFor();
  const first = await context.newPage();
  try {
    await first.goto(workspace);
    const accepted = vote(first);
    await approve(first).click();
    const result = await accepted;
    assert.equal(result.status(),200);
    const updated = await result.json();
    assert.deepEqual([updated.published,updated.draft,updated.sequence],[draft.draft,null,draft.sequence+1]);
    await approve(first).waitFor({state:"hidden"});
  } finally {
    await first.close();
  }
  const fingerprint = ()=>execFileSync(python,[
    "tests/e2e/operation_snapshot94.py",doc.id,draft.draft,String(draft.sequence+1),
  ],{encoding:"utf-8"}).trim();
  const before = fingerprint();
  const rejected = vote(stale);
  await approve(stale).click();
  const conflict = await rejected;
  assert.equal(conflict.status(),409);
  const request = conflict.request().postDataJSON();
  assert.deepEqual([request.revision,request.expected,request.accept],[draft.draft,draft.sequence,true]);
  assert.deepEqual(await conflict.json(),{detail:"承認状態が変わりました。"});
  const retry = stale.getByText("他の担当者が更新しました。最新の承認状況を表示しました。",{exact:true});
  await retry.waitFor();
  await approve(stale).waitFor({state:"hidden"});
  assert.equal(fingerprint(),before,"競合した承認で保存行・監査が変化した");
  await capture("94-leader-conflict",retry);

  // QA-047: 作成者本人が上限の題名と3バイトの添付を保存し、同じ公開版から取得する。
  const solo = await api("groups",owner,{kind:"プロジェクト",name:"境界値の班",leaders:["writer"]});
  const own = await api("documents",owner,{project:solo.id});
  assert.equal(own.owner,"writer");
  await switchActor(owner,portal+"#/workspace/"+own.id);
  await identity("writer");
  const editor = currentPage();
  const title = "文".repeat(200), bytes = Buffer.from("abc");
  await editor.locator("#title").fill(title);
  await editor.locator("#body").fill("## 題\n本文");
  await editor.locator("#files").setInputFiles({name:"a.txt",mimeType:"text/plain",buffer:bytes});
  const published = editor.waitForResponse(r=>r.url()===portal+"api/documents/"+own.id+"/revisions" && r.request().method()==="POST");
  await submitPublication(editor);
  const result = await published;
  assert.equal(result.status(),201);
  const input = result.request().postDataJSON();
  assert.equal(input.title,title);
  assert.deepEqual(input.sections,[{heading:"題",text:"本文"}]);
  assert.deepEqual(input.attachments,[{name:"a.txt",data:"YWJj"}]);
  const saved = await result.json();
  assert.ok(saved.published && saved.sequence===own.sequence+1);
  const message = editor.getByText("公開しました。",{exact:true});
  await message.waitFor();
  await capture("94-owner-published",message);
  await editor.goto(portal+"#document/"+own.id);
  await editor.getByRole("heading",{level:1,name:title,exact:true}).waitFor();
  await identity("writer");
  const response = editor.waitForResponse(r=>new URL(r.url()).pathname==="/api/documents/"+own.id+"/attachments/a.txt" && r.request().method()==="GET");
  const transfer = editor.waitForEvent("download");
  await editor.getByRole("button",{name:"添付 · a.txt",exact:true}).click();
  const downloaded = await response;
  assert.equal(downloaded.status(),200);
  const query = new URL(downloaded.url()).searchParams;
  assert.deepEqual([query.get("revision"),query.get("workspace")],[saved.published,"false"]);
  assert.equal(await downloaded.headerValue("cache-control"),"private, no-store");
  assert.match(await downloaded.headerValue("content-disposition"),/^attachment;/);
  assert.deepEqual(await downloaded.body(),bytes);
  const file = await transfer;
  assert.equal(file.suggestedFilename(),"a.txt");
  assert.deepEqual(await fs.readFile(await file.path()),bytes);
  const done = editor.getByText("「a.txt」を取得し、ブラウザーでダウンロードを開始しました。",{exact:true});
  await done.waitFor();
  await capture("94-owner-downloaded",done);
};
