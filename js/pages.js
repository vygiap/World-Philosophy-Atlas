/* Ba trang đứng ngoài các thời kỳ: bắt đầu, bản đồ, từ điển; và nút chạm xem nghĩa dùng ở mọi trang */
import { threads as westThreads, bridges, eastThreads, eastBridges, isIndia, tours as allTours } from "./data/guide.js";
import { meetOpen } from "./meet.js";
import { overview } from "./data/reading.js";
import { glossary } from "./data/glossary.js";

const tours = allTours.filter(([t]) => meetOpen || t !== "Đông gặp Tây");

const md = (s) => s.replace(/\*(.+?)\*/g, "<i>$1</i>");
export const books = (list) => `<ul class="books">${list.map(([t, ed, why, url]) => `<li><b>${url ? `<a href="${url}">${t}</a>` : t}</b><em>${md(ed)}</em>${why ? `<span>${md(why)}</span>` : ""}</li>`).join("")}</ul>`;
const img = (name) => `<img src="img/${name}-900.webp" srcset="img/${name}-900.webp 900w, img/${name}-1800.webp 1800w" sizes="(max-width: 900px) 100vw, 50vw" alt="" loading="lazy">`;
const face = (id) => `<img src="img/bust-${id}.webp" width="640" height="640" alt="" loading="lazy">`;

