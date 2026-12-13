const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function taskBoardReturn(browser, portal, evidence) {
  assert.equal(new URL(portal).hostname, "127.0.0.1");
  const fixture = await browser.newContext();
  try {
    async function post(route, token, data) {
      const result = await fixture.request.post(new URL("api/" + route, portal).href, {
        data, headers: {Authorization: "Bearer " + token},
      });
      assert.equal(result.status(), 201, route);
      return result.json();
    }
    const project = await post("groups", "browser-fixture", {
      kind:"プロジェクト", name:"合成・タスク復帰", leaders:["writer"], members:["browser-user"],
    });
    const steps = ["person/browser-user"];
    const title = key => "合成・資料確認 " + String(key).padStart(2, "0");
    const ids = new Set();
    for (let n=0; n<18; n++) {
      const draft = await post("documents", "editor-fixture", {project:project.id, steps});
      const revision = await post("documents/"+draft.id+"/revisions", "editor-fixture", {
        title:title(n), expected:draft.sequence, expected_route:steps,
        sections:[{heading:"作業", text:"合成データの承認待ちを確認します。"}],
      });
      assert.ok(revision.draft);
      assert.ok(!revision.published);
      ids.add(draft.id);
    }

    const captures = [];
    for (const width of [390, 1280]) {
      const context = await browser.newContext({locale:"ja-JP",viewport:{width,height:width===390?844:900}});
      try {
        await context.addInitScript(token=>localStorage.setItem("access",token),"browser-fixture");
        const page = await context.newPage();
        const query = new URLSearchParams({board:"公開承認",pending:"1",p:"2"});
        const board = new URL("#/activity-history?"+query,portal).href;
        await page.goto(board);
        const entries = page.locator("[data-ticket]").getByRole("link",{name:/^合成・資料確認 /});
        await entries.first().waitFor();
        const key = await entries.last().getAttribute("href");
        assert.ok(ids.has(key.split("/").at(-1)));
        const sameTask = page.locator('a[href="'+key+'"]');
        assert.equal(await page.getByRole("navigation",{name:"タスクの絞り込み"}).
          getByRole("link",{name:/^公開承認（/}).count(),1);
        for (const mode of ["link", "history"]) {
          await sameTask.evaluate(node=>node.scrollIntoView({block:"center"}));
          await sameTask.focus();
          const previousY = await page.evaluate(()=>window.scrollY);
          assert.ok(previousY>0,"合成カードが表示位置の変更を検証できる長さである");
          await sameTask.press("Enter");
          const back = page.getByRole("link",{name:"タスク一覧へ戻る",exact:true});
          await back.waitFor();
          assert.equal(new URL(await back.getAttribute("href"),portal).href,board);
          if (mode==="link") await back.press("Enter");
          else await page.goBack();
          await sameTask.waitFor();
          assert.equal(page.url(),board,"種類・承認待ちの絞り込みと2ページ目を保つ");
          assert.ok(await sameTask.evaluate(node=>document.activeElement===node),"[board-return-focus] 開いた審査カードに戻る");
          assert.ok(Math.abs((await page.evaluate(()=>window.scrollY))-previousY)<=2,
            "[board-return-scroll] 開いた行のスクロール位置を戻す");
        }
        const category = page.getByRole("navigation",{name:"タスクの絞り込み"});
        const pagination = page.getByRole("navigation",{name:"タスクのページ"});
        const active = category.getByRole("link",{name:/^公開承認（/});
        assert.equal(await active.getAttribute("aria-current"),"page");
        assert.equal(await pagination.getByRole("link",{name:"2",exact:true}).getAttribute("aria-current"),"page");
        const before = Number((await active.innerText()).match(/（(\d+)）/)[1]);
        if (evidence) {
          const id = "108-board-return-"+(width===390?"mobile":"desktop");
          await mkdir(evidence,{recursive:true});
          await page.screenshot({path:join(evidence,id+".png"),animations:"disabled"});
          captures.push(id);
        }

        await sameTask.press("Enter");
        const vote = page.getByRole("button",{name:"この版を承認",exact:true});
        await vote.waitFor();
        const response = page.waitForResponse(result=>result.request().method()==="POST" &&
          new URL(result.url()).pathname==="/api/documents/"+key.split("/").at(-1)+"/votes");
        await vote.press("Enter");
        assert.equal((await response).status(),200);
        await page.waitForURL(board);
        await page.getByRole("heading",{name:"承認待ち",exact:true}).waitFor();
        assert.equal(await sameTask.count(),0,"処理済みのカードを承認待ち一覧に残さない");
        assert.equal(await active.innerText(),"公開承認（"+(before-1)+"）");
        assert.ok(await page.locator("article h1").evaluate(node=>{
          const {top,bottom}=node.getBoundingClientRect();
          return document.activeElement===node && top>=0 && bottom<=innerHeight;
        }), "[board-return-heading] 消えたカードの代わりに画面内の見出しを読む");

        const last = await pagination.getByRole("link").last().innerText();
        const next = new URLSearchParams(query);
        next.set("p", "99");
        const reopened = await context.newPage();
        await reopened.goto(new URL("#/activity-history?"+next,portal).href);
        next.set("p", last);
        const pages = reopened.getByRole("navigation",{name:"タスクのページ"});
        const current = pages.getByRole("link",{name:last,exact:true});
        await current.and(pages.locator('[aria-current="page"]')).waitFor();
        assert.equal(reopened.url(),new URL("#/activity-history?"+next,portal).href,
          "[board-page-url] 表示中の最終ページがURLと読み上げで一致する");
        await reopened.close();
      } finally {
        await context.close();
      }
    }
    return captures;
  } finally {
    await fixture.close();
  }
};
