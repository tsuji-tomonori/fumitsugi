const assert = require("node:assert/strict");
const {mkdir} = require("node:fs/promises");
const {join} = require("node:path");

module.exports = async function publicationControl(browser, portal, evidence) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const captures=[];
  for(const width of [390,1280]) {
    const context=await browser.newContext({locale:"ja-JP",viewport:{width,height:900}});
    const newcomer=await browser.newContext({locale:"ja-JP",viewport:{width,height:900}});
    const writer="editor-fixture", reader="reader-fixture", stranger="second-login-fixture";
    try {
      const newcomerPage=await newcomer.newPage();
      async function api(resource, token, status, method="GET", data) {
        const url=new URL("api/"+resource,portal).href;
        if(token===stranger) {
          const observed=await newcomerPage.evaluate(async ({url,method,data})=>{
            const response=await fetch(url,{
              method,body:data?JSON.stringify(data):undefined,credentials:"same-origin",
              headers:{Authorization:"Bearer "+localStorage.getItem("access"),"Content-Type":"application/json"},
            });
            return {status:response.status,body:await response.json()};
          },{url,method,data});
          assert.equal(observed.status,status,method+" "+resource);
          return observed.body;
        }
        const result=await context.request.fetch(url,{method,data,headers:{Authorization:"Bearer "+token}});
        assert.equal(result.status(),status,method+" "+resource);
        return result.json();
      }
      const audience=await api("groups","browser-fixture",201,"POST",{
        kind:"部署",name:"合成・公開範囲 "+width,leaders:["browser-user"],members:["reader","second-reader","writer","reviewer"],
      });
      const team=await api("groups","browser-fixture",201,"POST",{
        kind:"プロジェクト",name:"合成・公開と受付 "+width,leaders:["writer","reviewer"],viewers:[audience.id],
      });
      const doc=await api("documents",writer,201,"POST",{
        project:team.id,steps:[],access_steps:["project_leader"],
      });
      const resource="documents/"+doc.id, edit=new URL("#/workspace/"+doc.id,portal).href;
      const versions=[];
      let sequence=doc.sequence;
      for (const [title,reason] of [["合成・公開前の基準","初版の記録"],["合成・承認済みの文書","最新版の記録"]]) {
        const v=await api(resource+"/revisions",writer,201,"POST",{
          expected:sequence,title,reason,expected_route:[],sections:[{heading:"確認",text:"合成・対象の文書。"}],
        });
        assert.ok(v.published && !v.draft);
        versions.push(v.published);
        sequence=v.sequence;
      }
      const receipt=await api(resource+"/access-requests",reader,201,"POST");
      await api("access-requests/"+receipt.id+"/votes","review-fixture",200,"POST",{
        expected:receipt.generation,accept:true,
      });
      const privateTitle="合成・履歴に出さない個人下書き";
      await api(resource+"/personal-draft",writer,200,"PUT",{
        expected:sequence,generation:0,title:privateTitle,text:"## メモ\n未提出の合成データ。",
      });
      assert.equal((await api(resource,reader,200)).id,versions[1]);
      const history=await api(resource+"/versions",writer,200);
      assert.deepEqual(history.map(row=>[row.id,row.current]),[[versions[1],true],[versions[0],false]]);

      await newcomer.addCookies([{name:"fixture_second_account",value:"1",url:portal}]);
      await newcomerPage.goto(portal);
      await newcomerPage.getByRole("button",{name:"社内アカウントでログイン",exact:true}).click();
      await newcomerPage.getByRole("heading",{name:"文書",exact:true}).waitFor();
      assert.equal((await api("me",stranger,200)).subject,"second-reader");
      await context.addInitScript(token=>localStorage.setItem("access",token),writer);
      const page=await context.newPage();
      const button=name=>page.getByRole("button",{name,exact:true});
      const writes=[];
      const actionPath="/api/"+resource+"/publication";
      page.on("request",req=>{
        if(req.method()==="POST"&&new URL(req.url()).pathname===actionPath) writes.push(req.postDataJSON().action);
      });
      async function opened() {
        await page.goto(edit);
        await button("公開履歴を確認").waitFor();
      }
      const impacts={
        "受付停止":["新しい閲覧申請だけ","引き続き閲覧"],
        "受付再開":["新しい閲覧申請","自動では付与されません"],
        "掲載停止":["添付は閲覧できなく","個別の閲覧承認は失効"],
        "再公開":["現在の公開範囲","失効した閲覧承認は戻りません"],
      };
      async function control(action, confirm=true) {
        const dialogSeen=page.waitForEvent("dialog").then(async dialog=>{
          const message=dialog.message();
          if(confirm) await dialog.accept(); else await dialog.dismiss();
          return message;
        });
        const response=confirm&&page.waitForResponse(r=>new URL(r.url()).pathname===actionPath&&
          r.request().method()==="POST");
        await button(action).press("Enter");
        const message=await dialogSeen;
        assert.ok(message.startsWith(action+"を確定しますか？")&&impacts[action].every(phrase=>message.includes(phrase)),
          "[publication-intent] 停止や再開の前に閲覧への影響を区別する");
        if (response) {
          assert.equal((await response).status(),200);
          await page.getByText(action+"を反映しました。",{exact:true}).waitFor();
        }
      }
      await opened();
      await button("公開履歴を確認").press("Enter");
      await page.getByText(/現行.*合成・承認済みの文書.*最新版の記録/).waitFor();
      await page.getByText(/公開履歴.*合成・公開前の基準.*初版の記録/).waitFor();
      assert.equal(await page.locator("article").getByText(privateTitle,{exact:false}).count(),0);
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
      if(evidence&&width===390) {
        await mkdir(evidence,{recursive:true});
        await page.screenshot({path:join(evidence,"110-publication-controls.png"),fullPage:true,animations:"disabled"});
        captures.push("110-publication-controls");
      }
      await control("掲載停止",false);
      assert.deepEqual(writes,[],"[publication-cancel] 確認を取り消すと更新しない");
      await button("掲載停止").waitFor();
      await control("受付停止");
      assert.equal((await api(resource,reader,200)).id,versions[1],
        "[intake-close-keeps-access] 受付を止めても承認済みの閲覧は続く");
      await api(resource+"/access-requests",stranger,409,"POST");
      await opened();
      await button("受付再開").waitFor();
      await control("掲載停止");
      await api(resource,reader,404);
      await opened();
      await button("受付再開").waitFor();
      await control("再公開");
      await api(resource,reader,404);
      await api(resource+"/access-requests",stranger,409,"POST");
      await opened();
      await control("受付再開");
      assert.equal((await api(resource+"/access-requests",reader,201,"POST")).status,"承認待ち");
      assert.deepEqual(writes,["受付停止","掲載停止","再公開","受付再開"]);
    } finally {
      await Promise.all([context.close(),newcomer.close()]);
    }
  }
  return captures;
};
