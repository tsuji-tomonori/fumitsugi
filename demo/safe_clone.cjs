"use strict";
const assert=require("node:assert/strict");
const {createHash}=require("node:crypto");
const {writeFileSync}=require("node:fs");
const path=require("node:path");

const allowed=(
  "文|文継|端末設定|ライト|ダーク|🔔︎|writer|reader|reviewer|ログアウト|文書|AI に質問|編集・承認|承認待ち|お気に入り|最近見た文書|"+
  "その他の操作|文書を探す|編集・公開|タスク|組織・管理|›|新版の編集|操作ガイド|レビュー|* 文書名|* 本文（各節を「## 見出し」で開始）|整形編集|Excel ブック・Word 文書を編集|"+
  "文書のメタデータ|保存前のプレビュー|引き継ぐ添付|追加する添付|この版のPNG添付をカバーにできます（250 KB以内）。|カバー画像|指定なし|改訂理由|"+
  "下書きは自分だけに保存され、公開版や承認中の版は変わりません。|下書きを保存入力を中止公開へ|文書の公開条件・閲覧範囲　上位設定を継承|承認経路の試行|"+
  "即時公開の確認|対象：第2版|この文書は承認なしで公開し、閲覧できる人にすぐ反映します。|キャンセル|即時公開する|スペース|総務室|公開しました。|閉じる|"+
  "文書を作成|1件|作業版と公開承認の履歴（1件）|公開済み|公開申請しました。|承認待ち（1/1段階・所有プロジェクトのリーダー）|第2版 · 日付|§1 片付け|"+
  "承認状況|公開承認 ／ 処理結果を確認|公開承認の件名とリンクをコピー|公開履歴を確認|通常の改訂では閲覧権を維持します。掲載停止や閲覧範囲変更後は再承認が必要です。|"+
  "掲載停止受付停止|下書きを保存入力を中止公開申請へ|公開承認の申請|対象：第4版|承認経路|所有プロジェクトのリーダー|申請する|文書の公開条件・閲覧範囲　設定済み|"+
  "差戻し|公開承認の差分|現行 第2版 → 申請 第4版|− 削除|＋ 追加|第4版 · 日付|公開承認 ／ 現在の担当：所有プロジェクトのリーダー ／ 承認または差戻し|"+
  "順番\t承認担当\t状況\t処理者|1\t所有プロジェクトのリーダー\t承認待ち\t—|* 差戻し理由|差し戻す場合だけ入力してください。|この版を承認|差し戻す|"+
  "すべての文書|最近開いた文書|検索条件|文書名・本文を検索|検索|第2版|第4版|質問|一覧に戻る|お気に入りに追加|文書名とリンクをコピー|"+
  "第2版 · 現行 · 公開日 日付（日本時間）|第4版 · 現行 · 公開日 日付（日本時間）|作成者：writer|プレビュー|原文|文継 AI|目次|片付け"
).split("|");

