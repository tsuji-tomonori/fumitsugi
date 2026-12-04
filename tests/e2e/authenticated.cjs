const assert = require("node:assert/strict");
const crypto = require("node:crypto");
const fs = require("node:fs");

function totp(secret, now = Date.now()) {
  const alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ234567";
  const bits = [...secret.toUpperCase()].map(c => {
    const n = alphabet.indexOf(c);
    if (n < 0) throw new Error("確認コードの設定値が不正です。");
    return n.toString(2).padStart(5, "0");
  }).join("");
  const key = Buffer.from(bits.match(/.{8}/g).map(b => parseInt(b, 2)));
  const counter = Buffer.alloc(8);
  counter.writeBigUInt64BE(BigInt(Math.floor(now / 30000)));
  const mac = crypto.createHmac("sha1", key).update(counter).digest();
  return ((mac.readUInt32BE(mac[19] & 15) & 0x7fffffff) % 1000000).toString().padStart(6, "0");
}

async function registered(page, portal, submit) {
  const [me] = await Promise.all([
    page.waitForResponse(r => r.url() === new URL("api/me", portal).href),
    submit()
  ]);
  if (me.status() !== 200) throw new Error("本人確認に失敗しました。");
  await page.locator(".workspace").waitFor();
}

async function setupSecret(page) {
  await page.evaluate(fs.readFileSync(require.resolve("jsqr/dist/jsQR.js"), "utf8"));
  const key = await page.waitForFunction(() => {
    for (const image of document.querySelectorAll("img,canvas")) {
      const w = image.naturalWidth || image.width, h = image.naturalHeight || image.height;
      if (!w || !h) continue;
      const canvas = document.createElement("canvas");
      canvas.width = w;
      canvas.height = h;
      const ctx = canvas.getContext("2d");
      try {
        ctx.drawImage(image, 0, 0, w, h);
        const decoded = window.jsQR(ctx.getImageData(0, 0, w, h).data, w, h);
        if (decoded?.data.startsWith("otpauth://totp/")) return new URL(decoded.data).searchParams.get("secret");
      } catch {}
    }
    return null;
  });
  return key.jsonValue();
}

async function openSession(browser, portal, account) {
  const url = new URL(portal);
  assert.equal(url.protocol, "https:");
  assert.match(account.username, /^fumitsugi-e2e-[0-9]+-[0-9]+-[a-f0-9]{32}@example\.invalid$/);
  assert.ok(account.password);
  let stage = "初期表示";
  try {
    const password = crypto.randomBytes(28).toString("base64url") + "aB2!";
    let secret;
    for (const first of [true, false]) {
      const context = await browser.newContext({locale:"ja-JP"});
      let keep = false;
      try {
        const page = await context.newPage();
        await page.goto(portal);
        await page.getByText("初回は招待の仮パスワードを変更し、", {exact:false}).waitFor();
        const settings = await (await page.request.get(new URL("auth.json", url).href)).json();
        const provider = new URL(settings.domain);
        assert.equal(provider.protocol, "https:");
        assert.match(provider.hostname, /^fumitsugi-[0-9]{12}-[a-z0-9-]+\.auth\.[a-z0-9-]+\.amazoncognito\.com$/);
        const trusted = () => assert.equal(new URL(page.url()).origin, provider.origin);
        const submit = () => page.locator('input[type=submit]:visible,button[type=submit]:visible').first().click();
        stage = first ? "初回ログイン" : "既登録ログイン";
        await page.getByRole("button", {name:"社内アカウントでログイン"}).click();
        const username = page.locator('input[name=username]:visible').first();
        await username.waitFor();
        trusted();
        await username.fill(account.username);
        await page.locator('input[type=password]:visible').first().fill(first ? account.password : password);
        await submit();
        if (first) {
          stage = "初回パスワード変更";
          const fields = page.locator('input[type=password]:visible');
          await fields.nth(1).waitFor();
          trusted();
          await fields.nth(0).fill(password);
          await fields.nth(1).fill(password);
          await submit();
        }
        stage = first ? "認証アプリ登録" : "登録済み確認コード";
        const code = page.locator('input:not([type=hidden]):not([type=submit]):not([type=button]):visible').first();
        await code.waitFor();
        trusted();
        if (first) secret = await setupSecret(page);
        if (30000 - Date.now() % 30000 < 3000) await new Promise(resolve => setTimeout(resolve, 3100));
        await code.fill(totp(secret));
        await registered(page, portal, submit);
        if (!first) { keep = true; return page; }
        await new Promise(resolve => setTimeout(resolve, 30100 - Date.now() % 30000));
      } finally {
        if (!keep) await context.close();
      }
    }
  } catch {
    throw new Error(stage + "で失敗しました。");
  }
}

async function smoke(portal, account) {
  const browser = await require("playwright").chromium.launch();
  try {
    await openSession(browser, portal, account);
  } finally {
    await browser.close();
  }
}

module.exports = {totp, registered, openSession};
if (require.main === module) {
  let account;
  try { account = JSON.parse(fs.readFileSync(0, "utf8")); } catch {}
  if (!account?.password || !process.argv[2]) {
    console.error("配備検証の設定が不足しています。");
    process.exitCode = 1;
  } else {
    smoke(process.argv[2], account).catch(error => {
      const message = /^[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}ー。]+$/u.test(error.message)
        ? error.message : "配備検証の設定または認証に失敗しました。";
      console.error(message);
      process.exitCode = 1;
    });
  }
}
