const assert = require("node:assert/strict");
const { chromium } = require("playwright");

(async () => {
  const url = new URL(process.argv[2]);
  assert.equal(url.protocol, "https:");
  const browser = await chromium.launch();
  try {
    const page = await browser.newPage({ locale: "ja-JP" });
    await page.goto(url.href);
    await page.getByRole("heading", {name:"文継にログイン"}).waitFor();
    const login = page.getByRole("button", {name:"社内アカウントでログイン"});
    await login.waitFor();
    const settings = await (await page.request.get(new URL("auth.json", url).href)).json();
    const me = await page.request.get(new URL("api/me", url).href);
    assert.equal(me.status(),401);
    const handshake = await page.evaluate(async () => {
      const response = await fetch("/login/session", {method:"POST", headers:{"Content-Type":"application/json"}, body:"{}"});
      return [response.status, response.headers.get("cache-control")];
    });
    assert.equal(handshake[0],400);
    assert.match(handshake[1], /no-store/);
    const auth = page.waitForRequest(req => new URL(req.url()).pathname === "/oauth2/authorize");
    await login.click();
    const target = new URL((await auth).url());
    assert.equal(target.origin, new URL(settings.domain).origin);
    assert.equal(target.searchParams.get("client_id"),settings.client);
    assert.equal(target.searchParams.get("redirect_uri"),url.href);
    assert.equal(target.searchParams.get("code_challenge_method"),"S256");
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