export function guidePages({ by, eraBy, west, east }) {
  // mỗi cánh một bản đồ; địa chỉ #ban-do-<câu hỏi> cho biết đang ở cánh nào
  const wings = {
    west: { title: "Bản đồ tám thời kỳ phương Tây", eras: west, threads: westThreads, lede: "Chọn một câu hỏi để xem nó đi qua hai nghìn sáu trăm năm như thế nào.", links: bridges.map(([h, p], i) => [west[i].id, west[i + 1].id, h, p]) },
    east: { title: "Bản đồ bảy thời kỳ phương Đông", eras: east, threads: eastThreads, lede: "Ấn Độ và Trung Hoa phần lớn nghĩ riêng, nên mỗi câu hỏi có hai đường. Nét chấm là chỗ tư tưởng đã thật sự đi từ bên này sang bên kia.", links: eastBridges },
  };
  const wingFor = (pick) => wings[pick === "dong" || eastThreads.some((t) => t.id === pick) ? "east" : "west"];
  const asks = (list) => `<section class="asks">${list.map((t) => `<a href="#ban-do-${t.id}">${img(t.img)}<div><h2>${t.q}</h2><p>${t.eg}</p><small>Tên gọi: ${t.name} (${t.en})</small></div></a>`).join("")}</section>`;
  const nm = (id) => by[id].short ?? by[id].name;

  /* ---------- Bắt đầu ---------- */
  const start = () => `<section class="band glaze begin"><div class="in"><h1 tabindex="-1">Triết học hỏi gì?</h1>
      <p class="lede">Trẻ con hỏi vì sao cho tới khi người lớn hết câu trả lời. Triết học là hỏi tiếp từ chỗ đó, và trả lời bằng lý lẽ mà người khác có thể cãi lại.</p>
      <p>Bạn không cần biết gì trước. Hãy chọn một câu hỏi dưới đây làm bạn tò mò, rồi xem người ta đã trả lời nó ra sao qua hơn hai nghìn năm.</p></div></section>
    <section class="band clay ask-head"><div class="in"><h2>Sáu câu hỏi của phương Tây</h2></div></section>${asks(westThreads)}
    <section class="band clay ask-head"><div class="in"><h2>Sáu câu hỏi của phương Đông</h2><p>Có câu gần giống, có câu đặt từ một chỗ khác hẳn. Ở Ấn Độ, người ta hay bắt đầu từ cái khổ. Ở Trung Hoa, hay bắt đầu từ việc sống với nhau.</p></div></section>${asks(eastThreads)}
    <section class="band clay"><div class="in"><h2>Đọc trang này thế nào?</h2>
      <div class="how"><p>Mỗi <b>thời kỳ</b> là một cánh cửa. Vào trong, bạn thấy ai sống cùng ai, việc gì đang xảy ra, và cốt lõi của cả thời ấy.</p>
      <p>Mỗi <b>triết gia</b> có một trang: bối cảnh, từng tư tưởng kèm lý lẽ và lời phản bác, rồi ba điều nên nhớ. Nếu vội, hãy bấm thẳng vào “Cốt lõi”.</p>
      <p>Gặp <b>chữ có gạch chấm</b>, chạm vào là hiện nghĩa. Mọi từ nằm trong <a href="#tu-dien">từ điển</a>.</p></div></div></section>
    <section class="band glaze"><div class="in"><h2>Chọn một đường đi</h2>
      <div class="tours">${tours.map(([t, d, ids]) => `<div><h3>${t}</h3><p>${d}</p><ol>${ids.map((id) => `<li><a href="#${id}">${face(id)}<span>${nm(id)}</span></a></li>`).join("")}</ol></div>`).join("")}</div>
      <p class="also">Muốn đi theo thứ tự thời gian? <a href="#hy-lap">Bắt đầu từ Hy Lạp cổ đại</a>, hoặc <a href="#an-do-co-dai">từ Ấn Độ cổ đại</a>.</p></div></section>
    <section class="band clay"><div class="in"><h2>Nếu chỉ mua một cuốn sách</h2>${books(overview)}</div></section>`;

  /* ---------- Bản đồ ---------- */
  const map = (pick) => { const m = wingFor(pick), isEast = m === wings.east, n = Object.fromEntries(m.eras.map((e) => [e.id, e.name]));
    return `<section class="band glaze chart"><div class="in">
      <nav class="sides" aria-label="Chọn bản đồ">${[["dong", "Phương Đông", isEast], ["tay", "Phương Tây", !isEast]].map(([to, t, on]) => on ? `<a aria-current="page">${t}</a>` : `<a href="#ban-do-${to}">${t}</a>`).join("")}</nav>
      <h1 tabindex="-1">${m.title}</h1>
      <p class="lede">${m.lede}</p>
      <div class="pick">${m.threads.map((t) => `<button data-id="${t.id}" aria-pressed="false" style="--c:${t.c}">${t.q}</button>`).join("")}</div></div>
      <svg class="lines" role="group" aria-label="Đường đi của câu hỏi qua các thời kỳ"></svg>
      <div class="in"><ol class="walk" aria-live="polite"></ol></div></section>
    <section class="band clay"><div class="in"><h2>Điều gì đi từ thời này sang thời kia?</h2>
      <ol class="bridges">${m.links.map(([a, b, h, p, pic]) => `<li><a href="#${b}">${img(pic ?? eraBy[b].scene)}<span>${n[b]}</span></a><div><em>${n[a]} sang ${n[b]}</em><h3>${h}</h3><p>${p}</p></div></li>`).join("")}</ol></div></section>`; };

  function drawMap(pick) {
    const svg = document.querySelector(".lines"), walk = document.querySelector(".walk"), btns = [...document.querySelectorAll(".pick button")];
    const mq = matchMedia("(max-width: 760px)"), { eras, threads } = wingFor(pick), two = eras === east;
    const india = (id) => isIndia(id, by[id].era.id);
    let on = threads.find((t) => t.id === pick) ?? threads[0];
    const draw = () => {
      const tall = mq.matches, L = 1600, H = tall ? 390 : 560, long = tall ? two ? 1900 : 1500 : L;
      // thời kỳ có nhiều người trong mạch này thì được rộng hơn
      const room = eras.map((e) => Math.max(1.1, .6 * on.steps.filter(([id]) => by[id].era.id === e.id).length)), unit = long / room.reduce((a, b) => a + b);
      const wide = room.map((x) => x * unit), from = wide.map((_, i) => wide.slice(0, i).reduce((a, b) => a + b, 0));
      // vị trí dọc theo thời gian: mỗi thời kỳ một khoang, người trong khoang cách đều nhau
      const spots = (t) => t.steps.map(([id], n) => {
        const e = eras.findIndex((x) => x.id === by[id].era.id), mates = t.steps.filter(([o]) => by[o].era.id === by[id].era.id).map(([o]) => o);
        const raw = from[e] + (mates.indexOf(id) + .5) / mates.length * wide[e] - (tall ? 10 : 0), pad = tall ? 46 : Math.min(two ? 68 : 99, Math.max(52, nm(id).length * 5.6));
        const a = tall ? Math.max(pad, raw) : Math.min(from[e] + wide[e] - pad, Math.max(from[e] + pad, raw)), k = threads.indexOf(t);
        // phương Đông: người Ấn Độ một hàng, người Trung Hoa một hàng
        const row = t.steps.filter(([o]) => india(o) === india(id)).findIndex(([o]) => o === id);
        const i = mates.indexOf(id), last = mates.length - 1;
        if (two) return { id, a: tall ? from[e] + (last ? 76 + i / last * (wide[e] - 146) : wide[e] / 2 + 6) : Math.min(a, L - 78), up: !(row % 2), b: (tall ? india(id) ? 108 : 282 : india(id) ? 205 : 400) + (row % 2 ? 1 : -1) * (tall ? 24 : 34) };
        const mid = tall ? 235 : 300, b = mid + (n % 2 ? 1 : -1) * (tall ? 62 : 92) + Math.sin(k * 2.1 + n * .7) * 16;
        return { id, a, b, up: !(n % 2) };
      });
      const at = (s) => tall ? [s.b, s.a] : [s.a, s.b];
      const curve = (ps) => ps.map((s, n) => { const [x, y] = at(s); if (!n) return `M${x} ${y}`; const q = ps[n - 1], m = (q.a + s.a) / 2, [x1, y1] = at({ a: m, b: q.b }), [x2, y2] = at({ a: m, b: s.b }); return `C${x1} ${y1} ${x2} ${y2} ${x} ${y}`; }).join("");
      // các đường của một câu hỏi: phương Tây một, phương Đông hai
      const runs = (ps) => two ? [ps.filter((s) => india(s.id)), ps.filter((s) => !india(s.id))] : [ps];
      const r = tall ? 36 : 44, mine = spots(on), met = (on.cross ?? []).map((pair) => pair.map((id) => mine.find((s) => s.id === id)));
      svg.setAttribute("viewBox", tall ? `0 0 ${H} ${long}` : `0 0 ${L} ${H}`);
      svg.innerHTML = `<defs><clipPath id="face" clipPathUnits="objectBoundingBox"><circle cx=".5" cy=".5" r=".5"/></clipPath></defs>` +
        eras.map((e, i) => { const [x, y, w, h] = tall ? [0, from[i], H, wide[i]] : [from[i], 0, wide[i], H];
          return `<svg x="${x}" y="${y}" width="${w - (tall ? 0 : 3)}" height="${h - (tall ? 3 : 0)}" viewBox="0 0 ${w} ${h}"><image href="img/${eraBy[e.id].scene}-900.webp" width="${w}" height="${h}" preserveAspectRatio="xMidYMid slice"/><rect width="${w}" height="${h}" fill="#120c0a" opacity=".62"/></svg>`; }).join("") +
        threads.filter((t) => t !== on).flatMap((t) => runs(spots(t)).map((ps) => `<path class="faint" d="${curve(ps)}" stroke="${t.c}"/>`)).join("") +
        met.map((ps) => `<path class="cross" d="${curve(ps)}" stroke="${on.c}"/>`).join("") +
        runs(mine).map((ps) => `<path class="main" pathLength="1" d="${curve(ps)}" stroke="${on.c}"/>`).join("") +
        // tên thời kỳ nằm trên các đường, để không bị gạch ngang
        eras.map((e, i) => { const x = tall ? 0 : from[i], y = tall ? from[i] : 0; return (tall ? `<text class="era" x="12" y="${y + 24}">${e.name}</text>` : `<text class="era" x="${x + 14}" y="34">${e.name.replace(/ (và|đến|thời|Trung|Thanh)( .+|$)/, (m) => `<tspan x="${x + 14}" dy="25">${m.trim()}</tspan>`)}</text><text class="span" x="${x + 14}" y="${/ (và|đến|thời|Trung|Thanh)( |$)/.test(e.name) ? 83 : 58}">${e.span}</text>`); }).join("") +
        mine.map((s) => { const [x, y] = at(s), { up } = s;
          return `<a href="#${s.id}" aria-label="${by[s.id].name}"><circle cx="${x}" cy="${y}" r="${r + 4}" fill="${on.c}"/><image href="img/bust-${s.id}.webp" x="${x - r}" y="${y - r}" width="${2 * r}" height="${2 * r}" clip-path="url(#face)"/>` +
            `<text x="${x}" y="${tall ? y + r + 22 : up ? y - r - 14 : y + r + 28}">${nm(s.id)}</text></a>`; }).join("");
      walk.style.setProperty("--c", on.c);
      walk.innerHTML = on.steps.map(([id, t]) => `<li><a href="#${id}">${face(id)}<b>${nm(id)}</b><em>${by[id].era.title}</em></a><p>${t}</p></li>`).join("");
      btns.forEach((b) => b.setAttribute("aria-pressed", b.dataset.id === on.id));
    };
    btns.forEach((b) => b.addEventListener("click", () => { on = threads.find((t) => t.id === b.dataset.id); history.replaceState(history.state, "", `#ban-do-${on.id}`); draw(); }));
    const redraw = () => svg.isConnected ? draw() : mq.removeEventListener("change", redraw);
    mq.addEventListener("change", redraw);
    draw();
  }

  /* ---------- Từ điển ---------- */
  const plain = (s) => s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/đ/gi, "d").toLowerCase();
  const dict = () => `<section class="band glaze dict"><div class="in"><h1 tabindex="-1">Từ điển</h1>
      <p class="lede">${glossary.length} từ hay gặp, giải thích bằng lời thường.</p>
      <label>Tìm một từ <input type="search" autocomplete="off" placeholder="ví dụ: logos"></label><p class="none" hidden>Chưa có từ này. Thử gõ ngắn hơn.</p>
      <dl>${[...glossary].sort((a, b) => a.t.localeCompare(b.t, "vi")).map((g) => `<div data-k="${plain([g.t, g.en, ...g.alt].join(" "))}"><dt>${g.t}<small lang="en">${g.en}</small></dt><dd>${md(g.d)}<span>Gặp ở ${g.who.map((id) => `<a href="#${id}">${nm(id)}</a>`).join(", ")}</span></dd></div>`).join("")}</dl></div></section>`;
  function search() {
    const box = document.querySelector(".dict input"), rows = [...document.querySelectorAll(".dict dl > div")], none = document.querySelector(".dict .none");
    box.addEventListener("input", () => { const k = plain(box.value.trim()); rows.forEach((r) => { r.hidden = !r.dataset.k.includes(k); }); none.hidden = rows.some((r) => !r.hidden); });
  }

  return {
    "bat-dau": { title: "Triết học hỏi gì?", html: start },
    "ban-do": { title: (pick) => wingFor(pick).title, html: map, run: drawMap },
    "tu-dien": { title: "Từ điển", html: dict, run: search },
  };
}

