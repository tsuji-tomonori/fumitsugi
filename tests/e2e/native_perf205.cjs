const coverage=require("./native_coverage.cjs");
const assert=require("node:assert/strict");
const fixture=require("./native_perf_fixture.json");
const fs=require("node:fs");
const os=require("node:os");
const {samples:count,warmup,inputTarget,derivedTarget,originalRows,originalColumns}=require("./native_perf_contract.json");
function p95(values){return [...values].sort((a,b)=>a-b)[Math.ceil(values.length*.95)-1]}
module.exports=async function nativePerf205(browser,origin,width,external,errors,capture=async()=>{},phase=null){
  const mobile=width!==1280,context=await browser.newContext({locale:"ja-JP",viewport:{width,height:mobile?1024:1000},isMobile:mobile,hasTouch:mobile});
  try{
    await coverage.route(context,origin,external);
    const owner={Authorization:"Bearer browser-fixture"},writer={Authorization:"Bearer editor-fixture"},reviewer={Authorization:"Bearer review-fixture"},reader={Authorization:"Bearer reader-fixture"};
    async function request(resource,method="GET",data,headers=owner){return context.request.fetch(origin+"api/"+resource,{method,data,headers})}
    async function api(resource,method="GET",data,headers=owner){const r=await request(resource,method,data,headers);assert.ok(r.ok(),resource+" "+r.status()+" "+await r.text());return r.json()}
    const groupData={kind:"プロジェクト",name:"性能205 "+width,leaders:["reviewer"],members:["writer"]};
    const group=await api("groups","POST",groupData),doc=await api("documents","POST",{project:group.id,steps:["project_leader"]},writer),resource="documents/"+doc.id;
    const book=JSON.parse(JSON.stringify(fixture).replaceAll("a".repeat(32),doc.id)),id=book.tables[0].id,chart=book.chart_views[0].id;
    const title="性能205 "+width,sections=[{heading:"帳票",text:"前\n<!--表計算:"+id+"-->\n<!--グラフ:"+chart+"-->\n後"}];
    const first=await api(resource+"/revisions","POST",{expected:doc.sequence,title,sections,spreadsheet:book},writer),current=await api(resource+"/votes","POST",{revision:first.draft,expected:first.sequence,accept:true},reviewer);
    const old=await api(resource,"GET",undefined,reader);
    const page=await context.newPage();page.on("pageerror",e=>errors.push(e.message));page.on("console",msg=>{if(msg.type()==="error")console.error(width,msg.text())});
    await page.addInitScript(()=>localStorage.setItem("access","editor-fixture"));await page.goto(origin+"#/workspace/"+doc.id);
    const button=n=>page.getByRole("button",{name:n,exact:true}),body=page.locator("#body");await body.waitFor({timeout:60000});
    assert.ok(phase===null||["input","derived","recovery"].includes(phase));
    const measuredSheet=old.spreadsheet.tables[0].sheets[0];
    const candidateOriginalAdmissible=measuredSheet.rows.length===originalRows&&measuredSheet.columns.length===originalColumns&&
      measuredSheet.cells.filter(c=>c.formula).length===originalRows-1&&measuredSheet.pivot_views.length===1&&old.spreadsheet.chart_views.length===1;
    assert.ok(candidateOriginalAdmissible);
    const metadata={case:"perf-"+width,width,height:mobile?1024:1000,candidateOriginalAdmissible,rows:book.tables[0].sheets[0].rows.length,columns:book.tables[0].sheets[0].columns.length,storedCells:book.tables[0].sheets[0].cells.length,normalizedBytes:Buffer.byteLength(JSON.stringify(old.spreadsheet)),browser:browser.version(),cpu:os.cpus()[0]?.model||"unknown",parallelism:os.availableParallelism()};
    const original=await body.inputValue();await button("整形編集").click();
    if(phase===null){
      const pane=page.locator("[data-inline-pane]").first(),nav=label=>pane.getByRole("button",{name:label,exact:true});
      const selected=pane.locator('[data-inline-table][aria-selected="true"]');
      await nav("次のページ").click();
      assert.equal(await selected.getAttribute("data-inline-row"),"30");
      await selected.locator("button").press("ArrowUp");
      assert.equal(await selected.getAttribute("data-inline-row"),"29");
      assert.ok(await selected.locator("button").evaluate(el=>document.activeElement===el));
      await nav("末尾へ").click();
      assert.equal(await pane.locator('[data-inline-row="999"][data-inline-column="2"]').innerText(),"2000");
      if(mobile)await capture(page,"native-pages-editor-768",nav("先頭へ"));else await capture(page,"native-pages-editor",nav("先頭へ"));
      await nav("先頭へ").click();
      assert.equal(await selected.getAttribute("data-inline-row"),"0");
    }
    await button("表を拡大表示").click();
    const dialog=page.locator("#native-grid-dialog"),grid=page.locator("#grid-scroll"),cell=(r,c)=>grid.locator('[data-grid-row="'+r+'"][data-grid-column="'+c+'"]'),msg=page.locator("#grid-message");
    assert.match(await msg.innerText(),/1000行 × 20列/);assert.equal(await grid.locator("table").getAttribute("aria-rowcount"),"1001");
    if(mobile)await capture(page,"native-perf-capacity-768",msg);else await capture(page,"native-perf-capacity",msg);
    async function select(r,c){if(mobile)await cell(r,c).tap();else await cell(r,c).click()}
    async function prepare(value){await button("セルを編集").click();await page.locator("#grid-value-kind").selectOption("number");await page.locator("#grid-value").fill(String(value))}
    async function measure(value,aggregate=null){
      await prepare(value);
      // The measurement begins on the real commit click, ends after the correct input and dependent
      // DOM values have appeared and Chromium has produced the following frame. No Playwright wait
      // latency or file content enters the receipt.
      await page.evaluate(({value,aggregate})=>{
        const commit=[...document.querySelectorAll("#grid-cell-editor button")].find(b=>b.textContent==="セル入力を確定");
        window.perfReceipt=null;
        window.perfHandles=Array.from(document.querySelectorAll("#grid-scroll [data-range-handle]"));
        commit.addEventListener("click",()=>{
          const start=performance.now(),check=()=>{
            const target=document.querySelector('#grid-scroll [data-grid-row="1"][data-grid-column="1"]');
            const result=document.querySelector('#grid-scroll [data-grid-row="1"][data-grid-column="2"]');
            if(target?.textContent.trim()!==String(value)||result?.textContent.trim()!==String(value*2))return;
            if(aggregate!==null&&!Array.from(document.querySelectorAll('#grid-live-charts [data-chart-mark]')).some(e=>(e.getAttribute('aria-label')||'').endsWith(': '+aggregate+' 円')))return;
            if(!document.querySelector('#grid-cell-editor').hidden)return;
            observer.disconnect();requestAnimationFrame(()=>{window.perfReceipt=performance.now()-start});
          };
          const observer=new MutationObserver(check);observer.observe(document.querySelector("#native-grid-dialog"),{subtree:true,childList:true,attributes:true,characterData:true});check();
        },{once:true,capture:true});
      },{value,aggregate});
      await button("セル入力を確定").click();
      await page.waitForFunction(()=>typeof window.perfReceipt==="number",null,{timeout:10000});
      const elapsed=await page.evaluate(()=>window.perfReceipt);assert.ok(Number.isFinite(elapsed)&&elapsed>=0);
      assert.equal(await page.evaluate(()=>window.perfHandles.length===2&&window.perfHandles.every(handle=>handle.isConnected)&&document.querySelectorAll("#grid-scroll [data-range-handle]").length===2),true);
      return elapsed;
    }
    // Real scroll and keyboard movement reach the last large-table window and return.
    await select(1,1);await grid.evaluate(e=>{e.scrollTop=600;e.scrollLeft=350});await cell(1,1).press("Control+ArrowDown");
    const visible=await grid.locator("[data-grid-row]").evaluateAll(v=>Math.max(...v.map(e=>Number(e.dataset.gridRow))));assert.ok(visible===999,visible);
    await grid.locator('[role="gridcell"][tabindex="0"]').press("Control+ArrowUp");await select(1,1);
    const input=[],derived=[];
    if(phase===null||phase==="input"){
    // Queue a real commit then immediately cancel the pending calculation; the entered number
    // is retained, no cell or old version changes. A subsequent real click is a fresh request.
    await prepare(600);
    await page.evaluate(()=>{
      const commit=[...document.querySelectorAll("#grid-cell-editor button")].find(b=>b.textContent==="セル入力を確定");commit.click();
      document.querySelector("#grid-calculation-cancel").click();
    });
    assert.match(await msg.innerText(),/中断/);assert.equal(await page.locator("#grid-value").inputValue(),"600");assert.equal(await cell(1,1).innerText(),"2");if(mobile)await capture(page,"native-perf-cancel-768",msg);else await capture(page,"native-perf-cancel",msg);await button("セル入力を取消").click();
    // A changed text while an older queued commit is pending must not be applied.
    await prepare(601);await page.evaluate(()=>{[...document.querySelectorAll("#grid-cell-editor button")].find(b=>b.textContent==="セル入力を確定").click();document.querySelector("#grid-value").value="602"});
    await page.waitForFunction(()=>document.querySelector("#grid-message").textContent.includes("入力が変わりました"));assert.equal(await page.locator("#grid-value").inputValue(),"602");assert.equal(await cell(1,1).innerText(),"2");if(mobile)await capture(page,"native-perf-changed-768",msg);else await capture(page,"native-perf-changed",msg);await button("セル入力を取消").click();
    await coverage.checkpoint("perf-"+width+"-queue",page);
    for(let i=0;i<warmup+count;i++){const elapsed=await measure(100+i);if(i>=warmup)input.push(elapsed)}
    await coverage.checkpoint("perf-"+width+"-input",page);
    if(phase==="input"){
      assert.equal((await api(resource+"/personal-draft","GET",undefined,writer)).draft,null);
      assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
      await page.close();return {...metadata,operation:phase,input,inputP95:p95(input)};
    }
    }else if(phase==="derived"){
      // An independently recreated fixture reaches the identical starting value
      // by a real edit, not a copied database or fabricated timing sample.
      await measure(100+warmup+count-1);
    }else{
      // Recovery needs the same final workbook, not a second graph-preview
      // journey. Both 30-sample arrays are still measured in separate stages.
      // Establish the final committed input and dependent cell by actual UI.
      const finalValue=200+warmup+count-1;
      await measure(finalValue);
      assert.equal(await cell(1,1).innerText(),String(finalValue));
      assert.equal(await cell(1,2).innerText(),String(finalValue*2));
    }
    if(phase!=="recovery"){
    await dialog.getByText("関連グラフの更新プレビュー",{exact:true}).click();await page.locator("#grid-live-charts [data-chart-mark]").first().waitFor();
    let unchanged=0;for(let n=6;n<=originalRows;n+=4)unchanged+=n*2;
    for(let i=0;i<warmup+count;i++){const value=200+i,elapsed=await measure(value,unchanged+2*value);if(i>=warmup)derived.push(elapsed)}
    await coverage.checkpoint("perf-"+width+"-derived",page);
    if(mobile)await capture(page,"native-perf-derived-768",page.locator("#grid-live-charts"));else await capture(page,"native-perf-derived",page.locator("#grid-live-charts"));
    if(phase==="derived"){
      assert.equal((await api(resource+"/personal-draft","GET",undefined,writer)).draft,null);
      assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
      await page.close();return {...metadata,operation:phase,derived,derivedP95:p95(derived)};
    }
    }
    if(phase===null){
      const input95=p95(input),derived95=p95(derived);
    console.log(JSON.stringify({width,samples:count,warmup,inputP95:input95,derivedP95:derived95,inputTarget,derivedTarget}));
    }
    if(phase==="recovery"){
      const started=Date.now();
      try{
        // Instrumentation overhead only: one real action, never a retry.
        // The normal 30-second click deadline and the 180-second stage
        // deadline remain unchanged.
        await button("本文へ反映して戻る").click({timeout:60000});
        await dialog.waitFor({state:"hidden"});
      }catch(error){
        const state=await page.evaluate(()=>({dialogOpen:document.querySelector("#native-grid-dialog")?.open??null,notice:document.querySelector("#operation-status")?.textContent??null})).catch(()=>null);
        console.error("instrumented recovery apply",JSON.stringify({elapsedMs:Date.now()-started,state}));
        throw error;
      }
      const savedBook=JSON.parse(await page.locator("#native-book").inputValue());
      const sheet=savedBook.tables[0].sheets[0],originalSheet=old.spreadsheet.tables[0].sheets[0];
      const value=sheet.cells.find(item=>item.row==="r2"&&item.column==="c2"),dependent=sheet.cells.find(item=>item.row==="r2"&&item.column==="c3");
      assert.equal(value.input.value,232);assert.equal(dependent.result.value,464);
      assert.deepEqual(sheet.pivot_views,originalSheet.pivot_views);
      assert.deepEqual(savedBook.chart_views,old.spreadsheet.chart_views);
      await api(resource,"GET",undefined,reader).then(live=>assert.deepEqual(live.spreadsheet,old.spreadsheet));
    }else await button("本文へ反映して戻る").click();
    assert.equal(await body.inputValue(),original);
    // Preserve both existing disconnect paths and inject an explicit HTTP timeout before and after commit.
    let attempts=0,ids=[];await page.route("**/personal-draft",async route=>{
      if(route.request().method()!=="PUT")return route.continue();
      attempts++;ids.push(route.request().postDataJSON().retry_id);
      if(attempts===1)return route.abort("failed");
      if(attempts===2)return route.fulfill({status:504,json:{detail:"応答の期限を超えました。"}});
      if(attempts===3){const response=await route.fetch();assert.equal(response.status(),200);return route.abort("failed")}
      if(attempts===4){const response=await route.fetch();assert.equal(response.status(),200);return route.fulfill({status:504,json:{detail:"応答の期限を超えました。"}})}
      if(attempts===5){const response=await route.fetch();return route.fulfill({response,body:"{"})}
      if(attempts===6){const response=await route.fetch();return route.fulfill({response,body:"{}"})}
      return route.continue();
    });
    const unsavedTitle=await page.locator("#title").inputValue(),unsavedBook=JSON.parse(await page.locator("#native-book").inputValue());
    async function saveFailure(){
      await button("下書きを保存").click();
      await page.waitForFunction(()=>document.body.innerText.includes("入力内容はこの画面に残っています")&&[...document.querySelectorAll("button")].some(b=>b.textContent==="下書きを保存"&&!b.disabled));
      assert.equal(await page.locator("#title").inputValue(),unsavedTitle);assert.equal(await body.inputValue(),original);
      assert.deepEqual(JSON.parse(await page.locator("#native-book").inputValue()),unsavedBook);
      assert.match(await page.locator("#native-book").inputValue(),/"value":\s*232/);
    }
    async function publishedUnchanged(){
      const live=await api(resource,"GET",undefined,reader);
      assert.equal(live.id,old.id);assert.deepEqual(live.sections,old.sections);assert.deepEqual(live.spreadsheet,old.spreadsheet);
    }
    async function timeoutFailure(expected){
      const waiting=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT"&&r.status()===504);
      await saveFailure();const response=await waiting;
      const stored=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;
      assert.deepEqual(stored,expected);await publishedUnchanged();
      return {status:response.status(),generation:stored===null?null:stored.generation};
    }
    await saveFailure();assert.equal((await api(resource+"/personal-draft","GET",undefined,writer)).draft,null);
    if(mobile)await capture(page,"native-perf-save-failure-768",page.locator("#operation-status"));else await capture(page,"native-perf-save-failure",page.locator("#operation-status"));
    const before=await timeoutFailure(null);
    await saveFailure();const committedDraft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;
    // API Cell schema materializes the two optional nulls absent from an edited literal.
    // Do not discard any fields from either complete workbook.
    const expectedSavedBook=structuredClone(unsavedBook);
    for(const table of expectedSavedBook.tables)for(const sheet of table.sheets)for(const cell of sheet.cells){
      if(!Object.hasOwn(cell,"formula"))cell.formula=null;
      if(!Object.hasOwn(cell,"result"))cell.result=null;
    }
    assert.equal(committedDraft.generation,1);assert.equal(committedDraft.title,unsavedTitle);assert.equal(committedDraft.text,original);assert.deepEqual(committedDraft.spreadsheet,expectedSavedBook);
    const after=await timeoutFailure(committedDraft);
    await saveFailure();assert.deepEqual((await api(resource+"/personal-draft","GET",undefined,writer)).draft,committedDraft);
    await saveFailure();assert.deepEqual((await api(resource+"/personal-draft","GET",undefined,writer)).draft,committedDraft);
    const saving=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT"&&r.status()===200);await button("下書きを保存").click();const savedResponse=await saving;
    await page.waitForFunction(()=>document.body.innerText.includes("下書きを保存しました"));
    if(mobile)await capture(page,"native-perf-save-retry-768",page.locator("#operation-status"));else await capture(page,"native-perf-save-retry",page.locator("#operation-status"));
    assert.equal(attempts,7);assert.ok(ids.every(v=>v===ids[0]&&/^[0-9a-f]{32}$/.test(v)));
    await coverage.checkpoint("perf-"+width+"-retry",page);
    const savedDraft=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;
    assert.deepEqual(savedDraft,committedDraft);await publishedUnchanged();
    const timeoutRecovery={before,after,retryAttempts:attempts,retryStatus:savedResponse.status(),finalGeneration:savedDraft.generation};
    await page.unroute("**/personal-draft");
    // During the response of a successful save, change the live editor. Its newer input must
    // survive and be saved as the next generation, not replaced by the response body.
    let release,committed;const hold=new Promise(resolve=>release=resolve),sent=new Promise(resolve=>committed=resolve);
    await page.route("**/personal-draft",async route=>{if(route.request().method()!=="PUT")return route.continue();const res=await route.fetch();committed();await hold;return route.fulfill({response:res})});
    await page.locator("#title").fill(title+" 保存開始");await button("下書きを保存").click();await sent;await page.locator("#title").fill(title+" 保存中の変更");release();
    await page.waitForFunction(()=>document.body.innerText.includes("保存中に変更した入力は未保存"));
    assert.equal(await page.locator("#title").inputValue(),title+" 保存中の変更");
    if(mobile)await capture(page,"native-perf-save-concurrent-768",page.locator("#operation-status"));else await capture(page,"native-perf-save-concurrent",page.locator("#operation-status"));
    assert.equal((await api(resource+"/personal-draft","GET",undefined,writer)).draft.title,title+" 保存開始");
    await page.unroute("**/personal-draft");
    const again=page.waitForResponse(r=>r.url().endsWith("/personal-draft")&&r.request().method()==="PUT"&&r.status()===200);await button("下書きを保存").click();await again;
    const final=(await api(resource+"/personal-draft","GET",undefined,writer)).draft;
    assert.equal(final.generation,3);assert.equal(final.title,title+" 保存中の変更");assert.deepEqual((await api(resource,"GET",undefined,reader)).spreadsheet,old.spreadsheet);
    await coverage.checkpoint("perf-"+width+"-concurrent",page);
    await page.close();
    if(phase==="recovery")return {...metadata,operation:phase,timeoutRecovery};
    assert.equal(phase,null);
    const published=await context.newPage();
    published.on("pageerror",error=>errors.push(error.message));
    await published.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
    await published.goto(origin+"#/documents/"+doc.id);
    const table=published.locator(".reader-section .native-table").first(),nav=label=>table.getByRole("button",{name:label,exact:true});
    await nav("末尾へ").click({timeout:60000});
    assert.equal(await table.locator('[data-native-row="999"][data-native-column="2"]').innerText(),"2000");
    if(mobile)await capture(published,"native-pages-reader-768",nav("前のページ"));else await capture(published,"native-pages-reader",nav("前のページ"));
    await nav("先頭へ").click();
    assert.equal(await table.locator('[data-native-row="1"][data-native-column="2"]').innerText(),"4");
    await published.close();
    const input95=p95(input),derived95=p95(derived);
    return {...metadata,input,derived,timeoutRecovery,inputP95:input95,derivedP95:derived95,thresholdMetWithinLegalFixture:input95<=inputTarget&&derived95<=derivedTarget};
  }finally{await context.close()}
};
