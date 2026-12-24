const assert = require("node:assert/strict");

// ACCESS-008: 同じ画面にほかの申請があっても、文書名で対象の表を探せること。
module.exports = async function accessStages(page,title) {
  const size = page.viewportSize();
  try {
    await page.setViewportSize({width:320,height:844});
    const table = page.getByRole("table",{name:title+"の閲覧承認状況",exact:true});
    assert.equal(await table.count(),1,"[access-table-name]");
    const headers = table.getByRole("columnheader");
    assert.deepEqual(await headers.allTextContents(),["順番","承認担当","状況","処理者"]);
    assert.deepEqual(await headers.evaluateAll(cells=>cells.map(cell=>cell.scope)),["col","col","col","col"]);
    const lines = await headers.evaluateAll(cells=>cells.map(cell=>{
      const range = new Range();
      range.selectNodeContents(cell);
      return range.getClientRects().length;
    }));
    assert.deepEqual(lines,[1,1,1,1],"[access-table-wrapping]");
    assert.ok(await table.evaluate(el=>el.parentElement.scrollWidth<=el.parentElement.clientWidth),
      "[access-table-width]");
  } finally {
    await page.setViewportSize(size);
  }
};

// ACCESS-014: 展開後の確定操作が画面下端に来ても、Tab で枠まで見えること。ここでは確定しない。
module.exports.openRevocation = async page=>{
  const size = page.viewportSize();
  const summary = page.getByText("閲覧承認の取消",{exact:true});
  const confirm = page.getByRole("button",{name:"取消を確定",exact:true});
  async function checkTab() {
    const bottom = await confirm.evaluate(el=>el.getBoundingClientRect().bottom);
    await page.setViewportSize({width:768,height:Math.ceil(bottom)});
    await page.keyboard.press("Tab");
    const observed = await confirm.evaluate(el=>{
      const r = el.getBoundingClientRect();
      const style = getComputedStyle(el);
      const ring = parseFloat(style.outlineWidth)+parseFloat(style.outlineOffset);
      return {focused:el.matches(":focus-visible"),ring,
        clearance:Math.min(r.top,r.left,innerHeight-r.bottom,innerWidth-r.right),
        hit:el.contains(document.elementFromPoint(r.left+r.width/2,r.top+r.height/2))};
    });
    assert.ok(observed.focused && observed.ring>0 && observed.clearance>=observed.ring && observed.hit,
      "[access-revocation-focus] "+JSON.stringify(observed));
    await page.keyboard.press("Shift+Tab");
    assert.ok(await summary.evaluate(el=>el.matches(":focus-visible")),"[access-revocation-back]");
  }
  try {
    await page.setViewportSize({width:768,height:844});
    assert.equal(await confirm.isVisible(),false);
    await summary.press("Enter");
    await checkTab();
    // Tab 時にブラウザーが余白を補わない場合も、同じ位置で確定せず往復できる。
    await confirm.evaluate(el=>el.style.scrollMargin="0px");
    try {
      await checkTab();
    } finally {
      await confirm.evaluate(el=>el.style.removeProperty("scroll-margin"));
    }
  } finally {
    await page.setViewportSize(size);
  }
};

// ACCESS-008: 承認担当が差戻し理由から判断を選んでも、隣の判断をフォーカス枠で隠さない。
module.exports.reviewFocus = async (page,title) => {
  const size=page.viewportSize(), theme=page.getByLabel("表示モード");
  const previous=await theme.inputValue();
  const panel=page.locator(".panel").filter({has:page.getByRole("heading",{name:title,exact:true})});
  const reason=panel.locator('input[id^="reason-"]');
  const approve=panel.getByRole("button",{name:"閲覧を承認",exact:true});
  const sendBack=panel.getByRole("button",{name:"閲覧を差し戻す",exact:true});
  const observed=target=>target.evaluate(el=>{
    const r=el.getBoundingClientRect(), css=getComputedStyle(el);
    return {left:r.left,right:r.right,
      ring:parseFloat(css.outlineWidth)+parseFloat(css.outlineOffset),
      clearance:Math.min(r.top,r.left,innerHeight-r.bottom,innerWidth-r.right),
      focused:el.matches(":focus-visible"),
      hit:el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))};
  });
  try {
    for(const width of [320,390,1280]){
      await page.setViewportSize({width,height:width===1280?800:640});
      for(const mode of ["light","dark"]){
        const label="[access-review-focus] "+width+"px "+mode;
        await theme.selectOption(mode);
        await page.locator("html[data-mode="+mode+"]").waitFor();
        await reason.press("Tab");
        const first=await observed(approve);
        await page.keyboard.press("Tab");
        const second=await observed(sendBack);
        for(const state of [first,second]){
          assert.ok(state.focused && state.hit && state.ring>0 && state.clearance>=state.ring,label);
        }
        assert.ok(second.left-first.right>=Math.max(first.ring,second.ring),
          label+" 隣の判断までフォーカス枠が重ならない");
        await page.keyboard.press("Shift+Tab");
        assert.ok(await approve.evaluate(el=>el.matches(":focus-visible")),label);
      }
    }
  } finally {
    await theme.selectOption(previous);
    await page.setViewportSize(size);
  }
};

