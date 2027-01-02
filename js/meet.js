/* Đối thoại Đông và Tây: trang mục lục, từng trang đối chiếu, và dải nối trên trang triết gia */
import { labels, pages, ledger } from "./data/dialogues.js";

/* Phần Đông gặp Tây đang tạm cất. Đổi thành true để mở lại mọi lối vào. */
export const meetOpen = false;

const md = (s) => s.replace(/\*(.+?)\*/g, "<i>$1</i>");
const pic = (name, sizes) => `<img src="img/${name}-900.webp" srcset="img/${name}-900.webp 900w, img/${name}-1800.webp 1800w" sizes="${sizes}" alt="" loading="lazy">`;
const face = (id) => id ? `<img class="face" src="img/bust-${id}.webp" width="640" height="640" alt="" loading="lazy">` : "";
const badge = (k) => `<span class="badge ${k}">${labels[k][0]}</span>`;

export const meetCards = (by, list = pages) => `<div class="pairs">${list.map((d) => `<a href="#doi-thoai-${d.id}"><div class="halves">${pic(d.img[0], "(max-width: 900px) 100vw, 40vw")}${pic(d.img[1], "(max-width: 900px) 100vw, 40vw")}</div>
  <div class="two-faces">${face(d.a)}${face(d.b)}</div><div class="txt"><em>${by[d.a].short ?? by[d.a].name} và ${by[d.b].short ?? by[d.b].name}</em><h3>${d.h}</h3></div></a>`).join("")}</div>`;

const row = (by) => ([k, e, eid, w, wid, when, t, url]) => {
  // Pyrrho không có trang riêng, nên không mượn gương mặt của Sextus
  const name = (n, id) => `<b>${n === "Pyrrho" ? "" : face(id)}${id && n !== "Pyrrho" ? `<a href="#${id}">${n}</a>` : n}</b>`;
  return `<li><div class="tie ${k}">${name(e, eid)}<i aria-hidden="true"></i>${name(w, wid)}</div><div><p class="tie-top">${badge(k)} <span>${when}</span></p><p>${md(t)} <a href="${url}">Nguồn</a></p></div></li>`;
};

/* Dải trên trang triết gia: người này gặp ai ở cánh bên kia? */
export function meetBand(p, by) {
  if (!meetOpen) return "";
  const mine = pages.filter((d) => d.a === p.id || d.b === p.id), ties = ledger.filter((l) => l[2] === p.id || l[4] === p.id);
  if (!mine.length && !ties.length) return "";
  return `<section class="band meet-band" id="dong-tay"><div class="in"><h2>${p.era.art === "silk" ? "Nhìn sang phương Tây" : "Nhìn sang phương Đông"}</h2>
    ${mine.length ? meetCards(by, mine) : ""}${ties.length ? `<ul class="ledger">${ties.map(row(by)).join("")}</ul>` : ""}</div></section>`;
}

export function meetPage(by) {
  const nm = (id) => by[id].short ?? by[id].name;
  const index = () => `<section class="band glaze begin"><div class="in"><h1 tabindex="-1">Đông và Tây nói chuyện</h1>
      <p class="lede">Hai cánh của triết học lớn lên cách xa nhau, vậy mà nhiều lần cùng đứng trước một câu hỏi. Ở đây bạn đặt hai người cạnh nhau, xem họ giống ở đâu, khác ở đâu, và chỗ nào dễ nhầm.</p></div></section>
    <section class="band meet-band"><div class="in">${meetCards(by)}</div></section>
    <section class="band clay"><div class="in"><h2>Ai đã thật sự gặp ai?</h2>
      <p class="lede">Giống nhau chưa chắc là ảnh hưởng nhau. Vì vậy mỗi mối nối trên trang này mang một trong ba nhãn.</p>
      <dl class="legend">${Object.keys(labels).map((k) => `<div><dt>${badge(k)}</dt><dd>${labels[k][1]}</dd></div>`).join("")}</dl>
      <ul class="ledger">${ledger.map(row(by)).join("")}</ul></div></section>`;

  const one = (d) => {
    const n = pages.indexOf(d), next = pages[(n + 1) % pages.length];
    const half = (id, img, side) => `<div class="half ${side}"><div class="live" data-live="${img}"><img class="scene-img" src="img/${img}-1800.webp" srcset="img/${img}-900.webp 900w, img/${img}-1800.webp 1800w" sizes="(max-width: 860px) 100vw, 56vw" width="1800" height="1125" alt=""></div><a href="#${id}">${face(id)}<span><b>${nm(id)}</b>${by[id].dates}</span></a></div>`;
    return `<section class="face-off">${half(d.a, d.img[0], "east")}${half(d.b, d.img[1], "west")}</section>
    <section class="band glaze face-top"><div class="in"><a class="back" href="#doi-thoai">Đông và Tây nói chuyện</a><h1 tabindex="-1">${d.h}</h1><p class="lede">${d.tag}</p><p class="stamp">${badge(d.label)} ${d.time}</p></div></section>
    <section class="band clay choose"><div class="in try"><div><h2>Bạn nghiêng về ai?</h2><p class="lede">${d.pick.q}</p><div class="ask">${d.pick.a.map(([t]) => `<button aria-pressed="false">${t}</button>`).join("")}</div></div>
      <p class="reply lede" aria-live="polite">Chọn một câu để xem bạn đang đi cùng ai.</p></div></section>
    <section class="band glaze alike"><div class="in"><h2>Giống ở đâu?</h2><ul>${d.same.map((t) => `<li>${md(t)}</li>`).join("")}</ul></div></section>
    <section class="differ"><div class="heads" aria-hidden="true"><span>${face(d.a)}${nm(d.a)}</span><span>${nm(d.b)}${face(d.b)}</span></div><h2>Khác ở đâu?</h2>
      ${d.rows.map(([q, e, w]) => `<div class="beam"><h3>${q}</h3><p class="e"><b>${nm(d.a)}</b>${md(e)}</p><p class="w"><b>${nm(d.b)}</b>${md(w)}</p></div>`).join("")}</section>
    <section class="band clay trap"><div class="in two"><div><h2>Chỗ dễ nhầm</h2><p class="lede">${md(d.trap)}</p></div><div><h2>Còn bạn?</h2><p class="lede">${d.ask}</p></div></div></section>
    <section class="band glaze"><div class="in"><nav class="pager" aria-label="Cuộc đối thoại khác"><a href="#doi-thoai">← Mọi cuộc đối thoại</a><a href="#doi-thoai-${next.id}">${next.h} →</a></nav>
      <div class="src"><h3 style="margin-top:2rem">Nguồn</h3><ul>${d.src.map((s) => `<li><a href="${s.url}">${s.title}</a></li>`).join("")}</ul></div></div></section>`;
  };
  const get = (k) => pages.find((d) => d.id === k);
  return {
    title: (k) => get(k)?.h ?? "Đông và Tây nói chuyện",
    art: "meet",
    html: (k) => get(k) ? one(get(k)) : index(),
    run(k) {
      const d = get(k); if (!d) return;
      const btns = [...document.querySelectorAll(".choose .ask button")];
      btns.forEach((b, i) => b.addEventListener("click", () => { btns.forEach((x) => x.setAttribute("aria-pressed", x === b)); document.querySelector(".choose .reply").innerHTML = md(d.pick.a[i][1]); }));
    },
  };
}