/* ---------- Chạm vào một từ để xem nghĩa ---------- */
const words = glossary.flatMap((g, n) => [g.t, ...g.alt].map((w) => ({ w, n }))).sort((a, b) => b.w.length - a.w.length);
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
// "Ý niệm" viết hoa là của Plato; "ý niệm" viết thường là nghĩa thường ngày, nên không gắn
const exact = new Set(["Ý niệm", "Thiền"]);
// trang mà chữ ấy được dùng theo nghĩa khác
const skip = { "Luật tự nhiên": ["pythagoras", "berkeley"], "Tự chủ": ["thales", "buddha"], "Tứ thư": ["banzhao"], "Nguyên tử": ["the-ky-20"], "Duy lý": ["sextus"], "Chủ nghĩa thực dụng": ["la-ma"] };
const plato = ["hy-lap", "plato", "aristotle", "parmenides", "protagoras", "plotinus"];
// chữ của riêng mạch Trung Hoa; ở trang khác, hoặc trong "vũ khí", "tâm lý học", thì là chữ thường ngày
const chinese = { "Khí": /(vũ|không|tính|binh|cơ)\s$/iu, "Lý học": /(tâm|sinh|vật|địa)\s$/iu, "Tâm học": /(yên|phân)\s$/iu, "Cách vật": /$^/ };
const sino = new Set(["bach-gia", "han-duong", "tong-minh-thanh"]);
const find = new RegExp(`(?<![\\p{L}\\p{N}])(${words.map(({ w }) => exact.has(w) ? esc(w) : `[${w[0].toLowerCase()}${w[0].toUpperCase()}]${esc(w.slice(1))}`).join("|")})(?![\\p{L}\\p{N}])`, "gu");
const which = (s) => words.find(({ w }) => w === s || (!exact.has(w) && w.toLowerCase() === s.toLowerCase()))?.n;
export function tagTerms(root, page, home = page) {
  const seen = new Set(), walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, (t) =>
    t.parentElement.closest("a, button, details, h1, h2, h3, label, svg, blockquote, .books, .src, .dict, .walk, .bridges, .facts, .begin, .asks, .notes, .reply, .duo, .hint, .wing-top, #thoi-ky, output, dt") ? NodeFilter.FILTER_REJECT : t.parentElement.closest("p, dd, li") ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_SKIP);
  const texts = []; while (walker.nextNode()) texts.push(walker.currentNode);
  for (const t of texts) {
    let from = 0; const out = [], s = t.data;
    for (const m of s.matchAll(find)) {
      const n = which(m[0]);
      const own = n !== undefined && chinese[glossary[n].t];
      if (n === undefined || (own && (!sino.has(home) || own.test(s.slice(0, m.index)))) || seen.has(n) || skip[glossary[n].t]?.includes(page) || (glossary[n].t === "Ý niệm" && !plato.includes(page))) continue;
      seen.add(n);
      // span chứ không phải button, để dấu phẩy theo sau không rơi xuống đầu dòng
      const b = document.createElement("span"); b.setAttribute("role", "button"); b.tabIndex = 0; b.setAttribute("aria-expanded", false); b.className = "term"; b.dataset.n = n; b.textContent = m[0];
      out.push(s.slice(from, m.index), b); from = m.index + m[0].length;
    }
    if (out.length) t.replaceWith(...out, s.slice(from));
  }
}
const tip = document.createElement("div");
tip.className = "tip"; tip.hidden = true; tip.setAttribute("role", "status");
document.body.append(tip);
let owner;
const shut = () => { tip.hidden = true; owner?.setAttribute("aria-expanded", false); owner = null; };
addEventListener("click", (e) => {
  const b = e.target.closest?.(".term");
  if (!b) { if (!e.target.closest?.(".tip") || e.target.closest("a")) shut(); return; }
  if (b === owner) return shut();
  shut(); owner = b; b.setAttribute("aria-expanded", true);
  const g = glossary[b.dataset.n];
  tip.innerHTML = `<b>${g.t}</b> <small lang="en">${g.en}</small><p>${md(g.d)}</p><a href="#tu-dien">Mở từ điển</a>`;
  tip.hidden = false;
  const r = b.getBoundingClientRect(), w = tip.offsetWidth, h = tip.offsetHeight, wide = document.documentElement.clientWidth;
  const below = r.bottom + 10 + h < innerHeight || r.top < h + 70;
  tip.style.left = `${scrollX + Math.max(12, Math.min(wide - w - 12, r.left + r.width / 2 - w / 2))}px`;
  tip.style.top = `${scrollY + (below ? r.bottom + 10 : r.top - h - 10)}px`;
});
addEventListener("resize", shut);
addEventListener("keydown", (e) => { if ((e.key === "Enter" || e.key === " ") && e.target.matches?.(".term")) { e.preventDefault(); e.target.click(); } });
// ô nghĩa nằm cuối trang, nên phím Tab phải đưa vào rồi đưa về đúng chỗ
addEventListener("keydown", (e) => {
  if (e.key !== "Tab" || !owner) return;
  if (document.activeElement === owner && !e.shiftKey) { e.preventDefault(); tip.querySelector("a").focus(); }
  else if (tip.contains(document.activeElement)) { e.preventDefault(); const b = owner; shut(); b.focus(); }
});
addEventListener("keydown", (e) => { if (e.key === "Escape" && owner) { const b = owner; shut(); b.focus(); } });
addEventListener("hashchange", shut);
// vuốt sang thẻ khác thì đóng lại, vì ô nghĩa không đi theo thẻ
addEventListener("scroll", (e) => { if (e.target !== document) shut(); }, true);