// ACCESS-042: 閲覧の差戻し理由は任意。入力した場合は同じ申請に正規化して保持する。
module.exports.rejectionReason = async (browser, portal, guideCapture) => {
  assert.equal(new URL(portal).hostname, "127.0.0.1");
  const fixture = await browser.newContext();
  try {
    async function api(resource, actor, status, method = "GET", data) {
      const response = await fixture.request.fetch(new URL("api/" + resource, portal).href, {
        method, data, headers:{Authorization:"Bearer " + actor},
      });
      assert.equal(response.status(), status, resource);
      return response.json();
    }
    const audience = await api("groups", "browser-fixture", 201, "POST", {
      kind:"プロジェクト", name:"合成・閲覧差戻しの対象", leaders:["writer"], members:["reader","reviewer"],
    });
    const project = await api("groups", "browser-fixture", 201, "POST", {
      kind:"プロジェクト", name:"合成・閲覧差戻しの作成", leaders:["writer"], viewers:[audience.id],
    });
    const steps = ["person/reviewer"];
    for (const [width, theme, entered, sent, shown] of [
      [390, "dark", "  ", null, "理由の記入なし"],
      [1280, "light", " 根拠資料を確認してください。 ", "根拠資料を確認してください。", "根拠資料を確認してください。"],
    ]) {
      const title = "合成・閲覧差戻し理由 " + width;
      const doc = await api("documents", "editor-fixture", 201, "POST", {
        project:project.id, steps, access_steps:steps, viewers:[audience.id],
      });
      const resource = "documents/" + doc.id;
      const version = await api(resource + "/revisions", "editor-fixture", 201, "POST", {
        title, expected:doc.sequence, expected_route:steps, sections:[{heading:"資料",text:"合成データ。"}],
      });
      await api(resource + "/votes", "review-fixture", 200, "POST", {
        revision:version.draft, expected:version.sequence, accept:true,
      });
      const request = await api(resource + "/access-requests", "reader-fixture", 201, "POST");
      const target = "/api/access-requests/" + request.id + "/votes";
      const context = await browser.newContext({locale:"ja-JP",viewport:{width,height:844}});
      try {
        const page = await context.newPage();
        await page.addInitScript(token=>localStorage.setItem("access",token),"review-fixture");
        await page.goto(new URL("#/requests/" + request.id, portal).href);
        await page.getByLabel("表示モード").selectOption(theme);
        await page.locator("html[data-mode=" + theme + "]").waitFor();
        const panel = page.locator(".panel").filter({has:page.getByRole("heading",{name:title,exact:true})});
        const reason = panel.getByRole("textbox",{name:"差戻し理由",exact:true});
        assert.equal(await reason.getAttribute("maxlength"),null);
        assert.equal(await reason.getAttribute("data-max-characters"),"200","[access-return-reason-bound]");
        assert.equal(await reason.evaluate(input=>input.required),false);
        const received = [];
        const isVote = req=>req.method()==="POST" && new URL(req.url()).pathname===target;
        page.on("request", req=>{ if (isVote(req)) received.push(req.postDataJSON()); });
        const rejection = panel.getByRole("button",{name:"閲覧を差し戻す",exact:true});
        const hint = panel.locator("#validation-for-reason-" + request.id);
        const excessive = "資".repeat(201);
        await reason.focus();
        await page.keyboard.insertText(excessive);
        assert.equal(await reason.inputValue(),excessive);
        await rejection.press("Enter");
        await hint.waitFor({state:"visible"});
        assert.equal(await hint.innerText(),"200文字以内で入力してください。");
        assert.equal(await reason.getAttribute("aria-invalid"),"true");
        assert.equal(await reason.getAttribute("aria-describedby"),"validation-for-reason-" + request.id);
        assert.ok(await reason.evaluate(input=>input===document.activeElement));
        assert.equal(await reason.inputValue(),excessive);
        assert.deepEqual(received,[],"[access-return-reason-before-request]");
        if(guideCapture && width===1280) await guideCapture(page,"100-access-return-limit",reason);
        const pending = (await api("access-requests","reader-fixture",200)).find(item=>item.id===request.id);
        assert.deepEqual([pending.status,pending.generation],[request.status,request.generation]);
        await reason.fill(entered);
        const outcome = page.waitForResponse(response=>isVote(response.request()));
        await panel.getByRole("button",{name:"閲覧を差し戻す",exact:true}).press("Enter");
        const response = await outcome;
        assert.equal(response.status(),200);
        assert.deepEqual(received,[{expected:request.generation, accept:false, reason:sent}]);
        const saved = (await api("access-requests","reader-fixture",200)).find(item=>item.id===request.id);
        assert.ok(saved,"同じ申請が取得できる");
        assert.deepEqual([saved.status,saved.generation,saved.decision.reason],
          ["差戻し",request.generation+1,shown]);
      } finally {
        await context.close();
      }
    }
  } finally {
    await fixture.close();
  }
};
