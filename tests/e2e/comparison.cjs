const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert/strict");

module.exports = function comparison(directory) {
  const captured = new Set();
  if (directory) fs.mkdirSync(directory, {recursive: true});
  return {
    async take(page, number, locator) {
      if (!directory) return;
      assert.ok(!captured.has(number), String(number));
      await locator.scrollIntoViewIfNeeded();
      await locator.evaluate(el => el.classList.add("comparison-target"));
      const annotation = await page.addStyleTag({content:
        ".comparison-target { outline: 4px solid #db1e32 !important; outline-offset: -3px !important; }"
      });
      try {
        await page.screenshot({path:path.join(directory,String(number).padStart(2,"0")+".png")});
        captured.add(number);
      } finally {
        await annotation.evaluate(el => el.remove());
        await locator.evaluate(el => el.classList.remove("comparison-target"));
      }
    },
    verify() {
      if (directory) assert.deepEqual([...captured].sort((a,b) => a-b), Array.from({length:37},(_,i) => i+1));
    }
  };
};
