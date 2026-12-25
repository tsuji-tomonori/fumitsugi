const assert=require("node:assert/strict");
const fs=require("node:fs");
const path=require("node:path");
const {execFileSync}=require("node:child_process");

module.exports=async function profileTrace99(context,origin){
  const enabled=process.env.RECORD_BROWSER==="1";
  if(!enabled)return async(_page,_name,perform)=>perform();
  assert.equal(new URL(origin).hostname,"127.0.0.1");
  const python=process.env.FUMITSUGI_BROWSER_PYTHON||path.resolve(process.env.VIRTUAL_ENV||".venv","bin/python");
  const snapshot=()=>JSON.parse(execFileSync(python,["-m","tests.e2e.trace99_snapshot"],{encoding:"utf8",maxBuffer:32*1024*1024}));
  const contract=JSON.parse(execFileSync(python,["-c","import json; from packages.tools.testing.settings_actions99 import ACTIONS,delta_for; print(json.dumps({k:{'requests':list(v.elements()),'delta':delta_for(k)} for k,v in ACTIONS.items() if k.startswith('profile-')}))"],{encoding:"utf8"}));
  await context.addInitScript(()=>{
    const original=window.fetch.bind(window);
    window.fetch=(input,init)=>{
      const url=new URL(input instanceof Request?input.url:input,location.href);
      if(url.origin!==location.origin||!url.pathname.startsWith("/api/"))return original(input,init);
      const action=sessionStorage.getItem("trace99-profile");
      if(!action)return original(input,init);
      const headers=new Headers(init?.headers??(input instanceof Request?input.headers:{}));
      headers.set("X-Test-Screen","organization");headers.set("X-Test-Action",action);
      return original(input,{...init,headers});
    };
  });
  const sortRows=rows=>rows.map(r=>JSON.stringify(r)).sort();
  return async(page,name,perform)=>{
    await page.waitForLoadState("networkidle");
    const before=snapshot(), requests=new Map();
    const start=req=>{if(new URL(req.url()).origin===new URL(origin).origin&&new URL(req.url()).pathname.startsWith("/api/"))requests.set(req,null)};
    const end=res=>{if(requests.has(res.request()))requests.set(res.request(),res)};
    await page.evaluate(name=>sessionStorage.setItem("trace99-profile",name),name);
    page.on("request",start);page.on("response",end);
    try{
      const result=await perform();
      if(name==="profile-update")await page.getByText("プロフィールを更新しました。",{exact:true}).waitFor();
      else if(name==="profile-stale")await page.getByRole("alert").and(page.getByText("プロフィールが変更されました。再度確認してください。",{exact:true})).waitFor();
      else if(name==="profile-contact")await page.getByText("連絡先：browser-contact@example.invalid",{exact:true}).waitFor();
      await page.waitForLoadState("networkidle");
      const actual=[...requests].map(([req,res])=>{
        assert.ok(res,name+" 応答なし");assert.equal(req.headers()["x-test-action"],name);
        const url=new URL(req.url());return [req.method(),url.pathname,res.status(),url.search.slice(1)];
      });
      assert.deepEqual(sortRows(actual),sortRows(contract[name].requests),name+" 通信区間");
      const after=snapshot();
      const delta=[...new Set([...Object.keys(before.rows),...Object.keys(after.rows)])].filter(key=>JSON.stringify(before.rows[key])!==JSON.stringify(after.rows[key]));
      assert.deepEqual(after.objects,before.objects);
      assert.deepEqual(after.invocations,before.invocations);
      if(name==="profile-update"){
        assert.deepEqual(delta,["profile/reader"]);
        const saved=await result.json(), old=before.rows["profile/reader"];
        assert.deepEqual(after.rows["profile/reader"],[old[0]+1,{...old[1],...saved}]);
      }else{
        assert.deepEqual(delta,[]);
        if(name.startsWith("profile-open")||name==="profile-reopen"){
          const stored=after.rows["profile/reader"][1];
          assert.deepEqual(result,{id:stored.id,name:stored.name,display_name:stored.display_name,generation:stored.generation??0});
        }else if(name==="profile-contact"){
          const stored=after.rows["profile/reader"][1], received=await result.json();
          assert.deepEqual(received,{id:stored.id,name:stored.name,display_name:stored.display_name,generation:stored.generation??0,
            contact_status:"確認済み",verified_contact:"browser-contact@example.invalid"});
        }
      }
      fs.appendFileSync("build/evidence/browser.jsonl",JSON.stringify({action:name,requests:actual,storage_checked:true,delta:contract[name].delta,readback:true})+"\n");
      return result;
    } finally{
      page.off("request",start);page.off("response",end);
      await page.evaluate(()=>sessionStorage.removeItem("trace99-profile"));
    }
  };
};
