const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function inquiryRace(browser, portal, evidence) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const captures = [];
  const fixture = await browser.newContext();
  const reporter = "reader-fixture";
  const operators = [
    {token:"review-fixture",subject:"reviewer"},
    {token:"browser-fixture",subject:"browser-user"},
  ];
  const board = new URL("#/activity-history?"+new URLSearchParams({board:"問い合わせ"}),portal).href;
  const api = async (token, path, status=200, data, headers={}, method=data===undefined?"GET":"POST") => {
    const response = await fixture.request.fetch(new URL("api/"+path,portal).href,{
      method,data,headers:{...headers,Authorization:"Bearer "+token},
    });
    assert.equal(response.status(),status,path);
    return response.json();
  };
  const read = async (token,key) => (await api(token,"inquiry-threads")).find(row=>row.id===key);
  async function open(actor,width,key) {
    const context = await browser.newContext({locale:"ja-JP",viewport:{width,height:width===390?844:900}});
    await context.addInitScript(token=>localStorage.setItem("access",token),actor.token);
    const page = await context.newPage();
    await page.goto(board);
    const card = page.locator('[data-ticket="'+key+'"]');
    await card.waitFor();
    return {...actor,context,page,card};
  }
  const button = (actor,name) => actor.card.getByRole("button",{name,exact:true});
  async function assertCount(actor) {
    const expected = (await api(actor.token,"inquiry-threads")).length;
    const tabs = actor.page.getByRole("navigation",{name:"タスクの絞り込み"});
    await tabs.getByRole("link",{name:"問い合わせ（"+expected+"）",exact:true}).waitFor();
    assert.equal(await tabs.getByRole("link",{name:"問い合わせ（"+expected+"）",exact:true}).getAttribute("aria-current"),"page");
    assert.equal(actor.page.url(),board,"[inquiry-race-filter] 競合後も同じ絞り込み");
    assert.ok(await actor.page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  }
  async function capture(actor,id) {
    if (!evidence) return;
    assert.doesNotMatch(await actor.page.locator("body").innerText(),
      /(?:browser|reader|review|login)-fixture|[\w.+-]+@[\w.-]+\.[a-z]{2,}|Bearer\s+\S+/i);
    await mkdir(evidence,{recursive:true});
    await actor.card.scrollIntoViewIfNeeded();
    await actor.page.screenshot({path:join(evidence,id+".png"),animations:"disabled"});
    captures.push(id);
  }
  // 双方が同じ世代を取得した実画面から、両方のPOSTが来るまで待って通信を解放する。
  // 応答を差し替えず、実APIの成功・競合結果を使う。
  async function race(path, contenders, expected, firstAction) {
    const endpoint = "/api/"+path;
    const matches = req=>req.method()==="POST" && new URL(req.url()).pathname===endpoint;
    let synchronized, arrived=0;
    const release = [];
    const gates = contenders.map((_,index)=>new Promise(resolve=>{release[index]=resolve;}));
    const both = new Promise(resolve=>{synchronized=resolve;});
    const observed = [];
    const routes = [];
    const response = contenders.map(({actor})=>actor.page.waitForResponse(reply=>matches(reply.request())));
    for (const [index,{actor}] of contenders.entries()) {
      const intercept = async route => {
        observed.push({subject:actor.subject,data:route.request().postDataJSON()});
        if (++arrived===contenders.length) synchronized();
        await gates[index];
        await route.continue();
      };
      const matcher = "**"+endpoint;
      await actor.page.route(matcher,intercept,{times:1});
      routes.push({actor,matcher,intercept});
    }
    let timer;
    try {
      await Promise.all(contenders.map(({actor,label})=>button(actor,label).press("Enter")));
      await Promise.race([both,new Promise((_,reject)=>{timer=setTimeout(()=>reject(new Error("両方の実画面送信を待てませんでした")),10000);})]);
      assert.equal(observed.length,2);
      assert.deepEqual(observed.map(row=>row.data.expected),[expected,expected],"[inquiry-race-same-generation]");
      for (const {actor,action} of contenders) {
        assert.equal(observed.find(row=>row.subject===actor.subject).data.action,action);
      }
      if (firstAction) {
        const first = contenders.findIndex(row=>row.action===firstAction);
        assert.ok(first>=0);
        // もう一つの画面も送信済みのまま保持し、逆の到達順も必ず検査する。
        release[first]();
        assert.equal((await response[first]).status(),200);
      }
    } finally {
      clearTimeout(timer);
      for (const unblock of release) unblock();
    }
    const replies = await Promise.all(response);
    for (const {actor,matcher,intercept} of routes) await actor.page.unroute(matcher,intercept);
    assert.deepEqual(replies.map(reply=>reply.status()).sort(),[200,409],"[inquiry-race-single-commit] 実APIは一方の操作だけを確定する");
    const success = replies.findIndex(reply=>reply.status()===200);
    const committed = await replies[success].json();
    await contenders[1-success].actor.page.getByRole("alert").filter({
      hasText:/別の操作が確定しました|同時に更新されました/,
    }).waitFor();
    assert.equal(committed.generation,expected+1);
    return {winner:contenders[success].actor,loser:contenders[1-success].actor,committed};
  }
  const notices = async () => (await api(reporter,"messages")).items.filter(row=>row.kind==="問い合わせ回答").map(row=>row.id).sort();

  try {
    let previousHandoff;
    for (const width of [390,1280]) {
      const answer = await api(reporter,"answers",200,{query:"合成・担当の競合 "+width});
      const receipt = await api(reporter,"activity/"+answer.request_id+"/inquiries",200,undefined,{"X-Fumitsugi-Answer":answer.inquiry_proof},"POST");
      const key = receipt.id, path = "inquiry-threads/"+key;
      const roles = [];
      try {
        for (const actor of operators) roles.push(await open(actor,width,key));
        const atStart = await read(reporter,key);
        assert.deepEqual([atStart.status,atStart.generation,atStart.assignee],["受付",0,null]);
        const first = await race(path,roles.map(actor=>({actor,label:"担当する",action:"引受"})),0);
        async function assigned(current,other,generation) {
          await button(current,"回答を送る").waitFor();
          await button(other,"担当を引き継ぐ").waitFor();
          for (const actor of roles) {
            assert.match(await actor.card.innerText(),new RegExp("申請者\\s+reader\\s+担当\\s+"+current.subject));
            assert.equal(await button(actor,"担当する").count(),0);
            assert.equal(await button(actor,"回答を送る").count(),actor===current?1:0);
            await assertCount(actor);
          }
          const who = await read(reporter,key);
          assert.deepEqual([who.assignee,who.generation,who.status],[current.subject,generation,"対応中"]);
          return who;
        }
        const {winner:owner,loser:challenger} = first;
        const taken = await assigned(owner,challenger,1);
        assert.deepEqual(taken.history.map(event=>event.operation),["受付","引受"]);
        await capture(challenger,"108-inquiry-conflict-"+width);
        // 同じ現行世代を知っていても申請者・無関係な執筆者には担当を変更する権限がない。
        await api("editor-fixture",path,404,{action:"引継",expected:1});
        await api(reporter,path,403,{action:"引継",expected:1});
        assert.deepEqual(await read(reporter,key),taken);
        const oldAnswer = "合成・交代の競合前に送った回答 "+width;
        const beforeNotice = await notices();
        await owner.card.locator("#reply-"+key).fill(oldAnswer);
        const second = await race(path,[
          {actor:owner,label:"回答を送る",action:"回答"},
          {actor:challenger,label:"担当を引き継ぐ",action:"引継"},
        ],1,width===1280?(previousHandoff?"回答":"引継"):undefined);
        const wonHandoff = second.winner===challenger;
        if (width===390) previousHandoff = wonHandoff;
        else assert.notEqual(wonHandoff,previousHandoff,"[inquiry-race-both-orders] 回答と担当交代の両方の到達順を検査");
        console.log("問い合わせ同世代競合 "+width+"px: 引受=200/409, "+
          (wonHandoff?"引継=200・回答=409":"回答=200・引継=409"));
        const finalAnswer = wonHandoff?"合成・交代後の担当が確認した回答 "+width:oldAnswer;
        const finalOperator = second.winner;
        if (wonHandoff) {
          const changed = await assigned(challenger,owner,2);
          assert.deepEqual(changed.history.map(event=>event.operation),["受付","引受","引継"]);
          assert.equal(changed.answer,null);
          assert.deepEqual(await notices(),beforeNotice);
          assert.equal(await owner.card.locator("#reply-"+key).count(),0,"[inquiry-race-no-former-answer] 旧担当に回答欄を残さない");
          const newField = challenger.card.locator("#reply-"+key);
          assert.equal(await newField.inputValue(),"","旧担当の未確定の回答を引き継がない");
          await newField.fill(finalAnswer);
          const posted = challenger.page.waitForResponse(reply=>reply.request().method()==="POST" &&
            new URL(reply.url()).pathname==="/api/"+path);
          await button(challenger,"回答を送る").press("Enter");
          assert.equal((await posted).status(),200);
        }
        const expectedGeneration = wonHandoff ? 3 : 2;
        const completed = await read(reporter,key);
        assert.deepEqual([completed.assignee,completed.generation,completed.status,completed.answer],
          [finalOperator.subject,expectedGeneration,"回答済み",finalAnswer]);
        assert.deepEqual(completed.history.map(event=>event.operation),
          wonHandoff?["受付","引受","引継","回答"]:["受付","引受","回答"]);
        assert.ok(completed.history.some(event=>event.operation==="回答" && event.actor===finalOperator.subject));
        const afterNotice = await notices();
        assert.equal(afterNotice.filter(id=>!beforeNotice.includes(id)).length,1);
        for (const actor of roles) {
          // 別担当の正規の回答が後で確定した場合は、現在の一覧を明示的に取得し直す。
          if (wonHandoff && actor===owner) await actor.page.reload();
          await actor.card.getByRole("heading",{name:"問い合わせ ・ 回答済み",exact:true}).waitFor();
          assert.equal(await button(actor,"回答を送る").count(),0);
          assert.equal(await button(actor,"担当を引き継ぐ").count(),0);
          if (actor===finalOperator) await actor.card.getByText(finalAnswer,{exact:true}).waitFor();
          else assert.equal(await actor.card.getByText(finalAnswer,{exact:true}).count(),0,"回答は現在の担当に限定する");
          await assertCount(actor);
        }
        await capture(finalOperator,"108-inquiry-race-"+width);
        const requester = await open({token:reporter,subject:"reader"},width,key);
        try {
          await requester.card.getByText(finalAnswer,{exact:true}).waitFor();
          const posted = requester.page.waitForResponse(reply=>reply.request().method()==="POST" &&
            new URL(reply.url()).pathname==="/api/"+path);
          await button(requester,"回答を確認して完了").press("Enter");
          assert.equal((await posted).status(),200);
          await requester.card.getByRole("heading",{name:"問い合わせ ・ 完了",exact:true}).waitFor();
          assert.equal(await button(requester,"回答を確認して完了").count(),0);
          assert.equal((await read(reporter,key)).generation,expectedGeneration+1);
          assert.deepEqual(await notices(),beforeNotice);
          await assertCount(requester);
        } finally {
          await requester.context.close();
        }
      } finally {
        await Promise.all(roles.map(actor=>actor.context.close()));
      }
    }
    return captures;
  } finally {
    await fixture.close();
  }
};

if(require.main===module) (async()=>{
  const browser=await require("playwright").chromium.launch();
  try {
    await module.exports(browser,"http://127.0.0.1:"+process.env.FUMITSUGI_TEST_PORT+"/",process.env.FUMITSUGI_BOARD_EVIDENCE_DIR);
  } finally {
    await browser.close();
  }
})().catch(error=>{console.error(error);process.exitCode=1;});
