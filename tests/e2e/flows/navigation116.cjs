const assert = require("node:assert/strict");

module.exports = async (page, capture) => {
  const menu = page.getByRole("button",{name:"メニュー",exact:true});
  const side = page.getByRole("navigation",{name:"目的別ナビ"});
  const current = side.locator('[aria-current="page"]');
  const theme = page.getByLabel("表示モード");
  const previous = await theme.inputValue();
  const viewport = page.viewportSize();
  const url = page.url();
  try {
    for (const mode of ["light","dark"]) {
      await theme.selectOption(mode);
      assert.equal(await page.locator("html").getAttribute("data-mode"),mode);
      await accountPanel(page,mode,capture);
      for (const width of [320,390,768]) {
        await page.setViewportSize({width,height:844});
        const label = mode+" "+width+"px";
        await menu.press("Enter");
        assert.equal(await menu.getAttribute("aria-expanded"),"true",label);
        await page.keyboard.press("Tab");
        assert.equal(await current.innerText(),"文書",label);
        assert.ok(await current.evaluate(el=>el.matches(":focus-visible")),label);
        if (width === 390) {
          await selectedTextContrast(current,label);
          await capture("116-nav-open-"+mode);
        }
        if (width === 768) {
          await page.setViewportSize({width:1280,height:844});
          await page.keyboard.press("Escape");
          assert.ok(await side.isVisible() && await current.evaluate(el=>el.matches(":focus")),mode);
          await selectedTextContrast(current,mode+" 1280px");
          await page.setViewportSize({width,height:844});
          assert.ok(await side.isVisible(),label);
        }
        await page.keyboard.press("Escape");
        assert.equal(await side.isVisible(),false,"[purpose-escape-close] "+label);
        assert.equal(await menu.getAttribute("aria-expanded"),"false",label);
        assert.ok(await menu.evaluate(el=>el.matches(":focus-visible") &&
          getComputedStyle(el).outlineStyle !== "none" && el.getBoundingClientRect().top >= 0 &&
          el.getBoundingClientRect().bottom <= innerHeight),"[purpose-escape-focus] "+label);
        assert.equal(page.url(),url,label);
        assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth),label);
        if (width === 390) await capture("116-nav-closed-"+mode);
      }
      await menu.press("Enter");
      assert.equal(await menu.getAttribute("aria-expanded"),"true",mode);
      await menu.press("Escape");
      assert.equal(await menu.getAttribute("aria-expanded"),"false",mode);
      assert.ok(await menu.evaluate(el=>el.matches(":focus-visible")),mode);
    }
  } finally {
    await page.setViewportSize(viewport);
    await theme.selectOption(previous);
  }
};

// UI-003: 兼務とは別に、一般閲覧者と監査のみの実画面でも同じ利用者メニューを確認する。
module.exports.accountRoles = (browser,portal,capture) => accountRoles(browser,portal,capture,[
  ["reader","reader-fixture",false,false,"documents","文書"],
  ["auditor","reader-fixture-auditor",false,true,"documents","文書"],
]);

// UI-003: 執筆者と審査担当も、その役割の業務画面で狭幅の開閉を確認する。
module.exports.accountWorkRoles = (browser,portal,capture) => accountRoles(browser,portal,capture,[
  ["writer","editor-fixture",false,false,"workspace","編集・承認"],
  ["reviewer","review-fixture",true,false,"requests","閲覧申請"],
],[320,390]);

async function accountRoles(browser,portal,capture,roles,widths) {
  for (const [role,token,admin,auditor,route,title] of roles) {
    const context = await browser.newContext({locale:"ja-JP",viewport:{width:390,height:844}});
    try {
      const page = await context.newPage();
      await page.addInitScript(value=>localStorage.setItem("access",value),token);
      const me = page.waitForResponse(r=>new URL(r.url()).pathname==="/api/me" && r.ok());
      await page.goto(new URL("#/"+route,portal).href);
      const actor = await (await me).json();
      assert.equal(actor.admin,admin);
      assert.equal(actor.auditor,auditor);
      await page.getByRole("heading",{name:title,exact:true,level:1}).waitFor();
      for (const mode of ["light","dark"]) {
        await page.getByLabel("表示モード").selectOption(mode);
        assert.equal(await page.locator("html").getAttribute("data-mode"),mode);
        await accountPanel(page,mode,async id=>{
          assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth),role+" "+id);
          await capture(page,id.replace("116-account-","116-account-"+role+"-"));
        },widths);
      }
    } finally {
      await context.close();
    }
  }
}

