const assert = require("node:assert/strict");

module.exports = async function listReturn(browser, origin,guideCapture) {
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const fixture = await browser.newContext();
  try {
    async function api(path, status, method="GET", data) {
      const result=await fixture.request.fetch(new URL("api/"+path,origin).href,{
        method,data,headers:{Authorization:"Bearer browser-fixture"},
      });
      assert.equal(result.status(),status,path);
      return result.json();
    }
    const audience=await api("groups",201,"POST",{
      kind:"プロジェクト",name:"一覧復帰の閲覧者",leaders:["browser-user"],members:["reader"],
    });
    const scope=await api("groups",201,"POST",{
      kind:"プロジェクト",name:"一覧復帰の合成スペース",leaders:["browser-user"],members:["reader"],
      viewers:[audience.id],
    });
    await api("metadata/list-retry-scope",200,"PUT",{label:"一覧復帰の属性",visibility:"全員",expected:0});
    const tag=await api("groups",201,"POST",{
      kind:"list-retry-scope",name:"一覧復帰の分類",leaders:["browser-user"],
    });
    const docs=new Map();
    for(let i=1;i<=20;i++){
      const fresh=await api("documents",201,"POST",{project:scope.id});
      const title="工程監査の確認 "+String(i).padStart(2,"0");
      await api("documents/"+fresh.id+"/revisions",201,"POST",{
        expected:fresh.sequence,title,metadata:[tag.id],
        sections:[{heading:"工程監査",text:"工程監査の作業記録。"+"検証結果を根拠と照合します。".repeat(24)}],
      });
      docs.set(fresh.id,title);
    }

    const narrow=await browser.newContext({locale:"ja-JP",isMobile:true,hasTouch:true,viewport:{width:390,height:844}});
    try{
      const page=await narrow.newPage();
      await page.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
      const [saved,title]=docs.entries().next().value;
      await page.goto(new URL("#document/"+saved,origin).href);
      await page.getByRole("heading",{name:title,level:1,exact:true}).waitFor();
      await page.getByRole("button",{name:"お気に入りに追加",exact:true}).click();
      await page.getByText("お気に入りに追加しました。",{exact:true}).waitFor();
      const noMatch=new URLSearchParams({shelf:"お気に入り",space:scope.id,q:"zzzzunknownfixture",p:"2"});
      await page.goto(new URL("#/documents?"+noMatch,origin).href);
      await page.getByText("該当する公開文書がありません。",{exact:true}).waitFor();
      const clear=page.getByRole("link",{name:"検索条件を解除",exact:true});
      const clearRoute=new URL(await clear.getAttribute("href"),origin);
      const remaining=new URLSearchParams(clearRoute.hash.split("?")[1]);
      assert.deepEqual([...remaining].sort(),[["shelf","お気に入り"],["space",scope.id]],
        "検索条件の解除でお気に入り・スペースを維持し、語句とページだけを外す");
      await clear.tap();
      await page.waitForURL(clearRoute.href);
      await page.getByRole("link",{name:title,exact:true}).waitFor();
      assert.equal(await page.locator("article .count").innerText(),"1件");
      assert.equal(await page.locator("#search").inputValue(),"");
      await page.getByRole("button",{name:"解除",exact:true}).click();
      await page.getByText("該当する公開文書がありません。",{exact:true}).waitFor();
      assert.equal(await clear.count(),0,"検索していない空のスペースに解除を表示しない");
    }finally{
      await narrow.close();
    }

    for(const width of [1280,390]){
      const mobile=width===390;
      const actor=await browser.newContext({locale:"ja-JP",isMobile:mobile,hasTouch:mobile,
        viewport:{width,height:mobile?844:760}});
      try{
        const page=await actor.newPage();
        await page.addInitScript(()=>{
          if(!localStorage.getItem("access")) localStorage.setItem("access","reader-fixture");
        });
        await page.goto(new URL("#/documents?"+new URLSearchParams({space:scope.id,tag:tag.id}),origin).href);
        const query=page.locator("#search");
        const filters=page.locator(".filters");
        const open=page.getByRole("link",{name:"文書を開く",exact:true});
        await query.fill("工程監査");
        await filters.getByRole("button",{name:"検索",exact:true}).click();
        await page.waitForURL(url=>new URLSearchParams(url.hash.split("?")[1]).get("q")==="工程監査");
        await open.first().waitFor();
        await page.getByRole("navigation",{name:"ページ送り"}).getByRole("link",{name:"2",exact:true}).press("Enter");
        const count=page.locator("article .count");
        await count.filter({hasText:/20件\s*2 \/ 2 ページ/}).waitFor();
        const listURL=page.url();
        const params=new URLSearchParams(new URL(listURL).hash.split("?")[1]);
        assert.deepEqual([params.get("q"),params.get("space"),params.get("p")],["工程監査",scope.id,"2"]);
        await require("./search_retry115.cjs")(page,width,scope.id);
        await filters.locator("summary").click();
        const link=open.nth(7);
        const href=await link.getAttribute("href");
        const following=await open.nth(8).getAttribute("href");
        const key=href.split("?")[0].split("/").at(-1);
        assert.ok(docs.has(key));
        async function enter() {
          await link.evaluate(element=>{
            element.scrollIntoView({block:"center"});
            element.focus({preventScroll:true});
          });
          assert.equal(await link.evaluate(element=>document.activeElement===element),true);
          const prior=await page.evaluate(()=>scrollY);
          assert.ok(prior>200);
          await page.keyboard.press("Enter");
          await page.getByRole("heading",{name:docs.get(key),level:1,exact:true}).waitFor();
          return prior;
        }
        for(const method of ["一覧に戻る","ブラウザーの履歴"]){
          const scroll=await enter();
          if(method==="一覧に戻る") await page.getByRole("link",{name:method,exact:true}).press("Enter");
          else await page.goBack();
          await page.waitForURL(listURL);
          await count.filter({hasText:/20件\s*2 \/ 2 ページ/}).waitFor();
          assert.equal(await query.inputValue(),"工程監査");
          assert.equal(await filters.evaluate(element=>element.open),false);
          const layout=await page.evaluate(async ()=>{
            await new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(done)));
            return {width:innerWidth,content:document.documentElement.scrollWidth,y:scrollY,
              focus:document.activeElement.getAttribute("href")};
          });
          assert.equal(layout.width,width);
          assert.ok(layout.content<=width);
          assert.ok(Math.abs(layout.y-scroll)<=2,
            width+"px: "+method+"でスクロール位置を復元 "+JSON.stringify({scroll,layout}));
          assert.equal(await page.evaluate(()=>document.activeElement.getAttribute("href")),href,
            width+"px: "+method+"で開いた文書のリンクに焦点を戻す");
          await page.keyboard.press("Tab");
          assert.equal(await page.evaluate(()=>document.activeElement.getAttribute("href")),following);
          assert.ok(await page.evaluate(()=>scrollY>200));
        }

        // 掲載停止の後は、以前に記録したリンクの焦点を一覧に復元しない。
        if(mobile){
          await enter();
          const ownerView=await api("documents/"+key+"?workspace=true",200);
          await api("documents/"+key+"/publication",200,"POST",{action:"掲載停止",expected:ownerView.settings.sequence});
          await page.getByRole("link",{name:"一覧に戻る",exact:true}).press("Enter");
          await page.waitForURL(listURL);
          await count.filter({hasText:/19件\s*2 \/ 2 ページ/}).waitFor();
          assert.equal(await page.getByText(docs.get(key),{exact:true}).count(),0);
          assert.equal(await page.locator("article a").evaluateAll((links,route)=>
            links.some(item=>item.getAttribute("href")===route),href),false);
          assert.equal(await page.locator("article h1").evaluate(element=>document.activeElement===element),true);

          // 2ページ目を見ている間に最後のページがなくなっても、過去のURLや題名は残さない。
          const disappearing=await open.first().getAttribute("href");
          const disappearingKey=disappearing.split("?")[0].split("/").at(-1);
          assert.ok(disappearingKey!==key && docs.has(disappearingKey));
          await open.first().press("Enter");
          await page.getByRole("heading",{name:docs.get(disappearingKey),level:1,exact:true}).waitFor();
          const historyLength=await page.evaluate(()=>history.length);
          const stopped=[disappearingKey,...[...docs.keys()].filter(id=>id!==key && id!==disappearingKey).slice(0,9)];
          for(const id of stopped){
            const owner=await api("documents/"+id+"?workspace=true",200);
            await api("documents/"+id+"/publication",200,"POST",{action:"掲載停止",expected:owner.settings.sequence});
          }
          await page.goBack();
          await count.filter({hasText:/^9件$/}).waitFor();
          const corrected=new URLSearchParams(new URL(page.url()).hash.split("?")[1]);
          assert.deepEqual([...corrected].sort(),[["q","工程監査"],["space",scope.id],["tag",tag.id]],
            "最後のページが消えたら、検索語とスペースを保った実在するページのURLへ戻る");
          assert.equal(await page.evaluate(()=>history.length),historyLength,"補正で履歴を追加しない");
          assert.equal(await page.getByRole("navigation",{name:"ページ送り"}).count(),0);
          assert.equal(await query.inputValue(),"工程監査");
          assert.equal(await filters.evaluate(element=>element.open),false);
          assert.equal(await open.count(),9);
          for(const id of stopped) assert.equal(await page.getByText(docs.get(id),{exact:true}).count(),0);
          assert.equal(await page.evaluate(()=>scrollY),0);
          assert.equal(await page.locator("article h1").evaluate(element=>document.activeElement===element),true);
          await page.keyboard.press("Tab");
          assert.equal(await page.evaluate(()=>document.activeElement.closest("article")!==null),true);
          console.log("UI-003: 390pxでブラウザーの戻る操作後、2/2から1/1へ復帰。9件。検索語・スペースを維持し、履歴増加・掲載停止文書・旧位置なし。");

          // 同じタブは別タブからの認証変更で再読込され、以前の題名と件数は残らない。
          const switcher=await actor.newPage();
          await switcher.goto(new URL("auth.json",origin).href);
          const changed=page.waitForResponse(response=>new URL(response.url()).pathname==="/api/me"
            && response.request().headers()["authorization"]==="Bearer editor-fixture");
          await switcher.evaluate(()=>localStorage.setItem("access","editor-fixture"));
          assert.equal((await (await changed).json()).subject,"writer");
          await page.getByText("該当する公開文書がありません。",{exact:true}).waitFor();
          assert.equal(await count.innerText(),"0件");
          assert.equal(await open.count(),0);
          assert.equal(await page.getByText(/^工程監査の確認 [0-9]{2}$/).count(),0);
        }
      } finally {
        await actor.close();
      }
    }

    // 先頭・近傍・節目・末尾を表示するだけでなく、キーボードで実際に移動する。
    const deepScope=await api("groups",201,"POST",{
      kind:"プロジェクト",name:"遠いページの合成スペース",leaders:["browser-user"],members:["reader"],
      viewers:[audience.id],
    });
    for(let i=1;i<=111;i++){
      const fresh=await api("documents",201,"POST",{project:deepScope.id});
      await api("documents/"+fresh.id+"/revisions",201,"POST",{
        expected:fresh.sequence,title:"ページ送り検証 "+String(i).padStart(3,"0"),
        sections:[{heading:"一覧の資料",text:"ページ位置を確認する合成文書です。"}],
      });
    }
    const deep=await browser.newContext({locale:"ja-JP",isMobile:true,hasTouch:true,viewport:{width:390,height:844}});
    try{
      const page=await deep.newPage();
      await page.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
      const legacyLoads=[];
      page.on("request",req=>{const url=new URL(req.url());
        if(req.method()==="GET" && url.pathname==="/api/documents" && !url.search) legacyLoads.push(req.url());});
      const available=page.waitForResponse(value=>new URL(value.url()).pathname==="/api/catalog"
        && new URL(value.url()).searchParams.get("number")==="1");
      await page.goto(new URL("#/documents?space="+deepScope.id,origin).href);
      const first=await (await available).json();
      assert.deepEqual([first.total,first.rows.length,first.rows.every(row=>row.project===deepScope.id)],[111,10,true]);
      const count=page.locator("article .count");
      const pager=page.getByRole("navigation",{name:"ページ送り",exact:true});
      await count.filter({hasText:/111件\s*1 \/ 12 ページ/}).waitFor();
      if(guideCapture) await guideCapture(page,"100-catalog-page-bounded",count);
      assert.equal(await pager.getByRole("link",{name:"10",exact:true}).count(),1,
        "[far-page-milestone] 先頭から節目の10ページへ直接移動できる");
      async function move(to, rows=10){
        const response=page.waitForResponse(value=>new URL(value.url()).pathname==="/api/catalog"
          && new URL(value.url()).searchParams.get("number")===String(to));
        await pager.getByRole("link",{name:String(to),exact:true}).press("Enter");
        const data=await (await response).json();
        assert.deepEqual([data.total,data.number,data.rows.length],[111,to,rows]);
        await count.filter({hasText:new RegExp("111件\\s*"+to+" / 12 ページ")}).waitFor();
        const params=new URLSearchParams(new URL(page.url()).hash.split("?")[1]);
        assert.deepEqual([params.get("space"),params.get("p")],[deepScope.id,String(to)]);
        assert.equal(await page.locator("article .entry").count(),rows);
      }
      await move(10); // 節目
      await move(11); // 近傍
      await move(12,1); // 最後
      assert.equal(await pager.getByRole("link",{name:"次へ",exact:true}).count(),0);
      if(guideCapture) await guideCapture(page,"100-pagination-last",pager);
      await move(1); // 先頭
      assert.equal(await pager.getByRole("link",{name:"前へ",exact:true}).count(),0);
      assert.deepEqual(legacyLoads,[],"ページ遷移で全件取得に戻らない");
      for(const status of [403,404]) {
        const detail="一覧の確認を拒否しました "+status;
        await page.route(url=>url.pathname==="/api/catalog",route=>route.fulfill({status,json:{detail}}),{times:1});
        await pager.getByRole("link",{name:"2",exact:true}).press("Enter");
        await page.getByText(detail,{exact:true}).waitFor();
        assert.deepEqual(legacyLoads,[],"能力がある新版の拒否を旧APIと誤認しない");
        assert.ok(await count.filter({hasText:/111件\s*1 \/ 12 ページ/}).count());
      }
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      console.log("UI-003: 390pxの111件で先頭→節目10→近傍11→最後12→先頭をキーボードで確認。");
    }finally{
      await deep.close();
    }
    // 直前のAPIがcapability照会を無視する期間だけ、既存の読取経路を使う。
    const old=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:800}});
    try {
      const page=await old.newPage();
      await page.addInitScript(()=>localStorage.setItem("access","reader-fixture"));
      await page.route(url=>url.pathname==="/api/me"&&url.searchParams.get("catalog")==="true",async route=>{
        const actual=await route.fetch();const body=await actual.json();
        assert.equal(body.catalog_paging,true);
        delete body.catalog_paging;delete body.catalog_views;await route.fulfill({response:actual,json:body});
      });
      const received=[];
      page.on("request",r=>{const u=new URL(r.url());if(u.pathname.startsWith("/api/"))received.push([r.method(),u.pathname,u.search]);});
      await page.goto(new URL("#/documents?space="+deepScope.id+"&p=12",origin).href);
      await page.locator("article .count").filter({hasText:/111件\s*12 \/ 12 ページ/}).waitFor();
      assert.equal(await page.locator("article .entry").count(),1);
      assert.ok(received.some(r=>r[1]==="/api/documents"&&r[2]===""));
      assert.ok(received.some(r=>r[1]==="/api/documents"&&r[2]==="?workspace=true"));
      assert.ok(received.every(r=>r[0]==="GET"&&r[1]!=="/api/catalog"));
    }finally{await old.close();}
  } finally {
    await fixture.close();
  }
};
