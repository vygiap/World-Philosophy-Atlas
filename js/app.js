import { eras } from "./data/eras.js";
import { era as greek } from "./data/greek-era.js";
import { era as roman } from "./data/roman.js";
import { era as medieval } from "./data/medieval.js";
import { era as renaissance } from "./data/renaissance.js";
import { era as baroque } from "./data/baroque.js";
import { era as enlightenment } from "./data/enlightenment.js";
import { era as nineteenth } from "./data/nineteenth.js";
import { era as twentieth } from "./data/twentieth.js";
import { figure, portrait, mark } from "./art.js";
import { scene } from "./scenes.js";
import { demos } from "./demos.js";
import { live } from "./live.js";
import { sketch } from "./sketches.js";
import { stories } from "./data/stories.js";
import { rider, originArt, PRINT } from "./look.js";

const main = document.querySelector("main");
const $ = (s, el = main) => el.querySelector(s);
const $$ = (s, el = main) => [...el.querySelectorAll(s)];
const ready = [greek, roman, medieval, renaissance, baroque, enlightenment, nineteenth, twentieth];
const eraBy = Object.fromEntries(ready.map((e) => [e.id, e]));
const by = Object.fromEntries(ready.flatMap((e) => e.people.map((p) => [p.id, { ...p, era: e }])));
const allLinks = ready.flatMap((e) => e.links);
let era = greek;
// Năm âm là trước Công nguyên
const yr = (y) => y < 0 ? `${-y} <small>TCN</small>` : `${y}`;
// *chữ* trong dữ liệu thành chữ nghiêng
const md = (s) => s.replace(/\*(.+?)\*/g, "<i>$1</i>");
const press = (buttons, on) => buttons.forEach((b) => b.setAttribute("aria-pressed", b === on));

/* ---------- Tám cánh cửa: trang chủ và cuối mỗi thời kỳ ---------- */
const doors = (on) => `<div class="gates">${eras.map((e) => { const d = eraBy[e.id]; return `<a href="#${e.id}" class="gate${e.id === on ? " on" : ""}"><img src="img/${d.scene}-900.webp" srcset="img/${d.scene}-900.webp 900w, img/${d.scene}-1800.webp 1800w" sizes="(max-width: 860px) 100vw, 60vw" alt="" ${on ? "" : 'loading="lazy"'}><span><b>${e.name}</b><small><i>${e.span}</i>${d.lede.split("?")[0]}?<em>${d.people.map((p) => p.short ?? p.name).join(", ")}</em><strong class="btn">Bước vào</strong></small></span></a>`; }).join("")}</div>`;
// Rê chuột hoặc chạm lần đầu để mở cửa, bấm vào cửa đang mở để đi vào
function openDoors() {
  const all = $$(".gate"); let was = false;
  const open = (g) => all.forEach((x) => x.classList.toggle("on", x === g));
  all.forEach((g) => {
    g.addEventListener("pointerdown", () => { was = g.classList.contains("on"); });
    g.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") open(g); });
    g.addEventListener("focus", () => open(g));
    g.addEventListener("click", (e) => { if (e.detail && !was) { e.preventDefault(); open(g); } });
  });
}
function homePage() {
  main.innerHTML = `<section class="home"><div class="intro-home"><h1 tabindex="-1">Atlas Triết học</h1><p class="lede">Hơn hai nghìn năm trăm năm, tám thời kỳ, ${Object.keys(by).length} người và những câu hỏi họ để lại. Chọn một cánh cửa để bước vào.</p></div>${doors("hy-lap")}</section>`;
  openDoors();
}

/* ---------- Trang thời kỳ ---------- */
const pct = (y) => ((y - era.min) / (era.max - era.min)) * 100;

