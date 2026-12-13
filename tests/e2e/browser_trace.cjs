const assert = require("node:assert/strict");
const fs = require("node:fs");
const {chromium} = require("playwright");

const {source, stage, port, inventory, output} = JSON.parse(process.env.FUMITSUGI_E2E_TRACE);
const origin = "http://127.0.0.1:" + port;
const prefix = "fumitsugi-e2e-trace:";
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
    const [settings = {}] = options;
    const header = "x-test-python-trace";
    const expected = inventory["app.py"].sha256;
    const context = await newContext({
      ...settings,
      extraHTTPHeaders: {...settings.extraHTTPHeaders, [header]: expected},
    });
    context.on("page", page => page.on("console", collect));
    context.on("response", response => {
      if (response.url() !== origin + "/app.py") return;
      if (response.status() === 200 && response.headers()[header] === expected) injections++;
      else errors++;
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
