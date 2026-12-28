const coverage=require("./native_coverage.cjs");
const assert = require("node:assert/strict");

module.exports=async function nativeGrid189(browser, origin, width, external, errors,capture=async()=>{}) {
  const mobile=width!==1280;
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?844:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const headers={Authorization:"Bearer browser-fixture"};
    async function api(path,method="GET",data){
      const result=await context.request.fetch(origin+"api/"+path,{method,headers,data});
      assert.ok(result.ok(),path+" "+result.status()+" "+await result.text());
      return result.json();
    }
    const project=await api("groups","POST",{name:"表計算189 "+width,kind:"プロジェクト",leaders:["browser-user"]});
    const doc=await api("documents","POST",{project:project.id});
    const id=doc.id+"/grid";
    const table={id,name:"編集する表",sheets:[{id:"sheet",name:"明細",rows:[{id:"r1"},{id:"r2"},{id:"r3"}],
      columns:[{id:"c1"},{id:"c2"},{id:"c3"},{id:"c4"}],cells:[
        {row:"r1",column:"c1",input:{kind:"text",value:"001"}},
        {row:"r2",column:"c2",input:{kind:"text",value:"旧入力"}},
      ]}]};
    const text="前文\n<!--表計算:"+id+"-->\n後文";
    const published=await api("documents/"+doc.id+"/revisions","POST",{title:"表計算189 "+width,expected:doc.sequence,
      sections:[{heading:"明細",text}],spreadsheet:{format_version:1,document:doc.id,tables:[table],placements:[{section:1,table:id}]}});
    const page=await context.newPage();
    page.on("pageerror",error=>{errors.push(error.message); console.error(width,error.message)});
    page.on("console",message=>{if(message.type()==="error")console.error(width,message.text())});
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    const button=name=>page.getByRole("button",{name,exact:true});
    const body=page.locator("#body");
    await body.waitFor({timeout:60000});
    const before=await body.inputValue();
    assert.equal(before,"## 明細\n"+text);
    // In-body editing uses the same table and cell IDs, never a dialog or Markdown substitution.
    await button("整形編集").click();
    const inline=page.locator('#rich-body [data-inline-table][data-inline-row="0"][data-inline-column="0"]');
    const inlineInput=inline.locator("textarea");
    await inline.getByRole("button").click();
    assert.equal(await page.locator("#native-grid-dialog").evaluate(el=>el.open),false);
    assert.equal(await inlineInput.inputValue(),"001");
    await inlineInput.fill("変更するが取消");
    await inline.getByRole("button",{name:"A1 セル入力を取消"}).click();
    assert.equal(await inline.getByRole("button").innerText(),"001");
    const second=page.locator('#rich-body [data-inline-table][data-inline-row="0"][data-inline-column="1"]');
    await second.getByRole("button").click();
    const secondInput=second.locator("textarea");
    if(width!==390){
      const ime=await context.newCDPSession(page);
      await secondInput.evaluate(el=>{window.inlineIme=[];for(const type of ["compositionstart","compositionend","keydown"])el.addEventListener(type,e=>window.inlineIme.push({type:e.type,trusted:e.isTrusted,composing:e.isComposing,key:e.key}));});
      await ime.send("Input.imeSetComposition",{text:"表内",selectionStart:2,selectionEnd:2});
      await ime.send("Input.dispatchKeyEvent",{type:"keyDown",key:"Enter",code:"Enter",windowsVirtualKeyCode:13});
      await ime.send("Input.dispatchKeyEvent",{type:"keyUp",key:"Enter",code:"Enter",windowsVirtualKeyCode:13});
      assert.ok(await secondInput.isVisible());
      if(!await page.evaluate(()=>window.inlineIme.some(e=>e.type==="compositionend")))await ime.send("Input.insertText",{text:"表内"});
      await page.waitForFunction(()=>window.inlineIme.some(e=>e.type==="compositionend"),{},{timeout:3000});
      assert.ok(await page.evaluate(()=>window.inlineIme.some(e=>e.type==="compositionstart"&&e.trusted)&&window.inlineIme.some(e=>e.type==="keydown"&&e.key==="Enter"&&e.trusted&&e.composing)));
      await ime.detach();
      assert.equal(await secondInput.inputValue(),"表内");
    }else{
      await secondInput.fill("表内");
    }
    await secondInput.press("Alt+Enter");
    await page.keyboard.insertText("=1+2");
    // 未確定入力は他モードや保存によって消えない。API書込みもない。
    await button("Markdown原文").click();
    assert.ok(await secondInput.isVisible());
    let premature=0;
    const observe=req=>{if(req.url().endsWith("/personal-draft")&&req.method()==="PUT")premature++};
    page.on("request",observe);
    await button("下書きを保存").click();
    await page.waitForTimeout(300);
    assert.equal(premature,0);
    page.off("request",observe);
    assert.equal(await secondInput.inputValue(),"表内\n=1+2");
    await second.locator("select").selectOption("number");
    await second.getByRole("button",{name:"B1 セル入力を確定"}).click();
    assert.ok(await secondInput.isVisible(),"不正な数値は消去しない");
    await second.locator("select").selectOption("text");
    await secondInput.press("Enter");
    assert.equal(await second.getByRole("button").innerText(),"表内\n=1+2");
    assert.equal(await page.locator('[data-inline-row="1"][data-inline-column="1"] button').evaluate(el=>document.activeElement===el),true);
    assert.equal(await body.inputValue(),before);
    assert.match(await page.locator("[data-inline-selection]").innerText(),/B2/);
    await button("表を拡大表示").click();
    assert.equal(await page.locator("#native-grid-dialog").evaluate(el=>el.open&&el.classList.contains("native-grid-expanded")),true);
    assert.match(await page.locator("#grid-message").innerText(),/B2/);
    await button("表の編集を取消").click();
    assert.equal(await page.locator('[data-inline-row="1"][data-inline-column="1"] button').evaluate(el=>document.activeElement===el),true);
    assert.equal(await page.locator('[data-inline-row="1"][data-inline-column="1"]').getAttribute("aria-selected"),"true");
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true);
    const beforeDirty=await page.locator("#native-book").inputValue(),dirtyWrites=[];
    const observeDirty=r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))dirtyWrites.push(r.url())};
    page.on("request",observeDirty);
    await button("表を拡大表示").click();await button("セルを編集").click();
    const uncommitted=page.locator("#grid-value");await uncommitted.fill("未確定の入力");
    page.once("dialog",prompt=>{assert.match(prompt.message(),/未保存の表編集/);return prompt.dismiss()});
    await button("表の編集を取消").click();assert.equal(await uncommitted.isVisible(),true);assert.equal(await uncommitted.inputValue(),"未確定の入力","[grid-cell-discard-kept]");
    page.once("dialog",prompt=>{assert.match(prompt.message(),/未保存の表編集/);return prompt.accept()});
    await button("表の編集を取消").click();assert.equal(await page.locator("#native-grid-dialog").isVisible(),false);
    assert.equal(await page.locator("#native-book").inputValue(),beforeDirty);assert.deepEqual(dirtyWrites,[]);page.off("request",observeDirty);
    assert.equal(await page.locator('[data-inline-row="1"][data-inline-column="1"] button').evaluate(el=>document.activeElement===el),true);
    await button("Markdown原文").click();
    await body.evaluate(el=>el.setSelectionRange(4,7));
    await page.locator("#native-tools summary").click();
    await button("表計算を編集").scrollIntoViewIfNeeded();
    const documentScroll=await page.evaluate(()=>window.scrollY);
    await button("表計算を編集").click();
    const dialog=page.locator("#native-grid-dialog");
    const grid=page.locator("#grid-scroll");
    await dialog.waitFor();
    const cell=(r,c)=>grid.locator(`[data-grid-row="${r}"][data-grid-column="${c}"]`);
    const select=async(r,c)=>mobile?cell(r,c).tap():cell(r,c).click();

    if(width===1280||width===320){
      // 行列の入力誤りと表示境界では、選択・値・寸法・固定を変更せず通信もしない。
      const mutations=[];
      const observe=r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))mutations.push(r.url())};
      const draftBefore=await api("documents/"+doc.id+"/personal-draft");
      const originalBefore=await api("documents/"+doc.id);
      const bookBefore=await page.locator("#native-book").inputValue();
      const snapshot=()=>grid.locator('[role=gridcell]').evaluateAll(cells=>cells.map(c=>[
        c.dataset.gridRow,c.dataset.gridColumn,c.textContent,c.style.width,c.style.height,c.style.position,c.getAttribute("tabindex"),c.getAttribute("aria-selected")
      ]));
      const message=page.locator("#grid-message");
      const undo=button("行列・セルの操作を元に戻す"),redo=button("表計算の操作をやり直す");
      const extend=async(r,c)=>{
        await button("タッチ範囲の終点を選択").click();
        await select(r,c);
      };
      const reject=async(action,expected)=>{
        const prior=await snapshot();
        await action();
        assert.match(await message.innerText(),expected);
        assert.deepEqual(await snapshot(),prior);
      };
      page.on("request",observe);
      await reject(()=>undo.click(),/戻せる操作がありません/);
      await reject(()=>redo.click(),/やり直せる操作がありません/);
      for(const [axis,label,last] of [["row","行",2],["column","列",3]]){
        const coord=i=>axis==="row"?[i,0]:[0,i];
        const summary=dialog.getByText(label+"の操作",{exact:true});
        await summary.click();
        const size=page.locator("#grid-size-"+axis),fixed=page.locator("#grid-frozen-"+axis);
        const sizeOriginal=await size.inputValue(),fixedOriginal=await fixed.inputValue();
        await select(...coord(0));
        let prior=await snapshot();
        await button(label+"を前へ移動").click();
        assert.deepEqual(await snapshot(),prior);
        await select(...coord(last));
        prior=await snapshot();
        await button(label+"を後へ移動").click();
        assert.deepEqual(await snapshot(),prior);
        await reject(()=>undo.click(),/戻せる操作がありません/);
        await select(...coord(0));await extend(...coord(last));
        assert.match(await message.innerText(),axis==="row"?/A1:A3/:/A1:D1/);
        await reject(()=>button(label+"を非表示").click(),/表示する行列を一つ以上残してください/);
        await reject(async()=>{
          page.once("dialog",prompt=>{assert.match(prompt.message(),/行列と値を削除/);return prompt.accept()});
          await button(label+"を削除").click();
        },/表示する行列を一つ以上残してください/);
        await select(...coord(0));
        // 1行/列を隠した状態で「残り全表示」を消すことも拒否する。
        const visibleBefore=await snapshot();
        await button(label+"を非表示").click();
        assert.equal(await cell(...coord(0)).count(),0);
        await select(...coord(1));await extend(...coord(last));
        await reject(()=>button(label+"を非表示").click(),/表示する行列を一つ以上残してください/);
        await reject(async()=>{
          page.once("dialog",prompt=>prompt.accept());
          await button(label+"を削除").click();
        },/表示する行列を一つ以上残してください/);
        await undo.click();
        assert.deepEqual(await snapshot(),visibleBefore);
        await redo.click();
        assert.equal(await cell(...coord(0)).count(),0);
        await undo.click();
        assert.deepEqual(await snapshot(),visibleBefore);
        for(const [box,action,values,error] of [
          [size,button(label+"の寸法を設定"),["0","2001","1.5"],/寸法は1〜2000pxです/],
          [fixed,button(label+"の固定を設定"),["-1",String(last+2),"1.5"],/固定する行列数を確認してください/]
        ]){
          for(const value of values){
            await box.fill(value);
            await reject(()=>action.click(),error);
            assert.equal(await box.inputValue(),value);
            assert.equal(await box.getAttribute("aria-invalid"),"true");
            assert.equal(await box.evaluate(el=>document.activeElement===el),true);
          }
        }
        // 同じ入力欄の訂正でエラーを解除し、端の寸法を反映・undo/redo・復元。
        const dimension=axis==="row"?"height":"width";
        for(const value of ["1","2000"]){
          const old=await snapshot();
          await size.fill(value);await button(label+"の寸法を設定").click();
          assert.equal(await size.getAttribute("aria-invalid"),null);
          assert.equal(await cell(...coord(0)).evaluate((el,key)=>el.style[key],dimension),value+"px");
          await undo.click();assert.deepEqual(await snapshot(),old);
        }
        await fixed.fill("1");await button(label+"の固定を設定").click();
        assert.equal(await fixed.getAttribute("aria-invalid"),null);
        assert.equal(await cell(...coord(0)).evaluate(el=>el.style.position),"sticky");
        await undo.click();
        assert.deepEqual(await snapshot(),visibleBefore);
        await size.fill(sizeOriginal);await fixed.fill(fixedOriginal);
        await summary.click();
      }
      // 境界での操作は文書に適用していない。後続の実保存だけが永続化する。
      assert.equal(await page.locator("#native-book").inputValue(),bookBefore);
      assert.deepEqual(await api("documents/"+doc.id+"/personal-draft"),draftBefore);
      assert.deepEqual(await api("documents/"+doc.id),originalBefore);
      assert.deepEqual(mutations,[]);
      page.off("request",observe);
    }
    if(width===320){
      await select(0,0);
      const session=await context.newCDPSession(page);
      async function dragHandle(name,to){
        const handle=grid.getByRole("button",{name});
        // 小さい表では先頭セルのハンドルを固定見出しの下に隠さない。
        await grid.evaluate(el=>{el.scrollTop=0;el.scrollLeft=0});
        await to.scrollIntoViewIfNeeded();
        await handle.scrollIntoViewIfNeeded();
        const h=await handle.boundingBox(), target=await to.boundingBox();
        assert.ok(h&&target);
        const handleHit=await page.evaluate(({x,y})=>document.elementFromPoint(x,y)?.closest("[data-range-handle]")?.getAttribute("aria-label"),{x:h.x+h.width/2,y:h.y+h.height/2});
        assert.equal(handleHit,name,JSON.stringify({name,h,target,handleHit}));
        const hit=await page.evaluate(({x,y})=>document.elementFromPoint(x,y)?.closest("[data-grid-row][data-grid-column]")?.getAttribute("data-grid-row"),{x:target.x+target.width/2,y:target.y+target.height/2});
        assert.equal(hit,await to.getAttribute("data-grid-row"),JSON.stringify({name,h,target,hit}));
        await session.send("Input.dispatchTouchEvent",{type:"touchStart",touchPoints:[{x:h.x+h.width/2,y:h.y+h.height/2}]});
        await session.send("Input.dispatchTouchEvent",{type:"touchMove",touchPoints:[{x:target.x+target.width/2,y:target.y+target.height/2}]});
        await session.send("Input.dispatchTouchEvent",{type:"touchEnd",touchPoints:[]});
        await page.waitForTimeout(80);
      }
      await dragHandle("範囲の終点ハンドル",cell(1,0));
      assert.match(await page.locator("#grid-message").innerText(),/A1:A2/);
      await dragHandle("範囲の始点ハンドル",cell(2,0));
      assert.match(await page.locator("#grid-message").innerText(),/A2:A3/);
      await session.detach();
    }
    if(width===1280){
      await grid.evaluate(el=>{el.scrollTop=0;el.scrollLeft=0});
      await cell(0,0).scrollIntoViewIfNeeded();
      await cell(1,1).scrollIntoViewIfNeeded();
      const a=await cell(0,0).boundingBox(), b=await cell(1,1).boundingBox();
      assert.ok(a&&b);
      const points=[a,b].map(box=>({x:box.x+box.width/2,y:box.y+box.height/2}));
      for(const [i,point] of points.entries())
        assert.deepEqual(await page.evaluate(({x,y})=>{const c=document.elementFromPoint(x,y)?.closest('[data-grid-row][data-grid-column]');return c?[c.dataset.gridRow,c.dataset.gridColumn]:null},point),[String(i),String(i)]);
      await page.mouse.move(points[0].x,points[0].y);
      await page.mouse.down();
      await page.mouse.move(points[1].x,points[1].y,{steps:4});
      await page.mouse.up();
      assert.match(await page.locator("#grid-message").innerText(),/A1:B2/,"[grid189-pc-drag]");
      for(const [r,c] of [[0,0],[0,1],[1,0],[1,1]]) assert.equal(await cell(r,c).getAttribute("aria-selected"),"true");
      assert.equal(await cell(0,2).getAttribute("aria-selected"),"false");
      await select(0,0);
      await page.keyboard.press("Delete");
      assert.equal(await cell(0,0).innerText(),"");
      await button("行列・セルの操作を元に戻す").click();
      assert.equal(await cell(0,0).innerText(),"001","[grid189-delete-undo]");
    }
    await select(1,1);
    assert.equal(await cell(1,1).getAttribute("aria-selected"),"true");
    assert.equal(await cell(1,1).getAttribute("aria-label"),"B2 旧入力");
    assert.equal(await cell(1,1).getAttribute("aria-colindex"),"3");
    assert.equal(await cell(1,1).locator("..").getAttribute("aria-rowindex"),"3");
    assert.equal(await grid.getByRole("columnheader").filter({hasText:/^B/}).count(),1);
    assert.equal(await grid.getByRole("rowheader").filter({hasText:/^2/}).count(),1,"[grid189-aria-position]");
    // DOM属性だけでなく、Chromiumが支援技術へ渡すAXツリー自体を照合する。
    const accessibility=await context.newCDPSession(page);
    try{
      const {nodes}=await accessibility.send("Accessibility.getFullAXTree");
      const active=nodes.filter(n=>!n.ignored&&n.role?.value==="gridcell"&&n.name?.value==="B2 旧入力");
      assert.equal(active.length,1);
      assert.equal(active[0].properties?.find(p=>p.name==="selected")?.value.value,true);
      const other=nodes.filter(n=>!n.ignored&&n.role?.value==="gridcell"&&n.name?.value==="C2 空欄");
      assert.equal(other.length,1);
      assert.equal(other[0].properties?.find(p=>p.name==="selected")?.value.value,false);
      for(const [role,initial] of [["rowheader","2"],["columnheader","B"]])
        assert.ok(nodes.some(n=>!n.ignored&&n.role?.value===role&&new RegExp("^"+initial+"(?: |$)").test(n.name?.value||"")),"[grid189-ax-tree]");
    }finally{await accessibility.detach();}
    if(!mobile){
      await page.keyboard.press("Shift+ArrowRight");
      assert.match(await page.locator("#grid-message").innerText(),/B2:C2/);
      await select(1,1);
      await page.keyboard.press("Tab");
      assert.equal(await cell(1,2).getAttribute("tabindex"),"0");
      await page.keyboard.press("Shift+Tab");
      assert.equal(await cell(1,1).getAttribute("tabindex"),"0");
      await page.keyboard.press("ArrowDown");
      assert.equal(await cell(2,1).getAttribute("tabindex"),"0");
      await page.keyboard.press("ArrowUp");
      assert.equal(await cell(1,1).getAttribute("tabindex"),"0","[grid189-keyboard-move]");
      await page.keyboard.press("F2");
      await page.locator("#grid-value").fill("この文字を取り消す");
      await page.locator("#grid-value").press("Escape");
      assert.equal(await cell(1,1).innerText(),"旧入力","[grid189-keyboard-cancel]");
      assert.equal(await dialog.evaluate(el=>el.open),true);
      await page.keyboard.press("F2");
      await page.locator("#grid-value").fill("Tabで確定した一時入力");
      await page.locator("#grid-value").press("Tab");
      assert.equal(await cell(1,1).innerText(),"Tabで確定した一時入力");
      assert.equal(await cell(1,2).getAttribute("tabindex"),"0");
      await button("行列・セルの操作を元に戻す").click();
      assert.equal(await cell(1,1).innerText(),"旧入力","[grid189-edit-tab]");
      await select(1,1);
      await page.keyboard.press("F2");
    }else{
      await button("タッチ範囲の終点を選択").tap();
      await select(2,2);
      assert.match(await page.locator("#grid-message").innerText(),/B2:C3/);
      await select(1,1);
      await button("セルを編集").tap();
    }
    const input=page.locator("#grid-value");
    if(width!==390){
      // Chromium CDP native composition path; events must be trusted, not dispatchEvent.
      await input.fill("");
      await input.evaluate(el=>{
        window.nativeIme=[];
        for(const type of ["compositionstart","compositionupdate","compositionend","keydown"])
          el.addEventListener(type,e=>window.nativeIme.push({type:e.type,trusted:e.isTrusted,composing:e.isComposing,key:e.key}));
      });
      const ime=await context.newCDPSession(page);
      await ime.send("Input.imeSetComposition",{text:"日本語",selectionStart:3,selectionEnd:3});
      await ime.send("Input.dispatchKeyEvent",{type:"keyDown",key:"Enter",code:"Enter",windowsVirtualKeyCode:13});
      await ime.send("Input.dispatchKeyEvent",{type:"keyUp",key:"Enter",code:"Enter",windowsVirtualKeyCode:13});
      assert.equal(await input.isVisible(),true,"IME確定のEnterでセルを移動しない");
      if(!await page.evaluate(()=>window.nativeIme.some(e=>e.type==="compositionend")))
        await ime.send("Input.insertText",{text:"日本語"});
      await page.waitForFunction(()=>window.nativeIme.some(e=>e.type==="compositionend"),{},{timeout:3000});
      const events=await page.evaluate(()=>window.nativeIme);
      // CDP insertText の compositionend 自体は合成。開始と確定キーはChromiumのtrusted eventを要求する。
      assert.ok(events.some(e=>e.type==="compositionstart"&&e.trusted));
      assert.ok(events.some(e=>e.type==="compositionend"));
      assert.ok(events.some(e=>e.type==="keydown"&&e.key==="Enter"&&e.trusted&&e.composing));
      assert.equal(await input.inputValue(),"日本語");
      await ime.detach();
    }else{
      await input.fill("日本語");
      // 合成IMEイベント中のEnterは移動・保存しない。
      await input.dispatchEvent("compositionstart",{data:"日本語"});
      await input.dispatchEvent("keydown",{key:"Enter",isComposing:true,bubbles:true});
      assert.equal(await input.isVisible(),true);
      await input.dispatchEvent("compositionend",{data:"日本語"});
    }
    // Structural operations must not retarget the pending input to an inserted/moved cell.
    const beforeAxes=await grid.locator('[role=gridcell]').evaluateAll(cells=>cells.map(c=>[
      c.dataset.gridRow,c.dataset.gridColumn,c.textContent,c.style.width,c.style.height,c.style.position,c.getAttribute("tabindex")
    ]));
    const pendingBook=await page.locator("#native-book").inputValue();
    const pendingDraft=await api("documents/"+doc.id+"/personal-draft");
    const pendingWrites=[];
    const observePending=r=>{if(r.url().startsWith(origin+"api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))pendingWrites.push(r.url())};
    page.on("request",observePending);
    for(const label of ["行","列"]){
      await dialog.getByText(label+"の操作",{exact:true}).click();
      for(const action of [label+"を挿入",label+"を前へ移動",label+"を後へ移動",label+"の寸法を設定",label+"を自動調整",label+"の固定を設定",label+"を非表示",label+"を再表示",label+"を削除"]){
        await button(action).click();
        assert.match(await page.locator("#grid-message").innerText(),/セルの確定または取消を先に実行/,"[grid189-pending-axis-refused] "+action);
        assert.deepEqual(await grid.locator('[role=gridcell]').evaluateAll(cells=>cells.map(c=>[
          c.dataset.gridRow,c.dataset.gridColumn,c.textContent,c.style.width,c.style.height,c.style.position,c.getAttribute("tabindex")
        ])),beforeAxes,action);
        assert.equal(await input.inputValue(),"日本語",action);
      }
      await dialog.getByText(label+"の操作",{exact:true}).click();
    }
    await button("行列・セルの操作を元に戻す").click();
    assert.match(await page.locator("#grid-message").innerText(),/セルの確定または取消を先に実行/);
    await button("表計算の操作をやり直す").click();
    assert.match(await page.locator("#grid-message").innerText(),/セルの確定または取消を先に実行/);
    assert.equal(await page.locator("#native-book").inputValue(),pendingBook);
    assert.deepEqual(await api("documents/"+doc.id+"/personal-draft"),pendingDraft);
    assert.deepEqual(pendingWrites,[]);
    assert.equal(await cell(1,1).getAttribute("tabindex"),"0");
    page.off("request",observePending);
    await input.focus();
    await input.press("End");
    await input.press("ArrowLeft");
    assert.equal(await input.evaluate(el=>el.selectionStart),2);
    assert.equal(await cell(1,1).getAttribute("tabindex"),"0");
    assert.equal(await input.inputValue(),"日本語","[grid189-editor-caret-only]");
    await input.press("End");
    await input.press("Alt+Enter");
    await input.press("End");
    await page.keyboard.insertText("=1+2");
    await input.press("Enter");
    assert.equal(await cell(1,1).innerText(),"日本語\n=1+2");
    assert.equal(await input.isVisible(),false);
    assert.equal(await cell(2,1).getAttribute("tabindex"),"0");
    if(width===1280) await capture(page,"native-grid-edit",cell(1,1));
    await select(1,1);
    await dialog.getByText("行の操作",{exact:true}).click();
    // 削除の取消では寸法・値を変更しない。
    const originalDimensions=await cell(1,1).evaluate(el=>[el.style.width,el.style.height]);
    page.once("dialog", prompt=>prompt.dismiss());
    await button("行を削除").click();
    assert.equal(await cell(1,1).innerText(),"日本語\n=1+2");
    assert.deepEqual(await cell(1,1).evaluate(el=>[el.style.width,el.style.height]),originalDimensions,"[grid189-delete-cancel-dimensions]");
    await button("行を挿入").click();
    assert.equal(await cell(2,1).innerText(),"日本語\n=1+2");
    if(width===1280){
      await select(2,1);
      await button("行を前へ移動").click();
      assert.equal(await cell(1,1).innerText(),"日本語\n=1+2");
      await button("行を後へ移動").click();
      assert.equal(await cell(2,1).innerText(),"日本語\n=1+2","[grid189-row-move]");
      await button("行を非表示").click();
      assert.equal(await cell(2,1).count(),0);
      await button("行を再表示").click();
      assert.equal(await cell(2,1).innerText(),"日本語\n=1+2","[grid189-row-visibility]");
      await select(2,1);
      // 固定数の設定と解除は実際のstickyセルの変化を照合する。
      await page.locator("#grid-frozen-row").fill("2");
      await button("行の固定を設定").click();
      for(const row of [0,1]) assert.equal(await cell(row,1).evaluate(el=>el.style.position),"sticky");
      await page.locator("#grid-frozen-row").fill("0");
      await button("行の固定を設定").click();
      for(const row of [0,1]) assert.notEqual(await cell(row,1).evaluate(el=>el.style.position),"sticky","[grid189-freeze-release]");
      await button("行を自動調整").click();
      // 次の明示寸法を保つため、元の軸を選び直す。
      assert.equal(await cell(2,1).evaluate(el=>el.style.height),"52px","[grid189-auto-row]");
    }
    await select(2,1);
    await page.locator("#grid-size-row").fill("70");
    await button("行の寸法を設定").click();
    await page.locator("#grid-frozen-row").fill("1");
    await button("行の固定を設定").click();
    await dialog.getByText("列の操作",{exact:true}).click();
    await button("列を後へ移動").click();
    assert.equal(await cell(2,2).innerText(),"日本語\n=1+2");
    if(width===1280){
      await button("列を自動調整").click();
      assert.equal(await cell(2,2).evaluate(el=>el.style.width),"72px","[grid189-auto-column]");
      await page.locator("#grid-frozen-column").fill("2");
      await button("列の固定を設定").click();
      await page.locator("#grid-frozen-column").fill("0");
      await button("列の固定を設定").click();
      for(const col of [0,1]) assert.notEqual(await cell(2,col).evaluate(el=>el.style.position),"sticky");
    }
    await page.locator("#grid-size-column").fill("180");
    await button("列の寸法を設定").click();
    await page.locator("#grid-frozen-column").fill("2");
    await button("列の固定を設定").click();
    await button("列を非表示").click();
    assert.equal(await cell(2,2).count(),0);
    await button("列を再表示").click();
    assert.equal(await cell(2,2).innerText(),"日本語\n=1+2");
    // 値がある選択列の削除取消は、列位置・寸法・値の維持を要求する。
    const columnBefore=await cell(2,2).evaluate(el=>[el.style.width,el.style.height]);
    const countBefore=await grid.getByRole("columnheader").count();
    page.once("dialog",prompt=>prompt.dismiss());
    await button("列を削除").click();
    assert.equal(await grid.getByRole("columnheader").count(),countBefore);
    assert.equal(await cell(2,2).innerText(),"日本語\n=1+2");
    assert.deepEqual(await cell(2,2).evaluate(el=>[el.style.width,el.style.height]),columnBefore,"[grid189-column-delete-cancel]");
    if(!mobile){
      const handle=grid.getByRole("button",{name:"C列の幅を調整"});
      await handle.scrollIntoViewIfNeeded();
      const b=await handle.boundingBox();
      await page.mouse.move(b.x+b.width/2,b.y+b.height/2);
      await page.mouse.down();await page.mouse.move(b.x+b.width/2+20,b.y+b.height/2);await page.mouse.up();
      const rowHandle=grid.getByRole("button",{name:"3行の高さを調整"});
      await rowHandle.scrollIntoViewIfNeeded();
      const rb=await rowHandle.boundingBox();
      await page.mouse.move(rb.x+rb.width/2,rb.y+rb.height/2);
      await page.mouse.down();await page.mouse.move(rb.x+rb.width/2,rb.y+rb.height/2+10);await page.mouse.up();
    }
    if(width===320){
      // 既に挿入した行を残し、末端の行を削除確定。列は増加の後、旧列を削除確定。
      await select(3,2);
      page.once("dialog",prompt=>prompt.accept());
      await button("行を削除").tap();
      assert.equal(await cell(3,2).count(),0);
      await select(2,3);
      await button("列を挿入").tap();
      assert.equal(await cell(2,4).count(),1);
      await select(2,4);
      page.once("dialog",prompt=>prompt.accept());
      await button("列を削除").tap();
      assert.equal(await cell(2,4).count(),0);
      await select(2,2);
      await button("列を非表示").tap();
      assert.equal(await cell(2,2).count(),0);
    }
    if(width===1280) await capture(page,"native-grid-axis",grid);
    await button("拡大・標準を切り替える").click();
    assert.equal(await dialog.evaluate(e=>e.classList.contains("native-grid-expanded")),true);
    assert.ok(await dialog.evaluate(e=>e.getBoundingClientRect().width <= innerWidth));
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    if(mobile){
      assert.ok(await grid.evaluate(e=>e.scrollWidth>e.clientWidth));
      // 実際に表内がスクロールする一方、本文・viewportは横に移動しない。
      const horizontal=await grid.evaluate(async el=>{
        const initial=el.scrollLeft, outer=[window.scrollX,document.documentElement.scrollLeft,document.body.scrollLeft];
        el.scrollLeft=0;
        await new Promise(requestAnimationFrame);
        const start=el.scrollLeft;
        el.scrollLeft=el.scrollWidth-el.clientWidth;
        await new Promise(requestAnimationFrame);
        const end=el.scrollLeft, actualOuter=[window.scrollX,document.documentElement.scrollLeft,document.body.scrollLeft];
        el.scrollLeft=initial;
        return {start,end,outer,actualOuter};
      });
      assert.ok(horizontal.end>horizontal.start,"[grid189-horizontal-scroll]");
      assert.deepEqual(horizontal.actualOuter,horizontal.outer);
      assert.deepEqual(horizontal.outer,[0,0,0]);
    }
    if(width===1280){
      await select(0,0);
      await page.keyboard.press("Control+ArrowDown");
      await page.keyboard.press("Control+ArrowRight");
      assert.equal(await cell(3,3).getAttribute("tabindex"),"0","[grid189-edge-cell]");
      await select(2,2);
    }
    const selectedBefore=await grid.locator('[role=gridcell][tabindex="0"]').getAttribute("aria-label");
    await button("本文へ反映して戻る").click();
    assert.equal(await body.inputValue(),before);
    assert.deepEqual(await body.evaluate(el=>[el.selectionStart,el.selectionEnd]),[4,7]);
    assert.equal(await body.evaluate(el=>document.activeElement===el),true);
    await page.waitForFunction(y=>Math.abs(window.scrollY-y)<=1,documentScroll,{timeout:3000});
    await button("表計算を編集").scrollIntoViewIfNeeded();
    const beforeCancelScroll=await page.evaluate(()=>window.scrollY);
    await button("表計算を編集").click();
    assert.equal(await grid.locator('[role=gridcell][tabindex="0"]').getAttribute("aria-label"),selectedBefore);
    await page.keyboard.press("Escape");
    assert.equal(await dialog.evaluate(el=>el.open),false);
    assert.equal(await body.evaluate(el=>document.activeElement===el),true);
    assert.deepEqual(await body.evaluate(el=>[el.selectionStart,el.selectionEnd]),[4,7]);
    await page.waitForFunction(y=>Math.abs(window.scrollY-y)<=1,beforeCancelScroll,{timeout:3000});
    assert.equal(await body.inputValue(),before,"[grid189-return-document-position]");
    const saved=page.waitForResponse(r=>r.url().endsWith("/personal-draft") && r.request().method()==="PUT");
    await button("下書きを保存").click();
    assert.equal((await saved).status(),200);
    const draft=(await api("documents/"+doc.id+"/personal-draft")).draft;
    const sheet=draft.spreadsheet.tables[0].sheets[0];
    assert.equal(draft.text,before);
    assert.equal(draft.spreadsheet.tables[0].id,id);
    assert.equal(sheet.rows[2].id,"r2");
    assert.equal(sheet.rows[2].size,mobile?70:80);
    assert.equal(sheet.columns[2].id,"c2");
    assert.equal(sheet.columns[2].size,mobile?180:200);
    if(width===320){
      assert.equal(sheet.rows.length,3);
      assert.ok(!sheet.rows.some(r=>r.id==="r3"));
      assert.equal(sheet.columns.length,4);
      assert.ok(!sheet.columns.some(c=>c.id==="c4"));
      assert.equal(sheet.columns[2].hidden,true);
      await page.locator("#native-tools summary").click();
      await button("表計算を編集").tap();
      assert.equal(await cell(2,2).count(),0,"保存後も非表示が復元された");
      await dialog.getByText("列の操作",{exact:true}).click();
      await button("列を再表示").tap();
      assert.equal(await cell(2,2).innerText(),"日本語\n=1+2");
      page.once("dialog",prompt=>{assert.match(prompt.message(),/未保存の表編集/);return prompt.accept()});
      await button("表の編集を取消").tap();
      const latest=(await api("documents/"+doc.id+"/personal-draft")).draft;
      assert.equal(latest.spreadsheet.tables[0].sheets[0].columns[2].hidden,true);
    }
    assert.equal(sheet.rows[0].frozen,true);
    assert.deepEqual(sheet.columns.map(c=>c.frozen),[true,true,false,false]);
    assert.equal(sheet.cells.find(c=>c.row==="r2"&&c.column==="c2").input.value,"日本語\n=1+2");
    assert.deepEqual(sheet.cells.find(c=>c.row==="r1"&&c.column==="c2").input,{kind:"text",value:"表内\n=1+2"});
    assert.deepEqual(sheet.cells.find(c=>c.row==="r1"&&c.column==="c1").input,{kind:"text",value:"001"});
    const current=await api("documents/"+doc.id);
    assert.equal(current.id,published.published);
    assert.equal(current.spreadsheet.tables[0].sheets[0].cells[1].input.value,"旧入力");
    await coverage.checkpoint("grid-"+width,page);
    return "grid-"+width;
  }finally{await context.close();}
};

module.exports.permissionRestore=async function permissionRestore(browser,origin,external,errors){
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:960}});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"}, writer={Authorization:"Bearer editor-fixture"};
    async function request(path,method="GET",data,headers=owner){
      return context.request.fetch(origin+"api/"+path,{method,headers,data});
    }
    async function api(path,method="GET",data,headers=owner){
      const result=await request(path,method,data,headers);
      assert.ok(result.ok(),path+" "+result.status()+" "+await result.text());
      return result.json();
    }
    const groupData={kind:"プロジェクト",name:"権限喪失と表の復元",leaders:["browser-user"],members:["writer"]};
    const group=await api("groups","POST",groupData);
    const doc=await api("documents","POST",{project:group.id,request_access:true});
    const id=doc.id+"/restore";
    const sections=[{heading:"明細",text:"旧版本文\n<!--表計算:"+id+"-->"}];
    const book={format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{
      id,name:"元の表",sheets:[{id:"sheet",name:"明細",rows:[{id:"r1"},{id:"r2"}],columns:[{id:"c1"},{id:"c2"}],
        cells:[{row:"r1",column:"c1",input:{kind:"text",value:"公開済み"}}]}]
    }]};
    async function publish(sequence,title,spreadsheet,sectionsToSave=sections){
      return api("documents/"+doc.id+"/revisions","POST",{title,expected:sequence,sections:sectionsToSave,spreadsheet});
    }
    const first=await publish(doc.sequence,"表の初版",book);
    const initial=await api("documents/"+doc.id);
    const page=await context.newPage();
    page.on("pageerror",error=>errors.push(error.message));
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    await page.locator("#body").waitFor({timeout:60000});
    const before=await page.locator("#body").inputValue();
    await page.locator("#native-tools summary").click();
    await page.getByRole("button",{name:"表計算を編集",exact:true}).click();
    await page.locator('[data-grid-row="0"][data-grid-column="0"]').click();
    await page.keyboard.press("F2");
    await page.locator("#grid-value").fill("未保存の表入力");
    await page.getByRole("button",{name:"セル入力を確定",exact:true}).click();
    await page.getByRole("button",{name:"本文へ反映して戻る",exact:true}).click();
    await page.getByRole("button",{name:"整形編集",exact:true}).click();
    const inBody=page.locator('#rich-body [data-inline-row="1"][data-inline-column="1"]');
    await inBody.getByRole("button").click();
    await inBody.locator("textarea").fill("本文内の未保存入力");
    await inBody.getByRole("button",{name:"B2 セル入力を確定"}).click();
    const currentBook=JSON.parse(await page.locator("#native-book").inputValue());
    assert.equal(currentBook.tables[0].sheets[0].cells.find(c=>c.row==="r2"&&c.column==="c2").input.value,"本文内の未保存入力");
    assert.equal(currentBook.tables[0].sheets[0].cells[0].input.value,"未保存の表入力");
    const removed=await api("groups/"+group.id,"PUT",{...groupData,members:[],expected:group.generation});
    const denied=page.waitForResponse(response=>response.url().endsWith("/personal-draft")&&response.request().method()==="PUT");
    await page.getByRole("button",{name:"下書きを保存",exact:true}).click();
    assert.equal((await denied).status(),403);
    assert.equal(await page.locator("#body").inputValue(),before);
    assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),currentBook);
    assert.equal((await request("documents/"+doc.id+"?workspace=true","GET",undefined,writer)).status(),403);
    assert.equal((await request("documents/"+doc.id,"GET",undefined,writer)).status(),404);
    assert.deepEqual((await api("documents/"+doc.id)).spreadsheet,initial.spreadsheet);
    // 第2版を公開し、初版の本文・表を明示的に同じ文書の新しい版として再提出する。
    const changed=structuredClone(initial.spreadsheet);
    changed.tables[0].sheets[0].cells[0].input.value="第2版";
    const second=await publish(first.sequence,"表の第2版",changed,[{heading:"明細",text:"第2版本文\n<!--表計算:"+id+"-->"}]);
    assert.equal((await api("documents/"+doc.id)).spreadsheet.tables[0].sheets[0].cells[0].input.value,"第2版");
    const third=await publish(second.sequence,"初版から復元",initial.spreadsheet,initial.sections);
    const restored=await api("documents/"+doc.id);
    assert.notEqual(third.published,first.published);
    assert.notEqual(third.published,second.published);
    assert.deepEqual(restored.sections,initial.sections);
    assert.deepEqual(restored.spreadsheet,initial.spreadsheet);
    assert.equal(restored.spreadsheet.tables[0].id,id);
    await api("groups/"+group.id,"PUT",{...groupData,expected:removed.generation});
    assert.equal((await api("documents/"+doc.id+"/personal-draft","GET",undefined,writer)).draft,null);
    assert.deepEqual((await api("documents/"+doc.id,"GET",undefined,writer)).spreadsheet,initial.spreadsheet);
    // 権限復帰後も元のタブの未保存入力を自動上書きしない。
    assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),currentBook);
    await coverage.checkpoint("grid-permission-restore",page);
    return ["grid-permission-revoked","grid-restore-old-version"];
  }finally{await context.close();}
};

