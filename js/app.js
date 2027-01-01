import { eras } from "./data/eras.js";
import { philosophers as people, links, events, stuff } from "./data/greek.js";
import { depth, origins } from "./data/greek-depth.js";
import { figure, portrait } from "./figures.js";
import { scene } from "./scenes.js";
import { demos } from "./demos.js";

const main = document.querySelector("main");
const $ = (s, el = main) => el.querySelector(s);
const $$ = (s, el = main) => [...el.querySelectorAll(s)];
const by = Object.fromEntries(people.map((p) => [p.id, p]));
// *chữ* trong dữ liệu thành chữ nghiêng
const md = (s) => s.replace(/\*(.+?)\*/g, "<i>$1</i>");
const press = (buttons, on) => buttons.forEach((b) => b.setAttribute("aria-pressed", b === on));

/* ---------- Trang thời kỳ ---------- */
const MAX = 630, MIN = 318;
const pct = (y) => ((MAX - y) / (MAX - MIN)) * 100;

function eraPage() {
  main.innerHTML = `
  <section class="clay hero" id="hy-lap">
    <div class="vista">${scene("hero", true)}<div class="in"><h1>Hy Lạp cổ đại</h1>
    <p class="lede">Thế giới làm từ gì, và ta nên sống thế nào? Trong khoảng ba thế kỷ, tám con người này đặt ra những câu hỏi mà triết học phương Tây còn theo đuổi tới nay.</p></div></div>
    <div class="frieze" role="group" aria-label="Chọn một triết gia">${people.map((p) => `<a href="#${p.id}">${figure(p.id)}<span><b>${p.name}</b>${p.tag}</span></a>`).join("")}</div>
  </section>

  <section class="band glaze" id="dong-thoi-gian"><div class="in">
    <h2>Ai sống cùng thời với ai?</h2>
    <p>Kéo thanh năm, hoặc chọn một sự kiện bên dưới.</p>
    <div class="now" aria-live="polite"><output for="year"></output><p></p></div>
    <div class="scrub">
      <input type="range" id="year" min="${-MAX}" max="${-MIN}" value="-430" aria-label="Năm trước Công nguyên">
      <div class="rows">${people.map((p) => `<a class="row" href="#${p.id}" data-id="${p.id}"><span>${p.name}</span><i><b class="${p.fuzzy.includes("b") ? "fb" : ""} ${p.fuzzy.includes("d") ? "fd" : ""}" style="left:${pct(p.born)}%;width:${pct(p.died) - pct(p.born)}%"></b></i></a>`).join("")}<div class="needle"></div></div>
    </div>
    <ul class="ticks">${events.map((e) => `<li><button data-y="${e.y}">${e.y}</button></li>`).join("")}</ul>
    <p class="hint">Các năm đều trước Công nguyên. Đầu thanh mờ nghĩa là năm sinh hoặc năm mất chỉ là ước đoán.</p>
  </div></section>

  <section class="band clay" id="vi-sao"><div class="in">
    <h2>Vì sao là ở đây, vào lúc này?</h2>
    <p class="lede">Không có một nguyên nhân duy nhất. Dưới đây là sáu điều kiện hay được nhắc tới, kèm lý do để dè dặt với từng điều.</p>
    <div class="origins"><div class="opts">${origins.map((o) => `<button data-id="${o.id}">${o.label}</button>`).join("")}</div><div class="why" aria-live="polite"></div></div>
  </div></section>

  <section class="glaze stuff">
    <div class="art">${stuff.map((s) => `<div data-id="${s.id}">${scene(s.who, false, "(max-width: 860px) 100vw, 55vw")}</div>`).join("")}</div>
    <div class="side"><h2>Thế giới làm từ gì?</h2>
      <p>Trước Socrates, đây là câu hỏi lớn nhất. Chọn một câu trả lời để nghe lý lẽ.</p>
      <div class="opts">${stuff.map((s) => `<button data-id="${s.id}">${s.label}</button>`).join("")}</div>
      <div class="say" aria-live="polite"></div></div>
  </section>

  <section class="band clay"><div class="in">
    <h2>Ba bước ngoặt</h2>
    <div class="turns">
      ${[[["thales", "heraclitus", "parmenides", "democritus"], "Từ thần thoại sang lý lẽ", "Các nhà tư tưởng đầu tiên tìm lời giải thích ngay trong tự nhiên. Họ đưa ra lý lẽ, và người sau có thể phản bác người trước."],
        [["socrates"], "Từ bầu trời sang con người", "Socrates dồn câu hỏi vào đời sống: can đảm, công bằng, điều tốt là gì? Triết học trở thành việc xem xét chính mình."],
        [["plato", "aristotle"], "Từ câu hỏi thành hệ thống", "Plato và Aristotle mở trường học, nối tri thức, đạo đức, chính trị và tự nhiên thành những hệ thống lớn. Triết học Trung cổ sẽ xây trên nền này."]]
        .map(([ids, h, t]) => `<div><div class="heads">${ids.map(portrait).join("")}</div><h3>${h}</h3><p>${t}</p></div>`).join("")}
    </div>
  </div></section>

  <section class="band glaze" id="anh-huong"><div class="in">
    <h2>Ai nghĩ tiếp, ai phản bác?</h2>
    <p class="key"><span><svg viewBox="0 0 54 10"><path d="M0 5H54" stroke="currentColor" stroke-width="2.5"/></svg>Học hỏi, tiếp nối</span><span><svg viewBox="0 0 54 10"><path d="M2 5H54" stroke="currentColor" stroke-width="4" stroke-dasharray="3 8" stroke-linecap="round"/></svg>Phản bác, tìm lối khác</span></p>
    <svg class="net" role="group" aria-label="Sơ đồ ảnh hưởng giữa tám triết gia"></svg>
    <div class="notes" aria-live="polite"></div>
  </div></section>

  <section class="band clay" id="thoi-ky"><div class="in">
    <h2>Tám thời kỳ của triết học phương Tây</h2>
    <p>Bạn đang xem bản mẫu của thời kỳ đầu tiên. Bảy thời kỳ sau sẽ lần lượt được thêm vào, mỗi thời kỳ mang phong cách nghệ thuật của riêng nó.</p>
    <ol class="eras">${eras.map((e) => `<li><b>${e.ready ? `<a href="#${e.id}">${e.name}</a>` : e.name}</b><em>${e.span}</em><em>${e.ready ? "Đang mở" : "Sắp có"}</em></li>`).join("")}</ol>
  </div></section>`;
  timeline(); whyHere(); worldStuff(); network();
}

