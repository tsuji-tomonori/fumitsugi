const assert = require("node:assert/strict");

// KNOW-006: 質問例は入力の補助であり、狭い画面でも明示的な送信だけを実行する。
module.exports = async function questionExample(browser, origin) {
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  for (const width of [320,390,820]) {
    const context = await browser.newContext({
      locale:"ja-JP",isMobile:true,hasTouch:true,viewport:{width,height:844},
    });
    try {
      const page = await context.newPage();
      await page.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
      await page.goto(new URL("#/questions",origin).href);
      const question = page.getByRole("textbox",{name:"公開文書への質問",exact:true});
      const sample = page.getByRole("button",{name:"質問例を入力",exact:true});
      const ask = page.getByRole("button",{name:/^根拠を調べる(?:…)?$/});
      const requests = [];
      const answer = request => new URL(request.url()).pathname==="/api/answers";
      let earlyRequest;
      const early = new Promise(resolve=>{earlyRequest=resolve;});
      let submitting = false;
      page.on("request",request=>{
        if (!answer(request)) return;
        requests.push(request.postDataJSON());
        if (!submitting) earlyRequest();
      });
      const example = "復旧の手順を教えてください";
      const edited = example+"。窓口も教えてください";
      let release;
      const pause = new Promise(resolve=>{release=resolve;});
      await page.route("**/api/answers",async route=>{
        await pause;
        await route.fulfill({status:504,json:{detail:"回答が時間内に届きませんでした。もう一度お試しください。"}});
      },{times:1});
      try {
        await sample.tap();
        await Promise.race([early,
          page.waitForFunction(example=>document.querySelector("#question")?.value===example,example)]);
        assert.deepEqual(requests,[],"[question-example-no-send] "+width);
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
        await question.fill(edited);
        submitting = true;
        await ask.tap();
        await page.waitForFunction(()=>document.querySelector('button[aria-busy="true"]:disabled'));
        assert.equal(await ask.isDisabled(),true,"[question-example-pending] "+width);
        await ask.evaluate(el=>{el.click();el.click();});
        const failed = page.waitForResponse(r=>answer(r.request())&&r.status()===504);
        release();
        await failed;
        await page.getByRole("alert").filter({hasText:"回答が時間内に届きませんでした。"}).waitFor();
        assert.equal(await question.inputValue(),edited,"[question-example-keep-input] "+width);
        assert.equal(await ask.isEnabled(),true);
        assert.equal(await ask.getAttribute("aria-busy"),null);
        assert.deepEqual(requests,[{query:edited}]);
        const retried = page.waitForResponse(r=>answer(r.request()));
        await ask.tap();
        assert.equal((await retried).status(),200);
        await page.getByRole("heading",{name:/^(回答|根拠不足)$/}).waitFor();
        assert.deepEqual(requests,[{query:edited},{query:edited}],"[question-example-retry-once] "+width);
      } finally {
        release();
      }
    } finally {
      await context.close();
    }
  }
};