// 表計算の入力上限はJavaScriptのUTF-16長ではなく、保存契約のUnicode文字数で照合する。
module.exports.inputBounds=async function nativeInputBounds(page,capture=async()=>{}){
  assert.equal(new URL(page.url()).hostname,"127.0.0.1");
  const button=name=>page.getByRole("button",{name,exact:true});
  const book=async()=>JSON.parse(await page.locator("#native-book").inputValue());
  const body=page.locator("#body"), initialBody=await body.inputValue(), initialBook=await book();
  const originalId=initialBook.tables[0].id;
  const writes=[];
  const observe=req=>{
    if(new URL(req.url()).origin===new URL(page.url()).origin&&
       new URL(req.url()).pathname.startsWith("/api/")&&["PUT","POST","PATCH","DELETE"].includes(req.method()))
      writes.push(req.method()+" "+req.url());
  };
  page.on("request",observe);
  try{
    const tools=page.locator("#native-tools");
    if(!await tools.evaluate(node=>node.open))await tools.locator("summary").click();
    const name=page.locator("#native-name"), rows=page.locator("#native-rows"), cols=page.locator("#native-columns");
    const create=button("カーソル位置に表計算を挿入");
    const badName="😀".repeat(201), validName="😀".repeat(200);
    assert.equal(await page.locator('label[for="native-name"] .required').isVisible(),true,"[native-name-action-required]");
    assert.equal(await name.getAttribute("aria-required"),"true");assert.equal(await name.getAttribute("required"),null);
    await name.fill("　");await create.click();
    await page.locator("#native-status").filter({hasText:"表名を入力"}).waitFor();
    assert.equal(await name.inputValue(),"　");assert.equal(await name.getAttribute("aria-invalid"),"true");
    assert.equal(await name.evaluate(e=>document.activeElement===e),true);assert.deepEqual(await book(),initialBook);assert.deepEqual(writes,[]);
    await name.fill(badName);
    assert.equal(await name.inputValue(),badName,"[native-name-codepoint-retained]");
    await create.click();
    await page.locator("#native-status").filter({hasText:"表名は200文字以内"}).waitFor();
    assert.equal(await name.inputValue(),badName);
    assert.equal(await name.evaluate(e=>document.activeElement===e),true);assert.equal(await name.getAttribute("aria-invalid"),"true");
    await capture(page,"native-grid-input-name",name);
    assert.deepEqual(await book(),initialBook);
    assert.equal(await body.inputValue(),initialBody);
    await name.fill(validName);
    for(const [field,bad,good,message] of [
      [rows,"0","1","行数は1〜1000行"],[rows,"1001","1","行数は1〜1000行"],
      [cols,"0","1","列数は1〜100列"],[cols,"101","1","列数は1〜100列"],
    ]){
      await field.fill(bad);await create.click();
      await page.locator("#native-status").filter({hasText:message}).waitFor();
      assert.equal(await field.inputValue(),bad);
      assert.deepEqual(await book(),initialBook,"[native-create-axis-before-request]");
      await field.fill(good);
    }
    await body.evaluate(node=>node.setSelectionRange(node.value.length,node.value.length));
    await create.click();
    const created=await book();
    assert.equal(created.tables.length,initialBook.tables.length+1);
    assert.equal(created.tables.at(-1).name,validName,"[native-name-codepoint-boundary]");
    assert.equal(await name.getAttribute("aria-invalid"),null);assert.deepEqual(writes,[]);
    assert.equal(created.tables.at(-1).sheets[0].rows.length,1);
    assert.equal(created.tables.at(-1).sheets[0].columns.length,1);
    await tools.locator("summary").click();
    await button("整形編集").click();
    const inline=page.locator('#rich-body [data-inline-table][data-inline-row="0"][data-inline-column="0"]').first();
    const over="😀".repeat(8001), exact="😀".repeat(8000);
    await inline.getByRole("button").click();
    let input=inline.locator("textarea");
    await input.fill(over);
    assert.equal(await input.inputValue(),over,"[native-inline-codepoint-retained]");
    const beforeInline=await book();
    await inline.getByRole("button",{name:"A1 セル入力を確定"}).click();
    await page.locator("#rich-status").filter({hasText:"8,000文字以内"}).waitFor();
    assert.equal(await input.inputValue(),over);
    assert.equal(await input.getAttribute("aria-invalid"),"true");assert.equal(await input.evaluate(e=>document.activeElement===e),true,"[native-inline-value-focus]");
    assert.deepEqual(await book(),beforeInline);
    await inline.locator("select").selectOption("number");
    await input.fill("1000000000000001");
    await inline.getByRole("button",{name:"A1 セル入力を確定"}).click();
    await page.locator("#rich-status").filter({hasText:"数値として入力できません"}).waitFor();
    assert.equal(await input.inputValue(),"1000000000000001");
    assert.equal(await input.getAttribute("aria-invalid"),"true");assert.equal(await input.evaluate(e=>document.activeElement===e),true);
    assert.deepEqual(await book(),beforeInline);
    for(const [kind,value] of [["date","2026-02-30"],["time","24:00"],["boolean","yes"]]){
      await inline.locator("select").selectOption(kind);await input.fill(value);await inline.getByRole("button",{name:"A1 セル入力を確定"}).click();
      assert.equal(await input.inputValue(),value);assert.equal(await input.getAttribute("aria-invalid"),"true");assert.equal(await input.evaluate(e=>document.activeElement===e),true);assert.deepEqual(await book(),beforeInline);assert.deepEqual(writes,[]);
    }
    await inline.locator("select").selectOption("number");await input.fill("1000000000000000");
    await inline.getByRole("button",{name:"A1 セル入力を確定"}).click();
    assert.equal((await book()).tables.find(table=>table.id===originalId).sheets[0].cells.find(cell=>cell.row==="r1"&&cell.column==="c1").input.value,1000000000000000,"[native-inline-number-boundary]");
    await inline.getByRole("button").click();
    input=inline.locator("textarea");
    await inline.locator("select").selectOption("text");
    await input.fill(exact);
    await inline.getByRole("button",{name:"A1 セル入力を確定"}).click();
    assert.equal((await book()).tables.find(table=>table.id===originalId).sheets[0].cells.find(cell=>cell.row==="r1"&&cell.column==="c1").input.value,exact,"[native-inline-codepoint-boundary]");
    await button("Markdown原文").click();
    await tools.locator("summary").click();
    await page.locator("#native-existing").selectOption(originalId);
    await button("表計算を編集").click();
    const dialog=page.locator("#native-grid-dialog"), grid=page.locator("#grid-scroll");
    const cell=(r,c)=>grid.locator('[data-grid-row="'+r+'"][data-grid-column="'+c+'"]');
    await cell(1,0).click();
    await button("セルを編集").click();
    input=page.locator("#grid-value");
    await input.fill(over);
    await button("セル入力を確定").click();
    await page.locator("#grid-message").filter({hasText:"8,000文字以内"}).waitFor();
    assert.equal(await input.inputValue(),over,"[native-grid-codepoint-retained]");
    assert.equal(await input.getAttribute("aria-invalid"),"true");assert.equal(await input.evaluate(e=>document.activeElement===e),true,"[native-grid-value-focus]");
    await capture(page,"native-grid-input-cell",input);
    await input.fill(exact);
    await button("セル入力を確定").click();
    assert.equal(await cell(1,0).innerText(),exact,"[native-grid-codepoint-boundary]");
    await cell(1,1).click();await button("セルを編集").click();
    await page.locator("#grid-value-kind").selectOption("number");
    await input.fill("1000000000000001");
    await button("セル入力を確定").click();
    await page.locator("#grid-message").filter({hasText:"数値として入力できません"}).waitFor();
    assert.equal(await input.inputValue(),"1000000000000001");
    assert.equal(await input.getAttribute("aria-invalid"),"true");assert.equal(await input.evaluate(e=>document.activeElement===e),true);
    await capture(page,"native-grid-input-number",input);
    for(const [kind,value] of [["date","2026-02-30"],["time","24:00"],["boolean","yes"]]){
      await page.locator("#grid-value-kind").selectOption(kind);await input.fill(value);await button("セル入力を確定").click();
      assert.equal(await input.inputValue(),value);assert.equal(await input.getAttribute("aria-invalid"),"true");assert.equal(await input.evaluate(e=>document.activeElement===e),true);assert.deepEqual(writes,[]);
    }
    await page.locator("#grid-value-kind").selectOption("number");await input.fill("1000000000000000");
    await button("セル入力を確定").click();
    assert.equal(await cell(1,1).innerText(),"1000000000000000","[native-grid-number-boundary]");
    for(const [axis,label,length] of [
      ["row","行",initialBook.tables[0].sheets[0].rows.length],
      ["column","列",initialBook.tables[0].sheets[0].columns.length],
    ]){
      await dialog.getByText(label+"の操作",{exact:true}).click();
      const dimension=page.locator("#grid-size-"+axis), freeze=page.locator("#grid-frozen-"+axis);
      for(const field of [dimension,freeze]){
        const id=await field.getAttribute("id");assert.equal(await dialog.locator('label[for="'+id+'"] .required').isVisible(),true);
        assert.equal(await field.getAttribute("aria-required"),"true");assert.equal(await field.getAttribute("required"),null);
      }
      for(const bad of ["","0","2001"]){
        await dimension.fill(bad);await button(label+"の寸法を設定").click();
        await page.locator("#grid-message").filter({hasText:"寸法は1〜2000px"}).waitFor();
        assert.equal(await dimension.inputValue(),bad);
        assert.equal(await dimension.getAttribute("aria-invalid"),"true");assert.equal(await dimension.evaluate(e=>document.activeElement===e),true,"[grid-dimension-action-focus]");
        if(axis==="row"&&bad==="0") await capture(page,"native-grid-input-dimension",dimension);
      }
      await dimension.fill(axis==="row"?"1":"2000");await button(label+"の寸法を設定").click();assert.equal(await dimension.getAttribute("aria-invalid"),null);
      for(const bad of ["","-1",String(length+1)]){
        await freeze.fill(bad);await button(label+"の固定を設定").click();
        await page.locator("#grid-message").filter({hasText:"固定する行列数を確認"}).waitFor();
        assert.equal(await freeze.inputValue(),bad,"[native-grid-freeze-retained]");
        assert.equal(await freeze.getAttribute("aria-invalid"),"true");assert.equal(await freeze.evaluate(e=>document.activeElement===e),true,"[grid-freeze-action-focus]");
      }
      await freeze.fill(String(length));await button(label+"の固定を設定").click();assert.equal(await freeze.getAttribute("aria-invalid"),null);
      await freeze.fill("1");await button(label+"の固定を設定").click();
    }
    await button("本文へ反映して戻る").click();
    const sheet=(await book()).tables.find(table=>table.id===originalId).sheets[0];
    assert.equal(sheet.cells.find(cell=>cell.row==="r2"&&cell.column==="c1").input.value,exact);
    assert.equal(sheet.cells.find(cell=>cell.row==="r2"&&cell.column==="c2").input.value,1000000000000000);
    assert.equal(sheet.rows[1].size,1);
    assert.equal(sheet.columns[1].size,2000);
    assert.equal(sheet.rows.filter(row=>row.frozen).length,1);
    assert.equal(sheet.columns.filter(column=>column.frozen).length,1);
    assert.deepEqual(writes,[],"[native-bounds-no-requests]");
    if(await tools.evaluate(node=>node.open))await tools.locator("summary").click();
  }finally{page.off("request",observe);}
};

