// Chuyển động nhẹ trong cảnh: khói, hơi nước, lá, sao, đèn. Toạ độ tính theo ảnh (0 tới 1).
const S = (x, y, o = {}) => ({ k: "smoke", x, y, ...o }), G = (x, y, r, c = "255,180,90") => ({ k: "glow", x, y, r, c });
const LIVE = {
  harbor: [{ k: "birds", n: 8 }], tagore: [{ k: "birds", n: 5 }, { k: "dust", n: 40 }], gandhi: [{ k: "stars", n: 80, h: .4 }, G(.222, .385, .08, "255,210,140"), G(.733, .39, .08, "255,210,140")], ambedkar: [{ k: "birds", n: 5 }], heyinzhen: [G(.685, .295, .1, "255,200,130"), G(.755, .63, .06, "255,190,110"), { k: "dust", n: 40 }], hushi: [{ k: "birds", n: 5 }], liangshuming: [{ k: "birds", n: 6 }, { k: "dust", n: 40 }], mouzongsan: [G(.55, .58, .08, "255,205,130")],
  "idea-tagore": [{ k: "birds", n: 4 }], "idea-gandhi": [{ k: "birds", n: 7 }], "idea-ambedkar": [{ k: "birds", n: 5 }], "idea-heyinzhen": [{ k: "dust", n: 50 }], "idea-hushi": [{ k: "birds", n: 4 }], "idea-liangshuming": [{ k: "birds", n: 6 }], "idea-mouzongsan": [G(.5, .6, .1, "255,190,110")],
  ink: [{ k: "mist", y: .5, a: .16, c: "240,236,224" }, { k: "birds", n: 6 }], zhangzai: [{ k: "dust", n: 50 }], zhuxi: [{ k: "mist", y: .42, a: .12, c: "238,236,224" }, { k: "birds", n: 5 }], wangyangming: [{ k: "stars", n: 90, h: .4 }, G(.512, .73, .09, "255,190,110")], lizhi: [G(.482, .64, .07, "255,160,80"), { k: "birds", n: 5 }], huangzongxi: [{ k: "stars", n: 50, h: .25 }, G(.685, .58, .07, "255,190,110")], daizhen: [{ k: "dust", n: 50 }, G(.747, .61, .05, "255,190,110")],
  "idea-zhangzai": [{ k: "stars", n: 60, h: .25 }, G(.5, .63, .1, "255,200,120")], "idea-zhuxi": [{ k: "stars", n: 80, h: .35 }, G(.5, .145, .14, "255,240,200")], "idea-wangyangming": [{ k: "birds", n: 4 }], "idea-lizhi": [G(.5, .64, .13, "255,205,130")], "idea-huangzongxi": [{ k: "birds", n: 6 }], "idea-daizhen": [G(.837, .62, .07, "255,190,110")],
  bronze: [{ k: "birds", n: 7 }, G(.42, .63, .05, "255,180,90"), G(.73, .62, .05, "255,180,90")], shankara: [{ k: "birds", n: 5 }, { k: "mist", y: .45, a: .1, c: "250,225,200" }], abhinavagupta: [{ k: "birds", n: 4 }, { k: "dust", n: 40 }], ramanuja: [{ k: "birds", n: 7 }, { k: "dust", n: 50 }], sriharsha: [{ k: "dust", n: 50 }], madhva: [{ k: "birds", n: 7 }], gangesha: [{ k: "birds", n: 4 }, { k: "dust", n: 40 }], lalla: [{ k: "birds", n: 5 }],
  "idea-shankara": [{ k: "stars", n: 70, h: .35 }, G(.7, .5, .12, "255,190,110")], "idea-abhinavagupta": [{ k: "stars", n: 60, h: .35 }, G(.4, .58, .1, "255,205,130"), G(.83, .44, .16, "255,170,90")], "idea-ramanuja": [{ k: "stars", n: 90, h: .45 }, G(.5, .44, .15, "255,215,140")], "idea-sriharsha": [{ k: "birds", n: 4 }], "idea-madhva": [{ k: "stars", n: 70, h: .3 }, G(.5, .36, .1, "255,220,150")], "idea-gangesha": [{ k: "birds", n: 5 }], "idea-lalla": [{ k: "stars", n: 30, h: .2 }, G(.5, .5, .1, "255,180,90")],
  silkroad: [{ k: "dust", n: 70 }, { k: "birds", n: 5 }], dongzhongshu: [G(.375, .63, .06, "255,170,80"), G(.7, .63, .06, "255,170,80")], wangchong: [{ k: "dust", n: 50 }, { k: "birds", n: 4 }], banzhao: [{ k: "dust", n: 50 }, G(.655, .57, .06, "255,190,110")], wangbi: [{ k: "mist", y: .5, a: .12, c: "235,245,225" }, { k: "birds", n: 3 }], xuanzang: [{ k: "dust", n: 110 }], fazang: [G(.36, .5, .05, "255,180,90"), G(.655, .5, .05, "255,180,90"), { k: "dust", n: 40 }], huineng: [{ k: "stars", n: 70, h: .25 }, G(.62, .5, .09, "255,180,100")],
  "idea-dongzhongshu": [{ k: "birds", n: 3 }], "idea-wangchong": [{ k: "stars", n: 70, h: .25 }, { k: "mist", y: .6, a: .12, c: "190,210,240" }, G(.68, .74, .07, "255,180,100")], "idea-banzhao": [{ k: "dust", n: 40 }, G(.86, .5, .1, "255,215,140")], "idea-wangbi": [{ k: "mist", y: .6, a: .12, c: "245,240,225" }], "idea-xuanzang": [{ k: "birds", n: 4 }], "idea-fazang": [G(.57, .55, .06, "255,180,90"), { k: "dust", n: 30 }], "idea-huineng": [{ k: "dust", n: 40 }, { k: "birds", n: 3 }],
  courtyard: [{ k: "birds", n: 7 }], gita: [{ k: "dust", n: 60 }, { k: "birds", n: 5 }], nagarjuna: [{ k: "mist", y: .55, a: .1, c: "240,240,225" }, { k: "birds", n: 4 }], nyaya: [{ k: "birds", n: 5 }], patanjali: [{ k: "mist", y: .55, a: .14, c: "255,225,205" }], vasubandhu: [{ k: "dust", n: 50 }, { k: "birds", n: 4 }], dignaga: [{ k: "dust", n: 60 }, { k: "birds", n: 4 }], dharmakirti: [{ k: "stars", n: 60, h: .35 }, G(.73, .67, .06, "255,170,80")],
  "idea-gita": [{ k: "birds", n: 4 }], "idea-nagarjuna": [{ k: "birds", n: 4 }], "idea-nyaya": [{ k: "birds", n: 4 }], "idea-patanjali": [G(.19, .65, .13, "255,200,120"), { k: "dust", n: 30 }], "idea-vasubandhu": [{ k: "stars", n: 60, h: .35 }, G(.6, .42, .2, "255,210,130")], "idea-dignaga": [{ k: "birds", n: 4 }], "idea-dharmakirti": [G(.3, .6, .16, "255,160,70"), G(.68, .58, .16, "255,160,70")],
  forest: [{ k: "birds", n: 7 }, { k: "mist", y: .5, a: .12, c: "250,230,200" }], uddalaka: [{ k: "birds", n: 4 }], yajnavalkya: [{ k: "birds", n: 4 }], mahavira: [{ k: "dust", n: 50 }, { k: "birds", n: 3 }], buddha: [{ k: "dust", n: 50 }, { k: "birds", n: 3 }], carvaka: [{ k: "stars", n: 50, h: .35 }, G(.645, .6, .07, "255,160,70"), G(.165, .53, .05, "255,160,70")],
  "idea-uddalaka": [{ k: "birds", n: 4 }], "idea-yajnavalkya": [{ k: "stars", n: 90, h: .45 }, G(.2, .7, .07, "255,160,70"), G(.797, .6, .13, "255,205,120")], "idea-mahavira": [{ k: "stars", n: 50, h: .3 }, G(.19, .4, .09, "255,215,140"), G(.8, .31, .1, "255,225,160")], "idea-buddha": [{ k: "birds", n: 4 }], "idea-carvaka": [{ k: "dust", n: 40 }, G(.55, .35, .1, "255,205,120")],
  warring: [{ k: "birds", n: 7 }, { k: "mist", y: .4, a: .14, c: "240,226,196" }], confucius: [{ k: "birds", n: 4 }], laozi: [{ k: "mist", y: .45, a: .16, c: "246,222,190" }], mozi: [{ k: "birds", n: 5 }], mencius: [{ k: "birds", n: 5 }], huishi: [{ k: "birds", n: 5 }], zhuangzi: [{ k: "birds", n: 4 }], xunzi: [{ k: "stars", n: 40, h: .25 }], hanfei: [{ k: "dust", n: 60 }, G(.567, .69, .03)],
  "idea-confucius": [{ k: "stars", n: 90, h: .5 }, G(.598, .105, .05, "255,246,214")], "idea-laozi": [{ k: "birds", n: 4 }, { k: "dust", n: 40 }], "idea-mozi": [{ k: "birds", n: 4 }], "idea-mencius": [{ k: "birds", n: 4 }], "idea-huishi": [{ k: "stars", n: 110, h: 1 }],
  "idea-zhuangzi": [G(.655, .1, .1, "255,240,200"), { k: "stars", n: 60, h: .5 }, { k: "dust", n: 60 }], "idea-xunzi": [G(.26, .67, .07, "255,140,50"), { k: "dust", n: 60 }], "idea-hanfei": [G(.2, .69, .05), G(.8, .69, .05), G(.303, .575, .04), G(.695, .575, .04), { k: "dust", n: 40 }],
  baroque: [{ k: "dust", n: 70 }], bacon: [{ k: "dust", n: 40 }], descartes: [{ k: "dust", n: 50 }], spinoza: [{ k: "dust", n: 50 }], locke: [{ k: "dust", n: 40 }],
  "idea-bacon": [G(.445, .69, .06), { k: "dust", n: 60 }], "idea-hobbes": [{ k: "birds", n: 7 }], "idea-descartes": [G(.465, .71, .07), G(.465, .21, .04, "255,120,60"), G(.525, .21, .04, "255,120,60"), { k: "stars", n: 60, h: .4 }], "idea-spinoza": [{ k: "birds", n: 5 }, { k: "mist", y: .45, a: .1, c: "240,246,250" }], "idea-locke": [G(.565, .62, .05, "255,140,50")], "idea-leibniz": [{ k: "birds", n: 4 }, { k: "dust", n: 30 }],
  enlight: [{ k: "birds", n: 6 }], voltaire: [{ k: "dust", n: 40 }], rousseau: [{ k: "birds", n: 5 }], kant: [{ k: "stars", n: 50, h: .4 }],
  "idea-voltaire": [{ k: "birds", n: 6 }, { k: "mist", y: .44, a: .14, c: "236,214,196" }], "idea-hume": [{ k: "dust", n: 60 }], "idea-rousseau": [G(.41, .58, .05, "255,140,50"), { k: "birds", n: 5 }], "idea-kant": [G(.46, .44, .14, "255,232,170"), { k: "dust", n: 60 }], "idea-wollstonecraft": [G(.52, .29, .1, "255,240,205"), G(.75, .29, .1, "255,240,205"), { k: "dust", n: 70 }],
  modern: [{ k: "stars", n: 50, h: .3 }],
  "idea-husserl": [G(.545, .495, .13, "255,236,190"), { k: "stars", n: 90, h: .4 }], "idea-russell": [{ k: "birds", n: 3 }], "idea-wittgenstein": [{ k: "birds", n: 4 }], "idea-heidegger": [{ k: "rain", x: .5, y: 0, w: 1, h: 1, n: 140 }, { k: "mist", y: .42, a: .18, c: "200,210,214" }], "idea-sartre": [G(.61, .5, .14, "255,236,200"), { k: "dust", n: 70 }], "idea-arendt": [G(.215, .66, .05, "255,140,50"), { k: "stars", n: 30, h: .2 }], "idea-beauvoir": [{ k: "birds", n: 4 }], "idea-rawls": [{ k: "mist", y: .4, a: .16, c: "240,244,255" }], "idea-foucault": [{ k: "dust", n: 50 }],
  gothic: [{ k: "dust", n: 70 }], augustine: [{ k: "birds", n: 4 }], avicenna: [{ k: "stars", n: 40, h: .3 }], anselm: [{ k: "birds", n: 5 }], ibnrushd: [{ k: "dust", n: 40 }], aquinas: [{ k: "dust", n: 40 }], ockham: [{ k: "dust", n: 60 }],
  "idea-augustine": [{ k: "dust", n: 60 }], "idea-avicenna": [G(.535, .5, .05, "255,226,160"), { k: "stars", n: 80, h: 1 }], "idea-anselm": [{ k: "birds", n: 5 }, { k: "mist", y: .46, a: .14, c: "245,236,238" }, G(.53, .19, .07, "255,236,190")], "idea-ibnrushd": [G(.48, .17, .1, "255,232,170"), { k: "birds", n: 4 }], "idea-aquinas": [G(.47, .33, .12, "255,238,200"), { k: "dust", n: 70 }], "idea-ockham": [{ k: "birds", n: 5 }],
  florence: [{ k: "birds", n: 7 }], pico: [{ k: "birds", n: 5 }], erasmus: [{ k: "dust", n: 50 }], machiavelli: [{ k: "rain", x: .5, y: 0, w: 1, h: .9, n: 90 }], copernicus: [{ k: "stars", n: 50, h: .4 }], montaigne: [{ k: "dust", n: 60 }],
  "idea-pico": [{ k: "birds", n: 5 }], "idea-erasmus": [{ k: "dust", n: 80 }], "idea-machiavelli": [{ k: "mist", y: .32, a: .2, c: "255,240,230" }, { k: "birds", n: 4 }], "idea-copernicus": [G(.5, .63, .12, "255,220,150"), { k: "stars", n: 70, h: .4 }], "idea-montaigne": [G(.235, .57, .05, "255,140,50"), G(.755, .55, .05, "255,140,50"), S(.235, .53, { s: .6, a: .25 }), S(.755, .5, { s: .7, a: .3 }), { k: "birds", n: 5 }],
  rome: [{ k: "birds", n: 6 }], epicurus: [{ k: "dust", n: 40 }], zeno: [{ k: "birds", n: 5 }], epictetus: [{ k: "dust", n: 30 }], marcus: [{ k: "snow", n: 90 }], sextus: [{ k: "dust", n: 40 }], plotinus: [{ k: "stars", n: 60, h: .4 }],
  "idea-epicurus": [G(.28, .45, .16, "255,170,90")], "idea-zeno": [{ k: "birds", n: 6 }, { k: "mist", y: .5, a: .1, c: "225,230,235" }], "idea-epictetus": [G(.55, .6, .06), { k: "rain", x: .5, y: 0, w: 1, h: .4, n: 60 }],
  "idea-marcus": [{ k: "birds", n: 6 }, { k: "mist", y: .42, a: .16, c: "250,244,238" }], "idea-sextus": [{ k: "birds", n: 4 }], "idea-plotinus": [G(.515, .18, .13, "255,240,200"), { k: "stars", n: 70, h: .6 }, { k: "dust", n: 30 }],
  hero: [{ k: "birds", n: 6 }], thales: [{ k: "stars", n: 40, h: .35 }], parmenides: [{ k: "stars", n: 70, h: .45 }], socrates: [{ k: "dust", n: 50 }], aristotle: [{ k: "dust", n: 40 }], heraclitus: [{ k: "mist", y: .8, a: .12, c: "220,226,236" }], democritus: [{ k: "dust", n: 50 }],
  "idea-thales": [{ k: "rain", x: .33, y: .25, w: .17, h: .14 }, { k: "birds", n: 3 }],
  "idea-pythagoras": [G(.072, .42, .07, "255,214,140"), G(.28, .44, .07, "255,214,140"), G(.5, .34, .07, "255,214,140"), G(.725, .475, .07, "255,214,140"), { k: "hop", at: [[.072, .42], [.28, .44], [.5, .34], [.725, .475]] }],
  "idea-heraclitus": [G(.805, .5, .06, "255,130,40"), S(.805, .44, { c: "120,104,98", a: .22, s: .7 }), { k: "birds", n: 4 }],
  "idea-parmenides": [G(.588, .38, .16, "255,226,160"), { k: "stars", n: 70, h: .5 }],
  "idea-socrates": [{ k: "birds", n: 4 }], "idea-democritus": [{ k: "dust", n: 90 }],
  "idea-plato": [G(.5, .28, .13, "255,240,200"), { k: "birds", n: 4 }], "idea-aristotle": [{ k: "leaves", x: .66, y: .2, w: .25, h: .2 }, { k: "birds", n: 4 }],
  protagoras: [{ k: "birds", n: 4 }], maimonides: [G(.235, .46, .07), { k: "stars", n: 20, h: .3 }], berkeley: [{ k: "birds", n: 4 }], james: [G(.33, .71, .04, "255,140,50"), { k: "leaves", x: .3, y: .2, w: .5, h: .2 }], popper: [G(.44, .62, .08, "255,140,60"), { k: "dust", n: 40 }], nussbaum: [{ k: "dust", n: 50 }],
  "idea-protagoras": [{ k: "leaves", x: .7, y: .35, w: .25, h: .2 }], "idea-maimonides": [{ k: "mist", y: .46, a: .22, c: "250,240,236" }], "idea-berkeley": [G(.18, .51, .04, "255,236,180"), { k: "dust", n: 50 }], "idea-james": [G(.585, .47, .07, "255,190,100"), { k: "mist", y: .5, a: .12, c: "210,200,220" }], "idea-popper": [{ k: "birds", n: 5 }], "idea-nussbaum": [{ k: "birds", n: 5 }],
  industry: [S(.235, .39), S(.35, .43, { a: .22 }), S(.52, .24), S(.69, .22), S(.81, .36, { a: .22 }), S(.9, .25), S(.54, .49, { c: "244,236,228", a: .3, s: .7 }), G(.27, .92, .03), G(.71, .95, .03), G(.52, .75, .05)],
  hegel: [{ k: "birds", n: 7 }, G(.24, .665, .02), G(.69, .66, .02)],
  schopenhauer: [{ k: "spray", x: .26, y: .87 }, { k: "spray", x: .57, y: .57 }, { k: "mist", y: .34, a: .1, c: "190,205,225" }],
  mill: [{ k: "leaves", x: .57, y: .42, w: .3, h: .22 }],
  kierkegaard: [{ k: "stars", n: 60, h: .32 }, G(.555, .345, .09), { k: "mist", y: .73, a: .12, c: "150,175,225" }],
  marx: [S(.465, .36, { c: "246,238,226", a: .34, s: 1.1, up: 1 }), { k: "dust", n: 40 }],
  nietzsche: [{ k: "mist", y: .62, a: .2, c: "250,236,232" }, { k: "mist", y: .78, a: .24, c: "250,236,232" }],
  "idea-nietzsche": [G(.605, .615, .09), { k: "birds", n: 5 }],
  "idea-hegel": [{ k: "dust", n: 60 }],
  "idea-schopenhauer": [G(.2, .95, .3, "255,90,20"), G(.52, .97, .3, "255,120,40"), G(.82, .95, .28, "255,80,20")],
  "idea-mill": [{ k: "birds", n: 4 }],
  "idea-kierkegaard": [G(.19, .5, .12), G(.48, .47, .09), { k: "stars", n: 40, h: .3 }, G(.75, .1, .14, "255,240,205")],
  "idea-marx": [{ k: "dust", n: 70 }, G(.525, .172, .04, "255,150,60"), G(.56, .18, .04, "255,150,60")],
};
const still = matchMedia("(prefers-reduced-motion: reduce)");
const R = (a, b) => a + Math.random() * (b - a);
let running = new Set(), raf = 0;
// chỉ chạy khi có ít nhất một cảnh đang nằm trong màn hình
const loop = (t) => { let any = false; for (const s of running) if (s.seen) { any = true; s.draw(t / 1000); } raf = any ? requestAnimationFrame(loop) : 0; };
const puffs = {};
const puff = (c) => puffs[c] ??= (() => { const v = document.createElement("canvas"); v.width = v.height = 64; const g = v.getContext("2d"), d = g.createRadialGradient(32, 32, 0, 32, 32, 32); d.addColorStop(0, `rgba(${c},1)`); d.addColorStop(.5, `rgba(${c},.45)`); d.addColorStop(1, `rgba(${c},0)`); g.fillStyle = d; g.fillRect(0, 0, 64, 64); return v; })();

