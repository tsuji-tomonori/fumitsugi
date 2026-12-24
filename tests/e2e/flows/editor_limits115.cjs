const assert = require("node:assert/strict");
const {submitPublication} = require("./publication145.cjs");

module.exports = async function editorLimits(browser,portal,capture=async()=>{}) {
  assert.equal(new URL(portal).hostname,"127.0.0.1");
  const context=await browser.newContext({locale:"ja-JP",viewport:{width:1280,height:900}});
  try {
    async function api(path,method="GET",data,status=200) {
      const response=await context.request.fetch(new URL("api/"+path,portal).href,{
        method,data,headers:{Authorization:"Bearer browser-fixture"},
      });
      assert.equal(response.status(),status,path);
      return response.json();
    }
    const project=await api("groups","POST",{
      kind:"プロジェクト",name:"合成・直接編集の入力上限",leaders:["browser-user"],
    },201);
    const doc=await api("documents","POST",{project:project.id,steps:[]},201);
    const page=await context.newPage();
    await page.addInitScript(()=>localStorage.setItem("access","browser-fixture"));
    await page.goto(new URL("#/workspace/"+doc.id,portal).href);
    const title=page.locator("#title"),body=page.locator("#body"),files=page.locator("#files");
    const cover=page.locator("#cover-attachment");
    const publication=page.getByRole("button",{name:/^(公開申請へ|公開へ)$/});
    const draft=page.getByRole("button",{name:"下書きを保存",exact:true});
    const writes=[];
    page.on("request",req=>{
      const path=new URL(req.url()).pathname;
      if(path.startsWith("/api/") && ["POST","PUT","PATCH","DELETE"].includes(req.method()))
        writes.push([req.method(),path,req.postDataJSON()]);
    });
    const validTitle="あ".repeat(199)+"𠮷";
    await title.fill(validTitle+"字");
    assert.equal(await title.getAttribute("maxlength"),null);
    assert.equal(await title.getAttribute("data-max-characters"),"200");
    await body.fill("## 概要\n確認する本文");
    await publication.click();
    await page.locator("#validation-for-title").getByText("200文字以内で入力してください。",{exact:true}).waitFor();
    assert.equal(await title.inputValue(),validTitle+"字");
    assert.deepEqual(writes,[],"[editor-title-before-request]");
    await title.fill(validTitle);
    const badBodies=[
      [Array.from({length:51},(_,i)=>"## 節"+i+"\n本文").join("\n"),"本文は50節以内です。"],
      ["## "+"見".repeat(201)+"\n本文","見出しは200文字以内です。"],
      ["## 概要\n"+"字".repeat(8001),"各節の本文は8000文字以内です。"],
      ["## 一\n"+"字".repeat(8000)+"\n## 二\n"+"字".repeat(8000)+"\n## 三\n"+"a".repeat(2001),"本文は50,000バイト以内です。"],
    ];
    for(const [value,message] of badBodies){
      await body.fill(value);
      await publication.click();
      await page.locator("#validation-for-body").getByText(message,{exact:true}).waitFor();
      assert.equal(await body.inputValue(),value);
      assert.equal(await title.inputValue(),validTitle);
      assert.equal(await body.evaluate(el=>el===document.activeElement),true);
      assert.equal(await page.getByRole("dialog",{name:"公開内容を確認"}).isVisible(),false);
      assert.deepEqual(writes,[],"[editor-section-before-request]");
    }
    await capture(page,"115-editor-section-invalid",body);
    await body.fill("## 概要\n確認する本文");
    const file=(name,size)=>({name,mimeType:"application/octet-stream",buffer:Buffer.alloc(size,1)});
    const badFiles=[
      [Array.from({length:6},(_,i)=>file("合成"+i+".txt",1)),/添付は5件以内/],
      [[file("合成.txt",525001)],/添付1件は525,000バイト以内/],
      [[file("合成a.txt",500001),file("合成b.txt",500000)],/添付の合計は1,000,000バイト以内/],
      [[file("名".repeat(101)+".txt",1)],/ファイル名を変更/],
      [[file("a.txt",1),file("A.txt",1)],/名前が重複/],
    ];
    for(const [chosen,error] of badFiles){
      await files.setInputFiles(chosen);
      await publication.click();
      await page.locator("#validation-for-files").getByText(error).waitFor();
      assert.equal(await page.getByRole("dialog",{name:"公開内容を確認"}).isVisible(),false);
      assert.deepEqual(await files.evaluate(el=>Array.from(el.files,file=>file.name)),chosen.map(item=>item.name));
      assert.equal(await files.evaluate(el=>el===document.activeElement),true);
      assert.deepEqual(writes,[],"[editor-file-before-publication]");
      await draft.click();
      await page.getByRole("alert").filter({hasText:"添付内容を確認してください。"}).waitFor();
      await page.locator("#validation-for-files").getByText(error).waitFor();
      assert.deepEqual(writes,[],"[editor-file-before-draft]");
      assert.deepEqual(await files.evaluate(el=>Array.from(el.files,file=>file.name)),chosen.map(item=>item.name));
    }
    await capture(page,"115-editor-file-invalid",files);
    await files.setInputFiles(file("large.png",250001));
    await cover.selectOption("large.png");
    await publication.click();
    await page.locator("#validation-for-cover-attachment").getByText("カバーは250,000バイト以内にしてください。",{exact:true}).waitFor();
    assert.equal(await cover.inputValue(),"large.png");
    assert.deepEqual(writes,[],"[editor-cover-before-request]");
    await capture(page,"115-editor-cover-invalid",cover);
    await cover.selectOption("");
    const attachment=file("補足.md",1);
    await files.setInputFiles(attachment);
    // 個人下書きは節を組み立てる前の作業内容も保存できる。
    const unfinished="まだ見出しのない編集内容";
    await body.fill(unfinished);
    const [kept]=await Promise.all([
      page.waitForResponse(r=>r.request().method()==="PUT" &&
        new URL(r.url()).pathname==="/api/documents/"+doc.id+"/personal-draft"),
      draft.click(),
    ]);
    assert.equal(kept.status(),200);
    await page.getByText("下書きを保存しました。",{exact:true}).waitFor();
    assert.equal(writes.length,1,"[editor-unfinished-draft-once]");
    const persisted=(await api("documents/"+doc.id+"/personal-draft")).draft;
    assert.equal(persisted.title,validTitle);
    assert.equal(persisted.text,unfinished);
    assert.deepEqual(persisted.attachments,[{name:attachment.name,data:attachment.buffer.toString("base64")}]);
    // 公開側の合計50,000バイトは見出しを含まない。下書きのraw textとは異なる。
    const boundary="## 一\n"+"字".repeat(8000)+"\n## 二\n"+"字".repeat(8000)+"\n## 三\n"+"a".repeat(2000);
    await body.fill(boundary);
    await page.locator("#revision-reason").fill("公開の再試行を確認する");
    const attempted=await require("./publication_retry115.cjs")(page,doc.id,async()=>{
      const row=(await api("documents?workspace=true")).find(item=>item.id===doc.id);
      assert.ok(row);
      return {row,draft:await api("documents/"+doc.id+"/personal-draft")};
    });
    const confirmed=page.waitForResponse(r=>r.request().method()==="POST" &&
      new URL(r.url()).pathname==="/api/documents/"+doc.id+"/revisions");
    await submitPublication(page);
    const accepted=await confirmed;
    assert.equal(accepted.status(),201);
    assert.deepEqual(accepted.request().postDataJSON(),attempted,"[publication-503-corrected-same-request]");
    await page.getByText("公開しました。",{exact:true}).waitFor();
    assert.equal(writes.length,3,"[editor-publication-corrected-once] 下書き・失敗・確定各1回");
    const result=await api("documents/"+doc.id);
    assert.equal(result.title,validTitle);
    assert.equal(result.sections.length,3);
    assert.equal(result.sections.reduce((total,section)=>total+Buffer.byteLength(section.text,"utf8"),0),50000);
    assert.deepEqual(result.attachments,[attachment.name]);
  } finally {
    await context.close();
  }
};
