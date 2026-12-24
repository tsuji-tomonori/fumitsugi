const assert = require("node:assert/strict");
const { mkdir } = require("node:fs/promises");
const { join } = require("node:path");

module.exports = async function inquiryReplyRecovery(browser, portal, evidence, guideCapture) {
  assert.equal(new URL(portal).hostname, "127.0.0.1");
  const reporter="reader-fixture", reviewer="review-fixture", successor="browser-fixture";
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:390,height:844}});
  try {
    await context.addInitScript(token=>localStorage.setItem("access",token),reviewer);
    async function call(route,token,{method="GET",data,headers={}}={}) {
      const result=await context.request.fetch(new URL("api/"+route,portal).href,{
        method, data, headers:{...headers,Authorization:"Bearer "+token},
      });
      assert.ok(result.ok(),method+" "+route);
      return result.json();
    }
    async function ticket(query) {
      const receipt=await call("answers",reporter,{method:"POST",data:{query}});
      const row=await call("activity/"+receipt.request_id+"/inquiries",reporter,{
        method:"POST",headers:{"X-Fumitsugi-Answer":receipt.inquiry_proof},
      });
      const path="inquiry-threads/"+row.id;
      const taken=await call(path,reviewer,{method:"POST",data:{action:"引受",expected:0}});
      assert.equal(taken.generation,1);
      return [row.id,path];
    }
    const [retryKey,retry]=await ticket("合成・問い合わせの回答再試行");
    const [lostKey,lost]=await ticket("合成・回答後の応答途絶");
    const [handoffKey,handoff]=await ticket("合成・担当交代後の表示");
    const [readKey,read]=await ticket("合成・受付後の一覧取得障害");
    const [laterKey,later]=await ticket("合成・処理中に別の操作へ移動");
    const [goneKey]=await ticket("合成・再取得時に対象が一覧から消える");
    const page=await context.newPage();
    const captures=[];
    async function capture(id) {
      if (!evidence) return;
      await mkdir(evidence,{recursive:true});
      await page.screenshot({path:join(evidence,id+".png"),animations:"disabled"});
      captures.push(id);
    }
    await page.goto(new URL("#/activity-history?"+new URLSearchParams({board:"問い合わせ"}),portal).href);
    const row=key=>page.locator('[data-ticket="'+key+'"]');
    const box=key=>page.locator("#reply-"+key);
    const send=key=>row(key).getByRole("button",{name:"回答を送る",exact:true});
    const network=path=>"**/api/"+path;
    async function focusedOutcome(key, label) {
      const heading=row(key).getByRole("heading",{name:"問い合わせ ・ 回答済み",exact:true});
      await heading.waitFor();
      assert.ok(await heading.evaluate(el=>{
        const box=el.getBoundingClientRect();
        return document.activeElement===el && box.top>=0 && box.bottom<=innerHeight;
      }),"[inquiry-result-focus] "+label);
    }
    async function savedOnce(key,body) {
      const rows=await call("inquiry-threads",reporter);
      const saved=rows.find(value=>value.id===key);
      assert.equal(saved.answer,body);
      assert.equal(saved.generation,2);
      assert.equal(saved.history.filter(event=>event.operation==="回答").length,1);
    }
    const draft="  合成・案内を確認しました。  ";
    await box(retryKey).fill(draft);
    await page.route(network(retry),route=>route.fulfill({
      status:503,json:{detail:"合成の一時的な障害です。"},
    }),{times:1});
    await send(retryKey).press("Enter");
    await page.getByRole("alert").filter({hasText:"合成の一時的な障害です。"}).waitFor();
    assert.equal(await box(retryKey).inputValue(),draft,"[ticket-draft-on-retry] 送信できなかった回答を保持する");
    assert.ok(await box(retryKey).evaluate(el=>document.activeElement===el),"入力欄へ戻る");
    await capture("108-inquiry-reply-kept");
    await send(retryKey).press("Enter");
    await row(retryKey).getByText(draft.trim(),{exact:true}).waitFor();
    await focusedOutcome(retryKey,"スマートフォン幅で確定した回答の状態に戻る");
    await savedOnce(retryKey,draft.trim());

    const confirmed="合成・応答が切れても登録済みです。";
    await box(lostKey).fill(confirmed);
    await page.route(network(lost),async route=>{
      const response=await route.fetch();
      assert.equal(response.status(),200);
      await route.fulfill({status:504,json:{detail:"合成の通信途絶です。"}});
    },{times:1});
    await send(lostKey).press("Enter");
    await page.getByRole("status").filter({hasText:"一覧で回答の登録を確認しました。"}).waitFor();
    assert.equal(await send(lostKey).count(),0);
    await focusedOutcome(lostKey,"一覧で受付を確認した回答の状態に戻る");
    await capture("108-inquiry-acknowledged");
    await savedOnce(lostKey,confirmed);

    const previous="合成・交代前に入力したままの回答";
    await box(handoffKey).fill(previous);
    const incoming=await browser.newContext({locale:"ja-JP",viewport:{width:390,height:844}});
    try {
      await incoming.addInitScript(token=>localStorage.setItem("access",token),successor);
      const successorPage=await incoming.newPage();
      const sameCard=successorPage.locator('[data-ticket="'+handoffKey+'"]');
      const answer=sameCard.getByRole("button",{name:"回答を送る",exact:true});
      const handover=sameCard.getByRole("button",{name:"担当を引き継ぐ",exact:true});
      await successorPage.goto(page.url());
      await handover.waitFor();
      assert.equal(await answer.count(),0,"[inquiry-before-handoff-not-assigned]");
      const taken=await call(handoff,successor,{method:"POST",data:{action:"引継",expected:1}});
      assert.equal(taken.generation,2);
      await send(handoffKey).press("Enter");
      await page.getByRole("alert").filter({hasText:"別の操作が確定しました"}).waitFor();
      assert.equal(await box(handoffKey).count(),0,"最新の一覧では旧担当に入力欄を残さない");
      assert.equal(await send(handoffKey).count(),0);
      assert.equal(await row(handoffKey).getByRole("button",{name:"担当を引き継ぐ",exact:true}).count(),1);

      await successorPage.reload();
      await answer.waitFor();
      assert.equal(await sameCard.count(),1,"[inquiry-handoff-same-card]");
      assert.equal(await answer.count(),1,"[inquiry-handoff-new-assignee]");
      assert.equal(await sameCard.locator("#reply-"+handoffKey).inputValue(),"","[inquiry-handoff-no-old-draft]");
      assert.equal(await handover.count(),0);
    } finally {
      await incoming.close();
    }

    await page.setViewportSize({width:1280,height:900});
    const acknowledged="合成・一覧を再取得できなくても受け付けました。";
    await box(readKey).fill(acknowledged);
    await page.route(network("inquiry-threads"),route=>route.fulfill({
      status:503,json:{detail:"合成の一覧取得障害です。"},
    }),{times:1});
    let requests=0;
    page.on("request",req=>{
      if(req.method()==="POST" && new URL(req.url()).pathname==="/api/"+read) requests++;
    });
    await send(readKey).press("Enter");
    await page.getByRole("status").filter({hasText:"操作は受け付けました。一覧全体の再取得に失敗しました。"}).waitFor();
    await row(readKey).getByText(acknowledged,{exact:true}).waitFor();
    assert.equal(await send(readKey).count(),0);
    assert.equal(requests,1);
    await focusedOutcome(readKey,"PC幅で一覧の取得に失敗しても確定した回答の状態に戻る");
    await capture("108-inquiry-result-focus-desktop");
    await savedOnce(readKey,acknowledged);

    // 要求が保留中の追加入力は送信せず、完了後に保存と通知を一件ずつ確認する。
    const noticeIds = async ()=>(await call("messages",reporter)).items
      .filter(item=>item.kind==="問い合わせ回答").map(item=>item.id).sort();
    const beforeNotice = await noticeIds();
    const invalidSibling = "合成・別の回答欄の未保存値";
    const beforeInvalid = (await call("inquiry-threads",reporter)).find(item=>item.id===laterKey);
    const invalidWrites = [];
    const recordInvalid = req=>{
      if(req.method()==="POST" && new URL(req.url()).pathname.startsWith("/api/inquiry-threads/")) {
        invalidWrites.push(req);
      }
    };
    page.on("request",recordInvalid);
    await box(goneKey).fill(invalidSibling);
    const theme = page.getByLabel("表示モード");
    const originalTheme = await theme.inputValue(), viewport = page.viewportSize();
    try {
      for (const width of [390,1280]) {
        await page.setViewportSize({width,height:viewport.height});
        for (const mode of ["light","dark"]) {
          await theme.selectOption(mode);
          const reply = box(laterKey);
          const hint = row(laterKey).locator("#validation-for-reply-"+laterKey);
          const invalid = mode==="light" ? "" : "  ";
          await reply.fill(invalid);
          await send(laterKey).press("Enter");
          const label = "[inquiry-reply-field-error] "+width+" "+mode;
          assert.ok(await hint.isVisible(),label);
          assert.equal(await hint.textContent(),"回答を入力してください。",label);
          assert.equal(await reply.evaluate(el=>el.matches(":focus") &&
            el.nextElementSibling?.id===el.getAttribute("aria-describedby") &&
            el.nextElementSibling.getBoundingClientRect().top>=el.getBoundingClientRect().bottom),true,label);
          assert.equal(await reply.getAttribute("aria-invalid"),"true",label);
          assert.equal(await reply.inputValue(),invalid,label);
          assert.equal(await box(goneKey).inputValue(),invalidSibling,label);
          assert.deepEqual(invalidWrites,[],label);
          await capture("115-inquiry-empty-"+width+"-"+mode);
          const oversized = "あ".repeat(200)+"𠮷";
          await reply.fill("");
          await reply.focus();
          await page.keyboard.insertText(oversized);
          await send(laterKey).press("Enter");
          assert.equal(await reply.inputValue(),oversized,"[inquiry-answer-preserve-unicode]");
          assert.equal(await hint.textContent(),"200文字以内で入力してください。");
          assert.equal(await reply.evaluate(el=>el===document.activeElement),true);
          assert.deepEqual(invalidWrites,[],"[inquiry-answer-length-no-write]");
          if(guideCapture && width===1280 && mode==="light") await guideCapture(page,"100-inquiry-limit",reply);
          await reply.fill("合成・修正した回答");
          assert.equal(await hint.isVisible(),false,label);
          assert.equal(await reply.getAttribute("aria-invalid"),null,label);
          assert.equal(await reply.getAttribute("aria-describedby"),null,label);
          assert.deepEqual(invalidWrites,[],label);
        }
      }
    } finally {
      page.off("request",recordInvalid);
      await theme.selectOption(originalTheme);
      await page.setViewportSize(viewport);
    }
    assert.deepEqual(await noticeIds(),beforeNotice);
    assert.deepEqual((await call("inquiry-threads",reporter)).find(item=>item.id===laterKey),beforeInvalid);
    const answerPosts = [];
    const observeAnswer = req=>{
      if(req.method()==="POST" && new URL(req.url()).pathname==="/api/"+later) {
        answerPosts.push(req.postDataJSON());
      }
    };
    page.on("request",observeAnswer);
    const laterAnswer="あ".repeat(199)+"𠮷";
    await box(laterKey).fill("");
    await box(laterKey).focus();
    await page.keyboard.insertText(laterAnswer);
    assert.equal(await box(laterKey).inputValue(),laterAnswer,"[inquiry-answer-boundary-preserved]");
    let requestSeen, releaseResponse;
    const arrived=new Promise(resolve=>{requestSeen=resolve;});
    const waiting=new Promise(resolve=>{releaseResponse=resolve;});
    await page.route(network(later),async route=>{
      requestSeen();
      await waiting;
      await route.continue();
    },{times:1});
    await send(laterKey).press("Enter");
    await arrived;
    const history=page.getByRole("link",{name:"自分の履歴",exact:true});
    try {
      const sending = row(laterKey).getByRole("button",{name:/^回答を送る\s*…?$/});
      assert.ok(await sending.isDisabled(),"[inquiry-answer-pending-disabled]");
      assert.equal(await sending.getAttribute("aria-busy"),"true");
      const bounds = await sending.boundingBox();
      assert.ok(bounds);
      await page.mouse.dblclick(bounds.x+bounds.width/2,bounds.y+bounds.height/2);
      await sending.press("Enter");
      assert.deepEqual(answerPosts,[{action:"回答",expected:1,answer:laterAnswer}],"[inquiry-answer-single-post]");
      assert.deepEqual(await noticeIds(),beforeNotice,"[inquiry-answer-notice-before-commit]");
      const pendingRow = (await call("inquiry-threads",reporter)).find(item=>item.id===laterKey);
      assert.deepEqual([pendingRow.generation,pendingRow.status,pendingRow.answer],[1,"対応中",null]);
      await history.focus();
      assert.ok(await history.evaluate(el=>document.activeElement===el));
    } finally {
      releaseResponse();
    }
    await row(laterKey).getByText(laterAnswer,{exact:true}).waitFor();
    assert.ok(await history.evaluate(el=>document.activeElement===el),
      "[inquiry-no-focus-steal] 応答を待つ間に移動したフォーカスは奪わない");
    await savedOnce(laterKey,laterAnswer);
    assert.equal(answerPosts.length,1,"[inquiry-answer-no-late-resend]");
    page.off("request",observeAnswer);
    const afterNotice = await noticeIds();
    assert.deepEqual(afterNotice.filter(id=>beforeNotice.includes(id)),beforeNotice);
    const addedNotice = afterNotice.filter(id=>!beforeNotice.includes(id));
    assert.equal(addedNotice.length,1,"[inquiry-answer-single-notice]");
    assert.deepEqual(await noticeIds(),afterNotice,"[inquiry-answer-stable-notice]");
    const outside = await call("messages","editor-fixture");
    assert.equal(outside.items.filter(item=>addedNotice.includes(item.id)).length,0);

    const goneAnswer="合成・受付後に表示対象が変わりました。";
    await box(goneKey).fill(goneAnswer);
    await page.route(network("inquiry-threads"),async route=>{
      const response=await route.fetch();
      assert.equal(response.status(),200);
      const rows=await response.json();
      assert.equal(rows.find(value=>value.id===goneKey).answer,goneAnswer);
      await route.fulfill({response,json:rows.filter(value=>value.id!==goneKey)});
    },{times:1});
    await send(goneKey).press("Enter");
    await row(goneKey).waitFor({state:"detached"});
    const board=page.getByRole("heading",{name:"自分のタスク",exact:true});
    assert.ok(await board.evaluate(el=>document.activeElement===el),
      "[inquiry-visible-fallback] 対象が消えたらタスク一覧の見出しへ戻る");
    await savedOnce(goneKey,goneAnswer);
    captures.push(...await require("./inquiry_race108.cjs")(browser,portal,evidence));
    return captures;
  } finally {
    await context.close();
  }
};
