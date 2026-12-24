const assert = require("node:assert/strict");
const {questionFlow,attachmentFlow} = require("./reader145.cjs");

module.exports = async function operationReader({portal,context,switchActor,currentPage,capture,python}) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const owner="editor-fixture", reader="reader-fixture", reviewer="review-fixture";
  async function post(actor,path,data,status=201) {
    const reply=await context.request.post(portal+"api/"+path,{headers:{Authorization:"Bearer "+actor},data});
    assert.equal(reply.status(),status,path);
    return reply.json();
  }
  const group=(actor,name,details)=>post(actor,"groups",{kind:"プロジェクト",name,...details});
  const make=(actor,project,settings={})=>post(actor,"documents",{project,...settings});
  const submit=(actor,doc,title,heading,text,attachments=[])=>post(actor,"documents/"+doc.id+"/revisions",{
    expected:doc.sequence,title,sections:[{heading,text}],attachments,
  });
  // UI-054: 同じ検索語の別冊があっても、開いた版の第1節だけを引用する。
  const writer="browser-fixture";
  const guides=await group(writer,"合成ガイド",{leaders:["browser-user"]});
  const guide=await make(writer,guides.id,{viewers:[guides.id]});
  const title="出張手続ガイド（合成）", query="旅費精算";
  const edition=(doc,days,bytes)=>submit(writer,doc,title,"手続",query+"は帰着後"+days+"営業日以内。",[
    {name:"旅費精算書.xlsx",data:Buffer.from(bytes).toString("base64")},
  ]);
  const first=await edition(guide,3,"version one");
  const other=await make(writer,guides.id,{viewers:[guides.id]});
  await submit(writer,other,"合成別冊","手続",query+"は帰着後15営業日以内。");
  const current=await edition(first,5,"new edition");
  assert.ok(current.published && first.published && first.published!==current.published);
  await switchActor(writer,portal+"#document/"+guide.id);
  const page=currentPage();
  await page.getByRole("heading",{level:1,name:title,exact:true}).waitFor();
  const response=page.waitForResponse(r=>r.url()===portal+"api/answers"&&r.request().method()==="POST");
  const answer=query+"は帰着後5営業日以内。";
  await questionFlow(page,{question:query,answer,title,version:current.published,section:1,document:guide.id});
  const result=await response;
  assert.equal(result.status(),200);
  const reply=await result.json();
  assert.equal(reply.answer,answer);
  assert.deepEqual(reply.citations.map(c=>[c.document,c.revision,c.section]),[[guide.id,current.published,1]]);
  await capture("94-current-citation",page.locator("#read-section-1 mark").first());

  // 閲覧申請のある版と一般公開版の2件。所属解除や版差替えではなく、既存の閲覧承認を取り消す。
  const audience=await group(owner,"合成閲覧班",{leaders:["writer"],members:["reader","reviewer"]});
  const editors=await group(owner,"合成承認班",{leaders:["writer","reviewer"],viewers:[audience.id]});
  const doc=await make(owner,editors.id,{steps:["project_leader"],access_steps:["project_leader"]});
  const needle="緑野台帳", limited="限定版の台帳", general="一般版の台帳";
  const draft=await submit(owner,doc,limited,needle,needle+"の限定手順。",[{name:"manual.txt",data:"YWJj"}]);
  const path="documents/"+doc.id;
  const published=await post(reviewer,path+"/votes",{expected:draft.sequence,revision:draft.draft,accept:true},200);
  assert.equal(published.published,draft.draft);
  const request=await post(reader,path+"/access-requests");
  const grantPath="access-requests/"+request.id;
  const grant=await post(reviewer,grantPath+"/votes",{expected:request.generation,accept:true},200);
  assert.equal(grant.status,"承認済み");
  const all=await group(owner,"一般向けの班",{leaders:["writer"]});
  const open=await make(owner,all.id);
  const shared=await submit(owner,open,general,"公開節",needle+"の一般手順。");
  assert.ok(shared.published);
  await switchActor(reader,portal+"#document/"+doc.id);
  const view=currentPage();
  await view.getByRole("heading",{level:1,name:limited,exact:true}).waitFor();
  const target=r=>new URL(r.url()).pathname==="/api/"+path+"/attachments/manual.txt";
  const before=view.waitForResponse(target);
  await attachmentFlow(view,{name:"manual.txt",contents:"abc",revision:draft.draft});
  const file=await before;
  assert.equal(file.status(),200);
  assert.equal(await file.headerValue("cache-control"),"private, no-store");
  assert.equal(await file.headerValue("location"),null);
  const search="api/search";
  const permitted=await post(reader,"search",{query:needle},200);
  const ids=hits=>hits.map(x=>[x.document,x.revision,x.section]).sort();
  const visible=[[open.id,shared.published,1]];
  assert.deepEqual(ids(permitted),[...visible,[doc.id,draft.draft,1]].sort());
  const revoked=await post(owner,grantPath+"/revocation",{expected:grant.generation},200);
  assert.equal(revoked.status,"取消済み");
  let downloads=0;
  const count=()=>downloads++;
  view.on("download",count);
  try {
    const after=view.waitForResponse(target);
    await view.getByRole("button",{name:"添付 · manual.txt",exact:true}).click();
    const denied=await after;
    assert.equal(denied.status(),404);
    assert.equal(new URL(denied.url()).searchParams.get("revision"),draft.draft);
    assert.equal(await denied.headerValue("location"),null);
    assert.ok(!(await denied.body()).includes(Buffer.from("abc")));
    const feedback=view.locator("#operation-status[role=alert]").filter({hasText:"文書一覧から開き直してください"});
    await feedback.waitFor();
    await capture("94-reader-revoked",feedback);
    assert.equal(downloads,0);
  } finally { view.off("download",count); }

  const filtered=view.waitForResponse(r=>r.url()===portal+search&&r.request().method()==="POST");
  await view.goto(portal+"#/documents?q="+encodeURIComponent(needle));
  const hits=await filtered;
  assert.equal(hits.status(),200);
  assert.deepEqual(hits.request().postDataJSON(),{query:needle});
  assert.deepEqual(ids(await hits.json()),visible);
  const kept=view.locator("article").getByText(general,{exact:true});
  await kept.waitFor();
  assert.ok(!(await view.locator("article").innerText()).includes(limited));
  await capture("94-after-revocation",kept);

  // KNOW-036: 根拠不足だけでは送信されず、本人の明示操作後に同じ要求が受付になる。
  let handoffs=0;
  const countHandoff=req=>{
    if(req.method()==="POST"&&req.url().endsWith("/inquiries?scope=self"))handoffs++;
  };
  view.on("request",countHandoff);
  try {
    await view.goto(portal+"#/questions");
    await view.locator("#question").fill("合成の非公開語句");
    const ask=view.waitForResponse(r=>r.url()===portal+"api/answers"&&r.request().method()==="POST");
    await view.getByRole("button",{name:"根拠を調べる",exact:true}).click();
    const answer=await ask;
    assert.equal(answer.status(),200);
    const missing=await answer.json();
    assert.deepEqual([missing.status,missing.citations],["根拠不足",[]]);
    assert.ok(missing.request_id&&missing.inquiry_proof);
    await view.getByRole("heading",{name:"根拠不足",exact:true}).waitFor();
    assert.equal(handoffs,0);
    await capture("100-answer-insufficient",view.getByRole("button",{name:"この回答について運営に問い合わせる",exact:true}));
    const ticket=view.waitForResponse(r=>r.request().method()==="POST"&&
      r.url()===portal+"api/activity/"+missing.request_id+"/inquiries?scope=self");
    await view.getByRole("button",{name:"この回答について運営に問い合わせる",exact:true}).click();
    const created=await ticket;
    assert.equal(created.status(),200);
    assert.ok(created.request().postData()===null);
    const inquiry=await created.json();
    assert.deepEqual(Object.keys(inquiry).sort(),["id","reporter","status","time","trace"]);
    assert.ok(inquiry.reporter==="reader"&&inquiry.trace===missing.request_id&&inquiry.status==="受付");
    const accepted=view.getByText("要求IDで問い合わせを受け付けました。",{exact:true});
    await accepted.waitFor();
    assert.equal(handoffs,1);
    const text=await view.locator("body").innerText();
    assert.ok(!text.includes(missing.inquiry_proof));
    await capture("94-answer-ticket",accepted);
  } finally { view.off("request",countHandoff); }

  // PUB-046: 3バイトの添付を保存し、本人が開き直した個人下書きから読み取る。
  await switchActor(owner,portal+"#/workspace/"+doc.id);
  const editor=currentPage();
  const attachment={name:"旅費精算書.xlsx",data:"YWJj"};
  await editor.locator("#title").fill("非公開案");
  await editor.locator("#body").fill("精算票を確認。");
  await editor.locator("#keep-files").selectOption([]);
  await editor.locator("#files").setInputFiles({name:attachment.name,mimeType:"application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",buffer:Buffer.from("abc")});
  const record=method=>editor.waitForResponse(r=>r.url()===portal+"api/"+path+"/personal-draft"&&r.request().method()===method);
  const put=record("PUT");
  await editor.getByRole("button",{name:"下書きを保存",exact:true}).click();
  const saved=await put;
  assert.equal(saved.status(),200);
  assert.deepEqual((await saved.json()).attachments,[attachment]);
  await editor.getByText("下書きを保存しました。",{exact:true}).waitFor();
  const get=record("GET");
  await editor.reload();
  const loaded=await get;
  assert.equal(loaded.status(),200);
  const personal=(await loaded.json()).draft;
  assert.equal(personal.generation,1);
  assert.deepEqual(personal.attachments,[attachment]);
  await editor.getByRole("button",{name:"自分の作業を読み込む",exact:true}).click();
  await editor.waitForFunction(name=>document.querySelector("#keep-files")?.value===name,attachment.name);
  assert.equal(await editor.locator("#title").inputValue(),"非公開案");
  await capture("94-personal-files",editor.locator("#keep-files"));

  // ACCESS-029: 合成DBの公開済み1件をローカルワーカーで通知化し、同じ通知を二役で比較する。
  const department=await group(writer,"公開部署",{kind:"部署",leaders:["browser-user"]});
  const privateName="所属者だけの名称";
  const project=await group(writer,privateName,{parent:department.id,leaders:["browser-user"]});
  const noticeTitle="全員向けのお知らせ";
  const noticeDoc=await make(writer,project.id);
  const noticeRev=await submit(writer,noticeDoc,noticeTitle,"案内","本文");
  assert.ok(noticeRev.published);
  const {execFileSync}=require("node:child_process");
  execFileSync(python,["-c",[
    "import os,sys",
    "if any(os.environ.get(k) for k in ('DSQL_HOST','BODY_BUCKET','ENCODER')): raise ValueError('合成SQLiteとローカル本文のみ使用できます。')",
    "from packages.backend.src.worker import process",
    "process(sys.argv[1])",
  ].join("\n"),noticeRev.published]);
  async function checkNotice(actor,member) {
    await switchActor(actor,portal+"#/documents");
    const browserPage=currentPage();
    const loaded=browserPage.waitForResponse(r=>r.url().startsWith(portal+"api/notices?")&&r.request().method()==="GET");
    await browserPage.goto(portal+"#/notices");
    const response=await loaded;
    assert.equal(response.status(),200);
    const rows=await response.json();
    assert.equal(rows.length,1);
    const [row]=rows;
    assert.ok(row.id===noticeDoc.id&&row.revision===noticeRev.published&&row.title===noticeTitle);
    const names=member?["公開部署",privateName]:["公開部署"];
    assert.deepEqual(row.organizations,names);
    if(!member)assert.ok(!JSON.stringify(row).includes(privateName));
    const entry=browserPage.locator("article .entry").filter({hasText:noticeTitle});
    const label=entry.getByText(names.join(" · "),{exact:true});
    await label.waitFor();
    if(!member)assert.ok(!(await browserPage.locator("body").innerText()).includes(privateName));
    if(member) await capture("94-notice-member",label);
    else await capture("94-notice-outsider",label);
  }
  await checkNotice(writer,true);
  await checkNotice(reader,false);
};
