// Ba trò thử nhỏ, mỗi trò minh hoạ một ý của triết gia.
let audio;
function pluck(freq) {
  audio ??= new AudioContext();
  const t = audio.currentTime, out = audio.createGain();
  out.gain.setValueAtTime(0.0001, t); out.gain.exponentialRampToValueAtTime(0.28, t + 0.01); out.gain.exponentialRampToValueAtTime(0.0001, t + 1.8);
  out.connect(audio.destination);
  [1, 2, 3].forEach((n) => { const o = audio.createOscillator(), g = audio.createGain(); o.type = "triangle"; o.frequency.value = freq * n; g.gain.value = 0.6 / n ** 2; o.connect(g).connect(out); o.start(t); o.stop(t + 1.9); });
}

const ratios = [["Cả dây", 1, "Nốt gốc. Hãy gảy tiếp một dây ngắn hơn."], ["Quãng tám, 2 : 1", 1 / 2, "Dây ngắn còn một nửa. Hai nốt gần như là một."], ["Quãng năm, 3 : 2", 2 / 3, "Dây còn hai phần ba. Nghe rộng và vững."], ["Quãng bốn, 4 : 3", 3 / 4, "Dây còn ba phần tư. Vẫn thuận tai."]];

const verdicts = [[18, "Hèn nhát", "Sợ cả những điều không đáng sợ, nên bỏ cuộc quá sớm."], [40, "Còn rụt rè", "Gần hơn rồi, nhưng nỗi sợ vẫn quyết định thay bạn."], [60, "Can đảm", "Sợ đúng điều, đúng lúc, đúng mức, và vẫn làm điều cần làm."], [82, "Hơi quá tay", "Bắt đầu bỏ qua những nguy hiểm có thật."], [101, "Liều lĩnh", "Không còn biết sợ. Với Aristotle, đó cũng là một khiếm khuyết."]];

const cave = [
  ["Nhìn vách hang", "Từ nhỏ, những người tù bị trói, mặt quay vào vách. Họ thấy những cái bóng và tin đó là tất cả những gì có thật."],
  ["Quay lại", "Một người được cởi trói, quay lại và thấy ngọn lửa cùng những hình nộm tạo ra bóng. Ánh sáng làm đau mắt, và ban đầu cái bóng vẫn có vẻ thật hơn."],
  ["Ra khỏi hang", "Bên ngoài là con ngựa thật và mặt trời. Với Plato, mặt trời ứng với cái Thiện: nhờ nó mà ta thấy được mọi thứ khác."],
];
const horse = `<path d="M-46 30L-40 2C-52 6 -54 18 -58 26C-62 6 -50 -10 -34 -12C-16 -16 2 -12 14 -16C20 -30 28 -42 40 -48L42 -56L48 -48C56 -44 62 -32 66 -26L60 -18L46 -24C40 -16 36 -8 34 2L40 30H32L24 6C10 10 -8 8 -22 4L-30 30H-38L-34 8L-38 30Z"/>`;

