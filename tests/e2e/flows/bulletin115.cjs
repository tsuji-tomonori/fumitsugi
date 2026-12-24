const assert = require("node:assert/strict");

module.exports = async function bulletinInputs(browser, portal, guideCapture) {
  assert.equal(new URL(portal).hostname, "127.0.0.1");
  const context = await browser.newContext({locale:"ja-JP",viewport:{width:390,height:844}});
  const owner = "browser-fixture", member = "reader-fixture", other = "editor-fixture";
  const groupName = "合成・周知フォーム確認用";
  const title = "合成・周知の入力と中止を確認";
  try {
    async function call(token, route, data) {
      const res = await context.request.fetch(new URL("api/"+route,portal).href,{
        method:data?"POST":"GET",data,headers:{Authorization:"Bearer "+token},
      });
      assert.ok(res.ok(),route);
      return res.json();
    }
    const group = await call(owner,"groups",{
      kind:"部署",name:groupName,leaders:["browser-user"],members:["reader"],
    });
    const notices = async actor => (await call(actor,"messages")).items.filter(row=>row.kind==="周知" && row.title===title);
    await context.addInitScript(({token,origin})=>{
        if(window.top===window && location.origin===origin) localStorage.setItem("access",token);
      },{token:owner,origin:new URL(portal).origin});
    const page = await context.newPage(), calls = [];
    const isBulletin = request => request.method()==="POST" && new URL(request.url()).pathname==="/api/bulletins";
    page.on("request",request=>{if(isBulletin(request))calls.push(request.postDataJSON());});
    const nextResponse = ()=>page.waitForResponse(response=>isBulletin(response.request()));
    const exactButton = name=>page.getByRole("button",{name,exact:true});
    await page.goto(portal);
    await page.getByRole("link",{name:"公開通知を開く",exact:true}).click();
    await page.getByRole("heading",{name:"公開通知",exact:true}).waitFor();
    const entry = page.locator("details").filter({has:page.getByText("部署・プロジェクトへ周知",{exact:true})});
    const open = async () => {
      const summary = entry.locator("summary");
      await summary.waitFor();
      if (!(await entry.evaluate(node=>node.open))) await summary.click();
      await page.locator("#bulletin-title").waitFor();
    };
    await open();
    const target = page.locator("#audience-id"), input = page.locator("#bulletin-title");
    assert.equal(await target.evaluate(el=>el.required),true);
    assert.equal(await input.evaluate(el=>el.required && el.dataset.maxCharacters==="200" && !el.hasAttribute("maxlength")),true);
    await target.selectOption(group.id);
    await input.fill("   ");
    await exactButton("対象と内容を確認").click();
    assert.equal(calls.length,0,"[bulletin-invalid-no-preview] 空白から確認通信を送らない");
    await page.locator("#bulletin-title[aria-invalid=true]:focus").waitFor();
    assert.equal((await notices(member)).length,0);
    async function preview() {
      await target.selectOption(group.id);
      await input.fill(title);
      const pending = nextResponse();
      await exactButton("対象と内容を確認").click();
      const result = await pending;
      assert.ok(result.ok());
      const body = await result.json();
      assert.deepEqual([body.kind,body.target,body.count,body.title,body.sent],["部署",groupName,2,title,false]);
      await exactButton("この対象へ送信").waitFor();
      return body;
    }
    await preview();
    await exactButton("送信せず戻る").click();
    await open();
    assert.equal(calls.length,1,"[bulletin-cancel-no-send] 確認を中止したときは送信しない");
    assert.equal((await notices(member)).length,0);
    const confirmed = await preview();
    assert.equal((await notices(member)).length,0);
    const recordedPreview = calls[1];
    assert.deepEqual({target:recordedPreview.target,title:recordedPreview.title},{target:group.id,title});
    assert.ok(recordedPreview.nonce && !Object.hasOwn(recordedPreview,"receipt"));
    const pending = nextResponse();
    await exactButton("この対象へ送信").evaluate(button=>{button.click();button.click();});
    const result = await pending;
    assert.ok(result.ok());
    assert.equal((await result.json()).sent,true);
    await page.getByText("対象者へ周知しました。",{exact:true}).waitFor();
    assert.deepEqual(calls.slice(2),[{...recordedPreview,receipt:confirmed.receipt}],"[bulletin-once] 同じ確認票と内容で送信は一度だけ");
    const accepted = await notices(member);
    assert.equal(accepted.length,1);
    assert.equal(accepted[0].read,false);
    assert.equal((await notices(other)).length,0);
    for (const n of [199,200,201]) {
      await open();
      await target.selectOption(group.id);
      const supplied = "あ".repeat(n-1)+"𠮷";
      const written = n===200 ? " "+supplied+" " : supplied;
      await input.fill("");
      await input.focus();
      await page.keyboard.insertText(written);
      assert.equal(await input.inputValue(),written,"[bulletin-codepoint-input] 入力で末尾の文字を切り落とさない");
      const before = calls.length;
      if(n===201) {
        await exactButton("対象と内容を確認").click();
        await page.getByText("200文字以内で入力してください。",{exact:true}).waitFor();
        await page.locator("#bulletin-title[aria-invalid=true]:focus").waitFor();
        assert.equal(await input.inputValue(),written);
        assert.equal(calls.length,before,"[bulletin-codepoint-limit] 201文字は確認通信を送らない");
        if(guideCapture) await guideCapture(page,"100-bulletin-limit",input);
      } else {
        const checked = nextResponse();
        await exactButton("対象と内容を確認").click();
        const response = await checked;
        assert.ok(response.ok());
        const receipt = await response.json();
        assert.equal(receipt.title,supplied);
        assert.equal(calls[before].title,supplied);
        assert.equal(receipt.sent,false);
        await exactButton("送信せず戻る").click();
        await open();
        assert.equal(calls.length,before+1);
      }
    }

  } finally {
    await context.close();
  }
};
