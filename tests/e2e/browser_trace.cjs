const assert = require("node:assert/strict");
const fs = require("node:fs");
const {createHash} = require("node:crypto");
const {chromium} = require("playwright");

const {source, stage, port, inventory, output} = JSON.parse(process.env.FUMITSUGI_E2E_TRACE);
const origin = "http://127.0.0.1:" + port;
const prefix = "fumitsugi-e2e-trace:";
const bootstrap = fs.readFileSync(require("node:path").join(__dirname, "browser_trace.py"), "utf8");
const paths = new Set(Object.keys(inventory));
const observations = new Map();
const versions = new Set();
let injections = 0;
let errors = 0;

function collect(message) {
  const text = message.text();
  if (message.type() !== "debug" || !text.startsWith(prefix)) return;
  try {
    const value = JSON.parse(text.slice(prefix.length));
    if (typeof value === "string") {
      versions.add(value);
      return;
    }
    assert.ok(Array.isArray(value) && value.length === 2);
    const [name, pairs] = value;
    assert.ok(paths.has(name) && Array.isArray(pairs) && pairs.length > 0);
    const known = observations.get(name) ?? new Set();
    for (const pair of pairs) {
      assert.ok(Array.isArray(pair) && pair.length === 2 && pair.every(Number.isSafeInteger));
      known.add(JSON.stringify(pair));
    }
    observations.set(name, known);
  } catch {
    errors++;
  }
}

const launch = chromium.launch.bind(chromium);
chromium.launch = async (...args) => {
  const browser = await launch(...args);
  const newContext = browser.newContext.bind(browser);
  browser.newContext = async (...options) => {
    const context = await newContext(...options);
    context.on("page", page => page.on("console", collect));
    await context.route(origin + "/app.py", async route => {
      try {
        const response = await route.fetch({maxRedirects: 0});
        const raw = await response.body();
        assert.equal(response.status(), 200);
        assert.equal(createHash("sha256").update(raw).digest("hex"), inventory["app.py"].sha256);
        const program = bootstrap + "\ntrace_start(" + JSON.stringify([...paths]) + ")\n"
          + "exec(compile(" + JSON.stringify(raw.toString("utf8")) + ", 'app.py', 'exec'), globals())\n";
        injections++;
        await route.fulfill({status: 200, contentType: "text/x-python; charset=utf-8", body: program});
      } catch {
        errors++;
        await route.abort();
      }
    });
    return context;
  };
  return browser;
};

process.once("exit", code => {
  if (code !== 0) return;
  const arcs = Object.fromEntries([...observations].map(([name, pairs]) => [
    name, [...pairs].map(pair => JSON.parse(pair)).sort((a,b) => a[0]-b[0] || a[1]-b[1])
  ]));
  fs.writeFileSync(output, JSON.stringify({source, stage, port, injections, errors, versions: [...versions], arcs}) + "\n", {flag: "wx"});
});
