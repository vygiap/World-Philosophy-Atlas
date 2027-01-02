// Hình “Điều đã thay đổi”: người đi trước bên trái, triết gia ở giữa, người theo sau bên phải.
import { portrait } from "./art.js";
import { work, reply, tone } from "./data/kin.js";

const TONES = [["f", "Tiếp nối"], ["o", "Phản bác hoặc đổi hướng"], ["n", "Gần nhau, hoặc chỉ là một sự kiện"]];
const KIND = { follow: "f", oppose: "o" };
const md = (s) => s.replace(/\*(.+?)\*/g, "<i>$1</i>");

const when = (w) => {
  if (!/\d/.test(w) || /về sau/.test(w)) return 3000;
  const n = +w.match(/\d+/)[0], y = /hế kỷ/.test(w) ? n * 100 - (/Cuối/.test(w) ? (/TCN/.test(w) ? 90 : 10) : /Đầu/.test(w) ? (/TCN/.test(w) ? 5 : 95) : 50) : n;
  return /TCN/.test(w) ? -y : y;
};

export function kinBand(p, by, links) {
  const nick = (id) => by[id].short ?? by[id].name, me = nick(p.id);
  const byTime = (a, b) => a.at - b.at;
  const up = links.filter((l) => l.to === p.id).map((l) => {
    const [at, w] = work[l.from];
    return { at, w: w ?? at, who: by[l.from].name, t: l.note, ids: [l.from], k: KIND[l.kind] };
  }).sort(byTime);

  const mine = links.filter((l) => l.from === p.id);
  const down = p.depth.impact.ripples.map(([w, who, t], i) => {
    const ids = /xứ Elea/.test(who) ? [] : Object.keys(by).filter((id) => id !== p.id && new RegExp(" " + nick(id) + "[ ,]").test(" " + who + ","));
    const known = ids.length === 1 && mine.find((l) => l.to === ids[0]);
    return { w, who, t, ids, at: when(w), k: known ? KIND[known.kind] : tone[p.id][i] };
  });
  const named = new Set(down.flatMap((r) => r.ids));
  for (const l of mine) if (!named.has(l.to)) {
    const [at, w] = reply[p.id + ">" + l.to] ?? work[l.to];
    down.push({ at, w: w ?? at, who: by[l.to].name, t: l.note, ids: [l.to], k: KIND[l.kind] });
  }
  down.sort(byTime);

  const row = (r) => {
    const to = (id, t) => `<a href="#${id}">${t}</a>`;
    const name = r.ids.length === 1 && !/,| và /.test(r.who) ? to(r.ids[0], r.who) : r.ids.reduce((s, id) => s.replace(nick(id), to(id, nick(id))), r.who);
    const kind = TONES.find((x) => x[0] === r.k)[1];
    return `<li class="${r.k}"><span class="node">${r.ids.length ? portrait(r.ids[0]) : ""}</span><div><em>${r.w}</em><b>${name}</b><span class="sr">${kind}.</span> ${md(/^của /.test(r.t) ? r.t : r.t[0].toUpperCase() + r.t.slice(1))}</div></li>`;
  };
  const used = new Set([...up, ...down].map((r) => r.k));
  return `<h2>Điều đã thay đổi</h2>
    <div class="kin"><svg aria-hidden="true"></svg>
      <div class="turn was"><h3>Trước ${me}</h3><p>${md(p.depth.impact.before)}</p></div>
      <div class="turn then"><h3>Sau ${me}</h3><p>${md(p.depth.impact.after)}</p></div>
      <div class="side up"><h3>Ai đi trước?</h3>${up.length ? `<ul>${up.map(row).join("")}</ul>` : `<p>${p.era.lone?.[p.id] ?? `Trong số triết gia ở trang này, không có ai đi trước mà nguồn nêu rõ là đã ảnh hưởng tới ${me}.`}</p>`}</div>
      <div class="hub">${portrait(p.id)}<b>${me}</b><em>${p.dates}</em></div>
      <div class="side down"><h3>Ai theo sau?</h3><ul>${down.map(row).join("")}</ul></div>
    </div>
    <ul class="key">${TONES.filter((x) => used.has(x[0])).map((x) => `<li class="${x[0]}">${x[1]}</li>`).join("")}</ul>`;
}

// Vẽ mũi tên từ người đi trước tới triết gia, rồi từ triết gia tới người theo sau
export function kinLines(root) {
  const box = root.querySelector(".kin"), svg = box.querySelector("svg"), face = box.querySelector(".hub .fig");
  const heads = TONES.map((x) => `<marker id="kin-${x[0]}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="16" markerHeight="16" markerUnits="userSpaceOnUse" orient="auto"><path class="tip ${x[0]}" d="M0 0L10 5L0 10Z"/></marker>`).join("");
  const draw = () => {
    const r = box.getBoundingClientRect(), hub = face.getBoundingClientRect();
    const tall = box.querySelector(".side.up").getBoundingClientRect().bottom <= hub.top; // điện thoại: trục dọc vẽ bằng CSS
    if (tall || !r.width) { svg.innerHTML = ""; return; }
    const cx = hub.left + hub.width / 2 - r.left, cy = hub.top + hub.height / 2 - r.top;
    const lines = [...box.querySelectorAll(".side li")].map((li) => {
      const n = li.querySelector(".node").getBoundingClientRect(), y = n.top + n.height / 2 - r.top;
      const all = [...li.parentElement.children], off = (all.indexOf(li) - (all.length - 1) / 2) * 15;
      const reach = Math.sqrt(Math.max(0, (hub.width / 2) ** 2 - off ** 2)) + 9;
      const [x1, y1, x2, y2] = li.closest(".up") ? [n.right - r.left + 5, y, cx - reach, cy + off] : [cx + reach, cy + off, n.left - r.left - 7, y];
      const c = (x1 + x2) / 2, k = li.className;
      return `<path class="${k}" d="M${x1} ${y1}C${c} ${y1} ${c} ${y2} ${x2} ${y2}" marker-end="url(#kin-${k})"/>`;
    });
    svg.innerHTML = `<defs>${heads}</defs>${lines.join("")}`;
  };
  new ResizeObserver(() => box.isConnected && draw()).observe(box);
}
