const assert=require("node:assert/strict");
const {execFileSync}=require("node:child_process");
const path=require("node:path");
module.exports=async function knowledge(browser,portal,guideCapture){
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const actors={admin:"browser-fixture",writer:"editor-fixture",reader:"reader-fixture"};
  const contexts={};
  try{
    for(const [key,token] of Object.entries(actors)){
      const context=contexts[key]=await browser.newContext({locale:"ja-JP"});
      await context.addInitScript(({origin,token})=>{if(location.origin===origin)localStorage.setItem("access",token);},{origin:new URL(portal).origin,token});
    }
    async function api(actor,path,status,data,method=data?"POST":"GET"){
      const response=await contexts[actor].request.fetch(portal+"api/"+path,{method,data,
        headers:{Authorization:"Bearer "+actors[actor]}});
      assert.equal(response.status(),status,path+" "+await response.text());
      return response.json();
    }
    const group=(name,kind,leaders,members=[],options={})=>api("admin","groups",201,{name,kind,leaders,members,...options});
    const project=await group("知識検査の合成班","プロジェクト",["writer"],[]);
    const secret=await group("検索非許可の合成班","プロジェクト",["writer"],[]);
    async function publish(title,heading,text,settings={},metadata=[]){
      const doc=await api("writer","documents",201,{project:project.id,...settings});
      const saved=await api("writer","documents/"+doc.id+"/revisions",201,{
        expected:doc.sequence,title,sections:[{heading,text}],metadata,
      });
      if(heading.includes("専用意味試験百")){
        const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
        execFileSync(python,["-m","tests.e2e.model_fixture100",saved.published],{encoding:"utf8"});
      }
      return saved;
    }
    async function pageFor(actor,route,heading){
      const page=await contexts[actor].newPage();
      await page.goto(portal+route);
      await page.getByRole("heading",{name:heading,level:1,exact:true}).waitFor();
      return page;
    }
    // KNOW-002: deterministic synthetic embeddings reach actual worker -> DB -> backend rank -> rendered result.
    const relevant=await publish("切り戻し手順（合成）","専用意味試験百 切り戻し","変更前の構成に戻します。");
    const unrelated=await publish("食事手順（合成）","専用意味試験百 食事","弁当を受け取ります。");
    const search=await pageFor("reader","#/documents","文書");
    const query="合成ロールバック百";
    const awaited=search.waitForResponse(r=>new URL(r.url()).pathname==="/api/search"&&r.request().method()==="POST");
    await search.locator("#search").fill(query);
    await search.getByRole("button",{name:"検索",exact:true}).click();
    const searchResponse=await awaited;
    assert.equal(searchResponse.status(),200,"[manual-semantic-search-status]");
    assert.deepEqual(searchResponse.request().postDataJSON(),{query},"[manual-semantic-search-query]");
    const hits=await searchResponse.json();
    assert.ok(hits.some(h=>h.document===relevant.id&&h.revision===relevant.published&&h.section===1));
    assert.ok(!hits.some(h=>h.document===unrelated.id));
    await search.getByRole("link",{name:"文書を開く",exact:true}).first().waitFor();
    const shown=search.locator("article strong").filter({hasText:/^切り戻し手順（合成）$/});
    await shown.waitFor();
    assert.ok(await shown.isVisible(),"[manual-semantic-search-shown]");
    assert.equal(await search.locator("article strong").filter({hasText:/^食事手順（合成）$/}).count(),0);
    if(guideCapture) await guideCapture(search,"100-semantic-search",shown);
    await search.close();

    async function ask(page,question){
      await page.locator("#question").fill(question);
      const pending=page.waitForResponse(r=>new URL(r.url()).pathname==="/api/answers"&&r.request().method()==="POST");
      await page.getByRole("button",{name:"根拠を調べる",exact:true}).click();
      const response=await pending;
      assert.equal(response.status(),200);
      const result=await response.json();
      await page.getByRole("heading",{name:result.citations.length?"回答":"根拠不足",exact:true}).waitFor();
      await page.locator("article").getByText(result.answer,{exact:true}).first().waitFor();
      return result;
    }
    const questions=await pageFor("reader","#/questions","質問");
    // KNOW-037: injected model failure, lexical recovery with real citation, then no-evidence refusal.
    const fallbackText="遷移縮退百は所定の手順で確認します。";
    const fallback=await publish("遷移縮退百の手順","専用意味試験百 切り戻し",fallbackText);
    const rescued=await ask(questions,"遷移縮退百");
    assert.deepEqual(rescued.citations.map(h=>[h.document,h.revision,h.section]),[[fallback.id,fallback.published,1]]);
    assert.ok(await questions.locator("article").getByText(rescued.answer,{exact:true}).first().isVisible(),
      "[manual-question-fallback-shown]");
    if(guideCapture) await guideCapture(questions,"100-fallback-grounding",questions.locator("article").getByText(rescued.answer,{exact:true}).first());
    const missing=await ask(questions,"無関係百鼠");
    assert.equal(missing.status,"根拠不足");assert.deepEqual(missing.citations,[]);
    // KNOW-038: actual API receives synthetic invalid IDs and a duplicate from candidate selector.
    const boundary=await publish("候補境界百の手順","候補境界百","候補境界百は許可された版だけ表示します。");
    const hidden=await publish("候補境界百の非許可文書","候補境界百","候補境界百の非許可本文。",{viewers:[secret.id]});
    await api("reader","documents/"+hidden.id,404);
    const answer=await ask(questions,"候補境界百");
    assert.deepEqual(answer.citations.map(h=>[h.document,h.revision,h.section]),[[boundary.id,boundary.published,1]]);
    assert.ok(!JSON.stringify(answer).includes(hidden.id));
    assert.equal(await questions.getByText("候補境界百の非許可本文。",{exact:true}).count(),0);
    const source=questions.getByRole("link",{name:"引用した版と節を開く",exact:true});
    assert.equal(await source.count(),1);
    const citation=await source.getAttribute("href");
    assert.ok(citation.includes(boundary.id)&&citation.includes(boundary.published));
    if(guideCapture) await guideCapture(questions,"100-candidate-boundary",source);

    // KNOW-040: precise single deadline, then ambiguity in a new published revision is not guessed.
    const deadline=await publish("資材検品の手順（合成）","資材検品の期限","5営業日以内。");
    const question="資材検品の期限はいつまで？";
    const definite=await ask(questions,question);
    assert.equal(definite.answer,"5営業日以内。");
    assert.deepEqual(definite.citations.map(h=>[h.document,h.revision]),[[deadline.id,deadline.published]]);
    await api("writer","documents/"+deadline.id+"/revisions",201,{expected:deadline.sequence,title:"資材検品の手順（合成）",
      sections:[{heading:"資材検品の期限",text:"仮締めは3営業日以内。確定は5営業日以内。"}]});
    const ambiguous=await ask(questions,question);
    assert.equal(ambiguous.status,"根拠不足");assert.deepEqual(ambiguous.citations,[]);
    if(guideCapture) await guideCapture(questions,"100-deadline-ambiguity",questions.getByRole("heading",{name:"根拠不足",exact:true}));
    await questions.close();

    // KNOW-039: alias dictionary, exclusions, same-name classification and nonmember visibility.
    await api("admin","metadata/dict100",200,{label:"合成辞書分類",visibility:"所属者",expected:0},"PUT");
    const first=await group("合成企画","dict100",["writer"],["reader"],{aliases:["PLAN100"],keywords:["立案"],exclusions:["中止"]});
    const second=await group("合成企画","dict100",["browser-user"],[],{aliases:["PLAN100"]});
    const visible=await api("writer","groups",200);
    assert.ok(visible.some(g=>g.id===first.id)&&!visible.some(g=>g.id===second.id));
    const tagged=await publish("辞書候補の合成文書","立案","辞書の利用手順。");
    const editor=await contexts.writer.newPage();
    await editor.goto(portal+"#/workspace/"+tagged.id);
    const body=editor.locator("#body");await body.waitFor();
    const picker=editor.locator("#doc-metadata");
    const suggest=editor.getByRole("button",{name:"本文から分類候補を選択",exact:true});
    await body.fill("## 説明\n中止 立案");
    await suggest.click();
    await editor.getByText("登録済みの分類に一致する候補はありません。",{exact:true}).waitFor();
    const excludedIds=await picker.evaluate(el=>Array.from(el.selectedOptions).map(o=>o.value));
    assert.deepEqual(excludedIds,[],"[dictionary-excluded-selection]");
    await body.fill("## 説明\nＰＬＡＮ１００");
    await suggest.click();
    await editor.locator("#suggestion-result").filter({hasText:"合成企画"}).waitFor();
    const suggestedIds=await picker.evaluate(el=>Array.from(el.selectedOptions).map(o=>o.value));
    assert.deepEqual(suggestedIds,[first.id],"[dictionary-allowed-selection]");
    assert.equal(await picker.locator("option[value='"+second.id+"']").count(),0);
    if(guideCapture) await guideCapture(editor,"100-dictionary-scope",editor.locator("#suggestion-result"));
    const control=await publish("辞書候補の対照文書（合成）","説明","分類を付けない対照文書。");
    const isPublication=req=>req.method()==="POST"&&new URL(req.url()).pathname==="/api/documents/"+tagged.id+"/revisions";
    const writes=[];
    const watch=req=>{if(isPublication(req)) writes.push(req);};
    editor.on("request",watch);
    await editor.getByRole("button",{name:"公開へ",exact:true}).click();
    const pending=editor.waitForResponse(r=>isPublication(r.request()));
    await editor.getByRole("button",{name:"即時公開する",exact:true}).click();
    const response=await pending;
    assert.equal(response.status(),201,"[dictionary-publish-status]");
    assert.deepEqual(response.request().postDataJSON().metadata,[first.id],"[dictionary-publish-metadata]");
    const saved=await response.json();
    assert.notEqual(saved.published,tagged.published);
    await editor.getByText(/公開しました/).first().waitFor();
    assert.equal(writes.length,1,"[dictionary-publish-once]");
    editor.off("request",watch);
    const readback=await api("reader","documents/"+tagged.id,200);
    assert.deepEqual([readback.id,readback.metadata],[saved.published,{[first.id]:first.name}],"[dictionary-publish-readback]");
    await editor.close();

    const catalog=await pageFor("reader","#/documents","文書");
    const filter=catalog.locator("#metadata-filter");
    await filter.waitFor();
    assert.equal(await filter.locator("option[value='"+second.id+"']").count(),0,"[dictionary-filter-hidden-option]");
    await filter.selectOption(first.id);
    const listing=catalog.waitForResponse(r=>new URL(r.url()).pathname==="/api/catalog"&&
      new URL(r.url()).searchParams.get("metadata")===first.id&&r.request().method()==="GET");
    await catalog.getByRole("button",{name:"検索",exact:true}).click();
    const filtered=await listing;
    assert.equal(filtered.status(),200);
    const result=await filtered.json();
    assert.deepEqual(result.rows.map(row=>[row.id,row.revision,row.metadata]),
      [[tagged.id,saved.published,{[first.id]:first.name}]],"[dictionary-filter-result]");
    assert.ok(!result.rows.some(row=>row.id===control.id||row.id===hidden.id));
    await catalog.getByRole("link",{name:"辞書候補の合成文書",exact:true}).waitFor();
    assert.equal(await filter.inputValue(),first.id,"[dictionary-filter-selection]");
    assert.equal(await catalog.getByRole("link",{name:"辞書候補の対照文書（合成）",exact:true}).count(),0,"[dictionary-filter-control-absent]");
    await catalog.close();
  }finally{await Promise.all(Object.values(contexts).map(c=>c.close()));}
};