function timeline() {
  const input = $("#year"), ticks = $$(".ticks button");
  const show = () => {
    const y = -input.value;
    $(".now output").innerHTML = `${y} <small>TCN</small>`;
    const alive = people.filter((p) => p.born >= y && p.died <= y);
    $$(".row").forEach((r) => r.classList.toggle("on", alive.some((p) => p.id === r.dataset.id)));
    const who = alive.map((p) => {
      const age = p.born - y;
      return `${p.name} ${age < 1 ? "vừa ra đời" : `${p.fuzzy.includes("b") ? "khoảng " : ""}${age} tuổi`}`;
    });
    const ev = events.find((e) => e.y === y), prev = events.filter((e) => e.y > y).pop();
    $(".now p").innerHTML = `${ev ? `<b>${ev.t}.</b> ${ev.d}` : prev ? `Sau năm ${prev.y}: ${prev.t}.` : "Chưa ai trong tám người ra đời."}${who.length ? `<br>${who.join(", ")}.` : ""}`;
    $(".needle").style.left = `calc(var(--n) + (100% - var(--n)) * ${pct(y) / 100})`;
    input.setAttribute("aria-valuetext", `${y} trước Công nguyên`);
    press(ticks, ticks.find((b) => +b.dataset.y === y));
  };
  input.addEventListener("input", show);
  ticks.forEach((b) => b.addEventListener("click", () => { input.value = -b.dataset.y; show(); }));
  show();
}

function whyHere() {
  const buttons = $$(".origins button");
  const show = (b) => {
    const o = origins.find((x) => x.id === b.dataset.id);
    $(".why").innerHTML = `<p class="lede">${md(o.p)}</p><h3>Nó có thể giúp gì cho triết học?</h3><p>${md(o.so)}</p><h3>Nhưng cần dè dặt</h3><p>${md(o.but)}</p>`;
    press(buttons, b);
  };
  buttons.forEach((b) => b.addEventListener("click", () => show(b)));
  show(buttons[0]);
}