function eraPage() {
  const { people, events, origins, explorer, turns } = era;
  const at = eras.findIndex((e) => e.id === era.id), next = eras[at + 1];
  const fresh = era.fresh;
  main.innerHTML = fresh ? freshEra() : `
  <section class="clay hero" id="${era.id}">
    <div class="vista ${era.night ? "night" : ""}">${scene(era.scene, true)}<div class="in"><h1>${era.title}</h1>
    <p class="lede">${era.lede}</p></div></div>
    <div class="frieze" style="--count:${people.length}" role="group" aria-label="Chọn một triết gia">${people.map((p) => `<a href="#${p.id}">${figure(p.id)}<span><b>${p.name}</b>${p.tag}</span></a>`).join("")}</div>
  </section>

  ${timeBand()}

  <section class="band clay" id="vi-sao"><div class="in">
    <h2>${origins.h}</h2>
    <p class="lede">${origins.p}</p>
    <div class="origins"><div class="opts">${origins.items.map((o) => `<button data-id="${o.id}">${o.label}</button>`).join("")}</div><div class="why" aria-live="polite"></div></div>
  </div></section>

  <section class="glaze stuff">
    <div class="art">${explorer.items.map((s) => `<div data-id="${s.id}">${scene(s.who, false, "(max-width: 860px) 100vw, 55vw")}</div>`).join("")}</div>
    <div class="side"><h2>${explorer.h}</h2>
      <p>${explorer.p}</p>
      <div class="opts">${explorer.items.map((s) => `<button data-id="${s.id}">${s.label}</button>`).join("")}</div>
      <div class="say" aria-live="polite"></div></div>
  </section>

  <section class="band clay"><div class="in">
    <h2>${turns.h}</h2>
    <div class="turns">
      ${turns.items
        .map(([ids, h, t]) => `<div><div class="heads">${ids.map(portrait).join("")}</div><h3>${h}</h3><p>${t}</p></div>`).join("")}
    </div>
  </div></section>

  ${netBand(next)}`;
  timeline(); whyHere(); fresh ? carriage() : worldStuff(); network(); openDoors();
  $$(".duo input").forEach((r) => r.addEventListener("input", () => r.closest("article").style.setProperty("--c", `${100 - r.value}%`)));
}

function timeBand() {
  const { people, events } = era;
  return `<section class="band glaze" id="dong-thoi-gian"><div class="in">
    <h2>Ai sống cùng thời với ai?</h2>
    <p>Kéo thanh năm, hoặc chọn một sự kiện bên dưới.</p>
    <div class="now" aria-live="polite"><output for="year"></output><p></p></div>
    <div class="scrub">
      <input type="range" id="year" min="${era.min}" max="${era.max}" value="${events[Math.floor(events.length / 2)].y}" aria-label="Năm">
      <div class="rows">${people.map((p) => `<a class="row" href="#${p.id}" data-id="${p.id}"><span>${p.short ?? p.name}</span><i><b class="${p.fuzzy.includes("b") ? "fb" : ""} ${p.fuzzy.includes("d") ? "fd" : ""}" style="left:${pct(p.born)}%;width:${pct(p.died) - pct(p.born)}%"></b></i></a>`).join("")}<div class="needle"></div></div>${era.fresh ? rider(era.art) : ""}
    </div>
    <ul class="ticks">${events.map((e) => `<li><button data-y="${e.y}">${yr(e.y)}</button></li>`).join("")}</ul>
    <p class="hint">TCN là trước Công nguyên. Đầu thanh mờ nghĩa là năm sinh hoặc năm mất chỉ là ước đoán.</p>
  </div></section>`;
}
const netBand = (next) => `<section class="band glaze" id="anh-huong"><div class="in">
    <h2>Ai nghĩ tiếp, ai phản bác?</h2>
    <p class="key"><span><svg viewBox="0 0 54 10"><path d="M0 5H54" stroke="currentColor" stroke-width="2.5"/></svg>Học hỏi, tiếp nối</span><span><svg viewBox="0 0 54 10"><path d="M2 5H54" stroke="currentColor" stroke-width="4" stroke-dasharray="3 8" stroke-linecap="round"/></svg>Phản bác, tìm lối khác</span></p>
    <svg class="net" role="group" aria-label="Sơ đồ ảnh hưởng giữa các triết gia"></svg>
    <div class="notes" aria-live="polite"></div>
  </div></section>

  <section class="band clay" id="thoi-ky"><div class="in">
    <h2>Tám thời kỳ của triết học phương Tây</h2>
    <p>${next ? `Cánh cửa tiếp theo là ${next.name}.` : "Bạn đã tới cánh cửa cuối cùng."}</p>
  </div>${doors((next ?? era).id)}</section>`;

