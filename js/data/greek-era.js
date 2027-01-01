// Ghép nội dung Hy Lạp cổ đại thành một thời kỳ. greek.js ghi năm TCN bằng số dương, ở đây đổi sang số âm.
import { philosophers, links, events, stuff } from "./greek.js";
import { depth, origins } from "./greek-depth.js";

const people = philosophers.map((p) => {
  const d = depth[p.id];
  return { ...p, native: p.greek, lang: "grc", born: -p.born, died: -p.died, depth: { ...d, ctx: { ...d.ctx, ev: d.ctx.ev.map(([y, t]) => [-y, t]) } } };
});

export const era = {
  id: "hy-lap", fresh: true, art: "greek", scene: "hero", title: "Hy Lạp cổ đại",
  lede: "Thế giới làm từ gì, và ta nên sống thế nào? Trong khoảng ba thế kỷ, tám con người này đặt ra những câu hỏi mà triết học phương Tây còn theo đuổi tới nay.",
  people, links, min: -630, max: -318,
  events: events.map((e) => ({ ...e, y: -e.y })),
  origins: { h: "Vì sao là ở đây, vào lúc này?", p: "Không có một nguyên nhân duy nhất. Dưới đây là sáu điều kiện hay được nhắc tới, kèm lý do để dè dặt với từng điều.", items: origins },
  explorer: { h: "Thế giới làm từ gì?", p: "Trước Socrates, đây là câu hỏi lớn nhất. Chọn một câu trả lời để nghe lý lẽ.", items: stuff },
  turns: { as: "walk", h: "Ba bước ngoặt", items: [
    [["thales", "heraclitus", "parmenides", "democritus"], "Từ thần thoại sang lý lẽ", "Các nhà tư tưởng đầu tiên tìm lời giải thích ngay trong tự nhiên. Họ đưa ra lý lẽ, và người sau có thể phản bác người trước."],
    [["socrates"], "Từ bầu trời sang con người", "Socrates dồn câu hỏi vào đời sống: can đảm, công bằng, điều tốt là gì? Triết học trở thành việc xem xét chính mình."],
    [["plato", "aristotle"], "Từ câu hỏi thành hệ thống", "Plato và Aristotle mở trường học, nối tri thức, đạo đức, chính trị và tự nhiên thành những hệ thống lớn. Triết học Trung cổ sẽ xây trên nền này."],
  ] },
  sel: "plato",
  // Vị trí trên sơ đồ: [dọc theo thời gian, lệch ngang], đều từ 0 đến 1
  spot: { thales: [0, .5], pythagoras: [.15, .12], heraclitus: [.3, .5], parmenides: [.46, .88], socrates: [.6, .08], democritus: [.68, .92], plato: [.82, .4], aristotle: [1, .72] },
  lone: { thales: "Không có mối nối trực tiếp nào tới những người còn lại mà nguồn nêu rõ. Ảnh hưởng của ông nằm ở cách đặt câu hỏi, qua các triết gia Miletus đi sau." },
};