export const demos = {
  strings: {
    html: `<div><h2>Nghe tỷ lệ</h2><p>Các quãng nhạc thuận tai ứng với tỷ lệ của những số nguyên nhỏ. Truyền thống Pythagoras coi đó là dấu hiệu rằng hài hoà có thể đo được. Bấm vào từng dây để nghe.</p><p class="verdict" aria-live="polite">Chưa gảy dây nào</p><p class="about"></p></div>
      <div>${ratios.map(([t, r], i) => `<button class="str" data-i="${i}" style="display:block;width:100%;min-height:72px;text-align:left"><span>${t}</span><svg viewBox="0 0 600 26" preserveAspectRatio="none" height="26" aria-hidden="true"><path d="M4 13H596" stroke="var(--soft)" stroke-width="3"/><g><path d="M4 13H${4 + 592 * r}" stroke="var(--fig)" stroke-width="5"/></g><path d="M4 1V25M${4 + 592 * r} 1V25" stroke="var(--slip)" stroke-width="5"/></svg></button>`).join("")}</div>`,
    run(el) {
      el.querySelectorAll(".str").forEach((b) => b.addEventListener("click", () => {
        const [t, r, say] = ratios[b.dataset.i], g = b.querySelector("g");
        try { pluck(196 / r); } catch { /* trình duyệt chặn âm thanh: vẫn có hình */ }
        g.classList.remove("vib"); void g.getBoundingClientRect(); g.classList.add("vib");
        el.querySelector(".verdict").textContent = t; el.querySelector(".about").textContent = say;
      }));
    },
  },
  mean: {
    html: `<div><h2>Tìm điểm giữa</h2><p>Theo Aristotle, mỗi đức tính nằm giữa hai thái cực: thiếu và thừa. Kéo thanh trượt để thay đổi mức dám đương đầu.</p></div>
      <div><input type="range" id="mean" min="0" max="100" value="12" aria-label="Mức dám đương đầu"><div class="ends"><span>Thiếu</span><span>Thừa</span></div><p class="verdict" aria-live="polite"></p><p class="about" style="min-height:3.2rem"></p><p>Điểm giữa không phải trung bình cộng. Nó tuỳ người và tuỳ hoàn cảnh, nên cần sự khôn ngoan thực tiễn để nhận ra.</p></div>`,
    run(el) {
      const input = el.querySelector("input");
      const show = () => { const [, t, say] = verdicts.find(([m]) => input.value < m); el.querySelector(".verdict").textContent = t; el.querySelector(".about").textContent = say; input.setAttribute("aria-valuetext", t); };
      input.addEventListener("input", show); show();
    },
  },
  cave: {
    html: `<div><h2>Ra khỏi hang</h2><p>Dụ ngôn cái hang, <i>Cộng hoà</i>, quyển VII.</p><div class="ask">${cave.map(([t]) => `<button aria-pressed="false">${t}</button>`).join("")}</div><p class="reply" aria-live="polite"></p></div><div class="scene"></div>`,
    run(el) {
      const btns = [...el.querySelectorAll(".ask button")], scene = el.querySelector(".scene");
      const rock = `<path d="M0 0H600V400H0Z" fill="#2a1a12"/>`;
      const prisoner = (x) => `<g transform="translate(${x} 400)" fill="var(--black)"><path d="M-34 0C-36 -50 -22 -66 -10 -70H10C22 -66 36 -50 34 0Z"/><circle cx="0" cy="-88" r="21"/></g>`;
      const views = [
        rock + `<ellipse cx="300" cy="170" rx="285" ry="165" fill="#a85526"/><ellipse cx="300" cy="170" rx="215" ry="125" fill="var(--clay)"/><g transform="translate(300 175) scale(2.3)" fill="var(--black)" opacity=".82">${horse}</g>` + prisoner(150) + prisoner(300) + prisoner(450),
        rock + `<circle cx="420" cy="230" r="150" fill="#7a3a1a"/><circle cx="420" cy="230" r="95" fill="#a85526"/><path d="M420 320C350 300 345 235 382 190C388 215 396 222 404 222C388 165 425 130 428 90C478 130 472 175 466 200C482 194 488 178 488 165C520 225 500 300 420 320Z" fill="var(--clay)"/><path d="M425 312C392 296 392 255 412 230C420 250 428 250 430 248C430 228 436 216 444 205C468 240 465 295 425 312Z" fill="var(--white)"/><path d="M0 318H600V400H0Z" fill="var(--black)"/><path d="M195 320V205" stroke="var(--clay)" stroke-width="7"/><g transform="translate(195 165) scale(1.5)" fill="var(--clay)">${horse}</g>`,
        `<path d="M0 0H600V400H0Z" fill="var(--clay)"/><circle cx="455" cy="105" r="58" fill="var(--white)"/>${Array.from({ length: 16 }, (_, i) => `<path d="M455 32V8" stroke="var(--white)" stroke-width="7" stroke-linecap="round" transform="rotate(${i * 22.5} 455 105)"/>`).join("")}<path d="M0 325C150 290 380 300 600 330V400H0Z" fill="var(--black)"/><g transform="translate(290 245) scale(2.1)" fill="var(--black)">${horse}</g><path d="M0 0H95C60 90 110 200 70 400H0Z" fill="#2a1a12"/>`,
      ];
      const show = (n) => { btns.forEach((b, i) => b.setAttribute("aria-pressed", i === n)); el.querySelector(".reply").textContent = cave[n][1]; scene.innerHTML = `<svg viewBox="0 0 600 400" role="img" aria-label="${cave[n][0]}">${views[n]}</svg>`; };
      btns.forEach((b, i) => b.addEventListener("click", () => show(i))); show(0);
    },
  },
};