/* ---------- Phong cách mới: mỗi thời kỳ một bố cục (bắt đầu từ Thế kỷ 19) ---------- */
const poster = (id, eager) => `<img class="poster" src="img/pt-${id}.webp" width="900" height="1200" alt="Chân dung ${by[id].name}, tranh tưởng tượng" ${eager ? "" : 'loading="lazy"'}>`;

const names = (ids) => `<div class="ends">${ids.map((id) => `<a href="#${id}">${by[id].short ?? by[id].name}</a>`).join("")}</div>`;
// Ba cách bày "các bước ngoặt": tranh ghép đôi có thanh kéo, đoàn người quanh bình gốm, và các bức chân dung theo nhóm
const turnBand = {
  duo: (t) => `<section class="glaze"><div class="band"><div class="in"><h2>${t.h}</h2><p class="lede">Kéo thanh trượt để đi từ người này sang người kia.</p></div></div>
    <div class="duo">${t.items.map(([[a, b], h, d]) => `<article>${scene(a, false, "(max-width: 860px) 100vw, 50vw")}${scene(b, false, "(max-width: 860px) 100vw, 50vw")}<div><h3>${h}</h3><p>${d}</p><input type="range" min="-20" max="120" value="50" aria-label="Kéo giữa ${by[a].name} và ${by[b].name}">${names([a, b])}</div></article>`).join("")}</div></section>`,
  walk: (t) => `<section class="band glaze walk"><div class="in"><h2>${t.h}</h2></div><div class="belly">${t.items.map(([ids, h, d]) => `<article style="--n:${ids.length}"><div class="clay">${ids.map((id) => `<a href="#${id}">${figure(id)}<b>${by[id].short ?? by[id].name}</b></a>`).join("")}</div><div><h3>${h}</h3><p>${d}</p></div></article>`).join("")}</div></section>`,
  panels: (t) => `<section class="band glaze panels"><div class="in"><h2>${t.h}</h2></div><div class="leaves">${t.items.map(([ids, h, d]) => `<article style="--n:${ids.length}"><div class="who-in">${ids.map((id) => `<a href="#${id}" aria-label="${by[id].name}">${poster(id)}</a>`).join("")}</div><div><h3>${h}</h3><p>${d}</p>${names(ids)}</div></article>`).join("")}</div></section>`,
};

function freshEra() {
  const { people, origins, explorer, turns } = era, next = eras[eras.findIndex((e) => e.id === era.id) + 1];
  return `
  <section class="hero fresh" id="${era.id}">
    <div class="vista night"><div class="live" data-live="${era.scene}">${scene(era.scene, true)}</div><div class="in"><h1>${era.title}</h1><p class="lede">${era.lede}</p></div></div>
    <div class="wall" style="--count:${people.length}" role="group" aria-label="Chọn một triết gia">${people.map((p) => `<a href="#${p.id}">${poster(p.id, true)}<span><b>${p.name}</b>${p.tag}</span></a>`).join("")}</div>
  </section>

  ${timeBand()}

  <section class="forces" id="vi-sao"><div class="art">${origins.items.map((o) => `<div data-id="${o.id}">${scene(originArt[o.id])}</div>`).join("")}</div>
    <div class="in"><h2>${origins.h}</h2><p class="lede">${origins.p}</p>
      <div class="origins"><div class="opts">${origins.items.map((o) => `<button data-id="${o.id}">${o.label}</button>`).join("")}</div><div class="why" aria-live="polite"></div></div></div>
  </section>

  <section class="band clay coach"><div class="in"><h2>${explorer.h}</h2><p class="lede">${explorer.p}</p></div>
    <div class="car"><div class="windows">${explorer.items.map((s) => `<button data-id="${s.id}" aria-label="${s.label}, ${by[s.who].name}">${scene(s.who, false, "(max-width: 860px) 76vw, 34vw")}<b>${by[s.who].short ?? by[s.who].name}</b></button>`).join("")}</div><div class="say" aria-live="polite"></div><div class="bogies" aria-hidden="true">${"<i></i>".repeat(4)}</div></div>
  </section>

  ${turnBand[turns.as ?? "panels"](turns)}

  ${netBand(next)}`;
}

