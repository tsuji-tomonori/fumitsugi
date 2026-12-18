const assert = require("node:assert/strict");
const {createHash} = require("node:crypto");
const fs = require("node:fs/promises");
const path = require("node:path");

async function editorHistory(browser, origin, widths, hooks) {
  const observations=[];
  const digest=value=>createHash("sha256").update(value).digest("hex");
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture=await browser.newContext();
  try {
    const seed=async(endpoint,data)=>{
      const reply=await fixture.request.post(new URL("api/"+endpoint,origin).href,{
        headers:{Authorization:"Bearer browser-fixture"},data,
      });
      assert.equal(reply.status(),201,endpoint);
      return reply.json();
    };
    const project=await seed("groups",{kind:"プロジェクト",name:"整形履歴の合成スペース",leaders:["browser-user"]});
    const range="3営業日以内";
    const paragraph="確認🧾：帰着後"+range+"に精算します。";
    const cell="参照📎：承認後"+range+"を目安にする";
    const raw="\x60\x60\x60settings\noptions = []\n\x60\x60\x60";
    const text=paragraph+"\n\n|項目|期限|\n|:---|---:|\n|交通費|"+cell+"|\n\n"+raw;
    const sourceText="## 精算期限\n"+text;

    for(const width of widths){
      const touch=width!==1280;
      const actor=await browser.newContext({locale:"ja-JP",isMobile:touch,hasTouch:touch,
        viewport:{width,height:width===390?844:960}});
      try{
        const document=await seed("documents",{project:project.id});
        await seed("documents/"+document.id+"/revisions",{
          expected:document.sequence,title:"出張精算の整形履歴 "+width,
          sections:[{heading:"精算期限",text}],
        });
        const page=await actor.newPage();
        await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
        if (hooks) await hooks.prepare(actor,page);
        await page.goto(new URL("#/workspace/"+document.id,origin).href);
        const buttons=name=>page.getByRole("button",{name,exact:true});
        const activate=button=>touch?button.tap():button.click();
        const body=page.locator("#rich-body");
        const useCell=width===820;
        const edit=useCell?body.getByRole("textbox",{name:"表のセル 2",exact:true}):
          body.locator("p[data-rich-block=p]").first();
        const line=useCell?cell:paragraph;
        const source=page.locator("#body");
        const selection=()=>page.evaluate(()=>window.getSelection().toString());
        const capture=async stage=>{
          const dir=hooks ? undefined : process.env.FUMITSUGI_EDITOR_HISTORY_DIR;
          if(!dir)return;
          await fs.mkdir(dir,{recursive:true});
          await page.screenshot({path:path.join(dir,width+"-"+stage+".png"),fullPage:true,animations:"disabled"});
        };
        await activate(buttons("整形編集"));
        if (touch) await edit.tap({position:{x:12,y:10}});
        else await edit.click();
        assert.equal(await edit.evaluate(el=>document.activeElement===el),true);
        assert.ok(await page.evaluate(value=>innerWidth===value && document.documentElement.scrollWidth<=value,width));
        await page.keyboard.press("Home");
        for(const _ of line.split(range)[0]) await page.keyboard.press("ArrowRight");
        for(const _ of range) await page.keyboard.press("Shift+ArrowRight");
        assert.equal(await selection(),range);
        assert.equal(await source.inputValue(),sourceText);
        await capture("01-selected");

        if (!touch) {
          const bold=page.locator("#rich-selection button").first();
          await page.keyboard.press("Alt+F10");
          assert.ok(await bold.evaluate(el=>document.activeElement===el),
            "[selection-toolbar-keyboard] Alt+F10で選択中の文字の書式にフォーカスする");
          await page.keyboard.press("Escape");
          assert.ok(await edit.evaluate(el=>document.activeElement===el),
            "[selection-toolbar-escape] Escapeで本文にフォーカスを戻す");
          assert.equal(await selection(),range,"選択した文字を保つ");
          assert.equal(await source.inputValue(),sourceText,"Escapeでは本文を書き換えない");
          await page.keyboard.press("Alt+F10");
          await page.keyboard.press("Enter");
        } else {
          await activate(buttons("太字"));
        }
        await activate(buttons("マーカー"));
        let formatted=await source.inputValue();
        const style=line.replace(range,"**=="+range+"==**");
        const alternative=line.replace(range,"==**"+range+"**==");
        assert.ok([style,alternative].some(value=>sourceText.replace(line,value)===formatted));
        assert.equal(await selection(),range);
        await capture("02-formatted");

        await activate(buttons("元に戻す"));
        assert.equal(await source.inputValue(),sourceText.replace(line,line.replace(range,"**"+range+"**")));
        await capture("03-undo");
        assert.equal(await selection(),range,width+"px: 書式を取り消しても編集中の文字範囲を保つ");
        assert.equal(await edit.evaluate(el=>document.activeElement===el),true);
        await buttons("マーカー").waitFor();

        await activate(buttons("やり直す"));
        assert.equal(await source.inputValue(),formatted);
        assert.equal(await selection(),range);
        assert.equal(await edit.evaluate(el=>document.activeElement===el),true);
        await capture("04-redo");

        if (useCell) {
          const writes=[];
          const observe=request=>{
            const url=new URL(request.url());
            if(url.origin===new URL(origin).origin && url.pathname.endsWith("/personal-draft")
              && request.method()==="PUT") writes.push(request);
          };
          const session=await actor.newCDPSession(page);
          page.on("request",observe);
          try {
            await edit.evaluate(element=>{
              const selection=window.getSelection();
              selection.selectAllChildren(element);
              selection.collapseToEnd();
            });
            const reading="ようかくにん";
            await session.send("Input.imeSetComposition",{
              text:reading,selectionStart:reading.length,selectionEnd:reading.length
            });
            assert.ok((await edit.innerText()).endsWith(reading));
            assert.equal(await source.inputValue(),formatted,"変換中の読みはMarkdownに反映しない");
            assert.deepEqual(writes,[]);
            const confirmed="（要確認）";
            await session.send("Input.insertText",{text:confirmed});
            formatted=formatted.replace("を目安にする","を目安にする"+confirmed);
            await page.waitForFunction(value=>document.querySelector("#body").value===value,formatted);
            assert.equal(await edit.locator("mark strong,strong mark").innerText(),range);
            assert.deepEqual(writes,[],"変換確定では下書き保存を送らない");
          } finally {
            page.off("request",observe);
            await session.detach();
          }
        }

        await activate(buttons("Markdown原文"));
        assert.equal(await source.inputValue(),formatted);
        await capture("05-markdown");
        await activate(buttons("整形編集"));
        const both=edit.locator("mark strong,strong mark");
        assert.equal(await both.innerText(),range);
        const saved=page.waitForResponse(r=>r.request().method()==="PUT"&&/\/personal-draft$/.test(r.url()));
        await activate(buttons("下書きを保存"));
        const response=await saved;
        assert.ok(response.ok());
        assert.equal(response.request().postDataJSON().text,formatted);
        await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
        if (hooks) await hooks.checkpoint("saved",page);
        await page.reload();
        await activate(buttons("自分の作業を読み込む"));
        await activate(buttons("整形編集"));
        assert.equal(await both.innerText(),range);
        const restored=await source.inputValue();
        assert.equal(restored,formatted);
        assert.equal(await body.locator("pre").innerText(),raw);
        await capture("06-reloaded");
        if (hooks) {
          await hooks.checkpoint("restored",page);
          observations.push({viewport:width, status:response.status(),
            formatted_sha256:digest(formatted), restored_sha256:digest(restored)});
        }
      }finally{await actor.close();}
    }
    return observations;
  }finally{await fixture.close();}
}

module.exports = (browser, origin) => editorHistory(browser,origin,[1280,820,390]);
module.exports.measureDesktop = (browser, origin, hooks) => editorHistory(browser,origin,[1280],hooks);
