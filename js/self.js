/* Trang "Bản đồ tư tưởng của bạn": trả lời từng chuyện khó xử, rồi xem mình đứng gần ai và tự mâu thuẫn ở đâu.
   Câu trả lời chỉ lưu trên máy người đọc. Dữ liệu ở js/data/self.js, kiểu dáng ở css/self.css. */
import { cases, clashes, circle } from "./data/self.js";

const KEY = "cua-ban-1";
const load = () => { try { return JSON.parse(localStorage.getItem(KEY)) ?? {}; } catch { return {}; } };
const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const clean = (a) => cases.map((c, i) => (c.opts[a?.[i]] ? a[i] : null));

// Chấm gần xa: trung bình điểm ở những chuyện người ấy có ý kiến, kéo nhẹ về giữa khi mới có ít chuyện
export function rank(a) {
  return circle.map((id) => {
    const on = cases.flatMap((c, i) => c.says.filter((s) => s[0] === id).map((s) => ({ i, v: s[1][a[i]] ?? 0, kind: s[2], text: s[3], src: s[4], url: s[5] })));
    return { id, on, same: on.filter((o) => o.v === 1).length, score: (on.reduce((t, o) => t + o.v, 0) + .5) / (on.length + 1) };
  });
}
export const clashOf = (a) => clashes.filter((c) => c.a[1].includes(a[c.a[0]]) && c.b[1].includes(a[c.b[0]]));