function carriage() {
  const buttons = $$(".windows button"), strip = $(".windows");
  const show = (b, move) => {
    const s = era.explorer.items.find((x) => x.id === b.dataset.id);
    $(".say").innerHTML = `<h3>${s.label}</h3><p>${s.text}</p><a class="btn" href="#${s.who}">Gặp ${by[s.who].name}</a>`;
    press(buttons, b);
    if (move) strip.scrollTo({ left: b.offsetLeft - (strip.clientWidth - b.clientWidth) / 2, behavior: "smooth" });
  };
  buttons.forEach((b) => b.addEventListener("click", () => show(b, true)));
  show(buttons[0]);
}

/* Một tư tưởng kể bằng cảnh: máy quay đi theo đoạn đang đọc */
const storyBand = (p) => {
  const s = stories[p.id], d = p.depth.ideas[s.idea];
  return `<section class="story" id="tu-tuong"><div class="stage"><div class="cam live" data-live="${s.img}">${scene(s.img).replace('loading="lazy"', 'fetchpriority="low"')}</div></div>
    <div class="beats"><div><article><h2>${d.h}</h2><p>${md(d.p)}</p></article></div>${d.steps.map((t, i) => `<div><article><h3>${s.caps[i]}</h3><p>${md(t)}</p></article></div>`).join("")}</div></section>
  <section class="band glaze verdicts"><div class="in two"><div><h3>Vì sao quan trọng</h3><p class="lede">${md(d.why)}</p></div><div><h3>Chỗ còn tranh cãi</h3><p class="lede">${md(d.doubt)}</p></div></div></section>`;
};
const deckBand = (p) => {
  const rest = p.depth.ideas.map((d, i) => [d, i]).filter(([, i]) => i !== stories[p.id].idea);
  return `<section class="band clay deck"><div class="in deck-top"><h2>${["", "Một", "Hai", "Ba", "Bốn"][rest.length]} tư tưởng nữa</h2><p class="turner"${rest.length < 2 ? " hidden" : ""}><button aria-label="Tư tưởng trước">←</button><span aria-live="polite"></span><button aria-label="Tư tưởng sau">→</button></p></div>
    <div class="cards" tabindex="0" role="group" aria-label="Các tư tưởng khác, vuốt ngang để xem">${rest.map(([d, i]) => `<article>${sketch(p.id + i)}<div><h3>${d.h}</h3><p class="lede">${md(d.p)}</p><ol class="steps">${d.steps.map((t) => `<li>${md(t)}</li>`).join("")}</ol><h4>Vì sao quan trọng</h4><p>${md(d.why)}</p><details><summary>Chỗ còn tranh cãi</summary><p>${md(d.doubt)}</p></details></div></article>`).join("")}</div></section>`;
};
let dropStory;
function runStory(p) {
  const cam = $(".cam"), shots = $$(".beats > div"), cams = stories[p.id].cams; let cur = -1;
  const aim = () => {
    let n = 0; shots.forEach((s, i) => { if (s.getBoundingClientRect().top < innerHeight * .55) n = i; });
    if (n === cur) return; cur = n;
    const wide = innerWidth > 860, w = cam.parentElement.clientWidth, h = cam.parentElement.clientHeight * (wide ? 1 : .64), W = Math.max(w, h * 1.6), H = W / 1.6;
    cam.style.width = `${W}px`; cam.style.height = `${H}px`;
    // điện thoại: cảnh nằm ở hai phần ba trên, chữ ở dưới
    const [u, v, z] = cams[n], k = wide ? z : Math.max(1, z * .8), at = (q, len, full, aimAt) => Math.min(0, Math.max(len - full, aimAt * len - q * full));
    const x = at(u, w, W * k, z === 1 ? .5 : wide ? .66 : .5), y = at(v, h, H * k, z === 1 ? .5 : wide ? .5 : .46);
    cam.style.transform = `translate(${x}px, ${y}px) scale(${k})`;
  };
  const again = () => { cur = -1; aim(); };
  addEventListener("scroll", aim, { passive: true }); addEventListener("resize", again); aim();
  dropStory = () => { removeEventListener("scroll", aim); removeEventListener("resize", again); };
  const box = $(".cards"), all = $$(".cards > article"), [back, on] = $$(".turner button");
  const at = () => all.reduce((m, c, i) => Math.abs(c.offsetLeft - all[0].offsetLeft - box.scrollLeft) < Math.abs(all[m].offsetLeft - all[0].offsetLeft - box.scrollLeft) ? i : m, 0);
  const end = () => box.scrollLeft + box.clientWidth > box.scrollWidth - 8;
  const mark = () => { const n = end() ? all.length - 1 : at(); $(".turner span").textContent = `${n + 1} / ${all.length}`; back.disabled = box.scrollLeft < 8; on.disabled = end(); };
  const go = (d) => box.scrollTo({ left: all[Math.max(0, Math.min(all.length - 1, at() + d))].offsetLeft - all[0].offsetLeft, behavior: "smooth" });
  back.addEventListener("click", () => go(-1)); on.addEventListener("click", () => go(1));
  box.addEventListener("keydown", (e) => { if (e.target === box && /^Arrow(Left|Right)$/.test(e.key)) { e.preventDefault(); go(e.key === "ArrowLeft" ? -1 : 1); } });
  box.addEventListener("scroll", mark, { passive: true }); mark();
}