function item(e) {
  if (e.k === "smoke") return Array.from({ length: 12 }, (_, i) => ({ o: i / 12, r: R(.8, 1.2), w: R(-1, 1) }));
  if (e.k === "birds") return Array.from({ length: e.n }, (_, i) => ({ x: R(0, 1), y: R(.06, .26), v: R(.008, .014), s: R(.7, 1.2), p: R(0, 6) }));
  if (e.k === "leaves") return Array.from({ length: 12 }, () => ({ o: R(0, 1), x: R(-.5, .5), y: R(-.5, .5), p: R(0, 6), v: R(.05, .09) }));
  if (e.k === "spray") return Array.from({ length: 16 }, () => ({ o: R(0, 1), x: R(-.05, .05), u: R(.03, .07), d: R(-.03, .05) }));
  if (e.k === "stars") return Array.from({ length: e.n }, () => ({ x: R(0, 1), y: R(0, e.h), p: R(0, 6), v: R(.6, 2), r: R(.6, 1.7) }));
  if (e.k === "dust") return Array.from({ length: e.n }, () => ({ x: R(0, 1), y: R(0, 1), p: R(0, 6), v: R(.004, .012), r: R(.8, 2.2) }));
  if (e.k === "mist") return Array.from({ length: 7 }, (_, i) => ({ x: i / 7, r: R(.13, .22), v: R(.006, .012), d: R(-.03, .03) }));
  if (e.k === "rain") return Array.from({ length: e.n ?? 26 }, () => ({ o: R(0, 1), x: R(-.5, .5), v: R(.5, .8) }));
  if (e.k === "snow") return Array.from({ length: e.n }, () => ({ x: R(0, 1), y: R(0, 1), v: R(.02, .05), p: R(0, 6), r: R(1, 2.6) }));
  return [0];
}
const PAINT = {
  snow(g, e, a, t, X, Y) { g.fillStyle = "#fff"; for (const s of a) { g.globalAlpha = .7; g.beginPath(); g.arc(X((s.x + .015 * Math.sin(t * .6 + s.p) + 1) % 1), Y((s.y + t * s.v) % 1), s.r, 0, 7); g.fill(); } },
  rain(g, e, a, t, X, Y, W) { g.strokeStyle = "#dff4fb"; g.lineWidth = Math.max(1, W * .0011); for (const q of a) { const k = (t * q.v + q.o) % 1, x = X(e.x + q.x * e.w), y = Y(e.y + e.h * k); g.globalAlpha = .75 * Math.min(1, (1 - k) * 4); g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + W * .007); g.stroke(); } },
  hop(g, e, a, t, X, Y, W) { const n = e.at.length - 1, u = (t * .22) % 1 * n, i = Math.floor(u), k = u - i, [x0, y0] = e.at[i], [x1, y1] = e.at[i + 1], r = W * .016; g.globalAlpha = .95; g.drawImage(puff("255,244,210"), X(x0 + (x1 - x0) * k) - r, Y(y0 + (y1 - y0) * k - .16 * 4 * k * (1 - k)) - r, 2 * r, 2 * r); },
  smoke(g, e, a, t, X, Y, W) { const s = (e.s ?? 1) * W, c = puff(e.c ?? "92,80,82"); for (const q of a) { const k = (t * .05 + q.o) % 1, r = s * (.008 + .05 * k) * q.r; g.globalAlpha = (e.a ?? .3) * Math.min(1, k * 8) * (1 - k); g.drawImage(c, X(e.x) + s * (e.up ? .015 : .13) * k ** 1.3 + Math.sin(t * .5 + q.o * 9) * s * .006 * k * q.w - r, Y(e.y) - s * (e.up ? .16 : .11) * k - r, 2 * r, 2 * r); } },
  glow(g, e, a, t, X, Y, W) { const f = .62 + .16 * Math.sin(t * 2.1 + e.x * 40) + .1 * Math.sin(t * 5.3 + e.y * 30), r = e.r * W; g.globalCompositeOperation = "screen"; g.globalAlpha = .5 * f; g.drawImage(puff(e.c), X(e.x) - r, Y(e.y) - r, 2 * r, 2 * r); g.globalCompositeOperation = "source-over"; },
  birds(g, e, a, t, X, Y, W) { g.globalAlpha = .7; g.strokeStyle = "#2a2226"; g.lineWidth = Math.max(1, W * .0012); for (const b of a) { const x = X((b.x + t * b.v) % 1.1 - .05), y = Y(b.y + .01 * Math.sin(t * .4 + b.p)), s = W * .006 * b.s, f = Math.sin(t * 5 + b.p) * s * .6; g.beginPath(); g.moveTo(x - s, y - f); g.quadraticCurveTo(x - s * .4, y - s * .35, x, y); g.quadraticCurveTo(x + s * .4, y - s * .35, x + s, y - f); g.stroke(); } },
  leaves(g, e, a, t, X, Y, W) { g.fillStyle = "#7c9c3e"; for (const l of a) { const k = (t * l.v + l.o) % 1; g.globalAlpha = .9 * Math.min(1, (1 - k) * 5, k * 8); g.save(); g.translate(X(e.x + l.x * e.w + .03 * Math.sin(t + l.p)), Y(e.y + l.y * e.h + .36 * k)); g.rotate(t * 1.2 + l.p); g.scale(1, Math.abs(Math.sin(t * 1.6 + l.p)) * .5 + .15); g.beginPath(); g.ellipse(0, 0, W * .0042, W * .0026, 0, 0, 7); g.fill(); g.restore(); } },
  spray(g, e, a, t, X, Y, W) { const c = puff("225,236,246"); for (const q of a) { const k = (t * .28 + q.o) % 1, r = W * .007 * (1 + k); g.globalAlpha = .4 * (1 - k) * Math.min(1, k * 6); g.drawImage(c, X(e.x + q.x + q.d * k) - r, Y(e.y - q.u * 4 * k * (1 - k) * 1.6) - r, 2 * r, 2 * r); } },
  stars(g, e, a, t, X, Y) { g.fillStyle = "#fff"; for (const s of a) { g.globalAlpha = Math.max(0, Math.sin(t * s.v + s.p)) * .85; g.beginPath(); g.arc(X(s.x), Y(s.y), s.r, 0, 7); g.fill(); } },
  dust(g, e, a, t, X, Y) { g.fillStyle = "#ffe6bd"; for (const s of a) { g.globalAlpha = .12 + .3 * Math.max(0, Math.sin(t * .6 + s.p)); g.beginPath(); g.arc(X((s.x + .02 * Math.sin(t * .2 + s.p) + 1) % 1), Y(1 - (s.y + t * s.v) % 1), s.r, 0, 7); g.fill(); } },
  mist(g, e, a, t, X, Y, W) { const c = puff(e.c); g.globalAlpha = e.a; for (const q of a) { const r = q.r * W; g.drawImage(c, X((q.x + t * q.v) % 1.4 - .2) - r, Y(e.y + q.d) - r * .28, 2 * r, r * .56); } },
};
// Gắn vào mọi khung .live[data-live] trong trang; gọi lại mỗi khi đổi trang
export function live(root) {
  running.forEach((s) => s.stop()); running.clear();
  root.querySelectorAll("[data-live]").forEach((box) => {
    const set = LIVE[box.dataset.live]; if (!set || still.matches) return;
    const v = document.createElement("canvas"), g = v.getContext("2d"), img = box.querySelector("img"); v.setAttribute("aria-hidden", "true"); box.append(v);
    const parts = set.map((e) => [e, item(e)]); let w = 0, h = 0, W = 0, H = 0, ox = 0, oy = 0;
    const size = () => { w = box.clientWidth; h = box.clientHeight; const d = Math.min(devicePixelRatio, 1.5); v.width = w * d; v.height = h * d; g.setTransform(d, 0, 0, d, 0, 0); W = Math.max(w, h * 1.6); H = W / 1.6; const [a, b] = getComputedStyle(img).objectPosition.split(" ").map(parseFloat); ox = (w - W) * a / 100; oy = (h - H) * b / 100; };
    const ro = new ResizeObserver(size); ro.observe(box);
    const s = { seen: false, draw(t) { g.clearRect(0, 0, w, h); for (const [e, a] of parts) PAINT[e.k](g, e, a, t, (x) => ox + x * W, (y) => oy + y * H, W); }, stop() { ro.disconnect(); io.disconnect(); } };
    const io = new IntersectionObserver(([x]) => { s.seen = x.isIntersecting; if (s.seen && !raf) raf = requestAnimationFrame(loop); }); io.observe(box); running.add(s);
  });
}
