// Dựng "bản đọc thử": toàn bộ chữ của các thời kỳ phương Đông chưa có tranh, gom vào một trang HTML.
// Dùng: node tools/draft.mjs early-india … > draft.html
import { readFile } from "node:fs/promises";
const files = process.argv.slice(2), eras = [];
for (const f of files) {
  const code = await readFile(new URL(`../js/data/${f}.js`, import.meta.url), "utf8");
  eras.push(await import(`data:text/javascript;base64,${Buffer.from(code).toString("base64")}`));
}
const md = (s) => s.replace(/\*(.+?)\*/g, "<i>$1</i>"), yr = (y) => y < 0 ? `${-y} TCN` : y;
const list = (a, f) => a.map(f).join("");
const person = (p, x, by) => `<article id="${p.id}"><header><h2>${p.name}</h2><p class="meta">${p.native}<br>${p.dates}<br>${p.place} · ${p.school}</p><p class="lede">${md(p.lead)}</p></header>
<section class="core"><h3>Cốt lõi</h3><ol>${list(x.core[p.id], (c) => `<li>${md(c)}</li>`)}</ol></section>
<blockquote><p>“${md(p.quote.text)}”</p><cite>${md(p.quote.note)}</cite></blockquote>
<section><h3>${p.depth.ctx.h}</h3>${list(p.depth.ctx.p, (t) => `<p>${md(t)}</p>`)}<dl class="ev">${list(p.depth.ctx.ev, ([y, t]) => `<dt>${yr(y)}</dt><dd>${md(t)}</dd>`)}</dl><p>${md(p.depth.ctx.so)}</p></section>
${list(p.depth.ideas, (d) => `<section class="idea"><h3>${d.h}</h3><p>${md(d.p)}</p><ol>${list(d.steps, (t) => `<li>${md(t)}</li>`)}</ol><h4>Vì sao quan trọng</h4><p>${md(d.why)}</p><h4>Chỗ còn tranh cãi</h4><p>${md(d.doubt)}</p></section>`)}
<section><h3>Điều đã thay đổi</h3><p><b>Trước:</b> ${md(p.depth.impact.before)}</p><p><b>Sau:</b> ${md(p.depth.impact.after)}</p><ul>${list(p.depth.impact.ripples, ([w, n, t]) => `<li>${w}. <b>${n}</b> ${md(t)}</li>`)}</ul></section>
<section class="think"><h3>${md(p.think.q)}</h3>${list(p.think.a, ([t, r]) => `<details><summary>${md(t)}</summary><p>${md(r)}</p></details>`)}</section>
<section class="src"><h3>Đọc tiếp</h3><ul>${list(x.reading[p.id] ?? [], ([t, e, n, u]) => `<li>${u ? `<a href="${u}">${t}</a>` : `<b>${t}</b>`}. ${e}. ${md(n)}</li>`)}</ul><h4>Nguồn đã đối chiếu</h4><ul>${list([...p.sources, ...p.depth.src], (s) => `<li><a href="${s.url}">${s.title}</a></li>`)}</ul></section></article>`;
const body = list(eras, ({ era, extra: x }) => { const by = Object.fromEntries(era.people.map((p) => [p.id, p])); return `<section class="era" id="${era.id}"><h1>${era.title}</h1><p class="lede">${md(era.lede)}</p>
<nav>${list(era.people, (p) => `<a href="#${p.id}">${p.name}</a>`)}</nav>
<h2>${era.origins.h}</h2><p>${md(era.origins.p)}</p>${list(era.origins.items, (o) => `<h3>${o.label}</h3><p>${md(o.p)}</p><p>${md(o.so)}</p><p class="but">${md(o.but)}</p>`)}
<h2>${era.explorer.h}</h2><dl class="ans">${list(era.explorer.items, (i) => `<dt>${by[i.who].name}: ${i.label}</dt><dd>${md(i.text)}</dd>`)}</dl>
${list(era.people, (p) => person(p, x, by))}
<h2>Ai nối ai, ai cãi ai</h2><ul>${list(era.links, (l) => `<li><b>${by[l.from]?.name ?? l.from} và ${by[l.to]?.name ?? l.to}.</b> ${md(l.note)}</li>`)}</ul>
<h2>Dòng thời gian</h2><dl class="ev">${list(era.events, (e) => `<dt>${yr(e.y)}</dt><dd><b>${md(e.t)}.</b> ${md(e.d)}</dd>`)}</dl>
<h2>Điều để lại</h2><p>${md(x.left)}</p>
<h2>Từ cần biết</h2><dl class="ans">${list(x.terms, ([t, en, d]) => `<dt>${t} <small>${en}</small></dt><dd>${md(d)}</dd>`)}</dl></section>`; });
console.log(`<!DOCTYPE html><html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Cánh Đông, bản đọc thử</title><style>
:root{--bg:#f6f1e7;--ink:#2a211b;--soft:#6d5d50;--line:#d9cdb9;--hot:#9c3f22;--card:#fffaf0}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#1d1815;--ink:#efe6d8;--soft:#b5a594;--line:#45392f;--hot:#e89a72;--card:#28211c}}
:root[data-theme=dark]{--bg:#1d1815;--ink:#efe6d8;--soft:#b5a594;--line:#45392f;--hot:#e89a72;--card:#28211c}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:1rem}body{margin:0;background:var(--bg);color:var(--ink);font:1.08rem/1.7 Georgia,"Noto Serif",serif;overflow-wrap:break-word}
main{max-width:43rem;margin:auto;padding:2.5rem 1.25rem 6rem}h1,h2,h3{line-height:1.25;text-wrap:balance}h1{font-size:2.6rem;margin:0 0 .5rem}h2{font-size:1.75rem;margin:3.5rem 0 .6rem}h3{font-size:1.25rem;margin:2.2rem 0 .4rem}h4{font-size:1rem;margin:1.2rem 0 .1rem;color:var(--hot)}p{margin:.5rem 0}
.lede{font-size:1.2rem}.meta,.but,cite,small{color:var(--soft);font-size:.95rem}cite{font-style:normal}a{color:var(--hot)}nav{display:flex;flex-wrap:wrap;gap:.5rem 1.2rem;margin:1.2rem 0}
article{border-top:1px solid var(--line);margin-top:4rem}article h2{font-size:2.1rem;margin-top:2rem}.core{background:var(--card);padding:.3rem 1.4rem 1rem;border-radius:10px;margin-top:1.5rem}.core h3{margin-top:1rem}
blockquote{margin:2rem 0;font-size:1.25rem}blockquote p{margin:0 0 .3rem}li{margin:.45rem 0}.ev{display:grid;grid-template-columns:6rem 1fr;gap:.5rem 1rem}.ev dt{color:var(--hot)}dd{margin:0}.ans dt{font-weight:700;margin-top:1rem}.ans small{font-weight:400}
details{border:1px solid var(--line);border-radius:8px;padding:.6rem 1rem;margin:.6rem 0}summary{cursor:pointer;font-weight:700}.src{font-size:.95rem}</style></head><body><main>${body}</main></body></html>`);