function timeline() {
  const { people, events } = era;
  const input = $("#year"), ticks = $$(".ticks button");
  const show = () => {
    const y = +input.value;
    $(".now output").innerHTML = yr(y);
    const alive = people.filter((p) => p.born <= y && p.died >= y);
    $$(".row").forEach((r) => r.classList.toggle("on", alive.some((p) => p.id === r.dataset.id)));
    const who = alive.map((p) => {
      const age = y - p.born;
      if (p.noAge) return p.name;
      return `${p.name} ${age < 1 ? "vừa ra đời" : `${p.fuzzy.includes("b") ? "khoảng " : ""}${age} tuổi`}`;
    });
    const ev = events.find((e) => e.y === y), prev = events.filter((e) => e.y < y).pop();
    $(".now p").innerHTML = md(`${ev ? `<b>${ev.t}.</b> ${ev.d}` : prev ? `Sau năm ${prev.y < 0 ? `${-prev.y} TCN` : prev.y}: ${prev.t}.` : "Thời kỳ này sắp bắt đầu."}${who.length ? `<br>${who.join(", ")}.` : ""}`);
    const left = `calc(var(--n) + (100% - var(--n)) * ${pct(y) / 100})`, ride = $(".rider");
    $(".needle").style.left = left;
    if (ride) { ride.style.left = left; $$(".wheel").forEach((w) => { w.style.transform = `rotate(${pct(y) * 40}deg)`; }); }
    input.setAttribute("aria-valuetext", y < 0 ? `${-y} trước Công nguyên` : `năm ${y}`);
    press(ticks, ticks.find((b) => +b.dataset.y === y));
  };
  input.addEventListener("input", show);
  ticks.forEach((b) => b.addEventListener("click", () => { input.value = b.dataset.y; show(); }));
  show();
}

