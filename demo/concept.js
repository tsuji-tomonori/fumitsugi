const canvas = document.querySelector("canvas");
const c = canvas.getContext("2d", { alpha: false });
const ink = "#182f32",
  muted = "#607678",
  line = "#dde7e5",
  teal = "#12685e",
  mint = "#e1f3ed",
  white = "#fff",
  purple = "#6153be",
  lilac = "#efedff",
  sand = "#fff0d2";
let t;
function box(x, y, w, h, r, fill, border, weight = 1.3) {
  c.beginPath();
  c.roundRect(x, y, w, h, r);
  if (fill) {
    c.fillStyle = fill;
    c.fill();
  }
  if (border) {
    c.lineWidth = weight;
    c.strokeStyle = border;
    c.stroke();
  }
}
function circle(x, y, r, color) {
  box(x - r, y - r, r * 2, r * 2, r, color);
}
function path(d, fill, stroke, width = 2) {
  const p = new Path2D(d);
  if (fill) {
    c.fillStyle = fill;
    c.fill(p);
  }
  if (stroke) {
    c.strokeStyle = stroke;
    c.lineWidth = width;
    c.stroke(p);
  }
}
function label(
  s,
  x,
  y,
  size = 19,
  bold = false,
  color = ink,
  align = "left",
  font = 'Arial, "Noto Sans CJK JP", sans-serif',
) {
  c.fillStyle = color;
  c.textAlign = align;
  c.textBaseline = "middle";
  c.font = (bold ? 700 : 400) + " " + size + "px " + font;
  c.fillText(s, x, y);
  return c.measureText(s).width;
}
function layer(x, y, draw, alpha = 1, scale = 1) {
  if (alpha <= 0) return;
  c.save();
  c.translate(x, y);
  c.scale(scale, scale);
  c.globalAlpha *= alpha;
  draw();
  c.restore();
}
function shadow(draw, blur = 24) {
  c.save();
  c.shadowColor = "#092c3926";
  c.shadowBlur = blur;
  c.shadowOffsetY = blur * 0.28;
  draw();
  c.restore();
}
const mix = (a, b, p) => a + (b - a) * p;
const ramp = (a, b) => Math.max(0, Math.min(1, (t - a) / (b - a)));
function ease(a, b) {
  let v = ramp(a, b);
  return v * v * (3 - 2 * v);
}
function track(keys) {
  let from = keys[0];
  for (const key of keys.slice(1)) {
    if (t < key[0]) return from.slice(1).map((v, i) => mix(v, key[i + 1], ease(from[0], key[0])));
    from = key;
  }
  return from.slice(1);
}
const icons = {
  doc: "M5 2H14L20 8V22H5Z M14 2V8H20 M9 12H16 M9 16H14",
  folder: "M2 5H9L12 8H22V20H2Z M3 11H21",
  check: "M4 12L10 18L21 6",
  search: "M17 10A7 7 0 1 1 3 10A7 7 0 1 1 17 10 M15 15L22 22",
  down: "M6 9L12 15L18 9",
  right: "M9 5L16 12L9 19",
  download: "M12 2V16 M6 10L12 16L18 10 M3 16V21H21V16",
  upload: "M12 16V2 M6 8L12 2L18 8 M3 16V21H21V16",
  send: "M4 12L12 4L20 12 M12 4V21",
  pen: "M4 16L17 3L21 7L8 20L3 21Z M14 6L18 10",
  spark: "M10 4Q11 13 19 13Q11 14 10 22Q9 14 1 13Q9 12 10 4Z M19 1V8M15.5 4.5H22.5",
  review: "M6 5H3V22H20V5H17 M8 2H15V7H8Z M7 14L10 17L16 11",
  clock: "M22 12A10 10 0 1 1 2 12A10 10 0 1 1 22 12 M12 6V12L16 14",
  bell: "M3 18H21L19 15V10Q19 3 12 3Q5 3 5 10V15Z M10 21H14",
  eye: "M1 12Q12 -3 23 12Q12 27 1 12Z M15 12A3 3 0 1 1 9 12A3 3 0 1 1 15 12",
  code: "M7 6L1 12L7 18 M17 6L23 12L17 18M14 3L10 21",
  close: "M5 5L19 19M19 5L5 19",
  table: "M2 4H22V20H2Z M2 10H22M10 10V20",
  list: "M3 5H4M3 12H4M3 19H4M9 5H22M9 12H22M9 19H22",
  tasks: "M1 6L3 8L7 3 M10 6H22 M1 15L3 17L7 12M10 15H22",
  link: "M10 14L14 10M9 9L13 5A4.3 4.3 0 1 1 19 11L16 14M15 15L11 19A4.3 4.3 0 1 1 5 13L8 10",
  undo: "M3 11H15Q21 11 21 17V19 M9 5L3 11L9 17",
  photo: "M2 4H22V21H2Z M2 18L9 11L13 15L17 12L22 17 M16 8H17",
  plus: "M12 3V21M3 12H21",
  star: "M12 2L15 9L22 10L17 15L18 22L12 18L6 22L7 15L2 10L9 9Z",
};
function icon(name, x, y, col = muted, size = 22) {
  layer(x - size / 2, y - size / 2, () => path(icons[name], null, col, 1.9), 1, size / 24);
}
function button(x, y, w, s, i, fill = teal, col = white, h = 46) {
  box(x, y, w, h, 10, fill, fill === white ? line : null);
  const left = x + (w - s.length * 18 - (i ? 30 : 0)) / 2;
  if (i) icon(i, left + 10, y + h / 2, col, 21);
  label(s, left + (i ? 30 : 0), y + h / 2, 18, true, col);
}
function badge(x, y, s, bg = mint, col = teal) {
  const w = s.length * 16 + 26;
  box(x, y - 16, w, 32, 16, bg);
  label(s, x + w / 2, y, 16, true, col, "center");
}
function avatar(x, y, n, r = 20) {
  layer(
    x,
    y,
    () => {
      circle(0, 0, 22, ["#f4dfc3", "#d9e3ff", "#efd9f7"][n]);
      c.clip();
      const hair = ["#453331", "#2a3447", "#4e2f3d"][n];
      circle(0, -3, 13, hair);
      if (n !== 1) box(-14, -4, 28, 18, 5, hair);
      circle(0, 26, 18, ["#218477", "#4556a4", "#9d5680"][n]);
      box(-4, 4, 8, 10, 4, "#e0a47c");
      circle(0, -1, 10, "#ffcd9e");
      path(
        n === 1
          ? "M-11 -2Q-3 -6 6 -7L11 -1Q11 -15 0 -14Q-11 -14 -11 -2"
          : "M-11 1Q-3 -2 0 -9Q4 -2 11 -2Q10 -15 -2 -14Q-12 -13 -11 1",
        hair,
      );
      for (const i of [-4, 4]) circle(i, 0, 1.1, hair);
      path("M-2 4Q0 6 2 4", null, "#ae6351", 1.1);
    },
    1,
    r / 22,
  );
}
function brand() {
  box(24, 16, 42, 42, 10, "#205b57");
  label("文", 45, 37, 28, true, white, "center", '"Noto Serif CJK JP",serif');
  label("文継", 78, 36, 25, true);
}
function shell(active = 0, user = 0) {
  box(0, 0, 1440, 810, 0, "#f6f9f8");
  box(0, 0, 1440, 74, 0, white);
  brand();
  box(370, 14, 590, 46, 12, "#f3f6f6");
  icon("search", 397, 37);
  label("文書を検索", 422, 37, 17, false, muted);
  box(914, 22, 31, 30, 7, white, line);
  label("/", 929, 37, 19, false, muted, "center");
  icon("bell", 1228, 37);
  avatar(1284, 37, user);
  label(["青木 美咲", "佐藤 蓮", "森 彩香"][user], 1316, 37, 16, true);
  icon("down", 1405, 37, muted, 17);
  box(0, 74, 226, 736, 0, white);
  box(0, 73, 1440, 1, 0, line);
  box(225, 74, 1, 736, 0, line);
  const nav = [
    ["doc", "文書"],
    ["spark", "AI に質問"],
    ["pen", "編集・承認"],
    ["review", "レビュー"],
    ["star", "お気に入り"],
    ["clock", "最近見た文書"],
  ];
  nav.forEach(([i, s], k) => {
    const y = 122 + 52 * k,
      col = k === active ? teal : ink;
    if (k === active) box(14, y - 23, 197, 46, 9, mint);
    icon(i, 42, y, col);
    label(s, 67, y, 18, k === active, col);
    if (k === 3 && user === 2 && t < 24.15) badge(163, y, "1", sand, "#9b5719");
  });
  box(24, 432, 176, 1, 0, line);
  label("スペース", 28, 472, 16, true, muted);
  ["全社共有", "経理部", "開発本部"].forEach((s, k) => {
    const y = 522 + 52 * k;
    icon("folder", 42, y, ["#268b78", "#d49040", "#7472bf"][k]);
    label(s, 67, y, 18);
    icon("right", 190, y, muted, 16);
  });
}
function fileIcon(x, y, excel = false) {
  layer(x, y, () => {
    const col = excel ? "#188058" : "#4167ac";
    path("M0 3Q0 0 3 0H23L35 12V42Q35 45 32 45H3Q0 45 0 42Z", excel ? "#d6f2e4" : "#e0e9ff");
    path("M23 0V12H35Z", excel ? "#74bc96" : "#8fa8e5");
    box(-4, 16, 34, 22, 4, col);
    label(excel ? "X" : "M↓", 13, 27, 15, true, white, "center");
  });
}
const title = "国内出張ガイド",
  file = "旅費精算書.xlsx",
  source = title + ".md";
