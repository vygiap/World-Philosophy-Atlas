// Vẽ chân dung phẳng (SVG) cho các thời kỳ từ Trung cổ tới nay, rồi chụp PNG để styles.py chuyển sang phong cách từng thời.
// node faces.js [tên...] → out/face-TÊN.png (đủ), out/head-TÊN.png (mặt nạ phần đầu), out/body-TÊN.png (mặt nạ cả người)
const { chromium } = require("playwright");
const S = { f: ["#dcae8a", "#b98462", "#f2cdab"], m: ["#c9966c", "#a06d48", "#e4b68c"], d: ["#b07c52", "#855735", "#d09d70"], p: ["#e8c0a2", "#c79478", "#f8dcc4"] };
const H = { white: ["#dcd8d0", "#f6f3ec", "#a8a399"], grey: ["#948d84", "#b9b2a7", "#665f57"], black: ["#2b2320", "#4d403a", "#15100e"], brown: ["#5a3c28", "#7e583c", "#38241a"], red: ["#8c4a28", "#b56a3c", "#5c2c16"], fair: ["#a07c4c", "#c9a468", "#6e5230"] };
const P = {
  // Trung cổ
  augustine: { s: "d", h: "grey", hair: "none", beard: [62, "full"], hat: "mitre", dress: ["cope", "#8e1f2b", "#e2b84a"] },
  avicenna: { s: "m", h: "black", hair: "none", beard: [74, "full"], hat: "turban", hatc: ["#f0e6d0", "#c9b890", "#2b6fa8"], dress: ["robe", "#1f5f8c", "#e9dcc0"] },
  anselm: { s: "p", h: "white", hair: "tonsure", thin: 1, age: 2, dress: ["habit", "#3a3634", "#5a5450"] },
  ibnrushd: { s: "d", h: "grey", hair: "none", beard: [88, "full"], hat: "turban", hatc: ["#f4efe2", "#cfc4a8", "#b5382c"], age: 1, dress: ["robe", "#2f6b4a", "#f0e2c0"] },
  aquinas: { s: "f", h: "brown", hair: "tonsure", fat: 1, dress: ["habit2", "#25221f", "#f2ead8"] },
  ockham: { s: "f", h: "brown", hair: "tonsure", thin: 1, hood: 1, dress: ["habit", "#7a5636", "#96704a"] },
  // Phục hưng
  pico: { s: "p", h: "fair", hair: "long", thin: 1, hat: "cap", hatc: ["#a8242c", "#7c161e"], dress: ["doublet", "#7a1f2a", "#f0e8d8"] },
  erasmus: { s: "p", h: "grey", hair: "short", hat: "beret", hatc: ["#1d1a19", "#383230"], age: 1, thin: 1, dress: ["fur", "#2a2422", "#6b4a30"] },
  machiavelli: { s: "f", h: "black", hair: "cropped", thin: 1, smile: 1, dress: ["doublet", "#9a2622", "#1f1b1b"] },
  montaigne: { s: "f", h: "brown", hair: "bald", stache: "curl", beard: [26, "goat"], age: 1, dress: ["ruff", "#26221f", "#f6f0e2"] },
  copernicus: { s: "f", h: "black", hair: "long", thin: 1, dress: ["doublet", "#a22a26", "#3a1d18"] },
  // Thế kỷ 17
  bacon: { s: "f", h: "brown", hair: "short", hat: "tall", hatc: ["#1c1917", "#36302c"], stache: "curl", beard: [34, "goat"], dress: ["ruff", "#2a2421", "#f6f0e2"] },
  hobbes: { s: "f", h: "white", hair: "long", high: 1, stache: "thin", beard: [18, "goat"], age: 2, dress: ["band", "#1f1c1b", "#f4eee0"] },
  descartes: { s: "f", h: "black", hair: "long", stache: "thin", beard: [12, "tuft"], dress: ["band", "#1d1b1c", "#f4eee0"] },
  spinoza: { s: "m", h: "black", hair: "curls", dress: ["band", "#2c241f", "#f4eee0"] },
  locke: { s: "p", h: "grey", hair: "long", thin: 1, age: 2, dress: ["cravat", "#5a3a28", "#f4eee0"] },
  leibniz: { s: "f", h: "black", hair: "wig", dress: ["cravat", "#6a2a30", "#f4eee0"] },
  // Khai sáng
  hume: { s: "p", h: "white", hair: "powder", fat: 1, dress: ["cravat", "#b0302c", "#f6f0e2"] },
  rousseau: { s: "f", h: "brown", hair: "none", hat: "fur", hatc: ["#4a3426", "#6e5038"], dress: ["fur", "#8a6a4a", "#3e2a1e"] },
  kant: { s: "p", h: "white", hair: "powder", thin: 1, high: 1, age: 1, dress: ["cravat", "#6a5a48", "#f6f0e2"] },
  wollstonecraft: { s: "p", h: "red", hair: "updo", fem: 1, dress: ["gown", "#f0ece2", "#c9c4b8"] },
  voltaire: { s: "p", h: "grey", hair: "wig", thin: 1, smile: 1, age: 2, dress: ["cravat", "#2c4a6a", "#f6f0e2"] },
  // Thế kỷ 19
  hegel: { s: "p", h: "grey", hair: "thin", age: 2, dress: ["fur", "#2e2a2a", "#5a4232"] },
  schopenhauer: { s: "p", h: "white", hair: "tufts", age: 2, dress: ["highcollar", "#22201f", "#f4eee2"] },
  mill: { s: "p", h: "grey", hair: "bald", chops: 1, thin: 1, age: 2, dress: ["highcollar", "#26262a", "#f4eee2"] },
  kierkegaard: { s: "p", h: "fair", hair: "quiff", thin: 1, glasses: "oval", dress: ["highcollar", "#2c3a4a", "#f4eee2"] },
  marx: { s: "m", h: "white", hair: "mane", beard: [110, "bush"], stache: "dark", age: 1, dress: ["highcollar", "#242120", "#f4eee2"] },
  nietzsche: { s: "f", h: "brown", hair: "swept", stache: "walrus", dress: ["highcollar", "#2a2624", "#f4eee2"] },
  // Thế kỷ 20
  husserl: { s: "p", h: "white", hair: "thin", beard: [52, "full"], glasses: "oval", dress: ["suit", "#3a3c44", "#f4f0e8"] },
  russell: { s: "p", h: "white", hair: "swept", thin: 1, age: 2, pipe: 1, dress: ["suit", "#5a4a3c", "#f4f0e8"] },
  wittgenstein: { s: "f", h: "brown", hair: "curlshort", thin: 1, dress: ["open", "#6a6152", "#d9cdb4"] },
  heidegger: { s: "f", h: "black", hair: "slick", stache: "small", dress: ["suit", "#3c4a3a", "#f4f0e8"] },
  sartre: { s: "f", h: "brown", hair: "slick", glasses: "round", pipe: 1, dress: ["suit", "#4a4a50", "#e8e2d4"] },
  arendt: { s: "p", h: "black", hair: "wave", fem: 1, dress: ["blouse", "#3a5a70", "#f0e8d8"] },
  beauvoir: { s: "p", h: "brown", hair: "turbanhair", fem: 1, dress: ["blouse", "#8c2f3a", "#f0e8d8"] },
  rawls: { s: "p", h: "grey", hair: "side", glasses: "square", thin: 1, age: 1, dress: ["suit", "#4c5668", "#f4f0e8"] },
  foucault: { s: "p", h: "grey", hair: "none", glasses: "thin", smile: 1, dress: ["turtle", "#ece6d8", "#c9c0ae"] },
};
const path = (d, f, x = "") => `<path d="${d}" fill="${f}" ${x}/>`, line = (d, c, w, x = "") => `<path d="${d}" stroke="${c}" stroke-width="${w}" fill="none" stroke-linecap="round" ${x}/>`;
const mir = (s) => s + `<g transform="matrix(-1 0 0 1 600 0)">${s}</g>`;
const dots = (a, f) => a.map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}"/>`).join("");