function whyHere() {
  const buttons = $$(".origins button");
  const show = (b) => {
    const o = era.origins.items.find((x) => x.id === b.dataset.id);
    $(".why").innerHTML = `<p class="lede">${md(o.p)}</p><h3>Nó có thể giúp gì cho triết học?</h3><p>${md(o.so)}</p><h3>Nhưng cần dè dặt</h3><p>${md(o.but)}</p>`;
    $$(".forces .art > div").forEach((d) => d.classList.toggle("on", d.dataset.id === o.id));
    press(buttons, b);
  };
  buttons.forEach((b) => b.addEventListener("click", () => show(b)));
  show(buttons[0]);
}

function worldStuff() {
  const buttons = $$(".stuff .opts button");
  const show = (b) => {
    const s = era.explorer.items.find((x) => x.id === b.dataset.id);
    $$(".stuff .art > div").forEach((d) => d.classList.toggle("on", d.dataset.id === s.id));
    $(".say").innerHTML = `<p>${s.text}</p><a class="btn" href="#${s.who}">Gặp ${by[s.who].name}</a>`;
    press(buttons, b);
  };
  buttons.forEach((b) => b.addEventListener("click", () => show(b)));
  show(buttons[0]);
}

let netWatch;
function network() {
  const svg = $(".net"), notes = $(".notes");
  const { spot, links, lone = {} } = era, people = Object.keys(spot).map((id) => by[id]);
  let sel = era.sel;
  const draw = () => {
    const w = svg.clientWidth; if (!w) return;
    const wide = w > 700, h = wide ? 480 : 860, r = wide ? 44 : 34;
    const at = (id) => { const [a, b] = spot[id], m = r + 8; return wide ? [m + 20 + a * (w - 2 * m - 40), m + b * (h - 2 * m - 28)] : [m + 8 + b * (w - 2 * m - 16), m + a * (h - 2 * m - 28)]; };
    svg.setAttribute("viewBox", `0 0 ${w} ${h}`); svg.style.height = `${h}px`;
    const touch = (l) => l.from === sel || l.to === sel;
    const near = new Set([sel, ...links.filter(touch).flatMap((l) => [l.from, l.to])]);
    const path = (l) => {
      const [x1, y1] = at(l.from), [x2, y2] = at(l.to), d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, g = r + 7;
      // đường đi dài thì cong để tránh các vòng tròn ở giữa
      const k = l.from === "parmenides" && l.to === "aristotle" ? (wide ? -.1 : .12) : .1, cx = (x1 + x2) / 2 - uy * d * k, cy = (y1 + y2) / 2 + ux * d * k;
      return `M${x1 + ux * g} ${y1 + uy * g}Q${cx} ${cy} ${x2 - ux * (g + 5)} ${y2 - uy * (g + 5)}`;
    };
    svg.innerHTML = `<defs><marker id="tip" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="15" markerHeight="15" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10L2.5 5Z" fill="var(--fig)"/></marker></defs>` +
      links.map((l) => `<path class="e ${l.kind} ${touch(l) ? "" : "dim"}" d="${path(l)}" marker-end="url(#tip)"/>`).join("") +
      people.map((p) => { const [x, y] = at(p.id); return `<g role="button" tabindex="0" data-id="${p.id}" aria-label="${p.name}" aria-pressed="${p.id === sel}" class="${p.id === sel ? "sel" : ""} ${near.has(p.id) ? "" : "dim"} ${p.era === era ? "" : "guest"}"><circle class="ring" cx="${x}" cy="${y}" r="${r}"/>${mark(p.id, x, y, r)}<text x="${x}" y="${y + r + 20}">${p.short ?? p.name}</text></g>`; }).join("");
    const mine = links.filter(touch);
    notes.innerHTML = `<h3>${by[sel].name}</h3>` + (mine.length
      ? `<ul>${mine.map((l) => `<li><b>${by[l.from].name} → ${by[l.to].name}:</b> ${md(l.note)}</li>`).join("")}</ul>`
      : `<p>${lone[sel] ?? ""}</p>`) +
      `<a class="btn" href="#${sel}">Đọc về ${by[sel].name}</a>`;
  };
  const pick = (e) => { const g = e.target.closest("g[data-id]"); if (!g) return; sel = g.dataset.id; draw(); $(`.net g[data-id=${sel}]`).focus({ preventScroll: true }); };
  svg.addEventListener("click", pick);
  svg.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); pick(e); } });
  let last = 0;
  netWatch = new ResizeObserver(() => { if (svg.clientWidth !== last) { last = svg.clientWidth; draw(); } });
  netWatch.observe(svg);
}