function worldStuff() {
  const buttons = $$(".stuff .opts button");
  const show = (b) => {
    const s = stuff.find((x) => x.id === b.dataset.id);
    $$(".stuff .art > div").forEach((d) => d.classList.toggle("on", d.dataset.id === s.id));
    $(".say").innerHTML = `<p>${s.text}</p><a class="btn" href="#${s.who}">Gặp ${by[s.who].name}</a>`;
    press(buttons, b);
  };
  buttons.forEach((b) => b.addEventListener("click", () => show(b)));
  show(buttons[0]);
}

// Vị trí trên sơ đồ: [dọc theo thời gian, lệch ngang], đều từ 0 đến 1
const spot = { thales: [0, .5], pythagoras: [.15, .12], heraclitus: [.3, .5], parmenides: [.46, .88], socrates: [.6, .08], democritus: [.68, .92], plato: [.82, .4], aristotle: [1, .72] };

let netWatch;
function network() {
  const svg = $(".net"), notes = $(".notes");
  let sel = "plato";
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
      people.map((p) => { const [x, y] = at(p.id); return `<g role="button" tabindex="0" data-id="${p.id}" aria-label="${p.name}" aria-pressed="${p.id === sel}" class="${p.id === sel ? "sel" : ""} ${near.has(p.id) ? "" : "dim"}"><circle class="ring" cx="${x}" cy="${y}" r="${r}"/><svg x="${x - r * .72}" y="${y - r * .76}" width="${r * 1.44}" height="${r * 1.5}" viewBox="46 6 70 92" aria-hidden="true">${portrait(p.id).replace(/<\/?svg[^>]*>/g, "")}</svg><text x="${x}" y="${y + r + 20}">${p.name}</text></g>`; }).join("");
    const mine = links.filter(touch);
    notes.innerHTML = `<h3>${by[sel].name}</h3>` + (mine.length
      ? `<ul>${mine.map((l) => `<li><b>${by[l.from].name} → ${by[l.to].name}:</b> ${l.note}</li>`).join("")}</ul>`
      : `<p>Không có mối nối trực tiếp nào tới bảy người còn lại mà nguồn nêu rõ. Ảnh hưởng của ông nằm ở cách đặt câu hỏi, qua các triết gia Miletus đi sau.</p>`) +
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
  const i = people.indexOf(p), prev = people[i - 1], next = people[i + 1];
  const mine = links.filter((l) => l.from === p.id || l.to === p.id);
  const { ctx, ideas, impact, src } = depth[p.id];
  const age = (y) => `${p.fuzzy.includes("b") ? "khoảng " : ""}${p.born - y} tuổi`;
  const sources = [...p.sources, ...src].filter((s, n, all) => all.findIndex((x) => x.url === s.url) === n);
  main.innerHTML = `
  <section class="glaze who">${scene(p.id, true)}<div class="in">
    <div class="intro"><a class="back" href="#hy-lap">Hy Lạp cổ đại</a>
      <h1 tabindex="-1">${p.name}</h1><p class="gr" lang="grc">${p.greek}</p>
      <p class="lede">${md(p.lead)}</p>
      <dl class="facts"><dt>Thời gian</dt><dd>${p.dates}</dd><dt>Nơi sống</dt><dd>${p.place}</dd><dt>Trường phái</dt><dd>${p.school}</dd></dl>
      <div class="jump">${[["boi-canh", "Bối cảnh"], ["tu-tuong", "Tư tưởng"], ["thay-doi", "Điều đã thay đổi"], ["thu-nghi", "Thử nghĩ"]].map(([id, t]) => `<button data-to="${id}">${t}</button>`).join("")}</div></div>
  </div></section>
  <section class="band clay" id="boi-canh"><div class="in">
    <h2>${ctx.h}</h2>
    <div class="ctx"><div>${ctx.p.map((t) => `<p>${md(t)}</p>`).join("")}</div>
      <ol class="life" aria-label="Các sự kiện trong đời ${p.name}">${ctx.ev.map(([y, t]) => `<li><b>${y} <small>TCN</small></b><span><em>${p.name} ${age(y)}</em>${md(t)}</span></li>`).join("")}</ol></div>
    <div class="so"><h3>Bối cảnh ấy gợi ra điều gì?</h3><p>${md(ctx.so)}</p></div>
  </div></section>
  <section class="band glaze" id="tu-tuong"><div class="in">${ideas.map((d) => `<article class="idea">
    <div><h2>${d.h}</h2><p class="lede">${md(d.p)}</p><h3>Vì sao quan trọng</h3><p>${md(d.why)}</p></div>
    <div><h3>Lần theo lý lẽ</h3><ol class="steps">${d.steps.map((t) => `<li>${md(t)}</li>`).join("")}</ol><h3>Chỗ còn tranh cãi</h3><p>${md(d.doubt)}</p></div></article>`).join("")}</div></section>
  ${p.demo ? `<section class="band glaze" style="padding-top:0"><div class="in demo">${demos[p.demo].html}</div></section>` : ""}
  <section class="band clay" id="thay-doi"><div class="in">
    <h2>Điều đã thay đổi</h2>
    <div class="shift"><div><h3>Trước ${p.name}</h3><p>${md(impact.before)}</p></div><div><h3>Sau ${p.name}</h3><p>${md(impact.after)}</p></div></div>
    <ol class="ripples">${impact.ripples.map(([w, who, t]) => `<li><em>${w}</em><b>${who}</b><span>${md(t)}</span></li>`).join("")}</ol>
  </div></section>
  <section class="band glaze"><div class="in saying"><div class="vase">${figure(p.id)}</div><div><blockquote>“${p.quote.text}”</blockquote><p class="cite">${md(p.quote.note)}</p></div></div></section>
  <section class="band clay" id="thu-nghi"><div class="in two">
    <div><h2>Thử nghĩ</h2><p class="lede">${p.think.q}</p>
      <div class="ask">${p.think.a.map(([t]) => `<button aria-pressed="false">${t}</button>`).join("")}</div>
      <p class="reply" aria-live="polite">Chọn một câu để xem nó dẫn tới đâu.</p></div>
    <div><h2>Nối với ai?</h2>
      ${mine.length ? `<ul class="rel">${mine.map((l) => { const o = by[l.from === p.id ? l.to : l.from]; return `<li>${portrait(o.id)}<span><a href="#${o.id}">${o.name}</a><br>${l.note}</span></li>`; }).join("")}</ul>` : `<p>Nguồn không nêu mối nối trực tiếp nào với bảy người còn lại trong thời kỳ này.</p>`}</div>
  </div></section>
  <section class="band glaze"><div class="in">
    <nav class="pager" aria-label="Triết gia khác">${prev ? `<a href="#${prev.id}">← ${prev.name}</a>` : "<span></span>"}${next ? `<a href="#${next.id}">${next.name} →</a>` : `<a href="#hy-lap">Về đầu thời kỳ</a>`}</nav>
    <div class="src"><h3 style="margin-top:2rem">Nguồn</h3><ul>${sources.map((s) => `<li><a href="${s.url}">${s.title}</a></li>`).join("")}</ul></div>
  </div></section>`;
  $$(".jump button").forEach((b) => b.addEventListener("click", () => document.getElementById(b.dataset.to).scrollIntoView()));
  const asks = $$(".two .ask button");
  asks.forEach((b, n) => b.addEventListener("click", () => { press(asks, b); $(".two .reply").innerHTML = md(p.think.a[n][1]); }));
  if (p.demo) demos[p.demo].run($(".demo"));
}

/* ---------- Điều hướng bằng #ten ---------- */
let view;
function route() {
  const id = location.hash.slice(1), p = by[id], want = p ? p.id : "era";
  if (id === "noi-dung" && view) return;
  const first = !view, changed = want !== view;
  if (changed) { netWatch?.disconnect(); view = want; p ? personPage(p) : eraPage(); }
  document.title = p ? `${p.name} · Atlas Triết học` : "Atlas Triết học";
  const spotEl = !p && id && document.getElementById(id);
  if (spotEl && id !== "hy-lap") spotEl.scrollIntoView();
  else if (changed || id === "hy-lap") scrollTo({ top: 0, behavior: changed ? "instant" : "smooth" });
  if (changed && !first && p) $("h1").focus({ preventScroll: true });
}
addEventListener("hashchange", route);
route();
