// Playwright の Chromium、Noto Sans CJK JP、FFmpeg を用意し、node demo/render.cjs 出力先.mp4 で生成する。
const { chromium } = require("playwright");
const { spawn } = require("node:child_process");
const { once } = require("node:events");
const path = require("node:path");
const fs = require("node:fs/promises");

const fps = 30;
const seconds = 42.5;
async function exportMovie(page, output) {
  const ffmpeg = spawn(
    "ffmpeg",
    [
      "-hide_banner",
      "-loglevel",
      "error",
      "-n",
      "-f",
      "image2pipe",
      "-framerate",
      String(fps),
      "-i",
      "pipe:0",
      "-vf",
      "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p",
      "-c:v",
      "libx264",
      "-crf",
      "15",
      "-preset",
      "fast",
      "-colorspace",
      "bt709",
      "-color_primaries",
      "bt709",
      "-color_trc",
      "bt709",
      "-movflags",
      "+faststart",
      output,
    ],
    { stdio: ["pipe", "ignore", "inherit"] },
  );
  const closed = once(ffmpeg, "close");
  try {
    for (let i = 0; i < fps * seconds; i++) {
      const frame = await page.evaluate((time) => {
        render(time);
        return canvas.toDataURL("image/png").split(",")[1];
      }, i / fps);
      if (!ffmpeg.stdin.write(Buffer.from(frame, "base64"))) await once(ffmpeg.stdin, "drain");
    }
  } finally {
    ffmpeg.stdin.end();
  }
  const [status] = await closed;
  if (status !== 0) throw new Error("動画の書き出しに失敗しました");
}
async function main() {
  const output = process.argv[2] || "fumitsugi.mp4";
  await fs.access(output).then(
    () => {
      throw new Error("出力先に既存ファイルがあります");
    },
    (e) => {
      if (e.code !== "ENOENT") throw e;
    },
  );
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH });
  try {
    const page = await browser.newPage();
    await page.setContent('<html lang="ja"><body><canvas width="1920" height="1080"></canvas></body></html>');
    await page.addScriptTag({ path: path.join(__dirname, "concept.js") });
    await exportMovie(page, output);
  } finally {
    await browser.close();
  }
}
main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
