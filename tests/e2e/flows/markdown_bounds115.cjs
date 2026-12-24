const assert=require("node:assert/strict");
const {submitPublication}=require("./publication145.cjs");

module.exports=async function markdownBounds(browser,portal){
 assert.equal(new URL(portal).hostname,"127.0.0.1");
 const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
 async function api(path,method="GET",data,status=200){
  const response=await context.request.fetch(new URL("api/"+path,portal).href,{method,data,headers:{Authorization:"Bearer browser-fixture"}});
  assert.equal(response.status(),status,await response.text());return response.json();
 }
 const prior=await api("approval-policy");
 try{
  if(prior.steps.length)await api("approval-policy","PUT",{expected:prior.generation,steps:[],access_steps:prior.access_steps,auto_values:prior.auto_values});
  const project=await api("groups","POST",{kind:"プロジェクト",name:"Markdownの全入力境界",leaders:["browser-user"]},201);
  const page=await context.newPage();page.setDefaultTimeout(30000);
  await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
  await page.goto(new URL("#/workspace",portal).href);
  await page.locator("details.create > summary").click();
  await page.locator("#project").selectOption(project.id);
  const chooser=page.getByLabel("ファイルを選択",{exact:true});
  const queue=page.getByLabel("選択中のファイル"), errors=page.locator("#import-errors");
  const load=page.getByRole("button",{name:"取り込んで編集",exact:true});
  const md=(text,name="境界.md")=>({name,mimeType:"text/markdown",buffer:Buffer.from(text)});
  const file=(name,size=1)=>({name,mimeType:"application/octet-stream",buffer:Buffer.alloc(size,1)});
  const small=md("# 文書\n## 節\n本文");
  const attempts=[];
  page.on("request",req=>{
   if(["POST","PUT","PATCH","DELETE"].includes(req.method())&&new URL(req.url()).pathname.startsWith("/api/documents"))
    attempts.push([req.method(),new URL(req.url()).pathname,req.postDataJSON()]);
  });
  async function removeAll(){
   while(await queue.locator("li").count())await queue.getByRole("button",{name:/を外す$/}).first().click();
  }
  const tooManySections=Array.from({length:51},(_,i)=>"## 節"+i+"\n内容").join("\n");
  const cases=[
   [[file("添付.txt")],".mdファイルを1件だけ"],
   [[small,md("# 別の文書\n## 節\n本文","別.md")],".mdファイルを1件だけ"],
   [[small,file("a".repeat(97)+".txt")],"ファイル名を変更してください"],
   [[small,...Array.from({length:6},(_,i)=>file("添付"+i+".txt"))],"添付は5件以内"],
   [[small,file("大きい.txt",525001)],"525,000バイト以内"],
   [[small,file("複数1.txt",500001),file("複数2.txt",500000)],"1,000,000バイト以内"],
   [[md("a".repeat(92433))],"Markdownが大きすぎます"],
   [[md("# "+"字".repeat(201)+"\n## 節\n本文")],"文書名は1〜200文字"],
   [[md("# 文書\n"+tooManySections)],"本文は50節以内"],
   [[md("# 文書\n## "+"見".repeat(201)+"\n本文")],"見出しは200文字以内"],
   [[md("# 文書\n## 節\n"+"字".repeat(8001))],"各節の本文は8000文字以内"],
   [[md("# 文書\n## 一\n"+"字".repeat(8000)+"\n## 二\n"+"字".repeat(8000)+"\n## 三\n"+"a".repeat(2001))],"本文は50,000バイト以内"],
  ];
  for(const [files,reason] of cases){
   await removeAll();
   await chooser.setInputFiles(files);
   await load.click();
   await errors.filter({hasText:reason}).waitFor({timeout:10000});
   assert.equal(await queue.locator("li").count(),files.length,"[markdown-boundary-input-retained]");
   assert.equal(await page.locator("#project").inputValue(),project.id);
   assert.deepEqual(attempts,[],"[markdown-boundary-no-request] "+reason);
  }
  await removeAll();
  const title="字".repeat(200), heading="見".repeat(200);
  const parts=[{heading,text:"字".repeat(8000)},{heading:"二",text:"字".repeat(8000)},{heading:"三",text:"a".repeat(1953)},
   ...Array.from({length:47},(_,i)=>({heading:"節"+i,text:"b"}))];
  const validFiles=[md("# "+title+"\n"+parts.map(part=>"## "+part.heading+"\n"+part.text).join("\n")),
   file("a".repeat(96)+".txt",525000),file("b.txt",474997),file("c.txt"),file("d.txt"),file("e.txt")];
  await chooser.setInputFiles(validFiles);
  await errors.waitFor({state:"hidden",timeout:10000}).catch(async()=>assert.equal((await errors.innerText()).trim(),""));
  const created=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/documents");
  await load.click();
  const response=await created;assert.equal(response.status(),201);
  const doc=await response.json();
  const titleField=page.locator("#title");
  await page.waitForFunction(value=>document.getElementById("title")?.value===value,title);
  assert.equal(await titleField.inputValue(),title);
  assert.equal(attempts.length,1,"[markdown-boundary-created-once]");
  const sent=page.waitForResponse(r=>r.request().method()==="POST"&&new URL(r.url()).pathname==="/api/documents/"+doc.id+"/revisions");
  await submitPublication(page);
  const published=await sent;assert.equal(published.status(),201);
  const read=await api("documents/"+doc.id);
  assert.equal(read.title,title);
  assert.deepEqual(read.sections,parts);
  assert.equal(read.sections.length,50);
  assert.equal(read.sections.reduce((sum,s)=>sum+Buffer.byteLength(s.text,"utf8"),0),50000);
  assert.deepEqual(read.attachments,validFiles.slice(1).map(f=>f.name));
  assert.equal(read.attachment_details.reduce((sum,f)=>sum+f.size,0),1000000);
  assert.equal(attempts.length,2,"[markdown-boundary-published-once]");
 }finally{
  const current=await api("approval-policy");
  if(current.generation!==prior.generation){
   const {id,generation,...values}=prior;
   await api("approval-policy","PUT",{...values,expected:current.generation});
  }
  await context.close();
 }
};
