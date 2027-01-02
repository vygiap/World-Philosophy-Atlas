// Các trò thử nhỏ, mỗi trò minh hoạ một ý của triết gia.
import { scene as image } from "./scenes.js";

let audio;
function pluck(freq) {
  audio ??= new AudioContext();
  if (audio.state !== "running") audio.resume(); // Safari tạm dừng âm thanh khi rời trang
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
// Trò xếp loại: từng món một, chọn ngăn, rồi nghe triết gia trả lời.
// bins: tên các ngăn. items: [món, ngăn theo triết gia, lời giải thích]
function sorter({ h, p, bins, items, end }) {
  return {
    html: `<div><h2>${h}</h2><p>${p}</p></div><div class="sorter"><p class="verdict" aria-live="polite"></p><div class="ask">${bins.map((b) => `<button>${b}</button>`).join("")}</div><p class="about" aria-live="polite"></p><p><button class="btn go" hidden>Món tiếp theo</button></p></div>`,
    run(el) {
      let n = 0, same = 0;
      const btns = [...el.querySelectorAll(".ask button")], go = el.querySelector(".go"), title = el.querySelector(".verdict"), about = el.querySelector(".about"), ask = el.querySelector(".ask");
      const show = () => { ask.hidden = false; title.textContent = items[n][0]; about.textContent = `${n + 1} trong ${items.length}. Bạn xếp vào đâu?`; btns.forEach((b) => { b.disabled = false; b.removeAttribute("aria-pressed"); }); go.hidden = true; };
      btns.forEach((b, i) => b.addEventListener("click", () => {
        const [, want, say] = items[n];
        if (i === want) same++;
        b.setAttribute("aria-pressed", true); btns.forEach((x) => { x.disabled = true; });
        about.textContent = `${i === want ? "Cùng ý." : `Triết gia xếp khác: ${bins[want].toLowerCase()}.`} ${say}`;
        go.hidden = false; go.textContent = n + 1 < items.length ? "Tiếp theo" : "Xem kết quả"; go.focus({ preventScroll: true });
      }));
      go.addEventListener("click", () => {
        if (++n < items.length) { show(); btns[0].focus({ preventScroll: true }); return; }
        if (n === items.length) { ask.hidden = true; title.textContent = `Bạn nghĩ giống triết gia ${same} trên ${items.length} lần`; about.textContent = end; go.textContent = "Làm lại"; return; }
        n = same = 0; show(); btns[0].focus({ preventScroll: true });
      });
      show();
    },
  };
}

const heights = [
  [20, "Đêm nay, trong lều", "Một lá thư xấu, một viên tướng vô ơn, bài diễn văn ngày mai. Ở cỡ này, mọi thứ đều lớn."],
  [45, "Cả doanh trại", "Hàng trăm căn lều. Trong mỗi lều có một người cũng đang lo chuyện của mình."],
  [70, "Một góc của trái đất", "Ông viết: châu Á, châu Âu chỉ là những góc của vũ trụ, mọi đại dương chỉ là một giọt nước."],
  [90, "Một điểm sáng", "Cả thời đại của bạn nằm trong chấm này. Những người từng nổi tiếng nhất cũng ở trong đó."],
  [101, "Giờ thì quay về", "Nhìn từ đây, danh vọng không còn đáng giữ. Nhưng việc trước mắt vẫn ở đó, và vẫn cần làm cho đúng."],
];
const senses = [["Tắt thị giác", "e", "Không còn gì để nhìn. Bạn vẫn biết rằng mình có."], ["Tắt thính giác", "s", "Im lặng hoàn toàn. Bạn vẫn biết rằng mình có."], ["Tắt xúc giác", "b", "Không biết tay chân mình ở đâu, thậm chí không biết mình có tay chân. Còn lại gì?"]];
const greats = [
  ["Hòn đảo", "hòn đảo", false, "Gaunilo nói: nếu lý lẽ đúng thì hòn đảo này phải có thật. Mà rõ ràng là không. Người bênh Anselm đáp: đảo nào cũng thêm được một bãi biển, một cây dừa, nên “hòn đảo lớn nhất có thể nghĩ ra” không có nghĩa."],
  ["Số tự nhiên", "số tự nhiên", false, "Lúc nào cũng cộng thêm một được. Không có số nào là lớn nhất, nên bước đầu tiên đã hỏng. Có những điều nói thành lời được mà không thể nghĩ ra."],
  ["Chính điều lớn nhất", "điều", true, "Anselm cho rằng chỉ ở đây lý lẽ mới chạy trọn vẹn, vì nó không thiếu bất cứ điều tốt nào. Kant thì không chịu bước ba: “có thật” không làm cho khái niệm lớn thêm chút nào."],
];
const weights = [
  ["Mật ong ngọt", "Nó ngọt với hầu hết mọi người."], ["Mật ong không hẳn là ngọt", "Với người đang ốm, nó có thể đắng. Ai bảo người khoẻ cảm nhận đúng hơn?"],
  ["Nhưng người khoẻ thì bình thường", "Cảm nhận của số đông đáng tin hơn."], ["Bình thường so với ai?", "Người ốm cũng đang ở trạng thái tự nhiên của người ốm. Lấy số đông làm chuẩn thì phải chứng minh cái chuẩn ấy trước."],
];
export const demos = {
  mohist: sorter({
    h: "Có lợi cho mọi người không?", p: "Mặc Tử xét mọi việc bằng một câu hỏi: nó làm cho dân no hơn, ấm hơn, yên hơn không? Bạn thử cầm cái thước ấy.",
    bins: ["Nên làm", "Nên bỏ"],
    items: [["Đắp thành để nước nhỏ khỏi bị đánh", 0, "Ông chống đánh nước khác, nhưng rất ủng hộ việc giữ nước. Học trò ông là những kỹ sư giữ thành."], ["Đúc chuông lớn, nuôi dàn nhạc cho cung đình", 1, "Chuông làm vui tai vua, nhưng tiền lấy từ thóc gạo của dân. Tuân Tử sẽ cãi: không có nhạc, người ta không biết cùng vui với nhau."], ["Chôn cha mẹ với quan tài dày, vàng ngọc và ba năm để tang", 1, "Của cải nằm dưới đất, người sống thì kiệt sức. Nhà Nho coi lời này là bất hiếu."], ["Chọn một bác nông dân giỏi làm quan", 0, "Có tài thì cất lên, không kể nhà cao hay thấp. Đây là một trong mười chủ trương của ông."], ["Đánh nước láng giềng để lấy thêm đất trồng", 1, "Người chết và ruộng bỏ hoang luôn nhiều hơn đất giành được. Và đó vẫn là ăn cướp."]],
    end: "Cái thước rất công bằng và hơi khô. Chỗ khó là những thứ quý mà không đong được bằng no, ấm, yên.",
  }),
  sprouts: sorter({
    h: "Mầm nào đang nhú?", p: "Mạnh Tử kể ra bốn mầm có sẵn trong lòng. Với mỗi cảnh, hãy gọi tên cái mầm vừa động đậy.",
    bins: ["Thương xót", "Hổ thẹn", "Nhường nhịn", "Biết phải trái"],
    items: [["Thấy con chim non rơi khỏi tổ, bạn chùn bước", 0, "Mầm của nhân. Nó tới trước khi bạn kịp nghĩ mình nên làm gì."], ["Nhận lời khen cho việc người khác làm, bạn thấy nóng mặt", 1, "Mầm của nghĩa. Ông nói người ăn mày sắp chết đói cũng không nhận bát cơm bị ném cho."], ["Còn một miếng bánh, bạn tự nhiên nhìn sang người bên cạnh", 2, "Mầm của lễ. Trước khi thành khuôn phép, lễ là cái nhìn ấy."], ["Nghe một chuyện kể, bạn biết ngay là có ai đó bị xử oan", 3, "Mầm của trí. Trí ở đây không phải là giỏi tính toán, mà là nhận ra điều đúng sai."], ["Bạn nói dối mẹ, rồi cả tối không ngủ được", 1, "Lòng hổ thẹn. Với Mạnh Tử, khó chịu như thế là một tin tốt: cái mầm còn sống."]],
    end: "Có mầm chưa phải là có cây. Ông ví người nóng vội với anh nông dân kéo lúa lên cho mau lớn, rồi lúa héo hết.",
  }),
  monkeys: {
    html: `<div><h2>Sáng ba, chiều bốn</h2><p>Người nuôi khỉ chỉ còn bảy hạt dẻ một ngày cho mỗi con. Hãy đề nghị với bầy khỉ.</p><div class="ask"><button aria-pressed="false">Sáng ba hạt, chiều bốn hạt</button><button aria-pressed="false">Sáng bốn hạt, chiều ba hạt</button></div></div><div class="apes"><div class="row7"></div><p class="verdict" aria-live="polite">Bầy khỉ đang chờ.</p><p class="about" aria-live="polite">Chuyện kể trong thiên “Tề vật luận” của sách Trang Tử.</p></div>`,
    run(el) {
      const btns = [...el.querySelectorAll("button")], row = el.querySelector(".row7"), nut = `<svg viewBox="0 0 30 30" aria-hidden="true"><path d="M15 2C22 7 28 12 27 19C26 26 20 28 15 28S4 26 3 19C2 12 8 7 15 2Z" fill="#a8582a"/><path d="M4 21Q15 15 26 21C24 27 19 28 15 28S6 27 4 21Z" fill="#e6c48c"/></svg>`;
      const show = (n) => { row.innerHTML = `<span>Sáng ${nut.repeat(n)}</span><span>Chiều ${nut.repeat(7 - n)}</span>`; };
      const say = [["Bầy khỉ nổi giận!", "Ba hạt buổi sáng thì ít quá. Thử đề nghị cách kia xem."], ["Bầy khỉ vui mừng!", "Vẫn là bảy hạt. Tên gọi và con số không hề thiệt, chỉ có vui và giận là đổi. Trang Tử nói người khôn đi được cả hai lối: không cãi với khỉ, cũng không quên rằng tổng là bảy."]];
      btns.forEach((b, i) => b.addEventListener("click", () => { btns.forEach((x) => x.setAttribute("aria-pressed", x === b)); show(3 + i); el.querySelector(".verdict").textContent = say[i][0]; el.querySelector(".about").textContent = say[i][1]; }));
      show(3);
    },
  },
  handles: sorter({
    h: "Bạn ngồi trên ngai", p: "Mỗi tình huống đòi bạn thưởng hoặc phạt. Hàn Phi đứng sau lưng, và ông không quan tâm bạn có tốt bụng hay không.",
    bins: ["Thưởng", "Phạt"],
    items: [["Viên quan hứa xây mười dặm đê, và xây đúng mười dặm", 0, "Lời khớp với việc. Thưởng ngay, và thưởng đúng mức đã nói trước."], ["Viên quan hứa năm dặm, rồi xây được tám dặm", 1, "Nghe lạ, nhưng ông phạt cả người làm hơn lời. Hại của lời không khớp việc lớn hơn lợi của ba dặm đê."], ["Vua ngủ quên, quan giữ mũ thấy lạnh nên đắp áo cho vua", 1, "Chuyện của Chiêu hầu nước Hàn. Vua phạt người giữ áo vì bỏ việc, và phạt cả người giữ mũ vì làm việc không phải của mình."], ["Viên quan được dân yêu vì tự ý mở kho phát gạo", 1, "Ông ta đang cầm cái cán thưởng của bạn. Dân sẽ nhớ ơn ông ta, không nhớ bạn."], ["Người lính xuất thân nô lệ lập công lớn", 0, "Luật không nể người sang. Thưởng theo công, không theo dòng dõi."]],
    end: "Bộ máy chạy rất êm. Giờ hãy thử ngồi vào chỗ viên quan đắp áo, và hỏi lần sau mình có còn đắp nữa không.",
  }),
  games: sorter({
    h: "Đang chơi trò gì?", p: "Cùng là lời nói, nhưng việc nó làm thì khác. Với mỗi câu, hãy nghĩ xem nó đang làm gì, đừng chỉ xem nó nói về gì.",
    bins: ["Mô tả", "Làm một việc", "Chạm vào nhau"],
    items: [["Nước sôi ở 100 độ, ở ngang mực nước biển", 0, "Câu này vẽ một sự việc và có thể đúng hoặc sai. Cuốn sách đầu của Wittgenstein nghĩ rằng mọi câu có nghĩa đều như vậy."], ["Tôi hứa mai sẽ tới", 1, "Câu này không mô tả lời hứa. Nói ra chính là hứa. Hỏi nó đúng hay sai thì hơi lạ."], ["Trời hôm nay đẹp nhỉ!", 2, "Người kia cũng thấy trời. Câu này chẳng báo tin gì, nó mở cửa cho hai người nói chuyện."], ["Tấm ván!", 1, "Người thợ xây gọi, người phụ đưa ván tới. Wittgenstein mở đầu cuốn sách sau của mình bằng một trò chơi ngôn ngữ nhỏ như thế."], ["Ui da!", 2, "Kêu đau không phải là báo cáo về một vật bên trong. Nó thay cho tiếng khóc, và gọi người khác tới."]],
    end: "Nhiều câu xếp vào đâu cũng có lý, tuỳ lúc nói. Đó chính là điều ông muốn nói: nghĩa sống trong hoàn cảnh.",
  }),
  veil: sorter({
    h: "Sau tấm màn", p: "Bạn sắp sinh ra lại trong một xã hội, chưa biết mình sẽ là ai. Luật nào bạn dám ký?",
    bins: ["Dám ký", "Không dám ký"],
    items: [["Chỉ con nhà có tiền được học đại học", 1, "Bạn có thể sinh vào nhà không có tiền. Cơ hội phải mở thật sự cho mọi người."], ["Bác sĩ được trả cao hơn, nhờ vậy vùng nghèo cũng có đủ bác sĩ", 0, "Chênh lệch này làm người ở đáy khá lên. Rawls cho phép, miễn là nó đúng là có tác dụng đó."], ["Cấm một tôn giáo nhỏ để đa số được yên lòng", 1, "Bạn có thể là người theo tôn giáo ấy. Tự do cơ bản không đem đổi lấy sự dễ chịu của số đông."], ["Mọi người có thu nhập bằng hệt nhau, dù vì thế ai cũng nghèo đi", 1, "Chỗ này gây cãi. Theo Rawls, từ chối một chênh lệch có lợi cho chính người nghèo nhất thì không hợp lý. Có người vẫn chọn ký, vì họ quý sự ngang hàng hơn tiền."], ["Ai cũng được chữa bệnh, kể cả người không đóng góp được", 0, "Bạn có thể sinh ra với một căn bệnh. Rawls nói ít về chuyện này, những người đi sau ông bổ sung."]],
    end: "Bạn vừa nghĩ về công bằng mà không cần biết ai tốt ai xấu. Chỉ cần không biết mình sẽ là ai.",
  }),
  harm: sorter({
    h: "Có được cấm không?", p: "Theo Mill, chỉ được ép buộc ai đó khi họ gây hại cho người khác. Bạn thử làm người ra luật.",
    bins: ["Được can thiệp", "Chỉ được khuyên"],
    items: [["Một người uống rượu say mỗi tối ở nhà mình", 1, "Họ hại mình, và ta có thể buồn, khuyên, tránh xa. Nhưng Mill không cho phép cấm."], ["Một người lính canh uống say trong phiên gác", 0, "Cùng là say, nhưng lần này họ bỏ một bổn phận rõ ràng với người khác. Ví dụ này của chính Mill."], ["Một cuốn sách xúc phạm điều nhiều người coi là thiêng liêng", 1, "Bị xúc phạm khác với bị hại. Nếu cấm điều làm số đông khó chịu thì chẳng còn ai được nghĩ khác."], ["Người kia sắp bước lên cây cầu sắp gãy mà không biết", 0, "Giữ tay họ lại để báo là đúng, vì họ không hề muốn rơi xuống sông. Nhưng nếu họ đã biết rõ mà vẫn muốn đi, Mill nói ta phải để họ đi."], ["Một người muốn tự bán mình làm nô lệ", 0, "Mill cho rằng không được. Dùng tự do để xoá bỏ tự do thì đã phá chính nguyên tắc. Nhiều người thấy đây là chỗ học thuyết của ông căng nhất."]],
    end: "Nguyên tắc nghe rất gọn. Chỗ khó là quyết định điều gì được tính là hại.",
  }),
  recur: sorter({
    h: "Đạo đức của ai?", p: "Nietzsche cho rằng cùng một việc có thể được gọi bằng hai cái tên, tuỳ người nói mạnh hay yếu, vui hay oán. Mỗi câu dưới đây nghe giống giọng nào?",
    bins: ["Giọng người cao quý", "Giọng người oán hận"],
    items: [["Ta vui và ta khoẻ, nên ta gọi đời là tốt", 0, "Bắt đầu từ chính mình, nói vâng trước. Chữ “xấu” chỉ là ý nghĩ tới sau."], ["Họ ác, vậy chúng ta, những người không như họ, là tốt", 1, "Ở đây kẻ thù được nghĩ ra trước, rồi mình mới tốt nhờ khác với nó. Ông gọi đó là đạo đức nói không."], ["Nho còn xanh lắm, tôi đâu có thèm", 1, "Không với tới thì chê. Truyện ngụ ngôn của Aesop gói gọn cả cơ chế oán hận."], ["Tôi quên kẻ đã hại tôi, vì tôi còn việc để làm", 0, "Với ông, quên được là một sức mạnh. Người oán hận thì nhớ mãi, vì họ không có lối nào khác để hành động."], ["Tôi tha thứ cho anh, vì tôi không làm gì được anh", 1, "Ông không chống sự tha thứ. Ông chống việc gọi sự bất lực bằng một cái tên đẹp."]],
    end: "Đừng vội xếp người khác vào hai hộp này. Ông muốn ta nghe thấy cả hai giọng trong chính mình.",
  }),
  induct: sorter({
    h: "Logic hay thói quen?", p: "Hume chia mọi điều ta biết làm hai loại. Có loại mà nói ngược lại là tự mâu thuẫn. Có loại mà nói ngược lại vẫn tưởng tượng được.",
    bins: ["Ngược lại là mâu thuẫn", "Ngược lại vẫn tưởng tượng được"],
    items: [["Ba góc của một tam giác phẳng cộng lại bằng hai góc vuông", 0, "Hume gọi đó là quan hệ giữa các ý niệm. Chỉ cần nghĩ là biết, không cần đi đo."], ["Ngày mai mặt trời sẽ mọc", 1, "Câu “ngày mai mặt trời không mọc” khó tin, nhưng không mâu thuẫn. Ta tin vào nó nhờ thói quen."], ["Lửa nóng", 1, "Không ai biết lửa nóng trước khi chạm vào hoặc được kể. Ông nói Adam vừa được tạo ra thì cũng không đoán nổi nước làm ngạt thở."], ["Người độc thân là người chưa có vợ hay chồng", 0, "Điều này đúng nhờ nghĩa của từ. Nó không cho ta biết gì thêm về thế giới."], ["Thả tay ra thì viên đá rơi", 1, "Bạn đã thấy nghìn lần. Nhưng lần thứ một nghìn lẻ một thì điều gì bảo đảm? Hume đáp: không lý lẽ nào, chỉ có thói quen rất mạnh."]],
    end: "Gần như mọi điều quan trọng trong đời sống nằm ở loại thứ hai. Đó là lý do Hume khiêm tốn, và cũng là lý do ông thoải mái.",
  }),
  maxim: sorter({
    h: "Nếu ai cũng làm như vậy?", p: "Kant đề nghị một phép thử: nói nguyên tắc của bạn ra, rồi tưởng tượng nó thành luật cho tất cả. Nó còn đứng được không?",
    bins: ["Đứng được", "Tự sụp đổ"],
    items: [["Khi cần tiền, tôi hứa sẽ trả dù biết mình không trả được", 1, "Nếu ai cũng hứa như vậy, không ai tin lời hứa nữa, và chính lời hứa của bạn cũng vô dụng. Đây là ví dụ của Kant."], ["Tôi giữ lời, kể cả khi bất lợi", 0, "Ai cũng làm thế thì lời hứa càng có giá trị. Nguyên tắc này tự nuôi được mình."], ["Tôi chen hàng khi vội", 1, "Nếu ai vội cũng chen thì không còn hàng để mà chen. Bạn đang cần người khác làm khác mình."], ["Tôi không bao giờ giúp ai, và cũng không xin ai giúp", 1, "Kant nói một thế giới như thế vẫn có thể tồn tại. Nhưng bạn không thể thật lòng muốn nó, vì sẽ có lúc bạn cần người khác."], ["Tôi dậy lúc sáu giờ để tập thể dục", 0, "Ai cũng làm thế thì cũng chẳng sao. Phép thử này chỉ cho biết điều gì được phép, không biến mọi thói quen thành bổn phận."]],
    end: "Phép thử không hỏi hậu quả có tốt không. Nó hỏi: bạn có đang tự cho mình một ngoại lệ không?",
  }),
  idols: sorter({
    h: "Ngẫu tượng nào đang lừa bạn?", p: "Bốn kiểu sai lầm Bacon chỉ ra vẫn còn nguyên trong đời sống hôm nay. Thử gọi tên chúng.",
    bins: ["Bộ lạc", "Hang động", "Chợ búa", "Nhà hát"],
    items: [["Thấy mặt người trong đám mây", 0, "Trí óc loài người thích tìm hình quen thuộc, kể cả ở chỗ không có. Ai cũng vậy."], ["Bác sĩ nhìn đâu cũng thấy bệnh, luật sư nhìn đâu cũng thấy kiện tụng", 1, "Mỗi người ngồi trong cái hang riêng, xây bằng nghề nghiệp và thói quen của mình."], ["Cãi nhau cả buổi về “thành công”, hoá ra mỗi người hiểu một kiểu", 2, "Từ ngữ sinh ra nơi chợ búa để dùng cho nhanh, không phải để chính xác."], ["Tin một học thuyết vì nó giải thích được mọi chuyện trên đời", 3, "Như một vở kịch hay, nó gọn gàng hơn đời thật. Chính sự trọn vẹn ấy đáng ngờ."], ["Nhớ lần điềm báo đúng, quên những lần nó sai", 0, "Bacon kể chuyện người ta treo tranh những thuỷ thủ sống sót nhờ cầu nguyện. Có người hỏi: thế tranh những người đã cầu nguyện mà vẫn chết đuối đâu?"]],
    end: "Ngẫu tượng thì không bỏ hết được. Nhưng gọi được tên nó, bạn đã bớt tin nó một chút.",
  }),
  doubt: sorter({
    h: "Cái gì sống sót qua nghi ngờ?", p: "Giả sử có một kẻ rất mạnh và xảo quyệt đang cố lừa bạn về mọi thứ. Niềm tin nào đổ, niềm tin nào còn đứng?",
    bins: ["Đổ", "Còn đứng"],
    items: [["Tôi đang cầm điện thoại hoặc ngồi trước màn hình", 0, "Trong mơ bạn cũng từng tin chắc như thế. Cảm giác không tự chứng minh được."], ["Thế giới đã có từ trước khi tôi sinh ra", 0, "Kẻ lừa dối có thể vừa tạo ra bạn năm phút trước, kèm đủ ký ức."], ["Hai cộng ba bằng năm", 0, "Khó tin nhưng đúng vậy: Descartes cho rằng kẻ ấy có thể làm bạn sai mỗi lần cộng. Sau này ông mới lấy lại toán học."], ["Tôi có hai bàn tay", 0, "Bàn tay cũng là thứ ta biết qua giác quan. Ba thế kỷ sau, G. E. Moore giơ hai tay lên và cãi lại điều này."], ["Tôi đang nghi ngờ, vậy có tôi", 1, "Muốn bị lừa thì phải có mặt. Càng nghi ngờ càng chắc. Đây là chỗ ông dừng lại và bắt đầu xây."]],
    end: "Descartes không khuyên ta sống trong nghi ngờ. Ông nói việc này mỗi người nên làm một lần trong đời.",
  }),
  prince: sorter({
    h: "Bạn sẽ là quân vương kiểu nào?", p: "Bạn vừa nắm quyền ở một thành phố nhỏ. Thử chọn, rồi xem Machiavelli nghĩ gì.",
    bins: ["Làm cho dân yêu", "Chấp nhận bị sợ"],
    items: [["Kho lương đầy, bạn tính phát quà thật hậu", 1, "Hào phóng mãi thì hết tiền, rồi phải tăng thuế và bị ghét. Thà chịu tiếng keo kiệt từ đầu."], ["Một viên tướng cướp bóc dân lành", 1, "Trừng phạt vài người cho đúng thì nhân từ hơn là để cả vùng rối loạn vì mềm lòng."], ["Bạn có cơ hội lấy đất của dân để trả nợ", 0, "Đừng bao giờ. Bị sợ thì được, bị ghét thì không. Mà đụng tới tài sản của dân là bị ghét."], ["Kẻ thù bao vây, bạn có hai lựa chọn: xây thành cao hoặc lo cho dân ấm no", 0, "Pháo đài tốt nhất là không bị dân ghét. Thành cao không cứu được người mà dân đã bỏ."]],
    end: "Ông viết: được vừa yêu vừa sợ là tốt nhất, nhưng khó có cả hai. Nếu phải chọn thì bị sợ an toàn hơn, miễn là đừng bị ghét.",
  }),
  custom: sorter({
    h: "Tự nhiên hay phong tục?", p: "Montaigne ngờ rằng nhiều điều ta gọi là “tự nhiên” chỉ là thói quen của nơi mình sinh ra. Bạn thử phân loại.",
    bins: ["Bản tính con người", "Phong tục"],
    items: [["Mặc màu đen khi có tang", 1, "Nhiều nơi ở châu Á mặc màu trắng. Người La Mã cổ thì mặc màu sẫm. Nỗi buồn là chung, màu sắc thì không."], ["Ghê tởm khi nghĩ tới món ăn của một dân tộc khác", 1, "Trẻ em học cách thấy ghê từ người lớn quanh mình. Cảm giác rất thật, nhưng nguồn gốc là phong tục."], ["Khổ sở khi thấy người khác bị hành hạ", 0, "Montaigne nghiêng về bản tính, và lấy lòng ghét tàn ác làm chỗ đứng chắc nhất của mình. Nhưng chính ông cũng kể rằng người ta có thể quen với nó."], ["Nghĩ rằng đàn bà kém hơn đàn ông", 1, "Ông viết rằng nam và nữ đúc cùng một khuôn. Trừ giáo dục và thói quen thì khác biệt không lớn."]],
    end: "Ông không bảo phải bỏ hết phong tục. Ông chỉ muốn ta biết cái nào là cái nào.",
  }),
  retro: {
    html: `<div><h2>Vì sao Hoả tinh đi lùi?</h2><p>Kéo thanh trượt để thời gian trôi. Đường kẻ là hướng mắt ta nhìn Hoả tinh. Khung bên phải là nền sao, nơi Hoả tinh để lại vệt đường đi. Khi trái đất vượt qua ở vòng trong, vệt ấy đổi chiều.</p><input type="range" min="0" max="300" value="110" aria-label="Thời gian"><div class="ends"><span>Trước</span><span>Sau</span></div><p class="verdict" aria-live="polite"></p><p class="about"></p></div>
      <svg viewBox="-10 0 620 460" role="img" aria-label="Sơ đồ mặt trời, trái đất và Hoả tinh, bên cạnh là đường đi của Hoả tinh trên nền sao"><rect x="462" y="34" width="138" height="406" fill="var(--soft)"/><text x="531" y="22" text-anchor="middle" fill="var(--slip)">Nền sao</text><g fill="var(--slip)" opacity=".7">${Array.from({ length: 26 }, (_, i) => `<circle cx="${(470 + (i * .7549 % 1) * 122).toFixed()}" cy="${(46 + (i * .5698 % 1) * 382).toFixed()}" r="${1.4 + i % 3 * .5}"/>`).join("")}</g>
      <circle cx="170" cy="230" r="110" fill="none" stroke="var(--line)" stroke-width="2"/><circle cx="170" cy="230" r="172" fill="none" stroke="var(--line)" stroke-width="2"/><circle cx="170" cy="230" r="26" fill="var(--fig)"/><text x="170" y="282" text-anchor="middle" fill="var(--slip)">Mặt trời</text>
      <path class="trail" fill="none" stroke="var(--fig)" stroke-width="4" stroke-linecap="round"/><path class="ray" stroke="var(--slip)" stroke-width="2" stroke-dasharray="6 6"/><circle class="e" r="13" fill="#7fb4d8"/><circle class="m" r="10" fill="#e0603a"/><circle class="p" r="9" fill="#e0603a" stroke="var(--slip)" stroke-width="3"/></svg>`,
    run(el) {
      const input = el.querySelector("input"), q = (s) => el.querySelector(s);
      // Các ngôi sao ở xa vô cùng, nên chỗ của Hoả tinh trên nền sao chỉ tuỳ vào hướng nhìn.
      // Chiều ngang của khung là thời gian, chiều dọc là hướng nhìn.
      const at = (d) => {
        const a = (d - 150) / 365.25 * 2 * Math.PI, b = (d - 150) / 687 * 2 * Math.PI;
        const ex = 170 + 110 * Math.cos(a), ey = 230 - 110 * Math.sin(a), mx = 170 + 172 * Math.cos(b), my = 230 - 172 * Math.sin(b);
        return { ex, ey, mx, my, px: 476 + d / 300 * 110, py: 237 + Math.atan2(my - ey, mx - ex) * 250 };
      };
      const show = () => {
        const d = +input.value, c = at(d), v = at(d + 1).py - c.py, back = v > 0.2, still = Math.abs(v) <= 0.2;
        for (const [k, x, y] of [[".e", c.ex, c.ey], [".m", c.mx, c.my], [".p", c.px, c.py]]) { q(k).setAttribute("cx", x); q(k).setAttribute("cy", y); }
        const dx = c.mx - c.ex, dy = c.my - c.ey, far = Math.min((450 - c.ex) / dx, dy ? ((dy > 0 ? 450 : 10) - c.ey) / dy : Infinity);
        q(".ray").setAttribute("d", `M${c.ex} ${c.ey}L${c.ex + dx * far} ${c.ey + dy * far}`);
        q(".trail").setAttribute("d", Array.from({ length: Math.floor(d / 3) + 1 }, (_, i) => { const s = at(i * 3); return `${i ? "L" : "M"}${s.px.toFixed(1)} ${s.py.toFixed(1)}`; }).join("") + `L${c.px} ${c.py}`);
        q(".verdict").textContent = still ? "Hoả tinh như dừng lại" : back ? "Hoả tinh đi lùi" : "Hoả tinh đi tới";
        q(".about").textContent = back ? "Hoả tinh vẫn đi đều một chiều. Chính chúng ta đang vượt qua nó." : still ? "Hướng nhìn của ta vừa đổi chiều." : "Trên nền sao, nó tiến dần về một phía.";
      };
      input.addEventListener("input", show); show();
    },
  },
  flying: {
    html: `<div><h2>Thử làm người bay</h2><p>Hãy tưởng tượng bạn lơ lửng trong khoảng không. Tắt dần từng giác quan, rồi xem còn lại gì.</p><div class="ask">${senses.map(([t], i) => `<button data-i="${i}" aria-pressed="false">${t}</button>`).join("")}</div><p class="about" style="min-height:6rem" aria-live="polite">Bạn đang thấy, đang nghe, đang cảm nhận thân thể mình.</p></div>
      <div class="fly"><svg viewBox="0 0 500 380" aria-hidden="true"><defs><radialGradient id="fg"><stop offset="0" stop-color="var(--fig)"/><stop offset="1" stop-color="var(--fig)" stop-opacity="0"/></radialGradient></defs><circle cx="250" cy="180" r="170" fill="url(#fg)" opacity=".35"/>
      <g class="b"><path d="M250 118C214 118 200 150 204 196C206 236 190 290 176 340H212L246 244H254L288 340H324C310 290 294 236 296 196C300 150 286 118 250 118Z" fill="var(--slip)"/><path d="M210 136C170 130 120 104 84 74M290 136C330 130 380 104 416 74" stroke="var(--slip)" stroke-width="24" stroke-linecap="round" fill="none"/><circle cx="250" cy="76" r="38" fill="var(--slip)"/></g>
      <g class="e"><path d="M226 74q9 -9 18 0M256 74q9 -9 18 0" stroke="var(--bg)" stroke-width="5" fill="none" stroke-linecap="round"/></g><g class="s"><path d="M176 52q-14 24 0 48M158 40q-22 36 0 72M324 52q14 24 0 48M342 40q22 36 0 72" stroke="var(--fig)" stroke-width="5" fill="none" stroke-linecap="round"/></g>
      <circle cx="250" cy="180" r="16" fill="var(--fig)"/></svg></div>`,
    run(el) {
      const off = new Set(), about = el.querySelector(".about");
      el.querySelectorAll(".ask button").forEach((b) => b.addEventListener("click", () => {
        const i = +b.dataset.i, g = el.querySelector(`.fly .${senses[i][1]}`);
        off.has(i) ? off.delete(i) : off.add(i); b.setAttribute("aria-pressed", off.has(i)); g.style.opacity = off.has(i) ? 0.06 : 1;
        about.textContent = off.size === 3 ? "Không thấy, không nghe, không cảm nhận thân thể. Vậy mà vẫn có ai đó đang biết rằng mình có. Ibn Sina gọi đó là linh hồn. Bạn có đồng ý không, hay bạn nghĩ đến lúc này cũng chẳng còn ai?" : off.size ? senses[off.has(i) ? i : [...off][0]][2] : "Bạn đang thấy, đang nghe, đang cảm nhận thân thể mình.";
      }));
    },
  },
  greatest: {
    html: `<div><h2>Cho lý lẽ chạy thử</h2><p>Thay “điều lớn nhất có thể nghĩ ra” bằng thứ khác, rồi xem lý lẽ của Anselm còn đứng vững không.</p><div class="ask">${greats.map(([t]) => `<button aria-pressed="false">${t}</button>`).join("")}</div></div><div><ol class="steps"></ol><p class="verdict" aria-live="polite"></p><p class="about"></p></div>`,
    run(el) {
      const btns = [...el.querySelectorAll(".ask button")];
      const show = (n) => {
        const [, w, ok, say] = greats[n];
        btns.forEach((b, i) => b.setAttribute("aria-pressed", i === n));
        el.querySelector(".steps").innerHTML = [`Tôi nghĩ tới ${w} mà không thể nghĩ ra ${w} nào lớn hơn.`, `Vậy ${w} ấy có trong ý nghĩ của tôi.`, "Có cả ngoài đời thì lớn hơn chỉ có trong ý nghĩ.", `Vậy ${w} ấy phải có thật ngoài đời.`].map((t) => `<li>${t}</li>`).join("");
        el.querySelector(".verdict").textContent = ok ? "Anselm: lý lẽ chạy trọn" : "Có gì đó không ổn"; el.querySelector(".about").textContent = say;
      };
      btns.forEach((b, i) => b.addEventListener("click", () => show(i))); show(0);
    },
  },
  razor: sorter({
    h: "Cạo hay giữ?", p: "Mỗi lời giải thích có một phần thêm vào. Nếu bỏ phần ấy đi mà vẫn giải thích được như cũ, dao cạo bảo ta bỏ nó.",
    bins: ["Giữ lại", "Cạo bỏ"],
    items: [["Đèn tắt vì bóng cháy, và có một con ma muốn vậy", 1, "Bóng cháy đã đủ để đèn tắt. Con ma không giải thích thêm điều gì."], ["Quỹ đạo sao Thiên Vương bị lệch vì có một hành tinh chưa ai thấy", 0, "Thêm một hành tinh là cần thiết để giải thích độ lệch. Năm 1846 người ta tìm ra nó: sao Hải Vương."], ["Hai con ngựa giống nhau, và còn có tính ngựa chung nằm trong cả hai", 1, "Theo Ockham, chỉ cần hai con ngựa giống nhau và một khái niệm trong đầu ta. Plato thì sẽ giữ lại."], ["Bệnh lây vì có những sinh vật nhỏ không nhìn thấy được", 0, "Nghe như thêm thắt, nhưng thiếu chúng thì không hiểu vì sao rửa tay lại cứu người. Dao cạo không cấm những điều lạ, chỉ cấm những điều thừa."]],
    end: "Dao cạo không nói thế giới đơn giản. Nó chỉ hỏi: bạn thêm điều này vào để làm gì?",
  }),
  desires: sorter({
    h: "Bạn cần hay bạn muốn?", p: "Epicurus chia ham muốn làm ba loại. Loại đầu phải được đáp ứng. Loại giữa thì vui nếu có sẵn. Loại cuối không có điểm dừng.",
    bins: ["Tự nhiên và cần thiết", "Tự nhiên, không cần thiết", "Hão huyền"],
    items: [["Nước uống khi khát", 0, "Hết khát là hết khổ. Và nước thì dễ kiếm."], ["Một bữa tiệc thật sang", 1, "Ăn là tự nhiên, nhưng sơn hào hải vị chỉ làm niềm vui khác đi."], ["Bạn bè", 0, "Ông coi tình bạn là thứ quý nhất mà sự khôn ngoan đem lại cho một đời hạnh phúc."], ["Được cả nước biết tên", 2, "Nổi tiếng bao nhiêu thì đủ? Không có câu trả lời, nên không bao giờ yên."], ["Hiểu rằng không cần sợ cái chết", 0, "Tâm trí yên ổn cũng cần thiết như bánh mì."]],
    end: "Đây là cách xếp dựa trên các thư và châm ngôn của Epicurus. Chỗ bạn nghĩ khác ông có khi là chỗ đáng suy nghĩ nhất.",
  }),
  control: sorter({
    h: "Trong tay ta hay ngoài tay ta?", p: "Câu mở đầu của *Cẩm nang* chia mọi sự làm hai. Hãy thử xếp vài chuyện thường ngày.".replace(/\*(.+?)\*/, "<i>$1</i>"),
    bins: ["Tuỳ ở ta", "Không tuỳ ở ta"],
    items: [["Người khác nghĩ gì về bạn", 1, "Bạn có thể cư xử tốt. Họ nghĩ sao là việc của họ."], ["Cách bạn đáp lại một lời xúc phạm", 0, "Lời nói chỉ làm đau nếu bạn đồng ý rằng mình bị hại."], ["Sức khoẻ của bạn", 1, "Bạn có thể chăm sóc thân thể, nhưng không thể ra lệnh cho nó đừng ốm."], ["Kết quả buổi phỏng vấn ngày mai", 1, "Kết quả thì không. Nhưng chuẩn bị kỹ và nói thật thì có."], ["Điều bạn quyết tâm theo đuổi", 0, "Đó là prohairesis, năng lực lựa chọn. Ông nói ngay cả Zeus cũng không tước được nó."]],
    end: "Nhiều việc có cả hai mặt. Khi gặp chúng, Epictetus khuyên tách ra: phần tôi làm, và phần còn lại.",
  }),
  above: {
    html: `<div><h2>Nhìn từ trên cao</h2><p>Kéo thanh trượt để lùi ra xa dần, theo bài tập Marcus hay dùng.</p><input type="range" min="0" max="100" value="0" aria-label="Khoảng cách nhìn"><div class="ends"><span>Gần</span><span>Xa</span></div><p class="verdict" aria-live="polite"></p><p class="about" style="min-height:6rem"></p></div><div class="sky"><div>${image("marcus", false, "(max-width: 860px) 100vw, 60vw")}</div></div>`,
    run(el) {
      const input = el.querySelector("input"), pic = el.querySelector(".sky > div");
      const show = () => {
        const v = +input.value, [, t, say] = heights.find(([m]) => v < m);
        pic.style.transform = `scale(${3.2 * Math.pow(.003, v / 100)})`; pic.style.borderRadius = `${Math.min(50, v)}%`;
        el.querySelector(".verdict").textContent = t; el.querySelector(".about").textContent = say; input.setAttribute("aria-valuetext", t);
      };
      input.addEventListener("input", show); show();
    },
  },
  scales: {
    html: `<div><h2>Cán cân của người hoài nghi</h2><p>Mật ong có ngọt không? Mỗi lần có lý lẽ đặt lên một bên, người hoài nghi tìm một lý lẽ nặng ngang bên kia.</p><p class="verdict" aria-live="polite"></p><p class="about" style="min-height:5.4rem" aria-live="polite"></p><button class="btn go">Đặt lý lẽ đầu tiên</button></div>
      <svg viewBox="0 0 600 380" aria-hidden="true"><path d="M300 60V340M200 344H400" stroke="var(--fig)" stroke-width="12" stroke-linecap="round"/><g class="beam"><path d="M80 80H520" stroke="var(--fig)" stroke-width="12" stroke-linecap="round"/><circle cx="300" cy="80" r="16" fill="var(--slip)"/></g>${[80, 520].map((x, i) => `<g class="pan"><path d="M${x} 80L${x - 64} 210M${x} 80L${x + 64} 210" stroke="var(--slip)" stroke-width="3"/><path d="M${x - 76} 210H${x + 76}Q${x + 50} 250 ${x} 250Q${x - 50} 250 ${x - 76} 210Z" fill="var(--fig)"/>${[0, 1].map((k) => `<circle class="w" data-n="${k * 2 + i}" cx="${x - 24 + k * 48}" cy="188" r="22" fill="var(--slip)"/>`).join("")}</g>`).join("")}</svg>`,
    run(el) {
      let n = 0;
      const go = el.querySelector(".go"), beam = el.querySelector(".beam"), pans = [...el.querySelectorAll(".pan")];
      const show = () => {
        const tilt = n % 2 && n < weights.length ? -9 : 0, dy = 220 * Math.sin(tilt * Math.PI / 180);
        beam.style.transform = `rotate(${tilt}deg)`; pans[0].style.transform = `translateY(${-dy}px)`; pans[1].style.transform = `translateY(${dy}px)`;
        el.querySelectorAll(".w").forEach((c) => { c.style.opacity = c.dataset.n < n ? 1 : 0; });
        const done = n > weights.length;
        el.querySelector(".verdict").textContent = !n ? "Cân đang trống" : done ? "Cân đứng yên" : weights[n - 1][0];
        el.querySelector(".about").innerHTML = !n ? "Chưa có lý lẽ nào." : done ? "Ta có thể nói mật ong <i>có vẻ</i> ngọt. Còn bản chất nó ngọt hay không, người hoài nghi ngưng phán đoán, và thấy nhẹ người." : weights[n - 1][1];
        go.textContent = !n ? "Đặt lý lẽ đầu tiên" : done ? "Làm lại" : n === weights.length ? "Kết luận" : n % 2 ? "Tìm lý lẽ bên kia" : "Thêm lý lẽ bên này";
      };
      go.addEventListener("click", () => { n = n > weights.length ? 0 : n + 1; show(); });
      show();
    },
  },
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
