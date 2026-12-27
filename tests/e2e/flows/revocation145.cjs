const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const {questionFlow, attachmentFlow} = require("./reader145.cjs");

const question = "精算期限";
const answer = "精算期限は帰着後3営業日以内です。";
const name = "旅費精算の合成資料.txt";
const contents = Buffer.from("LOCAL-145-EXPENSE-ONLY-FIXTURE");
const revisionData = {
  sections:[{heading:"精算期限",text:answer}],
  attachments:[{name,data:contents.toString("base64")}],
};

function assertLocal(page) {
  const url = new URL(page.url());
  assert.equal(url.protocol,"http:");
  assert.equal(url.hostname,"127.0.0.1");
}

async function snapshot(page, name) {
  const folder = process.env.FUMITSUGI_REVOKED_READER_EVIDENCE_DIR;
  if (!folder) return;
  await fs.mkdir(folder,{recursive:true});
  await page.screenshot({path:path.join(folder,name+".png"),fullPage:true,animations:"disabled"});
}

function noGrounding(result) {
  assert.equal(result.status,"根拠不足");
  assert.deepEqual(result.citations,[]);
  assert.ok(!result.answer.includes(answer));
}

async function ungrounded(api, viewer, document) {
  assertLocal(viewer);
  noGrounding(await api(viewer,"answers",200,"POST",{query:question,document}));
}

async function checkShelves(page, origin, title, visible) {
  for (const shelf of ["お気に入り","最近"]) {
    const queried = page.waitForResponse(response => {
      const url = new URL(response.url());
      return url.pathname === "/api/shelf" && url.searchParams.get("kind") === shelf;
    });
    const url = new URL("/#/documents?"+new URLSearchParams({shelf}),origin);
    await page.goto(url.href);
    const response = await queried;
    assert.equal(response.status(),200);
    const rows = await response.json();
    assert.equal(rows.some(row=>row.title===title),visible,"[shelf-access-current] 棚は現在閲覧できる文書だけを返す");
    const count = page.locator("article .count");
    await count.filter({hasText:visible ? /^1件$/ : /^0件$/}).waitFor();
    const documentLink = page.locator("article").getByRole("link",{name:title,exact:true});
    assert.equal(await documentLink.count(),visible ? 1 : 0);
    if (!visible) assert.equal(await page.locator("article").getByText(title,{exact:true}).count(),0);
  }
}

async function observeReader({api, owner, viewer, title, document, revision, guideCapture}) {
  assertLocal(owner);
  assertLocal(viewer);
  const resource = "/api/documents/"+document;
  const isAttachment = value => decodeURIComponent(new URL(value).pathname)===resource+"/attachments/"+name;
  const pin = response => assert.equal(new URL(response.url()).searchParams.get("revision"),revision);
  const panel = viewer.locator(".reader-ai");

  await viewer.getByRole("button",{name:"お気に入りに追加",exact:true}).click();
  await viewer.getByText("お気に入りに追加しました。",{exact:true}).waitFor();
  const shelfPage = await viewer.context().newPage();
  const origin = new URL(viewer.url()).origin;
  await checkShelves(shelfPage,origin,title,true);
  await questionFlow(viewer,{question,answer,title,version:revision,section:1,document});
  await attachmentFlow(viewer,{name,contents,revision});
  const pinnedLocation = viewer.url();
  await snapshot(viewer,"authorized-same-revision");
  // 再質問する画面と、失効前の未再確認引用を押す別画面を分離する。
  const staleViewer=await viewer.context().newPage();
  await staleViewer.goto(pinnedLocation);
  await questionFlow(staleViewer,{question,answer,title,version:revision,section:1,document});
  const stalePanel=staleViewer.locator(".reader-ai");
  assert.equal(await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).count(),1);

  // Keep the same reader page open across the real grant cancellation.
  return async () => {
    assert.equal(viewer.url(),pinnedLocation);
    let downloads = 0;
    const count = () => downloads++;
    viewer.on("download",count);
    try {
      await checkShelves(shelfPage,origin,title,false);
      console.log("UI-003: 同じ利用者の棚を再取得し、閲覧失効でお気に入りと最近の閲覧が各1件→0件。");
      const deniedAttachment = viewer.waitForResponse(value=>isAttachment(value.url()));
      await viewer.getByRole("button",{name:"添付 · "+name,exact:true}).click();
      const reply = await deniedAttachment;
      assert.equal(reply.status(),404);
      pin(reply);
      assert.equal(new URL(reply.url()).searchParams.get("workspace"),"false");
      assert.ok(!(await reply.body()).includes(contents));
      const unavailable = "この添付を取得できません。文書一覧から開き直してください。";
      const alert = viewer.locator("#operation-status[role=alert]");
      await alert.getByText(unavailable,{exact:true}).waitFor();
      assert.equal(await alert.textContent(),unavailable,"[revoked-attachment-guidance] 再試行を促さず、取得拒否の詳細は表示しない");
      assert.equal(downloads,0);
      if (guideCapture) await guideCapture(viewer,"100-revoked-midread",alert);
      await snapshot(viewer,"denied-same-attachment");

      await viewer.getByRole("button",{name:"原文",exact:true}).click();
      await panel.getByRole("textbox",{name:"質問を入力"}).fill(question);
      noGrounding(await submitFromScreen(
        viewer,panel.getByRole("button",{name:"質問する",exact:true}),"answers",200,
      ));
      await panel.locator(".reader-turn").last().getByRole("heading",{name:"根拠不足",exact:true}).waitFor();
      assert.equal(await viewer.getByRole("button",{name:"原文",exact:true}).getAttribute("aria-pressed"),"true","[reader-revoked-position]");
      assert.equal(await panel.getByRole("button",{name:"引用した版と節を開く",exact:true}).count(),0,"[reader-revoked-old-answer-hidden]");
      assert.equal(await panel.getByText(answer,{exact:true}).count(),0);
      assert.equal(await panel.getByText("引用した版を参照できません。",{exact:true}).count(),1);
      const quoteReads = [];
      const record = request => {
        const url = new URL(request.url());
        if (url.pathname===resource) quoteReads.push(url.searchParams.get("revision"));
      };
      staleViewer.on("request",record);
      try {
        const deniedCitation = staleViewer.waitForResponse(value=>new URL(value.url()).pathname===resource);
        await stalePanel.getByRole("button",{name:"引用した版と節を開く",exact:true}).click();
        const denied = await deniedCitation;
        assert.equal(denied.status(),404);
        pin(denied);
        await staleViewer.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true}).waitFor();
        await staleViewer.waitForURL(/#\/documents$/);
        assert.deepEqual(quoteReads,[revision]);
        assert.equal(await staleViewer.getByText(answer,{exact:true}).count(),0);
        assert.equal(await staleViewer.getByRole("button",{name:"添付 · "+name,exact:true}).count(),0);
        assert.equal(downloads,0);
        if (guideCapture) await guideCapture(staleViewer,"100-revoked-citation",staleViewer.getByText("引用した版を参照できません。別の版への切り替えは行いません。",{exact:true}));
        await snapshot(staleViewer,"denied-same-citation");
      } finally {
        staleViewer.off("request",record);
      }

      // Revocation affects the reader, not the published revision or other eligible users.
      const ownerApi = await api(owner,"documents/"+document+"?revision="+revision,200);
      assert.equal(ownerApi.id,revision);
      assert.equal(ownerApi.sections[0].text,answer);
      const ownerAnswer = await api(owner,"answers",200,"POST",{query:question,document});
      assert.equal(ownerAnswer.answer,answer);
      assert.deepEqual(ownerAnswer.citations.map(hit=>[hit.document,hit.revision,hit.section]),[[document,revision,1]]);
    } finally {
      viewer.off("download",count);
      await shelfPage.close();
      await staleViewer.close();
    }
  };
}

