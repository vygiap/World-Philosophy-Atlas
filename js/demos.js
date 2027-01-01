// Ba trò thử nhỏ, mỗi trò minh hoạ một ý của triết gia.
import { scene as image } from "./scenes.js";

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
      const views = ["cave1", "cave2", "plato"];
      scene.innerHTML = views.map((v) => `<div>${image(v, false, "(max-width: 860px) 100vw, 60vw")}</div>`).join("");
      const show = (n) => { btns.forEach((b, i) => b.setAttribute("aria-pressed", i === n)); el.querySelector(".reply").textContent = cave[n][1]; [...scene.children].forEach((d, i) => d.classList.toggle("on", i === n)); };
      btns.forEach((b, i) => b.addEventListener("click", () => show(i))); show(0);
    },
  },
};