export function selfPage({ by, base = "" }) {
  const nm = (id) => by[id].short ?? by[id].name;
  const pic = (c, eager) => `<img src="img/${c.img}-1800.webp" srcset="img/${c.img}-900.webp 900w, img/${c.img}-1800.webp 1800w" sizes="(max-width: 860px) 150vw, 100vw" width="1800" height="1125" alt="${c.alt}"${eager ? "" : ' loading="lazy"'}>`;
  const thumb = (c) => `<img src="img/${c.img}-900.webp" width="900" height="563" alt="">`;
  const face = (id) => `<img src="img/bust-${id}.webp" width="640" height="640" alt="">`;
  let box, st, seen, watch;
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch {} };
  const $ = (s) => box.querySelector(s), $$ = (s) => [...box.querySelectorAll(s)];
  const show = (html, cls) => { watch?.disconnect(); box.className = `self ${cls}`; box.innerHTML = html; };
  // gọi thêm một nhịp, phòng khi trang còn đang cuộn mượt tới chỗ cũ
  const top = () => { const up = () => scrollTo({ top: 0, behavior: "instant" }); up(); requestAnimationFrame(up); $("h1").focus({ preventScroll: true }); };

  /* ---------- Mở đầu ---------- */
  function intro() {
    const done = st.a.every(Boolean), some = st.a.some(Boolean);
    show(`<div class="b-strip" aria-hidden="true">${cases.map(thumb).join("")}</div>
      <div class="b-open"><h1 tabindex="-1">Bản đồ tư tưởng của bạn</h1>
        <p class="lede">Bốn chuyện khó xử, không chuyện nào có đáp án đúng. Trả lời xong, bạn sẽ thấy mình đứng gần triết gia nào, và chỗ nào bạn đang tự cãi lại mình.</p>
        <p class="b-go"><button class="btn b-big" data-go="${done ? "map" : "on"}">${done ? "Xem bản đồ của tôi" : some ? "Làm tiếp" : "Bắt đầu"}</button>${some ? '<button class="b-plain" data-go="new">Làm lại từ đầu</button>' : ""}</p>
        <p class="b-small">Chừng năm phút. Câu trả lời chỉ nằm trên máy này, không gửi đi đâu.</p></div>`, "at-open");
    $$("[data-go]").forEach((b) => b.addEventListener("click", () => {
      if (b.dataset.go === "new") again();
      else if (b.dataset.go === "map") { result(); top(); }
      else { ask(Math.max(0, st.a.findIndex((x) => !x))); top(); }
    }));
  }
  function again() {
    if (st.a.every(Boolean)) st.past = [...st.past, { d: st.d, a: st.a }].slice(-12);
    st.a = cases.map(() => null); st.why = {}; save(); ask(0); top();
  }

  /* ---------- Từng chuyện ---------- */
  function ask(n) {
    const c = cases[n];
    show(`<div class="b-scene">${pic(c, true)}</div>
      <div class="b-tale"><p class="b-step"><span>Chuyện ${n + 1} trên ${cases.length}</span>${n ? '<button class="b-plain" data-back>Quay lại chuyện trước</button>' : ""}</p>
        <h1 tabindex="-1">${c.name}</h1><p class="lede">${c.p}</p>
        <h2>${c.q}</h2>
        <div class="b-picks">${Object.entries(c.opts).map(([k, [t, d]]) => `<button data-k="${k}" aria-pressed="false"><b>${t}</b><span>${d}</span></button>`).join("")}</div>
        <div class="b-but" aria-live="polite"></div></div>`, "at-case");
    const pick = (k) => {
      $$(".b-picks button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.k === k));
      $(".b-but").innerHTML = `<p><b>Khoan đã.</b> ${c.opts[k][2]}</p><button class="btn">${n + 1 < cases.length ? "Tôi vẫn chọn thế, đi tiếp" : "Tôi vẫn chọn thế, xem bản đồ"}</button>`;
      $(".b-but .btn").addEventListener("click", () => { if (n + 1 < cases.length) ask(n + 1); else { st.d = new Date().toLocaleDateString("vi-VN"); save(); result(); } top(); });
    };
    $$(".b-picks button").forEach((b) => b.addEventListener("click", () => { st.a[n] = b.dataset.k; save(); pick(b.dataset.k); $(".b-but").scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" }); }));
    $("[data-back]")?.addEventListener("click", () => { ask(n - 1); top(); });
    if (st.a[n]) pick(st.a[n]);
  }

  /* ---------- Bản đồ ---------- */
  function result() {
    show(`<section class="b-sky"><div class="in"><div class="b-head"><h1 tabindex="-1">Bạn đang đứng ở đây</h1><p class="lede b-sum" aria-live="polite"></p></div>
        <div class="b-two"><div class="b-chart"><svg aria-hidden="true"></svg><div class="b-me">Bạn</div>${circle.map((id) => `<button class="b-star" data-id="${id}">${face(id)}<b>${nm(id)}</b></button>`).join("")}</div>
          <aside class="b-talk" aria-live="polite"></aside></div>
        <p class="b-small">Càng gần bạn là càng nhiều lần cùng phía. Ai chỉ lên tiếng ở một, hai chuyện thì đứng dè dặt hơn một chút. Chạm vào từng người để nghe họ nói.</p></div></section>
      <section class="band clay b-yours"><div class="in"><h2>Đổi một câu, bản đồ đổi theo</h2><p class="lede">Chọn khác đi rồi kéo lên xem ai tiến lại, ai lùi ra.</p>
        <div class="b-four">${cases.map((c, i) => `<fieldset id="chuyen-${i}"><legend>${c.name}</legend>${thumb(c)}<div>${Object.entries(c.opts).map(([k, [t]]) => `<button data-i="${i}" data-k="${k}">${t}</button>`).join("")}</div></fieldset>`).join("")}</div></div></section>
      <section class="band glaze b-clash"><div class="in"></div></section>
      <section class="band clay b-next"><div class="in"></div></section>`, "at-map");
    if (!by[seen]) seen = null;
    $$(".b-star").forEach((b) => b.addEventListener("click", () => { seen = b.dataset.id; talk(); if (innerWidth <= 980) $(".b-talk").scrollIntoView({ block: "nearest", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "instant" : "smooth" }); }));
    $$(".b-four button").forEach((b) => b.addEventListener("click", () => { st.a[+b.dataset.i] = b.dataset.k; save(); paint(); }));
    watch = new ResizeObserver(() => box.isConnected ? place() : watch.disconnect()); watch.observe($(".b-chart"));
    paint();
  }
  const sorted = () => rank(st.a).sort((x, y) => y.score - x.score || y.same - x.same || y.on.length - x.on.length);
  function paint() {
    const r = sorted(), near = r.filter((p) => p.score === r[0].score), far = r.filter((p) => p.on.length > 1).at(-1);
    if (!seen) seen = r[0].id;
    $(".b-sum").innerHTML = `Gần bạn nhất là <b>${near.slice(0, 2).map((p) => nm(p.id)).join("</b> và <b>")}</b>. Xa nhất là <b>${nm(far.id)}</b>.`;
    $$(".b-four button").forEach((b) => b.setAttribute("aria-pressed", st.a[+b.dataset.i] === b.dataset.k));
    place(); talk(); clash(); next(r[0], far);
  }
  function place() {
    const el = $(".b-chart"), w = el.clientWidth, h = el.clientHeight; if (!w) return;
    const size = w < 560 ? 54 : 74, X = w / 2 - size / 2 - 8, Y = h / 2 - size / 2 - 20, r = rank(st.a);
    const at = (p) => [Math.cos(p.t) * X * p.f, Math.sin(p.t) * Y * p.f];
    const ps = r.map((p, i) => ({ ...p, t: -Math.PI / 2 + i / r.length * 2 * Math.PI, f: .36 + .64 * Math.min(1, Math.max(0, (.875 - p.score) / .75)) }));
    // hai người quá sát nhau thì tách ra theo vòng; ai che mất chỗ của bạn ở giữa thì lùi ra một chút
    const mid = (w < 560 ? 33 : 42) + 6, clear = (p) => { for (let [x, y] = at(p); p.f < 1 && Math.abs(x) < mid + Math.max(size, nm(p.id).length * 9) / 2 && y < mid + size / 2 && y > -mid - size / 2 - 24; [x, y] = at(p)) p.f += .02; };
    for (let n = 0; n < 400; n++) { ps.forEach(clear); for (let i = 0; i < ps.length; i++) for (let j = i + 1; j < ps.length; j++) {
      const a = ps[i], b = ps[j], [x1, y1] = at(a), [x2, y2] = at(b);
      if (Math.abs(x1 - x2) < Math.max(size * 1.16, (nm(a.id).length + nm(b.id).length) * 4.6) && Math.abs(y1 - y2) < size + 26) { const d = Math.sin(b.t - a.t) < 0 ? -1 : 1; a.t -= d * .02; b.t += d * .02; }
    } }
    const c = [w / 2, h / 2], ring = (f) => `<ellipse cx="${c[0]}" cy="${c[1]}" rx="${X * f}" ry="${Y * f}"/>`;
    const svg = $(".b-chart svg"); svg.setAttribute("viewBox", `0 0 ${w} ${h}`);
    svg.innerHTML = `${[.36, .68, 1].map(ring).join("")}${ps.filter((p) => p.score > .5).map((p) => { const [x, y] = at(p); return `<path d="M${c[0]} ${c[1]}L${c[0] + x} ${c[1] + y}" style="stroke-width:${1 + 5 * (p.score - .5) / .375}"/>`; }).join("")}`;
    ps.forEach((p) => { const b = $(`.b-star[data-id=${p.id}]`), [x, y] = at(p); b.style.setProperty("--s", `${size}px`); b.style.transform = `translate(${c[0] + x}px, ${c[1] + y}px) translate(-50%, ${-size / 2}px)`; b.classList.toggle("b-near", p.score > .5); b.setAttribute("aria-label", `${by[p.id].name}, cùng phía ở ${p.same} trên ${p.on.length} chuyện`); });
  }
  const WORD = (v) => v === 1 ? ["b-same", "Cùng phía"] : v ? ["b-half", "Gần bạn"] : ["b-away", "Khác bạn"];
  function talk() {
    const p = rank(st.a).find((x) => x.id === seen);
    $$(".b-star").forEach((b) => b.setAttribute("aria-pressed", b.dataset.id === seen));
    $(".b-talk").innerHTML = `<div class="b-name">${face(p.id)}<div><h2>${by[p.id].name}</h2><p>Lên tiếng ở ${p.on.length} chuyện, cùng phía với bạn ở ${p.same}.</p></div></div>
      <ol>${p.on.map((o) => { const [cl, t] = WORD(o.v); return `<li><h3>${cases[o.i].name}<em class="${cl}">${t}</em></h3><p class="b-you">Bạn: ${cases[o.i].opts[st.a[o.i]][0]}</p><p>${o.text}</p><p class="b-from"><i>${o.kind === "gan" ? "Bàn một chuyện rất giống." : "Nguyên tắc của người ấy, áp vào đây là diễn giải."}</i> <a href="${o.url}">${o.src}</a></p></li>`; }).join("")}</ol>
      <a class="btn" href="${base}#${p.id}">Đọc về ${nm(p.id)}</a>`;
  }
  function clash() {
    const list = clashOf(st.a), side = (i) => `<div>${thumb(cases[i])}<p><em>${cases[i].name}</em><b>${cases[i].opts[st.a[i]][0]}</b></p></div>`, key = (c) => c.a.join("") + c.b.join("");
    $(".b-clash .in").innerHTML = list.length ? `<h2>${list.length === 1 ? "Một chỗ" : `${["", "", "Hai", "Ba", "Bốn", "Năm"][list.length] ?? list.length} chỗ`} bạn đang tự cãi mình</h2>
      <p class="lede">Mâu thuẫn không phải là sai. Có khi bạn có một lý do mà bạn chưa nói ra. Thử nói ra xem.</p>
      ${list.map((c) => `<article><div class="b-pair">${side(c.a[0])}${side(c.b[0])}</div><div class="b-say"><h3>${c.h}</h3><p>${c.p}</p><p class="b-ask-me">${c.q}</p><p class="b-they">${c.who}</p>
        <label>Hai chuyện này khác nhau vì<textarea rows="2" data-key="${key(c)}" id="vi-${key(c)}" placeholder="Viết cho riêng bạn đọc">${esc(st.why[key(c)] ?? "")}</textarea></label>
        <p class="b-fix"><span>Không thấy khác? Đổi một trong hai:</span>${[c.a[0], c.b[0]].map((i) => `<button class="b-plain" data-to="${i}">${cases[i].name}</button>`).join("")}</p></div></article>`).join("")}
      <p class="b-small">Đi qua đi lại giữa nguyên tắc và từng chuyện cụ thể, sửa bên này cho khớp bên kia, chính là cách <a href="${base}#rawls">John Rawls</a> làm việc. Ông gọi đó là <i>cân bằng suy tưởng</i> (reflective equilibrium).</p>`
      : `<h2>Bốn chuyện này chưa bắt được bạn</h2><p class="lede">Chưa thấy hai câu trả lời nào va nhau. Có thể bạn nhất quán, cũng có thể bốn chuyện là quá ít. Thử đổi một câu mà bạn phân vân nhất.</p>`;
    $$(".b-clash textarea").forEach((t) => t.addEventListener("input", () => { st.why[t.dataset.key] = t.value; save(); }));
    $$(".b-clash [data-to]").forEach((b) => b.addEventListener("click", () => { const f = $(`#chuyen-${b.dataset.to}`); f.scrollIntoView({ block: "center" }); f.querySelector("[aria-pressed=true]").focus({ preventScroll: true }); }));
  }
  function next(near, far) {
    const last = st.past.at(-1), diff = last ? cases.map((c, i) => [c, last.a[i], st.a[i]]).filter(([, x, y]) => x !== y) : [];
    const card = (p, h, t) => `<a href="${base}#${p.id}">${face(p.id)}<span><em>${h}</em><b>${by[p.id].name}</b>${t}</span></a>`;
    $(".b-next .in").innerHTML = `<h2>Nên gặp ai tiếp?</h2><div class="b-meet-two">${card(near, "Người nghĩ gần bạn nhất", "Đọc để xem mình có thật sự chịu được mọi hệ quả của lối nghĩ ấy không.")}${card(far, "Người đáng cãi nhau nhất", "Đọc để gặp lý lẽ mạnh nhất chống lại mình.")}</div>
      ${last ? `<h3>So với lần trước${last.d ? ` (${last.d})` : ""}</h3>${diff.length ? `<ul class="b-then">${diff.map(([c, x, y]) => `<li><b>${c.name}:</b> trước là “${c.opts[x][0].replace(/[“”]/g, "")}”, nay là “${c.opts[y][0].replace(/[“”]/g, "")}”.</li>`).join("")}</ul>` : "<p>Bạn trả lời y như lần trước.</p>"}` : ""}
      <p class="b-end"><button class="btn" data-new>Làm lại từ đầu</button><span>Lần này được giữ lại để lần sau so xem mình đã đổi ra sao.</span></p>
      <p class="b-small">Cách tính: ở mỗi chuyện, một triết gia được 1 điểm nếu cùng phía với bạn, nửa điểm nếu gần. Lời của họ được tóm ý, không phải trích nguyên văn, trừ chỗ trong ngoặc kép. Không ai trong số họ từng trả lời đúng bốn chuyện này, nên bản đồ là một lời mời đọc tiếp, không phải bài trắc nghiệm tính cách.</p>`;
    $("[data-new]").addEventListener("click", again);
  }

  return {
    title: "Bản đồ tư tưởng của bạn", html: () => `<div class="self"></div>`,
    run() { box = document.querySelector(".self"); const s = load(); st = { a: clean(s.a), why: s.why ?? {}, past: (s.past ?? []).filter((p) => clean(p.a).every(Boolean)), d: s.d ?? "" }; seen = null; intro(); },
  };
}
