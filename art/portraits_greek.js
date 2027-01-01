// Chân dung nửa người vẽ theo gốm Hy Lạp: nhìn nghiêng, mỗi người một mũi, một kiểu râu tóc, một đạo cụ.
// Ba lối: "do" (người đỏ trên men đen), "den" (người đen trên đất nung), "trang" (nét vẽ trên nền trắng).
// node portraits_greek.js [tên...] → out/pt-TÊN.png, rồi python portraits_greek.py
const { chromium } = require("playwright");
const TONE = {
  do: { bg: "#18110d", skin: "#dc7d42", ln: "#1c120c", thin: "#8a3f1c", hair: "#1c120c", hl: "#b3602f", cloth: "#dc7d42", band: "#7d2018", fold: "#1c120c", on: "#dc7d42", ink: "#dc7d42", pale: "#f2e2c4" },
  den: { bg: "#d9793f", skin: "#1b120d", ln: "#eda873", thin: "#c97a48", hair: "#6f1b14", hl: "#eda873", cloth: "#1b120d", band: "#8a241a", fold: "#eda873", on: "#1b120d", ink: "#1b120d", pale: "#f5e6c8" },
  trang: { bg: "#ece0c4", skin: "#ecd9b4", ln: "#4a2413", thin: "#a8683c", hair: "#5b2f18", hl: "#c98f58", cloth: "#b4472b", band: "#2f5f78", fold: "#571d10", on: "#4a2413", ink: "#4a2413", pale: "#fffaf0" },
};
const f = (d, c, x = "") => `<path d="${d}" fill="${c}" ${x}/>`;
const l = (d, c, w = 4, x = "") => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${x}/>`;
const rnd = (s) => () => (s = (s * 16807) % 2147483647) / 2147483647;
let T, n = 0;
// lọn tóc: các hàng chữ S chạy theo một miền bị cắt
const locks = (clip, kind, seed, box) => {
  const r = rnd(seed), [x0, y0, x1, y1] = box, id = `c${++n}`; let d = "";
  if (kind === "curl") for (let y = y0; y < y1; y += 21) for (let x = x0 + ((y / 21) % 2) * 11; x < x1; x += 23) { const a = r() * 6.3, k = 7 + r() * 3; d += `M${x + k * Math.cos(a)} ${y + k * Math.sin(a)}a${k} ${k} 0 1 1 ${-k * 1.2 * Math.cos(a) - 2} ${-k * 1.2 * Math.sin(a) + 2}a3 3 0 1 1 4 -2`; }
  if (kind === "wave") for (let x = x0; x < x1; x += 15) { d += `M${x} ${y0}`; for (let y = y0; y < y1; y += 34) d += `q${9 + r() * 4} 9 2 17t${-2 + r() * 3} 17`; }
  if (kind === "wild") for (let x = x0; x < x1; x += 13) { let a = x; d += `M${a} ${y0}`; for (let y = y0; y < y1; y += 46) { const k = (r() - .5) * 46; d += `q${k} 22 ${(r() - .6) * 26} 46`; } }
  if (kind === "straight") for (let x = x0; x < x1; x += 13) d += `M${x} ${y0}Q${x + 12} ${(y0 + y1) / 2} ${x - 4 + r() * 10} ${y1}`;
  return `<clipPath id="${id}"><path d="${clip}"/></clipPath><g clip-path="url(#${id})">${l(d, T.hl, kind === "curl" ? 2.6 : 3)}</g>`;
};
function head(o) {
  const { nose = [456, 346], snub, brow = 0, beard, beardD, hairD, hk = "curl", bk = "wave", tilt = 0, bald, smile, band, old, hat = "", big = 1, seed = 7 } = o, [nx, ny] = nose;
  const b = brow, neck = `M226 400L236 540H388L372 420Z`;
  const face = `M210 300C200 190 250 120 332 118C392 120 408 160 ${404 + b * .3} 206C${404 + b} 232 ${412 + b} 246 ${413 + b} 262C${412 + b * .6} 274 404 282 ${snub ? 398 : 408} 292` + (snub ? `C402 314 424 322 ${nx} ${ny - 12}C${nx + 9} ${ny} ${nx + 2} ${ny + 14} ${nx - 12} ${ny + 14}` : `L${nx} ${ny - 6}Q${nx + 5} ${ny + 8} ${nx - 10} ${ny + 10}`) + `L424 364C424 372 434 376 434 384C434 392 424 393 420 395C428 397 432 403 430 411C428 418 418 420 418 426C424 438 424 456 410 466C380 482 330 478 290 450C240 420 216 370 210 300Z`;
  const eye = [356, 292];
  return `<g transform="rotate(${tilt} 300 470) translate(${300 - 300 * big} ${480 - 480 * big}) scale(${big})">${f(neck, T.skin)}${l("M262 440Q268 500 250 540M300 470Q312 510 346 538", T.thin, 3)}${f(face, T.skin)}${l(face, T.ln, 4)}
  ${hairD && !bald ? f(hairD, T.hair) + locks(hairD, hk, seed, [150, 90, 430, 620]) + l(hairD, T.on === T.hair ? T.bg : T.ln, 2.5) : hairD ? f(hairD, T.hair) + locks(hairD, hk, seed, [150, 200, 330, 560]) : ""}
  ${f(beardD, T.hair) + locks(beardD, bk, seed + 3, [230, 300, 470, 720])}${l(beardD, T.skin === "#1b120d" ? T.ln : T.skin, 2.5)}
  ${f(`M392 384Q410 372 436 380Q434 388 420 392Q400 392 392 384Z`, T.hair)}${l(smile ? "M378 378Q396 402 428 396" : "M396 397Q412 394 428 396", T.ln, 4)}${smile ? f("M388 390Q404 404 428 396Q420 412 404 410Z", T.pale) : ""}${f("M398 400Q416 400 430 404Q426 416 410 414Z", T.cloth === "#b4472b" ? "#a8503a" : T.band)}
  ${f(`M${eye[0] - 32} ${eye[1]}Q${eye[0] - 2} ${eye[1] - (snub ? 28 : 21)} ${eye[0] + 30} ${eye[1] - 1}Q${eye[0]} ${eye[1] + 17} ${eye[0] - 32} ${eye[1]}Z`, T.pale)}<circle cx="${eye[0] + 8}" cy="${eye[1] - 4}" r="10.5" fill="${T.ink === T.skin ? "#1b120d" : T.on === "#dc7d42" ? "#1c120c" : T.ink}"/>${l(`M${eye[0] - 42} ${eye[1] + 6}Q${eye[0] - 4} ${eye[1] - (snub ? 34 : 26)} ${eye[0] + 32} ${eye[1] - 2}M${eye[0] - 32} ${eye[1]}Q${eye[0]} ${eye[1] + 18} ${eye[0] + 28} ${eye[1]}`, T.ln, 4.5)}
  ${l(snub ? "M306 262Q348 226 404 250" : `M306 268Q346 ${240 - b} 402 ${254 - b * .3}`, T.ln, 8)}${l(`M${nx - 34} ${ny + 2}Q${nx - 30} ${ny - 14} ${nx - 16} ${ny - 8}`, T.ln, 4)}
  ${old ? l("M330 200Q362 192 394 204M322 222Q360 212 400 226M326 320Q346 330 368 326M404 330Q388 346 384 366", T.thin, 3) : l("M404 334Q392 348 388 362", T.thin, 3)}
  ${f("M266 296C258 268 290 256 300 280C306 298 296 312 292 330C284 344 268 336 268 320Z", T.skin)}${l("M266 296C258 268 290 256 300 280C306 298 296 312 292 330C284 344 268 336 268 320ZM276 290Q290 276 292 296Q284 304 282 322", T.ln, 3.5)}
  ${band ? l(band, T.band, 17) + l(band, T.pale, 2.5, 'stroke-dasharray="2 12"') : ""}${hat}</g>`;
}
// áo choàng quấn vai, nếp vải toả từ vai trái
function robe(o = {}) {
  const r = rnd(o.seed ?? 5), base = "M232 500C150 520 70 560 44 650L16 800H584C586 700 560 590 470 540L388 506Q310 580 232 500Z"; let d = "", e = "";
  for (let i = 0; i < 17; i++) { const k = i / 16; d += `M${150 + 96 * k} ${540 - 34 * k}C${170 + 130 * k} ${640 - 10 * k} ${250 + 210 * k + r() * 14} ${700 - 46 * k} ${330 + 270 * k} ${840 - 190 * k}`; }
  for (let i = 0; i < 9; i++) e += `M${128 - 9 * i} ${556 + 14 * i}Q${140 - 9 * i + r() * 12} 690 ${170 - 18 * i} 810`;
  let c = ""; for (let i = 0; i < 14; i++) c += `M${300 + i * 20} ${560 + Math.abs(i - 6) * -3}Q${306 + i * 21} 640 ${300 + i * 24} 800`;
  const sash = "M150 536C190 680 330 790 560 830H60L40 660C60 590 100 556 150 536Z";
  const id = `c${++n}`;
  return `<clipPath id="${id}"><path d="${base}"/></clipPath><g clip-path="url(#${id})">` + f(base, o.a ?? (T.cloth === "#b4472b" ? "#f6ecd6" : T.cloth)) + l(c, T.fold, 2.6) + l(base, T.ln, 4) + f(`M232 498C140 524 66 560 42 650L12 810H600C600 740 590 690 566 640C470 700 330 640 262 506Z`, o.b ?? T.band) + l(d + e, T.cloth === "#1b120d" ? "#eda873" : T.cloth === "#b4472b" ? "#14303e" : "#e39a63", 2.6) + l("M262 506C330 640 470 700 566 640", T.pale, 9) + l("M262 506C330 640 470 700 566 640", T.ln, 3, 'stroke-dasharray="1 15"') + "</g>";
}
// cẳng tay với bàn tay: kiểu "chi", "nam", "ngua"
const arm = (x, y, rot, k, s = 1) => { const sk = T.skin, H = {
  chi: "M-22 30C-34 4 -34 -22 -24 -42C-20 -50 -12 -48 -10 -40L-12 -96C-12 -110 6 -110 7 -97L9 -48C20 -56 30 -48 30 -38C40 -40 46 -30 42 -18C38 6 32 22 24 34Z",
  nam: "M-24 34C-40 10 -40 -18 -28 -38C-20 -50 28 -52 38 -38C48 -22 44 12 26 34Z",
  ngua: "M-26 30C-50 10 -84 -4 -104 -16C-112 -24 -102 -34 -92 -30L-40 -18C-52 -34 -60 -48 -54 -56C-46 -62 -30 -38 -16 -24C10 -30 30 -10 26 30Z" }[k], I = { chi: "M9 -48L10 -18M30 -38Q30 -24 26 -12M-24 -42Q-6 -26 10 -24", nam: "M-30 -24L30 -26M-34 -6L34 -8M-32 12L32 10", ngua: "M-40 -18Q-26 -10 -18 2M-92 -30L-56 -14" }[k];
  return `<g transform="translate(${x} ${y}) rotate(${rot}) scale(${s})">${f("M-24 20C-30 90 -46 160 -62 300H74C50 180 36 100 28 20Z", sk)}${l("M-24 20C-30 90 -46 160 -62 300M28 20C36 100 50 180 74 300", T.ln, 4)}${f(H, sk)}${l(H + I, T.ln, 4)}</g>`; };
const star = (x, y, r, c) => f(Array.from({ length: 16 }, (_, i) => { const a = i * Math.PI / 8, q = i % 2 ? r * .36 : r; return `${i ? "L" : "M"}${x + q * Math.sin(a)} ${y - q * Math.cos(a)}`; }).join("") + "Z", c);
const waves = (y, c, k = 1) => Array.from({ length: 8 }, (_, i) => l(`M${i * 84 - 30} ${y}c20 -44 62 -40 62 -10c0 22 -30 22 -30 4c0 -10 12 -12 16 -4M${i * 84 - 30} ${y}h84`, c, 6 * k)).join("");
const P = {
  thales: ["do", () => `${star(486, 92, 40, T.pale)}${star(120, 128, 24, T.ink)}${star(214, 66, 15, T.ink)}${star(66, 262, 17, T.ink)}${star(552, 236, 20, T.ink)}${l("M486 92L552 236M120 128L214 66M120 128L66 262", T.ink, 2, 'stroke-dasharray="3 9"')}${waves(452, T.ink)}
    ${robe({ seed: 11 })}${head({ tilt: -15, hairD: "M214 330C180 250 196 130 300 100C372 86 420 120 412 196C392 176 370 176 352 190C336 214 310 220 300 250C280 250 262 262 262 300L258 352C240 356 224 350 214 330Z", hk: "curl", beardD: "M262 330C262 400 300 480 384 500C418 498 434 464 424 424C400 424 390 420 384 402C392 392 396 384 392 380C360 380 330 372 292 326Z", bk: "curl", band: "M206 236Q290 150 410 186", seed: 9 })}${arm(518, 470, 8, "chi", .95)}`],
  pythagoras: ["trang", () => { const dot = Array.from({ length: 4 }, (_, r) => Array.from({ length: r + 1 }, (_, i) => `<circle cx="${108 + i * 38 - r * 19}" cy="${70 + r * 34}" r="10" fill="${T.cloth}"/>`).join("")).join("");
    const lyre = `<g transform="translate(494 640) rotate(12) scale(.96)">${f("M-66 40C-70 110 66 110 62 40C30 62 -34 62 -66 40Z", "#8a4a22")}${l("M-60 44C-96 -40 -70 -110 -52 -170M56 44C92 -40 66 -110 48 -170", "#8a4a22", 15)}${l("M-82 -150H78", "#4a2413", 11)}${l([-32, -19, -6, 7, 20, 33].map((x) => `M${x} -148L${x * .8} 74`).join(""), "#4a2413", 2.6)}</g>`;
    return `${dot}${l("M40 300H110M30 330H96M44 360H90", T.thin, 4)}${robe({ seed: 21, b: "#6f4a78" })}${head({ old: 1, hairD: "M222 330C214 300 216 270 226 250L272 262L262 300L266 350C250 352 232 348 222 330Z", beardD: "M262 330C256 420 296 560 372 600C420 570 436 480 424 424C400 424 390 420 384 402C392 392 396 384 392 380C360 380 330 372 292 326Z", bk: "wave", seed: 31,
      hat: f("M196 262C160 170 220 70 322 74C410 78 434 150 414 214C350 196 270 210 196 262Z", "#b4472b") + l("M196 262C160 170 220 70 322 74C410 78 434 150 414 214C350 196 270 210 196 262ZM190 232Q280 130 414 168M198 176Q280 90 396 122M240 106Q300 70 340 76M206 250Q300 176 418 196", "#571d10", 4) + f("M196 262C170 290 150 380 176 460C196 430 204 380 210 320L226 268Z", "#b4472b") + l("M196 262C170 290 150 380 176 460M206 276Q186 340 184 420", "#571d10", 4) })}${lyre}${arm(440, 700, 24, "nam", .8)}`; }],
  heraclitus: ["den", () => `${Array.from({ length: 7 }, (_, i) => l(`M-20 ${60 + i * 34}q80 ${i % 2 ? -46 : 46} 160 0t160 0t160 0t160 0`, T.ink, 5 - i * .3)).join("")}
    ${robe({ seed: 4, b: "#8a241a" })}${head({ tilt: 13, old: 1, brow: 6, hairD: "M206 350C160 260 180 120 296 92C380 76 428 120 414 200C384 150 350 190 336 230C306 220 280 250 268 290C262 340 270 380 250 430C226 420 212 390 206 350Z", hk: "wild", beardD: "M256 320C236 420 250 590 330 672C352 640 372 660 392 690C440 610 448 500 424 424C400 424 390 420 384 402C392 392 396 384 392 380C360 380 330 372 292 326Z", bk: "wild", seed: 17 })}
    <g transform="translate(80 560) scale(1.15)">${f("M0 0C-54 -40 -40 -90 -10 -120C-14 -84 6 -84 4 -150C46 -110 30 -80 46 -96C60 -50 44 -10 0 0Z", T.pale)}${f("M2 -6C-24 -30 -14 -60 2 -78C6 -56 24 -56 20 -30C18 -14 12 -8 2 -6Z", "#8a241a")}</g>`],
  parmenides: ["do", () => `<g transform="translate(118 150)"><circle r="88" fill="${T.pale}"/><circle r="74" fill="none" stroke="${T.ln}" stroke-width="4"/><circle r="62" fill="none" stroke="${T.band}" stroke-width="5" stroke-dasharray="3 12"/>${l("M-40 20Q0 50 40 20", T.ln, 0)}</g>${robe({ seed: 8, b: "#e7d3ad" }).replaceAll("#e39a63", "#8a3f1c")}
    ${head({ hairD: "M210 320C180 240 196 120 300 96C376 84 420 118 412 196C380 166 342 178 316 210C292 222 270 250 268 292L262 350C262 430 250 500 214 560C186 540 176 470 190 400C196 370 206 350 210 320Z", hk: "wave", nose: [458, 338], beardD: "M262 330C262 420 300 520 380 540C424 520 436 470 424 424C400 424 390 420 384 402C392 392 396 384 392 380C360 380 330 372 292 326Z", bk: "straight", band: "M202 246Q290 146 412 180", seed: 41 })}
    ${l("M520 120V800", T.ink, 13)}${f("M520 60C484 90 484 130 520 150C556 130 556 90 520 60Z", T.ink)}${arm(520, 560, 0, "nam", .95)}`],
  socrates: ["den", () => `${l("M0 96H600", T.ink, 5)}${[90, 250, 410, 560].map((x) => f(`M${x - 26} 96h52v14h-10V470h-32V110h-10Z`, T.ink, 'opacity=".22"')).join("")}${robe({ seed: 15, b: "#f0dfbd" }).replaceAll("#eda873", "#3a1d10")}
    ${head({ big: 1.07, snub: 1, old: 1, bald: 1, brow: 8, nose: [446, 350], hairD: "M214 360C186 330 184 270 204 236C232 236 262 250 268 284L262 372C244 384 226 376 214 360Z", hk: "curl", beardD: "M258 330C244 420 280 510 372 524C424 510 440 470 424 424C400 424 390 420 384 402C392 392 396 384 392 380C360 380 330 372 292 326Z", bk: "curl", seed: 23 })}
    <g transform="translate(470 590)">${f("M-120 -60C-110 0 -50 20 -14 24V60C-40 66 -50 76 -52 84H52C50 76 40 66 14 60V24C50 20 110 0 120 -60Z", T.ink)}${f("M-112 -50H112L106 -38H-106Z", "#8a241a")}${l("M-118 -46C-160 -50 -164 -14 -106 -10M118 -46C160 -50 164 -14 106 -10", T.ink, 10)}${l("M-90 -20Q0 20 90 -20", "#eda873", 3, 'stroke-dasharray="10 8"')}</g>${arm(470, 690, 0, "nam", .8)}`],
  democritus: ["do", () => { const r = rnd(77); return `${Array.from({ length: 70 }, () => { const t = r(), a = -2.6 + r() * 2.3, q = 40 + 420 * t, x = 520 + q * Math.cos(a), y = 500 + q * Math.sin(a), s = 5 + r() * 11, c = [T.ink, T.pale, "#9c3322", T.ink][Math.floor(r() * 4)]; return r() < .5 ? `<circle cx="${x}" cy="${y}" r="${s}" fill="${c}"/>` : r() < .5 ? `<rect x="${x}" y="${y}" width="${s * 1.7}" height="${s * 1.7}" fill="${c}" transform="rotate(${r() * 90} ${x} ${y})"/>` : f(`M${x} ${y - s}L${x + s} ${y + s}H${x - s}Z`, c); }).join("")}
    ${robe({ seed: 33, b: "#7d2018" })}${head({ tilt: -7, smile: 1, hairD: "M206 330C164 250 180 118 300 88C384 74 432 120 416 206C396 176 362 196 346 214C330 236 300 236 290 262C272 270 262 280 262 312L256 372C232 376 214 356 206 330Z", hk: "curl", beardD: "M262 330C268 400 306 462 384 474C416 470 428 448 422 424C400 426 384 420 374 402C378 392 380 384 376 376C350 380 326 368 292 326Z", bk: "curl", seed: 57 })}${arm(520, 600, 6, "ngua", .95)}`; }],
  plato: ["trang", () => `${l("M300 34L448 290H152Z", "#c98f58", 5)}${l("M300 34V290M152 290L374 162M448 290L226 162", "#c98f58", 2.5)}<circle cx="300" cy="205" r="171" fill="none" stroke="#c98f58" stroke-width="3"/><circle cx="300" cy="205" r="85" fill="none" stroke="#c98f58" stroke-width="3"/>${robe({ seed: 19, b: "#2f5f78" })}
    ${head({ big: 1.05, hairD: "M212 330C178 250 196 128 300 104C372 92 418 122 412 190C380 184 350 184 322 196C296 214 272 246 268 290L264 360C244 366 224 356 212 330Z", hk: "straight", brow: 3, beardD: "M260 326C244 420 256 530 292 590H410C436 540 440 480 424 424C400 424 390 420 384 402C392 392 396 384 392 380C360 380 330 372 292 326Z", bk: "straight", seed: 29 })}
    <g transform="translate(120 640) rotate(-16)">${f("M-34 -130H34V110H-34Z", "#f6ecd6")}${l("M-34 -130H34V110H-34ZM-20 -100H22M-20 -80H16M-20 -60H22M-20 -40H12M-20 -20H22M-20 0H18", "#4a2413", 4)}${f("M-44 -144H44V-122H-44ZM-44 100H44V122H-44Z", "#8a4a22")}</g>${arm(508, 430, 4, "chi", .95)}`],
  aristotle: ["den", () => `<g>${l("M500 420C496 300 508 180 490 60", T.ink, 9)}${[[500, 330, 1], [498, 280, -1], [502, 220, 1], [500, 170, -1], [496, 110, 1], [490, 62, -.5]].map(([x, y, s]) => f(`M${x} ${y}C${x + 30 * s} ${y - 54} ${x + 76 * s} ${y - 40} ${x + 92 * s} ${y - 66}C${x + 90 * s} ${y - 8} ${x + 40 * s} ${y + 8} ${x} ${y}Z`, T.ink) + l(`M${x + 8 * s} ${y - 6}Q${x + 46 * s} ${y - 20} ${x + 80 * s} ${y - 52}`, "#eda873", 2.6)).join("")}</g>
    <g transform="translate(96 200)">${f("M-70 0C-40 -46 30 -46 62 -4L96 -32V34L62 4C30 42 -40 42 -70 0Z", T.ink)}<circle cx="-40" cy="-8" r="7" fill="${T.pale}"/>${l("M-22 -24Q-12 0 -22 24M0 -20q10 8 0 16t0 16M20 -20q10 8 0 16t0 16M70 -8L88 -20M70 0H90M70 8L88 20", "#eda873", 3)}</g>
    ${robe({ seed: 13, b: "#33566a" })}${head({ nose: [452, 340], hairD: "M216 322C190 250 200 132 300 108C368 96 414 122 410 192C396 200 388 184 376 200C366 186 352 204 342 196C330 214 316 208 308 226C286 236 268 262 266 296L262 340C244 346 226 340 216 322Z", hk: "straight", beardD: "M262 330C264 392 304 452 384 468C416 464 430 446 422 424C400 424 390 420 384 402C392 392 396 384 392 380C360 380 330 372 292 326Z", bk: "curl", seed: 61 })}<g transform="translate(508 470) rotate(68)">${f("M-96 -20H96V20H-96Z", T.pale)}${f("M-108 -25H-92V25H-108ZM92 -25H108V25H92Z", "#8a241a")}</g>${arm(500, 500, 6, "nam", .9)}`],
  protagoras: ["den", () => `${l("M110 60V520", T.ink, 9)}${Array.from({ length: 23 }, (_, i) => l(`M110 ${70 + i * 20}h${i % 5 ? 26 : 50}`, T.ink, i % 5 ? 4 : 7)).join("")}${robe({ seed: 27, b: "#2f5f78" }).replaceAll("#eda873", "#f0dfbd")}
    ${head({ tilt: -4, nose: [450, 342], brow: 4, hairD: "M210 330C172 250 188 124 300 98C378 86 424 120 412 200C388 178 352 184 330 206C306 222 280 250 268 292L262 356C244 366 222 356 210 330Z", hk: "curl", beardD: "M260 328C252 410 286 520 372 556C418 530 438 480 424 424C400 424 390 420 384 402C392 392 396 384 392 380C360 380 330 372 292 326Z", bk: "curl", seed: 71,
      hat: f("M196 214C196 130 262 66 336 70C404 76 428 130 420 190C350 160 266 170 196 214Z", T.ink) + l("M196 214C266 170 350 160 420 190M214 170C270 130 350 120 410 148M250 116C290 96 340 90 384 104", "#eda873", 4) })}
    ${arm(500, 560, 6, "ngua", .95)}<g transform="translate(470 520)">${l("M-60 0L40 -24M-10 -12V-70M-52 -70L32 -70", T.ink, 0)}</g>`],
};
const meander = (y, c) => Array.from({ length: 13 }, (_, i) => `M${i * 48 - 8} ${y + 34}V${y + 4}h34v22h-16v-10`).map((d) => l(d, c, 6, 'stroke-linejoin="miter"')).join("") + l(`M0 ${y + 38}H600M0 ${y - 4}H600`, c, 4);
const flipped = ["heraclitus", "aristotle", "parmenides"];
(async () => {
  const want = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 600, height: 800 }, deviceScaleFactor: 2 });
  for (const id of Object.keys(P)) { if (want.length && !want.includes(id)) continue;
    const [t, draw] = P[id]; T = TONE[t]; const art = draw();
    await p.setContent(`<body style="margin:0"><svg width="600" height="800" viewBox="0 0 600 800"><rect width="600" height="800" fill="${T.bg}"/><g ${flipped.includes(id) ? 'transform="translate(600 0) scale(-1 1)"' : ""}>${art}</g><rect y="742" width="600" height="58" fill="${T.bg}"/>${meander(752, T.ink)}</svg>`);
    await p.screenshot({ path: `${__dirname}/out/pt-${id}.png` }); }
  await b.close();
})();