function importFiles() {
  shell(2);
  label("文書の取り込み", 285, 138, 32, true);
  label("全社共有   /   経理部", 286, 193, 19, false, muted);
  const hover = t > 1.45 && t < 2.24;
  c.setLineDash([10, 8]);
  box(284, 241, 620, 392, 18, hover ? mint : white, hover ? teal : "#94b8b1", 2);
  c.setLineDash([]);
  if (t < 2.24) {
    circle(594, 382, 48, mint);
    icon("upload", 594, 382, teal, 42);
    label("ここにファイルをドロップ", 594, 473, 24, true, ink, "center");
    button(498, 517, 192, "ファイルを選択", "folder", white, teal);
  } else {
    [source, file].forEach((s, k) => {
      fileIcon(355, 354 + k * 90, k);
      label(s, 412, 377 + k * 90, 22, true);
      icon("check", 809, 377 + k * 90, teal, 28);
    });
    box(350, 536, 482, 7, 4, line);
    box(350, 536, 482 * ease(2.24, 2.94), 7, 4, teal);
  }
  layer(
    936 + ease(2.25, 2.93) * 180,
    182,
    () => {
      shadow(() => box(0, 0, 458, 436, 18, white, line), 42);
      icon("folder", 36, 39, teal, 26);
      label("ダウンロード", 61, 39, 21, true);
      icon("close", 420, 39);
      box(0, 79, 458, 1, 0, line);
      [source, file, "会議メモ.md"].forEach((s, k) => {
        const y = 134 + k * 86;
        if (t > 0.56 && k < 2) box(14, y - 39, 430, 78, 9, "#e5efff");
        fileIcon(38, y - 22, k === 1);
        label(s, 96, y, 20, k < 2);
        if (t > 0.56 && k < 2) icon("check", 403, y, "#386bcc");
      });
    },
    1 - ease(2.25, 2.85),
  );
  if (t > 0.89 && t < 2.24) {
    const [x, y] = track(pointer);
    layer(
      x - 35,
      y - 25,
      () => {
        shadow(() => box(0, 0, 266, 69, 12, white, line));
        fileIcon(17, 11);
        label(source, 68, 34, 17, true);
        circle(259, 1, 18, teal);
        label("2", 259, 1, 19, true, white, "center");
      },
      ease(0.89, 1.1),
    );
  }
}
function landscape(x, y, w) {
  layer(
    x,
    y,
    () => {
      const sky = c.createLinearGradient(0, 0, 0, 180);
      sky.addColorStop(0, "#badfe4");
      sky.addColorStop(1, "#fff3d9");
      box(0, 0, 720, 180, 14, sky);
      c.clip();
      circle(554, 64, 39, "#ff9c6e");
      for (const [a, b] of [
        [22, 36],
        [310, 60],
        [610, 26],
        [412, 38],
      ]) {
        box(a, b, 69, 5, 3, "#ffffffb3");
        box(a + 34, b - 7, 55, 4, 3, "#ffffffa8");
      }
      path(
        "M0 125L80 78L137 100L195 62L281 108L334 83L392 108L466 76L523 101L608 67L655 88L720 55V180H0Z",
        "#86b9be",
      );
      path("M72 130Q153 95 212 28Q222 24 240 28Q315 91 398 126Z", "#4d8c9e");
      path("M174 66L212 28Q222 24 240 28L288 66L254 52L260 67L228 46L216 63L215 50L188 69L194 55Z", "#fffaf0");
      path("M0 85Q67 72 171 114T339 112Q400 77 480 104T631 99L720 68V180H0Z", "#367d80");
      box(0, 122, 720, 58, 0, "#8fcac0");
      for (let i = 0; i < 26; i++) box((i * 77) % 720, 125 + (i % 6) * 7, 26 + (i % 4) * 13, 2, 1, "#c0e3cf");
      path("M0 96Q89 90 180 159L500 180H0Z M480 180L720 91V180Z", "#205b57");
      for (let x = 12; x < 720; x += 86) box(x, 144, 9, 40, 0, "#183f47");
      box(0, 139, 720, 8, 1, "#163f47");
      layer(-164 + ((t * 24) % 800), 103, () => {
        path("M-680 0H124Q145 0 166 14L204 27Q216 35 196 35H-680Z", "#fffef6");
        path("M133 3Q145 3 166 16L148 16Z", "#244a58");
        box(-680, 23, 862, 4, 2, "#e88a43");
        for (let a = -668; a < 125; a += 20) box(a, 7, 13, 10, 3, "#255965");
        for (let a = -646; a < 120; a += 160) {
          box(a, 1, 3, 34, 1, "#7a9597");
          box(a + 5, 4, 15, 27, 2, "#d2e3e2");
        }
      });
      for (let i = 0; i < 26; i++) {
        const a = (i * 107) % 720,
          b = 151 + ((i * 39) % 50);
        if (a < 134 || a > 560) circle(a, b, 14 + (i % 5) * 3, i % 2 ? "#18464c" : "#28665f");
      }
    },
    1,
    w / 720,
  );
}
function heading(state) {
  label("全社共有", 270, 114, 17, false, muted);
  icon("right", 355, 114, muted, 16);
  label("経理部", 377, 114, 17, false, muted);
  icon("right", 449, 114, muted, 16);
  label(title, 471, 114, 18, true);
  badge(623, 114, state, state === "公開中" ? mint : sand, state === "公開中" ? teal : "#915816");
}
function sheet(x, y) {
  box(x, y, 678, 142, 9, white, line);
  box(x + 1, y + 1, 676, 46, [8, 8, 0, 0], "#f0f6f4");
  [
    ["費目", "上限額", "必要書類"],
    ["宿泊費", "12,000 円 / 泊", "領収書"],
    ["交通費", "実費", "乗車記録"],
  ].forEach((row, j) => {
    if (j) box(x, y + 47 * j, 678, 1, 0, line);
    row.forEach((s, i) => label(s, x + [22, 209, 464][i], y + 24 + 47 * j, 18, j === 0, j ? ink : muted));
  });
  for (const a of [184, 440]) box(x + a, y, 1, 142, 0, line);
}
function outline() {
  label("目次", 1047, 206, 19, true);
  box(1048, 241, 3, 103, 2, line);
  box(1048, 242, 3, 43, 2, teal);
  label("精算期限", 1070, 262, 19, true, teal);
  label("支給基準", 1070, 318, 19, false, muted);
  box(1046, 381, 332, 1, 0, line);
  label("添付ファイル", 1047, 425, 19, true);
  attachment(1046, 459, 330);
}
function attachment(x, y, w) {
  box(x, y, w, 80, 12, white, line);
  fileIcon(x + 20, y + 17, true);
  label(file, x + 72, y + 28, 18, true);
  label("24 KB", x + 72, y + 55, 15, false, muted);
  box(x + w - 55, y + 19, 42, 42, 10, mint);
  icon("download", x + w - 34, y + 40, teal, 23);
}
function page() {
  box(255, 158, 748, 644, 16, white, line);
  landscape(290, 184, 678);
  label(title, 290, 394, 36, true);
  label("経理部", 296, 441, 17, false, muted);
  avatar(389, 441, 0, 14);
  label("青木 美咲", 411, 441, 17, false, muted);
  label("精算期限", 290, 506, 25, true);
  label("帰着後", 290, 554, 22);
  const updated = t >= 10;
  if (updated) box(355, 539, 121, 31, 4, "#ffea9d");
  label(updated ? "3営業日以内" : "5営業日以内", 356, 554, 22, updated, updated ? teal : ink);
  label("に旅費精算書を提出してください。", 482, 554, 22);
  label("支給基準", 290, 613, 25, true);
  sheet(290, 644);
}
function preview() {
  shell(0);
  heading("下書き");
  box(852, 90, 385, 49, 11, "#e6edeb");
  const p = ease(5.0, 5.38);
  shadow(() => box(856 + 183 * p, 94, 190, 41, 8, white), 7);
  icon("code", 881, 114, p ? muted : teal);
  label("Markdown", 911, 114, 19, true, p ? muted : teal);
  icon("eye", 1065, 114, p ? teal : muted);
  label("プレビュー", 1091, 114, 18, true, p ? teal : muted);
  button(1257, 91, 135, "編集", "pen");
  outline();
  if (p < 1)
    layer(
      0,
      0,
      () => {
        box(255, 158, 748, 644, 16, white, line);
        const lines = [
          "# " + title,
          "",
          "## 精算期限",
          "帰着後5営業日以内に旅費精算書を提出してください。",
          "",
          "## 支給基準",
          "| 費目   | 上限額        | 必要書類 |",
          "| ------ | ------------- | -------- |",
          "| 宿泊費 | 12,000 円/泊  | 領収書   |",
          "| 交通費 | 実費          | 乗車記録 |",
          "",
          "[" + file + "](./" + file + ")",
        ];
        lines.forEach((s, i) => {
          const y = 211 + 43 * i;
          label(i + 1, 302, y, 16, false, "#8ca09e", "right");
          label(
            s,
            330,
            y,
            i === 0 ? 27 : 21,
            s.startsWith("#"),
            s.startsWith("#") ? teal : i === 11 ? purple : ink,
            "left",
            '"DejaVu Sans Mono","Noto Sans Mono CJK JP",monospace',
          );
        });
      },
      1 - p,
    );
  layer(0, 25 * (1 - p), page, p);
}
function editor() {
  shell(2);
  heading("下書き");
  icon("check", 1025, 114, teal);
  label("保存済み", 1046, 114, 17, false, muted);
  button(1201, 91, 191, "承認を申請", "review");
  box(258, 159, 1134, 626, 16, white, line);
  box(258, 219, 1134, 1, 0, line);
  icon("undo", 297, 189);
  label("標準", 357, 188, 18, true);
  icon("down", 450, 189);
  for (const x of [330, 485, 709, 884]) box(x, 175, 1, 27, 0, line);
  const bold = t >= 12.4;
  if (bold) box(499, 169, 41, 40, 7, mint);
  label("B", 519, 190, 24, true, bold ? teal : ink, "center");
  path("M566 181H577 M571 181L565 197 M560 197H570", null, ink, 2.7);
  label("U", 616, 188, 22, true, ink, "center");
  box(607, 200, 18, 2, 0, ink);
  label("A", 667, 188, 22, true, ink, "center");
  box(655, 200, 24, 4, 1, "#facb66");
  ["list", "tasks", "table", "link", "photo", "code"].forEach((s, i) =>
    icon(s, [744, 797, 850, 923, 977, 1031][i], 189, ink, 24),
  );
  label("100%", 1280, 189, 18, false, muted);
  icon("down", 1353, 189);
  label(title, 382, 292, 38, true);
  label("精算期限", 382, 380, 28, true);
  const x = 460,
    y = 442;
  label("帰着後", 382, y, 26);
  const change = t >= 10,
    sel = t >= 10.65 && t < 12.65;
  if (t >= 9.24 && !change) box(x - 1, y - 19, 18, 38, 2, "#b4d8ff");
  if (sel) box(x - 1, y - 19, 147 * ease(10.65, 11.32), 38, 3, "#b4d8ff");
  if (t >= 13.36) box(x - 1, y - 18, 149 * ease(13.36, 13.62), 36, 4, "#ffea9d");
  label(change ? "3営業日以内" : "5営業日以内", x, y, 26, bold, bold ? teal : ink);
  label("に旅費精算書を提出してください。", 609, y, 26);
  if (t >= 10 && t < 10.65) box(x + 16, y - 17, 2, 34, 1, teal);
  label("支給基準", 382, 540, 28, true);
  sheet(382, 585);
  if (t > 10.95 && t < 14.4)
    layer(
      512,
      353 + 10 * (1 - ease(10.95, 11.34)),
      () => {
        shadow(() => box(0, 0, 308, 57, 12, "#193238"), 17);
        if (bold) box(9, 7, 43, 43, 6, "#47736e");
        label("B", 31, 29, 25, true, white, "center");
        label("U", 85, 27, 23, true, white, "center");
        box(76, 40, 18, 2, 1, white);
        icon("pen", 141, 26, white);
        box(129, 41, 24, 4, 1, "#ffdd65");
        icon("link", 199, 28, white);
        box(228, 12, 1, 33, 0, "#718687");
        label("本文", 243, 28, 16, true, white);
        icon("down", 287, 28, white, 15);
      },
      ease(10.95, 11.34) * (1 - ease(14, 14.4)),
    );
  if (t > 15.55) approvalModal();
}
function approvalModal() {
  const p = ease(15.55, 15.95),
    sent = t >= 18.3;
  layer(0, 0, () => box(0, 0, 1440, 810, 0, "#0b263b5e"), p);
  layer(
    448,
    144 + 35 * (1 - p),
    () => {
      shadow(() => box(0, 0, 598, 522, 21, white), 38);
      label("公開承認の申請", 36, 50, 26, true);
      icon("close", 550, 49);
      box(32, 97, 534, 71, 10, "#f4f8f7");
      icon("doc", 62, 132, teal, 25);
      label(title, 89, 132, 22, true);
      label("承認ルート", 36, 214, 19, true);
      box(68, 273, 3, 76, 1, line);
      ["経理課長", "経理部長"].forEach((s, i) => {
        const y = 275 + 83 * i;
        avatar(70, y, i + 1, 24);
        label(["佐藤 蓮", "森 彩香"][i], 113, y, 20, true);
        label(s, 241, y, 18, false, muted);
        badge(
          452,
          y,
          sent ? (i ? "順番待ち" : "承認待ち") : "未申請",
          sent && !i ? sand : "#edf1f2",
          sent && !i ? "#905814" : muted,
        );
      });
      box(0, 425, 598, 1, 0, line);
      if (!sent) {
        button(235, 450, 144, "キャンセル", null, white, muted);
        button(394, 450, 169, "申請する", "send");
      } else {
        button(32, 450, 534, "申請しました", "check", mint, teal);
      }
    },
    p,
  );
}
function review() {
  const done = t >= 24.15;
  shell(3, 2);
  label("レビュー", 267, 120, 27, true);
  icon("right", 403, 120);
  label("公開承認", 431, 120, 20, false, muted);
  box(263, 176, 707, 560, 16, white, line);
  box(991, 176, 404, 560, 16, white, line);
  label(title, 300, 233, 31, true);
  avatar(322, 303, 0);
  label("青木 美咲", 356, 303, 18, true);
  label("公開承認を申請", 473, 303, 17, false, muted);
  box(300, 351, 622, 1, 0, line);
  label("変更箇所", 299, 397, 21, true);
  icon("right", 412, 397, muted, 18);
  label("精算期限", 438, 397, 21, true);
  const diff = (y, add) => {
    const col = add ? teal : "#a03d3d";
    box(298, y, 635, 84, 8, add ? "#e9f8f2" : "#fff0ee");
    label(add ? "+" : "−", 324, y + 42, 28, true, col);
    label("帰着後", 355, y + 42, 20);
    box(415, y + 25, 116, 34, 4, add ? "#a9e8ca" : "#ffc8c1");
    label(add ? "3営業日以内" : "5営業日以内", 418, y + 42, 20, true, col);
    if (!add) box(416, y + 41, 113, 2, 1, col);
    label("に旅費精算書を提出してください。", 537, y + 42, 20);
  };
  diff(448, false);
  diff(545, true);
  label("承認状況", 1027, 228, 23, true);
  label(done ? "2 / 2" : "1 / 2", 1359, 228, 19, true, teal, "right");
  box(1027, 271, 332, 7, 4, line);
  box(1027, 271, 166 + 166 * ease(24.15, 24.67), 7, 4, teal);
  box(1050, 354, 3, 111, 1, line);
  for (let k = 0; k < 2; k++) {
    const y = 355 + k * 111,
      ok = !k || done;
    avatar(1051, y, k + 1, 25);
    label(["佐藤 蓮", "森 彩香"][k], 1092, y - 14, 20, true);
    label(["経理課長", "経理部長"][k], 1092, y + 15, 16, false, muted);
    badge(1261, y, ok ? "承認済み" : "承認待ち", ok ? mint : sand, ok ? teal : "#905814");
  }
  if (!done) {
    button(1025, 568, 336, "承認する", "check", teal, white, 56);
    button(1025, 642, 336, "差し戻す", "undo", white, muted);
  } else {
    layer(
      1025,
      564,
      () => {
        box(0, 0, 336, 119, 15, mint);
        circle(65, 59, 26, teal);
        icon("check", 65, 59, white, 30);
        label("公開しました", 113, 59, 25, true, teal);
      },
      ease(24.15, 24.49),
    );
  }
}
function sparkle(x, y) {
  const g = c.createLinearGradient(x - 20, y - 20, x + 20, y + 20);
  g.addColorStop(0, "#8377e8");
  g.addColorStop(1, "#493aab");
  box(x - 21, y - 21, 42, 42, 13, g);
  icon("spark", x, y, white, 28);
}
const query = "出張の精算はいつまで？";
function chat() {
  const ask = t >= 31.66,
    ref = t >= 36.5;
  box(939, 157, 473, 631, 16, white, line);
  sparkle(985, 202);
  label("文継 AI", 1020, 202, 23, true);
  icon("close", 1372, 202);
  box(940, 247, 471, 1, 0, line);
  if (!ask) {
    layer(1175, 422, () => {
      for (let i = 0; i < 3; i++) circle(0, 0, 107 - i * 29, "#8475d00e");
      icon("spark", 0, 0, purple, 69);
    });
    icon("folder", 1119, 573, purple);
    label("全社共有", 1140, 573, 18, true, purple);
    icon("down", 1235, 573, purple, 16);
  } else {
    layer(
      0,
      26 * (1 - ease(31.66, 31.99)),
      () => {
        box(1069, 275, 317, 60, [17, 17, 4, 17], lilac);
        label(query, 1227, 305, 22, true, ink, "center");
      },
      ease(31.66, 31.99),
    );
    sparkle(987, 399);
    label("文継 AI", 1022, 398, 20, true);
    if (t < 32.77) {
      for (let i = 0; i < 3; i++) circle(990 + i * 16, 462 + 4 * Math.sin(t * 12 + i * 2), 5, purple);
    } else {
      const answer = ["帰着後", "3営業日以内", "に", "旅費精算書を提出してください。"];
      let count = Math.floor(ramp(32.77, 34.14) * answer.join("").length);
      let x = 968;
      answer.forEach((s, i) => {
        if (i === 3) x = 968;
        x += label(s.slice(0, Math.max(count, 0)), x, i === 3 ? 501 : 461, 23, i === 1, i === 1 ? purple : ink);
        count -= s.length;
      });
      layer(
        965,
        553 + 15 * (1 - ease(34.2, 34.58)),
        () => {
          label("参照元", 1, 0, 16, true, muted);
          box(0, 24, 419, 70, 12, ref ? lilac : white, ref ? purple : "#cdc7ef", 1.7);
          icon("doc", 27, 59, purple);
          label(title, 51, 59, 18, true, purple);
          icon("right", 193, 59, purple, 16);
          label("精算期限", 212, 59, 18, true, purple);
          icon("right", 391, 59, purple);
        },
        ease(34.2, 34.58),
      );
    }
  }
  const msg = query.slice(0, Math.floor(ramp(29.3, 31.01) * query.length));
  box(960, 677, 431, 87, 15, white, ask ? line : purple, 2);
  const w = label(ask || !msg ? "質問を入力" : msg, 978, 720, 20, false, ask || !msg ? muted : ink);
  if (!ask && msg) box(980 + w, 706, 2, 28, 0, purple);
  circle(1351, 720, 24, ask ? "#e5e7ed" : purple);
  icon("send", 1351, 720, ask ? muted : white, 25);
}
function published() {
  const open = ease(28, 28.5),
    ref = ease(36.5, 37.24);
  shell(0);
  heading("公開中");
  button(1079, 91, 173, "AI に質問", "spark", lilac, purple);
  button(1263, 91, 128, "編集", "pen", white, ink);
  layer(0, 0, outline, 1 - open);
  layer(
    255,
    158,
    () => {
      box(0, 0, 748 - 80 * open, 644, 16, "#fff");
      c.clip();
      layer(0, -ref * 180, () => layer(-255, -158, page), 1, 1 - open * 0.107);
      if (ref) {
        c.globalCompositeOperation = "multiply";
        const x = -10,
          y = 337 - ref * 180;
        box(x + 20, y - 49, 5, 91 * ref, 3, purple);
        box(x + 40, y + 2, 484 * ease(36.95, 37.65), 32, 5, "#ffcf3c55");
        c.globalCompositeOperation = "source-over";
        layer(
          0,
          80 * (1 - ref),
          () => {
            label("添付ファイル", 31, 458, 21, true);
            attachment(32, 502, 599);
          },
          ref,
        );
      }
    },
    1,
    1,
  );
  layer(500 * (1 - open), 0, chat, open);
  if (t >= 39.67) {
    const p = ease(39.67, 40.17);
    layer(
      884,
      38 - 32 * (1 - p),
      () => {
        shadow(() => box(0, 0, 512, 104, 15, white, line), 36);
        fileIcon(23, 28, true);
        label(file, 81, 34, 21, true);
        box(81, 63, 342, 6, 3, line);
        box(81, 63, 342 * ease(39.8, 40.65), 6, 3, teal);
        if (t > 40.65) {
          circle(468, 52, 21, teal);
          icon("check", 468, 52, white, 24);
        }
      },
      p,
    );
  }
}
const pointer = [
  [0, 1290, 515],
  [0.54, 1182, 324],
  [0.94, 1182, 324],
  [1.91, 574, 408],
  [2.38, 574, 408],
  [3, 685, 497],
  [3.7, 724, 426],
  [4.8, 1143, 118],
  [5.29, 1143, 118],
  [6, 1196, 340],
  [7.58, 1325, 113],
  [7.9, 1325, 113],
  [8.48, 821, 499],
  [9.24, 469, 444],
  [10, 469, 444],
  [10.65, 460, 445],
  [11.32, 608, 445],
  [11.53, 608, 445],
  [12.29, 543, 381],
  [12.55, 543, 381],
  [13.24, 653, 382],
  [13.54, 653, 382],
  [14.27, 739, 512],
  [15.43, 1295, 114],
  [15.73, 1295, 114],
  [16.84, 1033, 510],
  [18.18, 933, 619],
  [18.55, 933, 619],
  [19.58, 1009, 654],
  [20.24, 906, 579],
  [21.31, 594, 506],
  [22.13, 632, 607],
  [22.56, 632, 607],
  [24, 1201, 596],
  [24.46, 1201, 596],
  [25.38, 1181, 701],
  [26.65, 1070, 529],
  [27.86, 1164, 115],
  [28.24, 1164, 115],
  [29.17, 1070, 718],
  [29.5, 1070, 718],
  [30.41, 1282, 760],
  [31.56, 1350, 719],
  [31.87, 1350, 719],
  [32.87, 1373, 540],
  [34.96, 1373, 540],
  [36.4, 1191, 609],
  [36.68, 1191, 609],
  [37.78, 690, 384],
  [38.47, 690, 384],
  [39.55, 852, 700],
  [39.83, 852, 700],
  [40.64, 890, 746],
];
const camera = [
  [0, 720, 405, 1],
  [0.98, 790, 392, 1.1],
  [2.28, 694, 410, 1.15],
  [3.02, 720, 405, 1],
  [3.96, 787, 342, 1.18],
  [4.88, 820, 358, 1.22],
  [5.96, 720, 405, 1],
  [7.76, 720, 405, 1],
  [8.31, 720, 405, 1],
  [9.44, 691, 442, 1.74],
  [11.5, 691, 442, 1.78],
  [13.72, 691, 442, 1.78],
  [15.34, 720, 405, 1],
  [15.64, 720, 405, 1],
  [16.46, 747, 405, 1.36],
  [19.22, 747, 405, 1.36],
  [20, 720, 405, 1],
  [20.68, 720, 405, 1],
  [21.55, 660, 510, 1.83],
  [22.45, 660, 510, 1.83],
  [23.89, 980, 470, 1.47],
  [24.85, 980, 470, 1.47],
  [25.85, 720, 405, 1],
  [27.66, 720, 405, 1],
  [28.53, 720, 405, 1],
  [29.49, 1096, 564, 1.86],
  [31.58, 1096, 564, 1.86],
  [32.44, 1096, 461, 1.72],
  [35.13, 1096, 461, 1.72],
  [36.6, 990, 430, 1.64],
  [37.52, 822, 434, 1.2],
  [38.31, 822, 434, 1.2],
  [39.5, 590, 611, 1.94],
  [39.82, 590, 611, 1.94],
  [40.54, 720, 405, 1],
  [42.5, 720, 405, 1],
];
const clicks = [0.56, 2.24, 5, 7.75, 9.24, 12.4, 13.36, 15.55, 18.3, 24.15, 28, 29.17, 31.66, 36.5, 39.67];
function cursor() {
  const [x, y] = track(pointer);
  let size = 1;
  for (const at of clicks) {
    const v = ramp(at - 0.08, at + 0.39);
    if (v > 0 && v < 1) {
      layer(x, y, () => box(-32 * v, -32 * v, 64 * v, 64 * v, 32 * v, null, teal, 3), 1 - v);
      size = 1 - 0.22 * Math.sin(Math.PI * v);
    }
  }
  layer(
    x,
    y,
    () => {
      if (t >= 9 && t < 11.6) {
        path("M-5 -12H5 M0 -12V12 M-5 12H5", null, ink, 2);
        return;
      }
      shadow(() => path("M0 0L3 33L11 25L18 39L25 35L18 22L30 21Z", "#132f38", white, 2.5), 6);
    },
    1 - ease(40.42, 41),
    size,
  );
}
function render(seconds) {
  t = seconds;
  c.setTransform(canvas.width / 1440, 0, 0, canvas.height / 810, 0, 0);
  c.lineCap = "round";
  c.lineJoin = "round";
  let [x, y, z] = track(camera);
  const dx = Math.max(1440 * (1 - z), Math.min(0, 720 - x * z)),
    dy = Math.max(810 * (1 - z), Math.min(0, 405 - y * z));
  layer(
    dx,
    dy,
    () => {
      if (t < 3.05) importFiles();
      else if (t < 7.9) preview();
      else if (t < 19.97) editor();
      else if (t < 25.98) review();
      else published();
      cursor();
    },
    1,
    z,
  );
  for (const at of [3.05, 7.9, 19.97, 25.98]) {
    const p = ramp(at - 0.17, at + 0.19);
    if (p > 0 && p < 1) {
      const x = 1440 * (2.85 * p - 1.52);
      path("M" + x + " 0h2080l-210 810h-2080Z", at === 19.97 ? "#205b57" : "#d7efe8");
    }
  }
}