function body(p) {
  const [k, c, t] = p.dress, sh = "M40 600C50 512 120 476 232 446L300 480L368 446C480 476 550 512 560 600Z";
  const neck = p.neck ?? "";
  let o = path(sh, c);
  const fold = mir(line("M150 492C140 530 148 570 166 600M100 524C94 552 98 580 108 600", "#000", 7, 'opacity=".28"'));
  if (k === "cope") o += fold + mir(path("M232 446C196 480 200 560 236 600H172C140 550 150 490 196 458Z", t)) + path("M232 446L300 500L368 446L372 470L300 540L228 470Z", "#f4ead2") + dots([[300, 556, 20]], t) + dots([[300, 556, 10]], "#2b6fa8") + mir(dots([[186, 500, 7], [178, 536, 7], [188, 572, 7]], "#c23a3a"));
  if (k === "robe") o += fold + path("M232 446L300 590L368 446L340 450L300 520L260 450Z", t) + mir(line("M216 454C230 520 270 570 290 600", t, 9));
  if (k === "habit") o += fold + path("M196 456C230 436 370 436 404 456C400 500 350 540 300 548C250 540 200 500 196 456Z", t) + line("M206 470C240 520 360 520 394 470", "#000", 6, 'opacity=".25"');
  if (k === "habit2") o = path(sh, t) + line("M270 500V600M330 500V600", "#000", 5, 'opacity=".2"') + path("M196 458C230 438 370 438 404 458C396 492 350 522 300 528C250 522 204 492 196 458Z", "#fbf6ea") + mir(path("M196 456C130 474 54 504 40 600H196C176 560 180 500 222 470Z", c));
  if (k === "doublet") o += fold + path("M226 450C260 470 340 470 374 450L378 474C340 498 260 498 222 474Z", t) + line("M300 492V600", "#000", 4, 'opacity=".4"') + dots([[300, 512, 6], [300, 540, 6], [300, 568, 6]], "#e2b84a");
  if (k === "fur") o += fold + mir(path("M236 444C186 470 176 540 206 600H286C262 560 250 500 262 462Z", t) + line("M214 480l14 10M202 510l18 8M200 542l20 4M210 574l20 0M246 520l12 8M248 552l14 4", "#000", 6, 'opacity=".25"'));
  if (k === "ruff") { o += fold + line("M300 500V600", "#000", 4, 'opacity=".4"'); for (let i = 0; i < 19; i++) { const a = Math.PI * (i / 18), x = 300 - 152 * Math.cos(a), y = 440 + 66 * Math.sin(a); o += `<ellipse cx="${x}" cy="${y}" rx="17" ry="30" transform="rotate(${90 - i * 10} ${x} ${y})" fill="${i % 2 ? t : "#d9d1bf"}"/>`; } o += path("M190 436C220 480 380 480 410 436L390 420H210Z", t) + line("M206 444C240 476 360 476 394 444", "#b0a793", 5); }
  if (k === "band") o += fold + path("M226 446C250 470 350 470 374 446L420 468L352 540L300 496L248 540L180 468Z", t) + line("M300 496V470", "#b0a793", 4) + line("M300 510V600", "#000", 4, 'opacity=".4"');
  if (k === "cravat") o += fold + path("M234 440C260 470 340 470 366 440L372 470C340 496 260 496 228 470Z", t) + path("M276 480C262 530 268 570 284 590L300 560L318 592C334 568 338 528 324 480Z", t) + line("M286 496C280 530 284 556 290 570M312 496C320 530 316 556 312 572", "#b0a793", 4) + mir(path("M228 448C190 470 178 540 190 600H150C140 540 150 484 200 456Z", "#000", 'opacity=".22"'));
  if (k === "highcollar") o += fold + path("M240 420L262 470L300 490L338 470L360 420L372 462L300 520L228 462Z", t) + path("M262 478L300 494L338 478L350 520L300 506L250 520Z", "#1a1718") + mir(path("M228 452C206 490 250 560 290 600H236C190 550 180 490 204 458Z", "#000", 'opacity=".25"'));
  if (k === "gown") o += path("M214 470C250 540 350 540 386 470L368 446L300 470L232 446Z", "#e8c0a2") + line("M206 476C250 556 350 556 394 476", t, 9) + mir(line("M170 500C190 540 220 570 260 590", t, 6));
  if (k === "suit") o += path("M236 446L300 590L364 446L300 480Z", t) + path("M284 486H316L324 510L312 600H288L276 510Z", "#7c2a2c") + mir(path("M232 446L196 470L214 500L198 512L292 600L300 590Z", "#000", 'opacity=".25"'));
  if (k === "open") o += path("M236 446L300 560L364 446L300 480Z", S[p.s][1]) + mir(path("M236 440L204 466L246 530L300 560Z", t)) + fold;
  if (k === "blouse") o += path("M240 446L300 530L360 446L300 480Z", S[p.s][0]) + mir(path("M238 440L200 462L244 540L300 530Z", t)) + fold;
  if (k === "turtle") o += fold + path("M236 404C260 430 340 430 364 404L376 470C340 500 260 500 224 470Z", c) + line("M232 430C262 454 338 454 368 430", t, 6) + line("M228 452C262 478 338 478 372 452", t, 6);
  return o;
}
function head(p) {
  const [s, sd, sl] = S[p.s], [h, hl, hd] = H[p.h], j = p.fat ? 14 : p.thin ? -10 : 0, c = 424 + (p.fat ? 8 : 0), fem = p.fem;
  const L = 200 - j * .5, R = 400 + j * .5;
  const face = `M${L} 266C196 190 240 156 300 156C360 156 404 190 ${R} 266C${R + j * .6} 330 ${374 + j} 380 ${346 + j * .6} ${c - 22}C328 ${c - 2} 314 ${c + 4} 300 ${c + 4}C286 ${c + 4} 272 ${c - 2} ${254 - j * .6} ${c - 22}C${226 - j} 380 ${L - j * .6} 330 ${L} 266Z`;
  let back = "", o = "", top = "";
  const hi = p.high ? -14 : 0;
  const long = (len, w, d = "") => mir(path(`M206 ${222 + hi}C${166 - w} 270 ${160 - w} 380 ${170 - w} ${len}C196 ${len + 20} 232 ${len + 6} 244 ${len - 40}L222 320Z`, h) + line(`M196 270C${172 - w} 330 ${180 - w} 390 ${190 - w} ${len}M214 300C200 350 208 400 216 ${len - 16}`, hl, 6) + line(`M184 300C${166 - w} 350 ${172 - w} 400 ${178 - w} ${len - 10}`, hd, 6) + d);
  const cap = (part = 300, rise = 130) => path(`M${L - 6} 290C176 220 200 ${rise} 300 ${rise}C400 ${rise} 424 220 ${R + 6} 290C396 250 384 226 ${part + 60} ${206 + hi}C${part + 20} ${190 + hi} ${part - 20} ${196 + hi} ${part - 60} ${208 + hi}C216 226 204 250 ${L - 6} 290Z`, h) + line(`M214 240Q232 168 ${part - 6} ${rise + 18}M242 206Q262 168 ${part - 4} ${rise + 30}M386 240Q368 168 ${part + 6} ${rise + 18}M358 206Q340 168 ${part + 4} ${rise + 30}`, hl, 6) + line(`M204 264Q208 180 ${part - 30} ${rise + 14}M396 264Q392 180 ${part + 30} ${rise + 14}`, hd, 6);
  const k = p.hair;
  const curlRow = (r, a, col) => dots(a.map(([x, y]) => [x, y, r]), col);
  if (k === "long") { back = long(440, 0); top = cap(300); }
  if (k === "curls") { const a = []; for (let i = 0; i < 9; i++) a.push([188 - 10 * Math.sin(i * .9), 220 + i * 27]); back = mir(curlRow(30, a, h) + curlRow(13, a.map(([x, y]) => [x - 6, y - 8]), hl) + curlRow(8, a.map(([x, y]) => [x + 12, y + 12]), hd)); top = cap(300, 124); }
  if (k === "wig") { const a = []; for (let i = 0; i < 11; i++) a.push([172 - 16 * Math.sin(i * .5) - i, 178 + i * 29], [214 - 8 * (i % 2) - (i > 6 ? 0 : 8), 160 + i * 29]); back = mir(curlRow(32, a, h) + curlRow(14, a.map(([x, y]) => [x - 7, y - 9]), hl) + curlRow(8, a.map(([x, y]) => [x + 13, y + 13]), hd)); const t = [[230, 142], [262, 124], [300, 132], [338, 124], [370, 142]]; top = cap(300, 120) + curlRow(28, t, h) + curlRow(12, t.map(([x, y]) => [x - 4, y - 8]), hl); }
  if (k === "powder") { top = cap(300, 132) + mir(`<rect x="160" y="268" width="52" height="26" rx="13" fill="${h}"/><rect x="164" y="298" width="50" height="26" rx="13" fill="${h}"/>` + line("M168 281H204M172 311H206", hd, 5)); back = path("M250 380H350V470H250Z", hd); }
  if (k === "short" || k === "slick" || k === "side") top = k === "side" ? cap(250) : cap(300);
  if (k === "slick") top += line("M232 196Q280 160 360 184M224 214Q260 172 340 168", hl, 5);
  if (k === "cropped") top = path(`M${L - 2} 276C186 196 220 142 300 142C380 142 414 196 ${R + 2} 276C398 236 378 206 346 200L322 208L300 198L278 208L254 200C222 206 202 236 ${L - 2} 276Z`, h) + line("M226 210Q246 170 290 160M374 210Q354 170 310 160", hl, 6);
  if (k === "tonsure") top = path(`M${L - 6} 290C186 236 200 206 224 196C250 210 350 210 376 196C400 206 414 236 ${R + 6} 290C398 262 388 240 372 228C340 238 260 238 228 228C212 240 202 262 ${L - 6} 290Z`, h) + line("M210 250Q216 222 232 210M390 250Q384 222 368 210M250 220H350", hl, 6) + path("M228 192C244 160 356 160 372 192C340 206 260 206 228 192Z", sl);
  if (k === "bald" || k === "tufts") top = mir(path(`M${L - 2} 300C180 256 184 214 206 196C204 236 208 268 214 306Z`, h) + line("M196 284q-6 -40 6 -70", hl, 6)) + line("M244 206Q300 190 356 206", sl, 6);
  if (k === "tufts") top += mir(path("M206 196C160 190 140 226 150 256C130 270 142 306 176 308C190 318 208 306 212 296C196 262 196 226 206 196Z", h) + line("M160 232q20 -12 34 0M156 268q20 -8 34 4M170 296q14 -6 26 0", hd, 6));
  if (k === "thin") top = mir(path(`M${L - 4} 304C172 250 178 200 216 170C208 220 208 262 214 306Z`, h) + line("M190 280q-4 -50 20 -86", hl, 6)) + path("M214 190C240 140 360 134 388 190C350 166 262 168 214 190Z", h) + line("M244 172q30 -18 70 -18M330 158q30 4 44 22", hl, 5);
  if (k === "quiff") { top = cap(330, 122) + path("M250 210C230 150 270 92 350 104C410 112 424 160 400 196C380 166 340 160 300 180C276 190 262 198 250 210Z", h) + line("M268 184C262 140 310 112 360 122M290 172C296 146 340 132 384 152", hl, 7) + mir(path("M196 290C180 260 184 240 196 226L212 300Z", h)); }
  if (k === "mane") { back = mir(path("M220 140C130 130 110 240 126 330C130 380 160 400 200 400L220 300Z", h) + line("M150 220q20 -40 60 -54M140 270q16 -30 50 -40M146 320q14 -24 44 -28M170 366q12 -18 34 -18", hl, 8) + line("M144 244q20 -30 50 -40M150 346q12 -18 36 -20", hd, 7)); top = path("M196 280C160 180 220 100 300 102C380 100 440 180 404 280C396 232 372 200 340 196C316 180 284 180 260 196C228 200 204 232 196 280Z", h) + line("M220 220Q236 148 294 126M380 220Q364 148 306 126M252 190Q270 156 298 146M348 190Q330 156 302 146", hl, 8); }
  if (k === "swept") top = path(`M${L - 6} 290C172 200 220 116 320 122C410 126 428 210 ${R + 6} 290C396 244 384 214 352 196C300 186 250 190 226 224C210 244 204 264 ${L - 6} 290Z`, h) + line("M222 224Q250 150 340 146M240 206Q280 164 372 176M214 250Q222 180 290 142", hl, 7) + line("M232 214Q268 156 356 160", hd, 5);
  if (k === "curlshort") { const a = []; for (let i = 0; i <= 12; i++) { const t = Math.PI * (1.08 - i / 12 * 1.16); a.push([300 + 100 * Math.cos(t), 236 - 92 * Math.sin(t)]); } const b = []; for (let i = 1; i < 9; i++) { const t = Math.PI * (1 - i / 9); b.push([300 + 74 * Math.cos(t), 216 - 54 * Math.sin(t)]); } top = curlRow(23, a, h) + curlRow(22, b, h) + curlRow(8, a.map(([x, y]) => [x - 5, y - 6]), hl) + curlRow(7, b.map(([x, y]) => [x + 6, y + 5]), hd) + curlRow(7, b.map(([x, y]) => [x - 7, y - 6]), hl); }
  if (k === "wave") { back = mir(path("M220 140C150 140 146 250 164 330C170 366 200 372 216 350L220 260Z", h) + line("M170 240q10 50 6 90M190 230q10 60 8 110", hl, 6)); top = path("M196 300C170 200 220 118 310 122C400 122 430 210 404 300C404 250 386 216 350 200C320 210 260 206 236 224C214 244 204 266 196 300Z", h) + line("M214 250Q226 176 320 148M238 216Q290 170 384 196M330 144Q390 160 398 236", hl, 7); }
  if (k === "updo") { back = `<ellipse cx="300" cy="140" rx="104" ry="72" fill="${h}"/>` + line("M214 130Q300 60 386 130M232 110Q300 64 368 110M206 158Q220 120 250 104", hl, 7) + mir(path("M204 230C176 280 182 330 176 372C196 380 212 350 214 310Z", h)); top = cap(300, 126) + path("M196 168Q300 110 404 168L400 190Q300 134 200 190Z", "#3a6a8c") + line("M206 300q-14 30 -6 56M394 300q14 30 6 56", h, 9); }
  if (k === "turbanhair") { back = mir(path("M214 180C176 220 172 300 186 340L214 310Z", h)); top = cap(300, 140) + path("M194 206C186 130 250 92 300 92C350 92 414 130 406 206C380 168 340 158 300 158C260 158 220 168 194 206Z", "#2f5f78") + line("M206 180Q250 120 300 104M394 180Q350 120 300 104M232 168Q266 130 300 124M368 168Q334 130 300 124", "#5b8da6", 7); }
  if (p.hood) { back += path("M150 470C120 300 160 110 300 96C440 110 480 300 450 470C420 440 400 420 396 380L204 380C200 420 180 440 150 470Z", p.dress[1]) + line("M176 400C160 280 196 150 300 124C404 150 440 280 424 400", p.dress[2], 12) + path("M196 380C176 250 220 150 300 146C380 150 424 250 404 380Z", "#3a2718"); }
  // tai, cổ, mặt
  o += path("M252 376H348V456Q300 500 252 456Z", sd) + mir(`<ellipse cx="${L - 5}" cy="290" rx="13" ry="28" fill="${sd}"/>`);
  o += path(face, s) + `<clipPath id="fc"><path d="${face}"/></clipPath><g clip-path="url(#fc)">` + path(`M${R + 20} 150V440H296C350 420 372 360 372 300C374 230 360 180 320 156Z`, sd, 'opacity=".55"') + path("M228 222Q252 184 300 184Q276 212 236 240Z", sl, 'opacity=".8"') + mir(`<ellipse cx="238" cy="328" rx="${fem ? 22 : 18}" ry="14" fill="${fem ? "#e09a86" : sl}" opacity=".6"/>`) + "</g>";
  const A = p.age ?? 0;
  if (A) o += line("M246 226Q300 214 354 226" + (A > 1 ? "M254 208Q300 198 346 208" : ""), sd, 4) + mir(line("M262 330Q246 346 244 370", sd, 5) + line("M226 302Q244 314 266 308", sd, 4));
  // râu
  const [B, kind] = p.beard ?? [0];
  if (kind === "full" || kind === "bush") { const w = kind === "bush" ? 34 : 4, b = 420 + B; o += path(`M${204 - w * .3} 306C${196 - w} 360 ${210 - w} ${b - 60} ${244 - w * .5} ${b - 22}C270 ${b} 330 ${b} ${356 + w * .5} ${b - 22}C${390 + w} ${b - 60} ${404 + w} 360 ${396 + w * .3} 306C384 336 372 350 350 356C330 346 270 346 250 356C228 350 216 336 ${204 - w * .3} 306Z`, h) + [214, 236, 258, 280, 300, 320, 342, 364, 386].map((x, i) => line(`M${300 + (x - 300) * (1 + w / 90)} ${382 - Math.abs(i - 4) * 9}q${(i < 4 ? -1 : 1) * (kind === "bush" ? 14 : 6)} ${B * .4} ${(4 - i) * 4} ${B * .7 + 8}`, i % 2 ? hl : hd, 7)).join(""); }
  if (kind === "goat" || kind === "tuft") o += path(`M${kind === "tuft" ? 288 : 272} 392Q300 384 ${kind === "tuft" ? 312 : 328} 392Q${kind === "tuft" ? 308 : 322} ${418 + B * .6} 300 ${424 + B}Q${kind === "tuft" ? 292 : 278} ${418 + B * .6} ${kind === "tuft" ? 288 : 272} 392Z`, h) + line(`M300 396V${414 + B}`, hl, 5);
  if (p.chops) o += mir(path("M198 280C194 330 206 372 236 396C240 372 232 350 222 330Z", h) + line("M206 306q6 40 22 66", hl, 5));
  // mũi
  o += path("M300 262L313 322Q302 336 285 328Q293 318 291 262Z", sl) + line("M303 262Q308 300 318 320Q313 336 297 333Q287 334 281 325", sd, 6);
  // miệng
  const lip = fem ? "#b8443e" : "#a8584a", sm = p.smile ? -6 : 0;
  o += path(`M${fem ? 274 : 270} ${366 + sm}Q288 ${358} 300 363Q312 ${358} ${fem ? 326 : 330} ${366 + sm}Q300 ${fem ? 386 : 380} ${fem ? 274 : 270} ${366 + sm}Z`, lip) + line(`M${fem ? 272 : 267} ${366 + sm}Q300 ${371} ${fem ? 328 : 333} ${366 + sm}`, "#6b2f28", 4);
  const m = p.stache;
  const mc = m === "dark" ? H.black : H[p.h];
  if (kind === "full" || m === "dark") o += path("M244 354Q270 336 300 346Q330 336 356 354Q330 368 300 360Q270 368 244 354Z", mc[2]) + line("M256 352Q280 344 298 350M344 352Q320 344 302 350", mc[1], 4);
  if (m === "thin") o += path("M254 354Q278 342 300 350Q322 342 346 354Q322 358 300 356Q278 358 254 354Z", hd);
  if (m === "curl") o += path("M238 346Q262 352 280 342Q294 342 300 349Q306 342 320 342Q338 352 362 346Q346 366 318 360L300 356L282 360Q254 366 238 346Z", h) + line("M250 354Q276 356 296 350M350 354Q324 356 304 350", hl, 3);
  if (m === "walrus") o += path("M222 384C220 350 262 330 300 344C338 330 380 350 378 384C366 400 346 396 330 388L300 380L270 388C254 396 234 400 222 384Z", h) + line("M236 382Q250 352 292 350M258 384Q268 362 296 356M364 382Q350 352 308 350M342 384Q332 362 304 356", hl, 6) + line("M246 388Q258 358 294 353M354 388Q342 358 306 353", hd, 5);
  if (m === "small") o += path("M276 352Q288 342 300 345Q312 342 324 352Q312 358 300 356Q288 358 276 352Z", hd);
  // mắt, mày
  const by = fem ? 244 : 246, bw = fem ? 6 : 10;
  o += mir(path("M224 282Q250 256 278 282Q252 300 224 282Z", "#f8f0e2") + `<circle cx="252" cy="280" r="12.5" fill="${p.s === "p" ? "#4a5a62" : "#3a2414"}"/><circle cx="252" cy="280" r="6" fill="#120c0a"/>` + line("M221 282Q250 251 281 281", "#2a1a14", fem ? 8 : 6) + line("M228 288Q252 302 276 287", sd, 4) + line("M228 266Q252 250 276 264", sd, 4) + line(`M220 ${by + 6}Q246 ${by - 12} 278 ${by + 3}`, k === "none" || p.h === "white" ? H[p.h][p.h === "white" ? 2 : 2] : hd, bw));
  o += dots([[248, 275, 4], [344, 275, 4]], "#fff");
  if (p.glasses) { const g = { oval: `<ellipse cx="250" cy="282" rx="36" ry="27"/>`, round: `<circle cx="250" cy="282" r="36"/>`, square: `<rect x="213" y="254" width="74" height="56" rx="14"/>`, thin: `<rect x="214" y="256" width="72" height="50" rx="20"/>` }[p.glasses], w = { round: 9, square: 8 }[p.glasses] ?? 4; o += `<g fill="#ffffff22" stroke="${w > 5 ? "#1f1816" : "#8a6a3a"}" stroke-width="${w}">${mir(g)}</g>` + line("M286 276Q300 268 314 276M214 274L196 268M386 274L404 268", w > 5 ? "#1f1816" : "#8a6a3a", w); }
  o += top;
  // mũ
  const [a, b, d] = p.hatc ?? [];
  if (p.hat === "mitre") o += path("M192 214C186 140 240 60 300 20C360 60 414 140 408 214Q300 176 192 214Z", "#f4ead2") + path("M284 34H316V186H284Z", "#e2b84a") + path("M192 214Q300 176 408 214L404 180Q300 144 196 180Z", "#e2b84a") + dots([[300, 168, 9], [246, 174, 8], [354, 174, 8], [300, 110, 9], [300, 70, 7]], "#b5272f") + mir(line("M232 150Q240 110 268 80", "#c9a040", 6));
  if (p.hat === "turban") o += path("M186 226C150 170 190 84 300 78C410 84 450 170 414 226C380 190 340 180 300 180C260 180 220 190 186 226Z", a) + line("M188 214Q250 120 400 122M196 180Q260 108 372 98M200 218Q300 150 420 168M236 190Q340 150 414 206", b, 9) + path("M270 84C276 50 324 50 330 84Z", d) + dots([[300, 168, 12]], d);
  if (p.hat === "beret") o += path("M176 208C150 150 220 108 300 108C380 108 450 150 424 208C380 184 340 178 300 178C260 178 220 184 176 208Z", a) + line("M196 176Q240 132 320 128M214 190Q300 156 390 184", b, 8) + mir(path("M196 200C178 240 180 280 190 306L210 300L212 210Z", a));
  if (p.hat === "cap") o += path("M196 206C196 130 240 96 300 96C360 96 404 130 404 206Q300 168 196 206Z", a) + path("M192 212Q300 166 408 212L404 184Q300 144 196 184Z", b);
  if (p.hat === "tall") o += path("M214 196L232 40Q300 24 368 40L386 196Z", a) + line("M246 60L236 180", b, 9) + path("M140 210Q300 140 460 210Q440 236 300 196Q160 236 140 210Z", a) + path("M220 172Q300 148 380 172L377 148Q300 126 223 148Z", "#8a6a3a");
  if (p.hat === "fur") { o += path("M184 220C170 130 230 80 300 80C370 80 430 130 416 220Q300 176 184 220Z", a); const q = []; for (let i = 0; i < 26; i++) { const t = i / 25; q.push(`M${184 + 232 * t} ${216 - 34 * Math.sin(Math.PI * t)}q${(i % 3 - 1) * 8} -${24 + i % 4 * 6} ${(i % 2 ? 6 : -6)} -${34 + i % 5 * 5}`); } o += line(q.join(""), b, 8); }
  if (p.pipe) o += line("M322 374Q360 392 396 398", "#2a1a12", 9) + path("M386 372H424V402Q420 424 404 424Q388 422 388 400Z", "#5c3420") + line("M386 372H424", "#1a100c", 8);
  return [back, o];
}
const svg = (p, mode) => {
  const [back, o] = head(p), style = mode ? "<style>*{fill:#fff!important;stroke:#fff!important;opacity:1!important}[fill=none]{fill:none!important}</style>" : "";
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600" width="720" height="720">${style}${back}${mode === "head" ? "" : body(p)}${o}</svg>`;
};
(async () => {
  require("fs").mkdirSync(__dirname + "/out", { recursive: true });
  const b = await chromium.launch(), g = await b.newPage({ viewport: { width: 720, height: 720 } }), want = process.argv.slice(2);
  for (const k of want.length ? want : Object.keys(P)) for (const [n, mode] of [["face", ""], ["head", "head"], ["body", "body"]]) {
    await g.setContent(`<body style="margin:0;${mode ? "background:#000" : ""}">${svg(P[k], mode)}`);
    await g.screenshot({ path: `${__dirname}/out/${n}-${k}.png`, omitBackground: !mode });
  }
  await b.close();
})();