// Isolated revision and draft preserve both valid Unicode boundaries and normalized defaults.
module.exports.boundsSave=async function boundsSave(browser,origin,width,external,errors,capture=async()=>{}){
  const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:900},isMobile:width===390,hasTouch:width===390});
  try{
    await coverage.route(context,origin,external);
    async function api(path,method="GET",data){
      const r=await context.request.fetch(origin+"api/"+path,{method,data,headers:{Authorization:"Bearer browser-fixture"}});
      assert.ok(r.ok(),await r.text());return r.json();
    }
    const project=await api("groups","POST",{kind:"プロジェクト",name:"表計算の入力境界 "+width,leaders:["browser-user"]});
    const doc=await api("documents","POST",{project:project.id});
    const id=doc.id+"/grid";
    const table={id,name:"境界検証",sheets:[{id:"sheet",name:"明細",rows:[{id:"r1"},{id:"r2"}],columns:[{id:"c1"},{id:"c2"}],cells:[{row:"r1",column:"c1",input:{kind:"text",value:"旧入力"}}]}]};
    await api("documents/"+doc.id+"/revisions","POST",{title:"境界",expected:doc.sequence,sections:[{heading:"明細",text:"旧本文\n<!--表計算:"+id+"-->"}],spreadsheet:{format_version:1,document:doc.id,tables:[table],placements:[{section:1,table:id}]}});
    const published=await api("documents/"+doc.id);
    const page=await context.newPage();page.setDefaultTimeout(30000);
    page.on("pageerror",err=>errors.push(err.message));
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(origin+"#/workspace/"+doc.id);
    await page.locator("#body").waitFor();
    await module.exports.inputBounds(page,width===1280?capture:undefined);
    const expected=JSON.parse(await page.locator("#native-book").inputValue()),text=await page.locator("#body").inputValue();
    const saved=page.waitForResponse(r=>r.request().method()==="PUT"&&r.url().endsWith("/personal-draft"));
    await page.getByRole("button",{name:"下書きを保存",exact:true}).click();
    const response=await saved;assert.equal(response.status(),200);
    const sent=response.request().postDataJSON().spreadsheet;
    // placementsは原文のmarkerの位置から送信時に導出する。表データを変えてはならない。
    assert.deepEqual(sent.tables,expected.tables);
    assert.deepEqual(sent.placements,[{section:1,table:id},{section:1,table:expected.tables.at(-1).id}]);
    const canonical=value=>({...value,tables:value.tables.map(t=>({...t,sheets:t.sheets.map(s=>({
      merges:[],pivots:[],charts:[],...s,
      rows:s.rows.map(a=>({size:null,frozen:false,...a})),
      columns:s.columns.map(a=>({size:null,frozen:false,...a})),
      cells:s.cells.map(c=>({formula:null,result:null,style:null,...c})),
    }))}))});
    const read=(await api("documents/"+doc.id+"/personal-draft")).draft;
    assert.equal(read.text,text);
    assert.deepEqual(read.spreadsheet,canonical(sent),"[native-boundaries-http-readback]");
    assert.deepEqual((await api("documents/"+doc.id)).spreadsheet,published.spreadsheet);
    const sheet=read.spreadsheet.tables.find(value=>value.id===id).sheets[0];
    assert.equal(Array.from(sheet.cells.find(c=>c.row==="r1"&&c.column==="c1").input.value).length,8000);
    assert.equal(Array.from(sheet.cells.find(c=>c.row==="r2"&&c.column==="c1").input.value).length,8000);
    assert.equal(Array.from(read.spreadsheet.tables.at(-1).name).length,200);

    // 行列の最大値は、64KBのセル入力と混在させず500KBの別制約と混同しない。
    const huge=await api("documents","POST",{project:project.id});
    const loaded=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname==="/api/documents/"+huge.id+"/personal-draft");
    await page.goto(origin+"#/workspace/"+huge.id);
    assert.equal((await loaded).status(),200);
    await page.waitForFunction(()=>document.getElementById("title")?.value==="");
    await page.locator("#title").fill("最大行列の実境界");
    await page.locator("#body").fill("## 最大行列\n合成表の行列数を確認する");
    await page.locator("#native-tools summary").click();
    await page.locator("#native-name").fill("行列の上限");
    await page.locator("#native-rows").fill("1000");
    await page.locator("#native-columns").fill("100");
    await page.getByRole("button",{name:"カーソル位置に表計算を挿入",exact:true}).click();
    const maxBook=JSON.parse(await page.locator("#native-book").inputValue());
    const maxSheet=maxBook.tables[0].sheets[0];
    assert.deepEqual([maxSheet.rows.length,maxSheet.columns.length],[1000,100],"[native-max-axes-created]");
    await page.locator("#native-existing").selectOption(maxBook.tables[0].id);
    await page.getByRole("button",{name:"表計算を編集",exact:true}).click();
    const grid=page.locator("#grid-scroll [role=grid]");
    assert.equal(await grid.getAttribute("aria-rowcount"),"1001");
    assert.equal(await grid.getAttribute("aria-colcount"),"101");
    assert.ok(await grid.locator("[data-grid-row][data-grid-column]").count()<=360);
    for(const label of ["行","列"]){
      await page.locator("#native-grid-dialog").getByText(label+"の操作",{exact:true}).click();
      await page.getByRole("button",{name:label+"を挿入",exact:true}).click();
      await page.locator("#grid-message").filter({hasText:"行列数の上限"}).waitFor();
    }
    await page.getByRole("button",{name:"表の編集を取消",exact:true}).click();
    assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),maxBook,"[native-max-axes-rejection-unchanged]");
    const maximumSaved=page.waitForResponse(r=>r.request().method()==="PUT"&&r.url().endsWith("/personal-draft"));
    await page.getByRole("button",{name:"下書きを保存",exact:true}).click();
    assert.equal((await maximumSaved).status(),200);
    const maxRead=(await api("documents/"+huge.id+"/personal-draft")).draft.spreadsheet.tables[0].sheets[0];
    assert.deepEqual([maxRead.rows.length,maxRead.columns.length],[1000,100],"[native-max-axes-http-readback]");
    if(width===1280)await module.exports.markdownBounds(page,origin,api,project.id);
    await coverage.checkpoint("grid-input-bounds-"+width,page);
    if(width===1280){
      await module.exports.pasteBounds(page,origin,api,project.id);
      await coverage.checkpoint("grid-paste-bounds-"+width,page);
    }
    return "grid-input-bounds-"+width;
  }finally{await context.close();}
};