// UI-003: 直通リンクのない画面は、目的とその中の画面をそれぞれ一つずつ示す。
module.exports.activity = async (page,width) => {
  const menu = page.getByRole("button",{name:"メニュー",exact:true});
  const url = page.url();
  if (width === 390) await menu.press("Enter");
  for (const [name,label,href] of [
    ["目的別ナビ","組織・管理","#/organization"],
    ["目的内メニュー","閲覧状況","#/activity"],
  ]) {
    const current = page.getByRole("navigation",{name,exact:true}).locator('a[aria-current="page"]');
    assert.deepEqual(await current.allTextContents(),[label],"[activity-current] "+name+" "+width);
    assert.equal(await current.getAttribute("href"),href);
  }
  if (width === 390) {
    await menu.press("Escape");
    assert.equal(await menu.getAttribute("aria-expanded"),"false");
  }
  assert.equal(page.url(),url);
};

// UI-003: 長い合成表示名でも、所属の開閉で次の操作を覆わない。
async function accountPanel(page,mode,capture,widths=[320,390,781,900]) {
  const summary = page.locator(".account-name");
  const group = page.locator(".account-card p");
  const logout = page.getByRole("button",{name:"ログアウト",exact:true});
  const original = [await summary.textContent(),await group.textContent()];
  const set = (locator,text)=>locator.evaluate((el,value)=>{el.textContent=value;},text);
  try {
    await set(summary,"設計保守部門の品質保証担当者");
    await set(group,"部門横断品質検証担当".repeat(20));
    for (const width of widths) {
      await page.setViewportSize({width,height:844});
      for (const opened of [true,false]) {
        const label = "[account-clearance] "+mode+" "+width+"px open="+opened;
        await summary.press("Enter");
        assert.equal(await group.isVisible(),opened,label);
        await page.keyboard.press("Tab");
        const result = await logout.evaluate(el=>{
          const box = el.getBoundingClientRect();
          const style = getComputedStyle(el);
          const ring = parseFloat(style.outlineWidth)+parseFloat(style.outlineOffset);
          const card = document.querySelector(".account-card").getBoundingClientRect();
          return el.matches(":focus-visible") && ring>0 &&
            Math.min(box.left,box.top,innerWidth-box.right,innerHeight-box.bottom)>=ring &&
            el.contains(document.elementFromPoint(box.x+box.width/2,box.y+box.height/2)) &&
            (!document.querySelector(".account").open || (card.left>=0 && card.right<=innerWidth && card.top>=box.bottom+ring));
        });
        assert.ok(result,label);
        await capture("116-account-"+width+"-"+(opened?"open":"closed")+"-"+mode);
      }
    }
  } finally {
    if (await group.isVisible()) await summary.press("Enter");
    await set(summary,original[0]);
    await set(group,original[1]);
  }
}


// UI-003: 選択中の目的名は、フォーカス枠とは別に文字が読めること。
async function selectedTextContrast(current,label) {
  const ratio = await current.evaluate(el=>{
    const style = getComputedStyle(el);
    const canvas = document.createElement("canvas");
    canvas.width = canvas.height = 1;
    const context = canvas.getContext("2d");
    const luminance = color=>{
      context.clearRect(0,0,1,1);
      context.fillStyle = color;
      context.fillRect(0,0,1,1);
      const [r,g,b,a] = context.getImageData(0,0,1,1).data;
      if (a!==255) throw Error("選択中の目的名と背景は不透明色で測定する");
      const [red,green,blue] = [r,g,b].map(v=>v/255).map(v=>v<=0.04045?v/12.92:((v+0.055)/1.055)**2.4);
      return 0.2126*red+0.7152*green+0.0722*blue;
    };
    const fg = luminance(style.color), bg = luminance(style.backgroundColor);
    return (Math.max(fg,bg)+0.05)/(Math.min(fg,bg)+0.05);
  });
  assert.ok(ratio>=4.5,"[purpose-current-text-contrast] "+label+" "+ratio);
}