/* ---------- Trang triết gia ---------- */
function personPage(p) {
  era = p.era;
  const { people } = era, i = people.findIndex((x) => x.id === p.id), prev = people[i - 1], next = people[i + 1];
  const mine = allLinks.filter((l) => l.from === p.id || l.to === p.id);
  const { ctx, ideas, impact, src } = p.depth;
  const age = (y) => `${p.fuzzy.includes("b") ? "khoảng " : ""}${y - p.born} tuổi`;
  const fresh = era.fresh && stories[p.id];
  const sources = [...p.sources, ...src].filter((s, n, all) => all.findIndex((x) => x.url === s.url) === n);
  main.innerHTML = `
  <section class="glaze who">${fresh ? `<div class="live" data-live="${p.id}">${scene(p.id, true)}</div>` : scene(p.id, true)}<div class="in">
    <div class="intro"><a class="back" href="#${era.id}">${era.title}</a>
      <h1 tabindex="-1">${p.name}</h1>${p.native === p.name ? "" : `<p class="gr" lang="${p.lang}">${p.native}</p>`}
      <p class="lede">${md(p.lead)}</p>
      <dl class="facts"><dt>Thời gian</dt><dd>${p.dates}</dd><dt>Nơi sống</dt><dd>${p.place}</dd><dt>Trường phái</dt><dd>${p.school}</dd></dl>
      <div class="jump">${[["boi-canh", "Bối cảnh"], ["tu-tuong", "Tư tưởng"], ["thay-doi", "Điều đã thay đổi"], ["thu-nghi", "Thử nghĩ"]].map(([id, t]) => `<button data-to="${id}">${t}</button>`).join("")}</div></div>
  </div></section>
  <section class="band clay${fresh ? " setting" : ""}" id="boi-canh"><div class="in">
    ${fresh ? `<div class="sit">${poster(p.id)}<p class="hint">Chân dung tưởng tượng, theo lối ${PRINT[era.art]}.</p></div>` : ""}<h2>${ctx.h}</h2>
    <div class="ctx"><div>${ctx.p.map((t) => `<p>${md(t)}</p>`).join("")}</div>
      <ol class="life" aria-label="Các sự kiện trong đời ${p.name}">${ctx.ev.map(([y, t]) => `<li><b>${yr(y)}</b><span>${p.noAge ? "" : `<em>${p.name} ${age(y)}</em>`}${md(t)}</span></li>`).join("")}</ol></div>
    <div class="so"><h3>Bối cảnh ấy gợi ra điều gì?</h3><p>${md(ctx.so)}</p></div>
  </div></section>
  ${fresh ? storyBand(p) + deckBand(p) : `<section class="band glaze" id="tu-tuong"><div class="in">${ideas.map((d) => `<article class="idea">
    <div><h2>${d.h}</h2><p class="lede">${md(d.p)}</p><h3>Vì sao quan trọng</h3><p>${md(d.why)}</p></div>
    <div><h3>Lần theo lý lẽ</h3><ol class="steps">${d.steps.map((t) => `<li>${md(t)}</li>`).join("")}</ol><h3>Chỗ còn tranh cãi</h3><p>${md(d.doubt)}</p></div></article>`).join("")}</div></section>`}
  ${p.demo ? `<section class="band glaze"${fresh ? "" : ' style="padding-top:0"'}><div class="in demo">${demos[p.demo].html}</div></section>` : ""}
  <section class="band clay" id="thay-doi"><div class="in">
    <h2>Điều đã thay đổi</h2>
    <div class="shift"><div><h3>Trước ${p.name}</h3><p>${md(impact.before)}</p></div><div><h3>Sau ${p.name}</h3><p>${md(impact.after)}</p></div></div>
    <ol class="ripples">${impact.ripples.map(([w, who, t]) => `<li><em>${w}</em><b>${who}</b><span>${md(t)}</span></li>`).join("")}</ol>
  </div></section>
  <section class="band glaze${fresh ? " loud" : ""}"><div class="in saying"><div class="vase">${fresh ? poster(p.id) : figure(p.id)}</div><div><blockquote>“${p.quote.text}”</blockquote><p class="cite">${md(p.quote.note)}</p></div></div></section>
  <section class="band clay" id="thu-nghi"><div class="in two">
    <div><h2>Thử nghĩ</h2><p class="lede">${md(p.think.q)}</p>
      <div class="ask">${p.think.a.map(([t]) => `<button aria-pressed="false">${t}</button>`).join("")}</div>
      <p class="reply" aria-live="polite">Chọn một câu để xem nó dẫn tới đâu.</p></div>
    <div><h2>Nối với ai?</h2>
      ${mine.length ? `<ul class="rel">${mine.map((l) => { const o = by[l.from === p.id ? l.to : l.from]; return `<li>${portrait(o.id)}<span><a href="#${o.id}">${o.name}</a><br>${md(l.note)}</span></li>`; }).join("")}</ul>` : `<p>${era.lone?.[p.id] ?? ""}</p>`}</div>
  </div></section>
  <section class="band glaze"><div class="in">
    <nav class="pager" aria-label="Triết gia khác">${prev ? `<a href="#${prev.id}">← ${prev.name}</a>` : "<span></span>"}${next ? `<a href="#${next.id}">${next.name} →</a>` : `<a href="#${era.id}">Về đầu thời kỳ</a>`}</nav>
    <div class="src"><h3 style="margin-top:2rem">Nguồn</h3><ul>${sources.map((s) => `<li><a href="${s.url}">${s.title}</a></li>`).join("")}</ul></div>
  </div></section>`;
  $$(".jump button").forEach((b) => b.addEventListener("click", () => document.getElementById(b.dataset.to).scrollIntoView()));
  const asks = $$(".two .ask button");
  asks.forEach((b, n) => b.addEventListener("click", () => { press(asks, b); $(".two .reply").innerHTML = md(p.think.a[n][1]); }));
  if (p.demo) demos[p.demo].run($(".demo"));
  if (fresh) runStory(p);
}