// 実画面の変換候補・変換前拒否・500KB保存契約の拒否後保持は別々に観測する。
module.exports.markdownBounds=async function markdownBounds(page,origin,api,project){
  const doc=await api("documents","POST",{project});
  const resource="documents/"+doc.id;
  const loaded=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname==="/api/"+resource+"/personal-draft");
  await page.goto(origin+"#/workspace/"+doc.id);assert.equal((await loaded).status(),200);
  await page.locator("#title").fill("Markdown変換の実境界");
  await page.locator("#native-tools summary").click();
  const body=page.locator("#body"),book=page.locator("#native-book");
  const before=await book.inputValue(),oldDraft=await api(resource+"/personal-draft");
  const button=name=>page.getByRole("button",{name,exact:true});
  const source=(rows,cols,value="x")=>{
    const line="|"+Array(cols).fill(value).join("|")+"|";
    const separator="|"+Array(cols).fill("---").join("|")+"|";
    return ["## 合成",line,separator,...Array(rows-1).fill(line)].join("\n");
  };
  const writes=[];
  const observe=r=>{if(new URL(r.url()).pathname.startsWith("/api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))writes.push(r.method());};
  page.on("request",observe);
  try{
    for(const [rows,cols] of [[1001,1],[1,101]]){
      const invalid=source(rows,cols);await body.fill(invalid);
      await button("変換候補を更新").click();
      await page.locator("#native-status").filter({hasText:"変換候補 0件"}).waitFor();
      assert.equal(await body.inputValue(),invalid,"[native-markdown-axes-retained]");
      assert.equal(await book.inputValue(),before);
    }
    for(const [invalid,message] of [[source(51,100),"5,000個"],[source(1,1,"😀".repeat(8001)),"8,000文字"]]){
      await body.fill(invalid);await button("変換候補を更新").click();
      await page.locator("#native-candidate").selectOption("0");
      await button("表計算に変換").click();
      await page.locator("#native-status").filter({hasText:message}).waitFor();
      assert.equal(await page.locator("#native-confirm").isVisible(),false);
      assert.equal(await body.inputValue(),invalid,"[native-markdown-cell-bound-retained]");
      assert.equal(await book.inputValue(),before);
    }
    assert.deepEqual(writes,[],"[native-markdown-invalid-no-write]");
    const oversized=source(1000,5);await body.fill(oversized);
    await button("変換候補を更新").click();await page.locator("#native-candidate").selectOption("0");
    await button("表計算に変換").click();await button("変換を確定").click();
    const local=await book.inputValue(),localBody=await body.inputValue();
    assert.equal(JSON.parse(local).tables[0].sheets[0].rows.length,1000);
    // #205: the exact normalized-size preflight now rejects on the client. Verify the actual
    // error and zero browser writes, then independently submit the same impossible native data
    // as an older client, so the server's 422 and atomic persistence boundary remain tested.
    await button("下書きを保存").click();
    await page.locator("#operation-status").filter({hasText:"500 KB以内"}).waitFor();
    assert.deepEqual(writes,[]);
    assert.equal(await book.inputValue(),local);assert.equal(await body.inputValue(),localBody);
    const oversizedBook=JSON.parse(local);
    oversizedBook.placements=oversizedBook.tables.map(table=>({section:1,table:table.id}));
    const failure=await page.request.put(origin+"api/"+resource+"/personal-draft",{
      headers:{Authorization:"Bearer browser-fixture"},
      data:{title:"Markdown変換の実境界",text:localBody,expected:doc.sequence,generation:oldDraft.draft?.generation||0,
        spreadsheet:oversizedBook,attachments:[]},
    });
    assert.equal(failure.status(),422);assert.match(await failure.text(),/500 KB/);
    assert.deepEqual(writes,[]);
    assert.deepEqual(await api(resource+"/personal-draft"),oldDraft,"[native-markdown-oversize-no-persist]");
    await button("表計算の操作を元に戻す").click();
    assert.equal(await body.inputValue(),oversized,"[native-markdown-oversize-undo]");
    await body.fill(source(1,100));await button("変換候補を更新").click();await page.locator("#native-candidate").selectOption("0");
    await button("表計算に変換").click();await button("変換を確定").click();
    const persisted=page.waitForResponse(r=>r.request().method()==="PUT"&&r.url().endsWith("/personal-draft"));
    await button("下書きを保存").click();assert.equal((await persisted).status(),200);
    const draft=(await api(resource+"/personal-draft")).draft.spreadsheet;
    assert.equal(draft.tables.length,1);
    assert.equal(draft.tables[0].sheets[0].columns.length,100,"[native-markdown-corrected-http-readback]");
    assert.equal(draft.tables[0].sheets[0].cells.length,100);
    assert.deepEqual(writes,["PUT"]);
  }finally{page.off("request",observe);}
};

// 5,000個の入力領域と実セル数、TSV容量と正規化後容量を混同しない。
module.exports.pasteBounds=async function pasteBounds(page,origin,api,project){
  const doc=await api("documents","POST",{project}),resource="documents/"+doc.id,id=doc.id+"/paste";
  const sheet={id:"sheet",name:"貼付",rows:Array.from({length:82},(_,i)=>({id:"r"+(i+1)})),
    columns:Array.from({length:100},(_,i)=>({id:"c"+(i+1)})),cells:[]};
  await api(resource+"/revisions","POST",{title:"貼付境界",expected:doc.sequence,
    sections:[{heading:"合成",text:"<!--表計算:"+id+"-->"}],
    spreadsheet:{format_version:1,document:doc.id,placements:[{section:1,table:id}],tables:[{id,name:"貼付",sheets:[sheet]}]}});
  const published=await api(resource),initial=await api(resource+"/personal-draft");
  const loaded=page.waitForResponse(r=>r.request().method()==="GET"&&new URL(r.url()).pathname==="/api/"+resource+"/personal-draft");
  await page.goto(origin+"#/workspace/"+doc.id);assert.equal((await loaded).status(),200);
  await page.locator("#title").waitFor();
  await page.waitForFunction(()=>document.getElementById("title")?.value==="貼付境界");
  const button=name=>page.getByRole("button",{name,exact:true}),book=page.locator("#native-book");
  const original=await book.inputValue(),body=await page.locator("#body").inputValue();
  await page.locator("#native-tools summary").click();
  await page.locator("#native-existing").selectOption(id);await button("表計算を編集").click();
  const dialog=page.locator("#native-grid-dialog"),first=page.locator('#grid-scroll [data-grid-row="0"][data-grid-column="0"]');
  await first.click();await dialog.getByText("コピー・連続入力・検索置換",{exact:true}).click();
  const input=page.locator("#grid-paste-text"),writes=[];
  const observe=r=>{if(new URL(r.url()).pathname.startsWith("/api/")&&["POST","PUT","PATCH","DELETE"].includes(r.method()))writes.push(r.method());};
  page.on("request",observe);
  try{
    const sparse=Array.from({length:50},()=>Array(100).fill(""));
    sparse[0][0]="先頭";sparse[49][99]="末尾";
    await input.fill(sparse.map(row=>row.join("\t")).join("\n"));
    await button("TSVを値として貼り付け").click();
    await first.filter({hasText:"先頭"}).waitFor();
    assert.equal(await first.innerText(),"先頭","[grid-paste-5000-sparse]");
    const rows=(r,c)=>Array(r).fill(Array(c).fill("x").join("\t")).join("\n");
    const hundredKB=("x".repeat(7999)+"\n").repeat(12)+"x".repeat(4000);
    assert.equal(Buffer.byteLength(hundredKB),100000);
    for(const [raw,message] of [[rows(61,82),"行列数の上限"],[rows(50,100),"保存容量"],[hundredKB+"x","100KB以内"]]){
      await input.fill(raw);await button("TSVを値として貼り付け").click();
      await page.locator("#grid-message").filter({hasText:message}).waitFor();
      assert.equal(await input.inputValue(),raw,"[grid-paste-invalid-input-kept]");
      if(message!=="保存容量"){assert.equal(await input.getAttribute("aria-invalid"),"true");assert.equal(await input.evaluate(e=>document.activeElement===e),true,"[grid-tsv-parser-focus]")}
      else assert.equal(await input.getAttribute("aria-invalid"),null,"正本の表容量超過とTSV構文エラーを区別する");
      assert.equal(await first.innerText(),"先頭");
      assert.equal(await book.inputValue(),original);
    }
    await input.fill(hundredKB);await button("TSVを値として貼り付け").click();
    assert.equal((await first.innerText()).length,7999);
    await button("行列・セルの操作を元に戻す").click();assert.equal(await first.innerText(),"先頭");
    assert.deepEqual(writes,[],"[grid-paste-before-save-no-write]");
    await button("本文へ反映して戻る").click();
    const local=JSON.parse(await book.inputValue()).tables[0].sheets[0];
    assert.deepEqual(local.cells.map(c=>[c.row,c.column,c.input.value]),[["r1","c1","先頭"],["r50","c100","末尾"]],"[grid-paste-invalid-atomic]");
    const saved=page.waitForResponse(r=>r.request().method()==="PUT"&&r.url().endsWith("/personal-draft"));
    await button("下書きを保存").click();assert.equal((await saved).status(),200);
    const read=(await api(resource+"/personal-draft")).draft;
    assert.notDeepEqual(read,initial.draft);
    assert.equal(read.text,body);assert.deepEqual(read.spreadsheet.tables[0].sheets[0].cells.map(c=>[c.row,c.column,c.input.value]),
      [["r1","c1","先頭"],["r50","c100","末尾"]],"[grid-paste-http-readback]");
    assert.deepEqual((await api(resource)).spreadsheet,published.spreadsheet);
    assert.deepEqual(writes,["PUT"]);
  }finally{page.off("request",observe);}
};