async function submitFromScreen(page, button, resource, status) {
  assertLocal(page);
  const response = page.waitForResponse(r =>
    r.request().method()==="POST" && new URL(r.url()).pathname==="/api/"+resource
  );
  await button.click();
  const sent = await response;
  assert.equal(sent.status(),status);
  return sent.json();
}

async function approvePublication(approver, document, draft) {
  assertLocal(approver);
  await approver.goto(new URL("/#/workspace/"+document+"?revision="+draft,approver.url()).href);
  const button = approver.getByRole("button",{name:"この版を承認",exact:true});
  return submitFromScreen(approver,button,"documents/"+document+"/votes",200);
}

async function requestReading(viewer, document, title) {
  assertLocal(viewer);
  await viewer.goto(new URL("/#/documents",viewer.url()).href);
  await viewer.reload();
  const row = viewer.locator(".entry").filter({has:viewer.getByText(title,{exact:true})});
  const button = row.getByRole("button",{name:"閲覧を申請",exact:true});
  const request=await submitFromScreen(viewer,button,"documents/"+document+"/access-requests",201);
  const pending=viewer.locator("article .panel").filter({has:viewer.getByRole("heading",{name:title,exact:true})});
  await pending.getByRole("button",{name:"閲覧申請を取り下げる",exact:true}).waitFor();
  const task=pending.getByRole("link",{name:"この閲覧承認を開く",exact:true});
  assert.equal(await task.getAttribute("href"),"#/requests/"+request.id);
  return request;
}

async function approveReading(approver, id) {
  assertLocal(approver);
  await approver.goto(new URL("/#/requests/"+id,approver.url()).href);
  const button = approver.getByRole("button",{name:"閲覧を承認",exact:true});
  return submitFromScreen(approver,button,"access-requests/"+id+"/votes",200);
}

async function revokeReading(owner, id) {
  assertLocal(owner);
  await owner.goto(new URL("/#/requests/"+id,owner.url()).href);
  await owner.getByText("閲覧承認の取消",{exact:true}).click();
  const button = owner.getByRole("button",{name:"取消を確定",exact:true});
  const revoked = await submitFromScreen(owner,button,"access-requests/"+id+"/revocation",200);
  await owner.getByText("閲覧承認を取り消しました。",{exact:true}).waitFor();
  return revoked;
}

module.exports = {
  revisionData,ungrounded,observeReader,approvePublication,requestReading,approveReading,revokeReading,
};