function project({expected,actor,labels,values}){
  function guard(ok,reason){if(!ok)throw Error("capture-"+reason)}
  const app=document.getElementById("app");
  guard(location.href===expected && localStorage.getItem("access")===actor+"-fixture","identity");
  guard(app && document.querySelectorAll("#app").length===1 && window.top===window,"app");
  const restricted=/(?:bearer\b|(?:^|[^a-z])(?:mfa|qr|otp|totp|jwt|secret|password|passkey|token|credential|fixture)(?:[^a-z]|$)|認証コード|秘密|パスワード|二要素|ワンタイム|@|https?:|data:|eyJ\w+\.|AKIA[A-Z0-9]{16})/i;
  const normalize=s=>s.replace(/\b\d{4}-\d\d-\d\d\b/g,"日付").trim();
  guard(!restricted.test(document.body.textContent),"secret");
  const approved=new Set(labels.concat(Object.keys(values)));
  for(const line of document.body.innerText.split("\n")){
    const w=normalize(line);
    guard(!w||approved.has(w),"screen");
  }
  const boxes=[],overlay=[];
  const clean=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const cssColor=s=>/^rgba?\([0-9., ]+\)$/.test(s)?s:"transparent";
  const px=n=>Math.round(n*10)/10+"px";
  function box(out,r,style,text=""){
    if(!r.width||!r.height||r.top>=innerHeight||r.bottom<=0||r.left>=innerWidth||r.right<=0)return;
    out.push('<div style="left:'+px(r.left)+';top:'+px(r.top)+';width:'+px(r.width)+';height:'+px(r.height)+';'+style+'">'+clean(text)+'</div>');
  }
  const modal=app.querySelector("dialog[open]");
  for(const el of document.body.querySelectorAll("*")){
    if(!app.contains(el)){
      guard(["SCRIPT","SCRIPT-PY"].includes(el.tagName)&&(!el.src||el.getAttribute("src")==="/app.py"),"outside");
      continue;
    }
    guard(/^(MAIN|DIV|HEADER|SPAN|STRONG|INPUT|SELECT|OPTION|A|DETAILS|SUMMARY|P|BUTTON|NAV|ARTICLE|H[1-4]|LABEL|TEXTAREA|SMALL|DIALOG|OL|UL|LI|ASIDE|CODE|DEL|INS|PRE|SECTION|TABLE|TBODY|TD|TH|THEAD|TR)$/.test(el.tagName),"element");
    for(const {name,value} of el.attributes){
      guard(!/^(on|style|src|action|poster|formaction|srcdoc)/i.test(name)&&!restricted.test(name+" "+value),"attribute");
      if(name==="href")guard(/^#(?:\/|document\/)/.test(value)&&new URL(value,location.href).origin===location.origin,"link");
    }
    const control=el.matches("input,textarea,select");
    if(control){
      guard(!el.matches('[type="password"],[type="email"],[type="hidden"]') && !restricted.test(el.value),"credential");
      const panel=el.closest("details#office-panel");
      if(panel){
        guard(!panel.open&&panel.dataset.active==="false"&&panel.dataset.pending==="false"&&panel.dataset.saving==="false"&&!panel.dataset.receipt,"panel");
        const preset={"office-sample-sheet":"1","office-body-zoom":"100","office-zoom":"100",
          "office-replace":"on","office-marks":"on","office-auto":"on","office-consent":"on",
          "office-format":"xlsx","office-mode":"after","office-layout":"page"};
        guard(!el.checked&&el.value===(Object.hasOwn(preset,el.id)?preset[el.id]:""),"input");
      }else{
        guard((el.id==="step-order"&&el.value==="project_leader")||(el.id==="approval-preview-applicant"&&el.value===({editor:"writer",review:"reviewer"})[actor])||(el.id==="native-book"&&el.value==="null")||!el.value||Object.hasOwn(values,el.value)||el.matches("select")&&[...el.options].some(o=>o.value===el.value),"input");
      }
    }
    const s=getComputedStyle(el),r=el.getBoundingClientRect();
    guard(!s.backgroundImage.includes("url("),"asset");
    if(!el.checkVisibility({opacityProperty:true,visibilityProperty:true,contentVisibilityAuto:true})||s.visibility!=="visible"||!el.getClientRects().length||s.opacity==="0")continue;
    const out=modal?.contains(el)?overlay:boxes;
    const bg=cssColor(s.backgroundColor);
    const edge=parseFloat(s.borderTopWidth);
    if(edge||bg!=="rgba(0, 0, 0, 0)"){
      box(out,r,"background:"+bg+";border:"+px(edge)+" solid "+cssColor(s.borderTopColor)+";border-radius:"+px(parseFloat(s.borderTopLeftRadius)||0));
    }
    const textStyle="font-size:"+px(parseFloat(s.fontSize))+";color:"+cssColor(s.color)+";font-weight:"+(Number(s.fontWeight)||400)+";";
    if(control){
      const val=el.tagName==="SELECT"?el.selectedOptions[0]?.textContent:el.value;
      const alias=Object.hasOwn(values,val)?values[val]:approved.has(val)?val:"";
      box(out,r,textStyle+"padding:7px 12px;",alias);
      continue;
    }
    let parent=el.parentElement,masked=false;
    while(parent&&parent!==app){
      if(Object.hasOwn(values,normalize(parent.textContent))){masked=true;break}
      parent=parent.parentElement;
    }
    if(masked)continue;
    const placeholder=values[normalize(el.textContent)];
    if(typeof placeholder==="string"&&el.childElementCount){
      const range=document.createRange();range.selectNodeContents(el);
      box(out,range.getBoundingClientRect(),textStyle+"overflow:visible;white-space:nowrap;",placeholder);
      continue;
    }
    for(const node of el.childNodes){
      if(node.nodeType!==3||!node.textContent.trim())continue;
      const text=normalize(node.textContent);
      const display=Object.hasOwn(values,text)?values[text]:approved.has(text)||labels.some(l=>l.includes(text))?text:"";
      const range=document.createRange();range.selectNodeContents(node);
      const region=range.getBoundingClientRect();
      const lines=range.getClientRects().length;
      const lh=lines>1?parseFloat(s.lineHeight):region.height;
      box(out,region,textStyle+"line-height:"+px(lh||region.height)+";overflow:visible;"+(lines===1?"white-space:nowrap;":""),display);
    }
  }
  guard(boxes.length>6,"empty");
  if(modal)boxes.push('<div style="inset:0;background:rgba(11,27,44,.46)"></div>',...overlay);
  return {fragment:boxes.join(""),scroll:[scrollX,scrollY],scale:devicePixelRatio,viewport:[innerWidth,innerHeight]};
}

async function recorder(browser,root,plan,origin,values){
  const isolated=await browser.newContext({javaScriptEnabled:false,offline:true,serviceWorkers:"block",viewport:{width:1280,height:960},deviceScaleFactor:1});
  let requests=0;
  await isolated.route("**/*",r=>{requests++;return r.abort()});
  isolated.on("request",()=>requests++);
  const tab=await isolated.newPage();
  await tab.setContent('<p>offline</p><script>document.body.textContent="active"</script>');
  assert.equal(await tab.locator("p").innerText(),"offline");
  assert.equal(await tab.evaluate(()=>navigator.onLine),false);
  const title=plan.accept?"承認して新版を公開":"差し戻して旧版を維持";
  const shots=[];
  const clock=()=>Number(process.hrtime.bigint()/1000n);
  return {
    async frame(page,actor,hash,focus,step,after){
      const time=clock();
      const data=await page.evaluate(project,{expected:origin+"/"+hash,actor,labels:allowed,values});
      const bound=await focus.count()&&await focus.isVisible()?await focus.boundingBox():null;
      const target=bound?["x","y","width","height"].map(k=>Math.round(bound[k])):null;
      const {fragment, ...dimensions}=data;
      const scene=plan.scenes[step];
      const html=compose(title,scene,step,after,fragment,target);
      await tab.setContent(html,{waitUntil:"load"});
      const png=await tab.screenshot({type:"png",animations:"disabled"});
      assert.equal(requests,0);
      const name=String(step*2+Number(after)).padStart(2,"0")+".png";
      writeFileSync(path.join(root,name),png,{flag:"wx",mode:0o600});
      const row={time,target,...dimensions,file:name,digest:createHash("sha256").update(png).digest("hex")};
      shots.push(row);
      return row;
    },
    async finish(){
      assert.equal(shots.length,12);assert.equal(requests,0);await isolated.close();
    }
  }
}

function compose(title,scene,step,after,fragment,rect){
  const mark=rect&&!after?'<div style="left:'+(rect[0]-5)+'px;top:'+(rect[1]-5)+'px;width:'+(rect[2]+10)+'px;height:'+(rect[3]+10)+'px;border:4px solid #f4314b;border-radius:11px;box-shadow:0 0 0 2px white"></div>':"";
  return '<!doctype html><html lang="ja"><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'"><style>'+
    '*{box-sizing:border-box}body{margin:0;font-family:"Noto Sans CJK JP",sans-serif;color:white;background:#0c263a}div{position:absolute;overflow:hidden;white-space:pre-wrap;overflow-wrap:anywhere}header,footer{padding:0 42px;display:flex;align-items:center;gap:22px}header{height:72px;font-size:22px}header b{font-size:26px}em{color:#68e3cb;font-style:normal}article{height:760px;background:#f6f8fa;position:relative;overflow:hidden}footer{height:121px;font-size:27px;line-height:1.55}strong{margin-left:auto}small{font-size:19px;padding:6px 16px;border:1px solid #77b6c7;border-radius:24px}i{height:7px;display:block;background:#5edfc5}</style>'+
    '<header><b>文継</b><em>／</em>'+title+'<strong>'+scene.heading+'</strong><small>'+scene.person+'</small><em>0'+(step+1)+' / 06</em></header><article inert>'+fragment+mark+
    '</article><i style="width:'+((step+1)/6*100)+'%"></i><footer><small style="flex-shrink:0">'+(after?"操作後":"操作前")+'</small>'+scene.caption+'</footer></html>';
}

module.exports={project,allowed,recorder};