/* ---------- Điều hướng bằng #ten ---------- */
let view;
function route() {
  const id = location.hash.slice(1), p = by[id];
  if (id === "noi-dung" && view) return;
  // các mục nằm trong trang thời kỳ; mọi địa chỉ lạ đều về trang chủ
  const part = ["dong-thoi-gian", "vi-sao", "anh-huong", "thoi-ky"].includes(id), home = !p && !eraBy[id] && !part;
  if (eraBy[id]) era = eraBy[id];
  const want = home ? "trang-chu" : p ? p.id : era.id, first = !view, changed = want !== view;
  document.body.dataset.art = home ? "home" : (p ? p.era : era).art;
  document.body.classList.toggle("fresh", !home && !!(p ? p.era : era).fresh);
  if (changed) { netWatch?.disconnect(); dropStory?.(); dropStory = null; view = want; home ? homePage() : p ? personPage(p) : eraPage(); live(main); }
  document.title = home ? "Atlas Triết học" : `${p ? p.name : era.title} · Atlas Triết học`;
  if (part) document.getElementById(id).scrollIntoView();
  else if (changed || eraBy[id]) scrollTo({ top: 0, behavior: changed ? "instant" : "smooth" });
  if (changed && !first && (p || home)) $("h1").focus({ preventScroll: true });
}
addEventListener("hashchange", route);
route();
