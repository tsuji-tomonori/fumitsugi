const assert = require("node:assert/strict");
const fs = require("node:fs");
const { chromium } = require("playwright");
const {openSession} = require("./authenticated.cjs");

async function api(page, path, status, method = "GET", body) {
  const result = await page.evaluate(async ({path, method, body}) => {
    const response = await fetch("/api/" + path, {method,
      headers:{"Authorization":"Bearer " + localStorage.getItem("access"),"Content-Type":"application/json"},
      body: body ? JSON.stringify(body) : undefined});
    return [response.status, await response.json()];
  }, {path, method, body});
  if (result[0] !== status) throw new Error("文書操作のHTTP応答が一致しません。");
  return result[1];
}

async function lifecycle(owner, approver, viewer, name) {
  const actors = await Promise.all([owner,approver,viewer].map(p => api(p,"me",200)));
  const [author, lead, reader] = actors.map(a => a.subject);
  assert.equal(new Set([author,lead,reader]).size,3);
  const create = (path,body) => api(owner,path,201,"POST",body);
  const audience = await create("groups", {kind:"プロジェクト",name:name+"-閲覧",leaders:[author],members:[lead,reader]});
  const project = await create("groups", {kind:"プロジェクト",name:name+"-執筆",leaders:[author,lead],viewers:[audience.id]});
  const doc = await create("documents", {project:project.id,steps:["project_leader"],
    access_steps:["project_leader"],viewers:[audience.id]});
  const path = "documents/" + doc.id;
  const draft = await create(path+"/revisions", {title:name, expected:doc.sequence,sections:[{heading:"検証",text:name}]});
  await api(viewer,path,404);
  const published = await api(approver,path+"/votes",200,"POST",{revision:draft.draft,accept:true,expected:draft.sequence});
  assert.equal(published.published,draft.draft);
  const request = await api(viewer,path+"/access-requests",201,"POST");
  const access = "access-requests/" + request.id;
  await api(viewer,path,404);
  const allowed = await api(approver,access+"/votes",200,"POST",{expected:request.generation,accept:true});
  await viewer.reload();
  const article = viewer.locator("article");
  const guide = viewer.getByRole("navigation",{name:"目的内メニュー"});
  await guide.getByRole("link",{name:"文書",exact:true}).click();
  await article.getByRole("link",{name,exact:true}).click();
  await article.getByRole("heading",{name,exact:true,level:1}).waitFor();
  assert.equal((await api(viewer,path,200)).document,doc.id);
  await api(owner,access+"/revocation",200,"POST",{expected:allowed.generation});
  await api(viewer,path,404);
  await viewer.reload();
  await viewer.locator(".workspace").waitFor();
  await article.getByRole("heading",{name,exact:true,level:1}).waitFor({state:"hidden"});
}
async function main(config) {
  const browser = await chromium.launch();
  try {
    const marker = await browser.newPage();
    const deployed = await (await marker.request.get(new URL("release.json?sha="+config.sha,config.portal).href)).json();
    assert.equal(deployed.sha,config.sha);
    const [owner,approver,viewer] = await Promise.all(config.accounts.map(a => openSession(browser,config.portal,a)));
    const origin = new URL(config.origin);
    assert.equal(origin.protocol,"https:");
    assert.match(origin.hostname,/^[a-z0-9]+\.execute-api\.[a-z0-9-]+\.amazonaws\.com$/);
    const endpoint = new URL("/api/me",origin);
    const token = await viewer.evaluate(()=>localStorage.getItem("access"));
    const direct = await marker.request.get(endpoint.href,{headers:{Authorization:"Bearer "+token},maxRedirects:0});
    assert.equal(direct.status(),403);
    await lifecycle(owner,approver,viewer,config.marker);
    const tab = await viewer.context().newPage();
    await tab.goto(config.portal);
    await tab.locator(".workspace").waitFor();
    assert.equal((await api(tab,"me",200)).subject,(await api(viewer,"me",200)).subject);
    await viewer.getByRole("button",{name:"ログアウト"}).click();
    await tab.getByRole("heading",{name:"文継にログイン"}).waitFor();
    assert.ok((await api(approver,"me",200)).subject);
    process.stdout.write(JSON.stringify({sha:config.sha, checks:["入口","公開承認","閲覧承認","実ナビ","失効","別タブ"]}));
  } finally { await browser.close(); }
}
async function local() {
  const browser = await chromium.launch();
  try {
    const users = await Promise.all(["editor-fixture","review-fixture","reader-fixture"].map(async token => {
      const page = await browser.newPage();
      await page.addInitScript(t => localStorage.setItem("access",t),token);
      await page.goto("http://127.0.0.1:" + (process.env.FUMITSUGI_TEST_PORT || "8042") + "/");
      await page.locator(".workspace").waitFor();
      return page;
    }));
    await lifecycle(...users,"FT-ローカル検証");
  } finally { await browser.close(); }
}

const run = process.argv[2] === "--local" ? local() : main(JSON.parse(fs.readFileSync(0,"utf8")));
run.catch(error => {
  if (process.argv[2] === "--local") console.error(error);
  console.error("配備後の文書ライフサイクル検証に失敗しました。"); process.exitCode=1;
});
