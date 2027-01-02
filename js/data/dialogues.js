/* Đối thoại Đông và Tây.
   Nhãn: met = đã gặp (có bằng chứng người này đọc hoặc nghe về người kia), maybe = còn tranh cãi, same = cùng câu hỏi (không có liên hệ nào được biết).
   pages: trang đối chiếu. a là phía Đông, b là phía Tây. rows: [điểm, phía Đông, phía Tây]. */
const sep = (slug, title) => ({ title: `${title} (Stanford Encyclopedia of Philosophy)`, url: `https://plato.stanford.edu/entries/${slug}/` });
const warn = sep("comparphil-chiwes", "Comparative Philosophy: Chinese and Western");

export const labels = {
  met: ["Đã gặp", "Có bằng chứng bên này đã đọc hoặc nghe về bên kia."],
  maybe: ["Còn tranh cãi", "Có người đưa ra manh mối, có người không chịu. Trang này nói rõ manh mối ấy là gì."],
  same: ["Cùng câu hỏi", "Hai bên không biết nhau. Giống nhau là do cùng gặp một vấn đề của con người."],
};

export const pages = [
  {
    id: "song-tot", a: "confucius", b: "aristotle", label: "same", img: ["confucius", "aristotle"],
    h: "Người ta trở nên tốt bằng cách nào?", tag: "Khổng Tử và Aristotle đều đáp: bằng cách làm đi làm lại. Nhưng làm lại việc gì, và để đi tới đâu?",
    time: "Khổng Tử mất khoảng một thế kỷ trước khi Aristotle ra đời. Không có dấu vết nào cho thấy hai bên nghe về nhau.",
    pick: { q: "Bạn muốn con mình lớn lên thành người tử tế. Bạn bắt đầu từ đâu?", a: [
      ["Dạy con chào ông bà, rót nước mời khách", "Bạn bắt đầu gần Khổng Tử. Một cử chỉ nhỏ, làm với lòng kính, dạy trẻ biết trong nhà còn có người khác. Aristotle sẽ hỏi thêm: rồi khi lớn lên, con có biết *vì sao* làm vậy không, và biết lúc nào nên làm khác không?"],
      ["Cho con tập tự quyết, rồi cùng nhau nghĩ lại", "Bạn bắt đầu gần Aristotle. Đức hạnh cần phán đoán: đúng lúc, đúng người, đúng mức. Khổng Tử sẽ hỏi thêm: con học phán đoán ở đâu, nếu trước đó chưa từng có một gia đình và những khuôn phép để noi theo?"],
    ] },
    same: [
      "Cả hai hỏi “nên là người thế nào” trước khi hỏi “nên làm việc gì”. Tính nết đứng trước quy tắc.",
      "Cả hai tin rằng không ai sinh ra đã tốt sẵn. Người ta thành tốt nhờ tập, từ nhỏ, trong một cộng đồng.",
      "Cả hai nói tới *điểm giữa*, chỗ không thừa không thiếu, và cả hai mượn hình ảnh người bắn cung.",
      "Cả hai trông vào người làm gương: bậc quân tử bên này, người có khôn ngoan thực tiễn bên kia.",
    ],
    rows: [
      ["Tập bằng gì?", "Bằng *lễ*: những khuôn phép chung, từ tang lễ tới lời chào.", "Bằng *thói quen*: làm việc can đảm nhiều lần thì thành can đảm."],
      ["Bắt đầu từ đâu?", "Từ gia đình. Hiếu với cha mẹ là gốc của lòng nhân.", "Từ thành bang. Nhà nước tốt đặt luật tốt để rèn công dân."],
      ["Đi tới đâu?", "Tới một đời sống giữa người với người: cha con, bạn bè, vua tôi.", "Tới *eudaimonia*. Ở quyển cuối, ông đặt đời chiêm nghiệm lên cao nhất. Khổng Tử không có ý nào tương ứng."],
      ["Trình bày thế nào?", "Bằng lời đối đáp ngắn, mỗi học trò một câu trả lời khác.", "Bằng bài giảng có định nghĩa, phân loại và lý lẽ."],
    ],
    trap: "Thấy chữ “đức” bên này và chữ “virtue” bên kia, ta dễ dịch người này thành người kia. Nhưng *nhân* không phải là một mục trong bảng đức tính của Aristotle, còn *lễ* thì gần như không có chữ Hy Lạp nào tương đương. Coi Khổng Tử là “Aristotle của phương Đông” là đọc ông bằng những câu hỏi của người khác.",
    ask: "Bạn nhớ lần cuối mình làm một việc tử tế. Lúc ấy bạn làm theo thói quen, theo khuôn phép, hay vì đã nghĩ kỹ?",
    src: [{ title: "Phê bình sách The Ethics of Confucius and Aristotle của Yu Jiyuan (Notre Dame Philosophical Reviews)", url: "https://ndpr.nd.edu/reviews/the-ethics-of-confucius-and-aristotle-mirrors-of-virtue/" }, sep("confucius", "Confucius"), sep("aristotle-ethics", "Aristotle’s Ethics"), warn],
  },
  {
    id: "giac-mo", a: "zhuangzi", b: "descartes", label: "same", img: ["idea-zhuangzi", "idea-descartes"],
    h: "Làm sao biết mình không đang mơ?", tag: "Trang Tử và Descartes cùng bước vào một giấc mơ. Một người đi tìm chỗ đứng chắc chắn, người kia thì nới tay ra.",
    time: "Gần hai nghìn năm ngăn cách hai người. Descartes không biết tới Trang Tử.",
    pick: { q: "Bạn vừa nhận ra rằng lúc này có thể là một giấc mơ. Bạn muốn làm gì?", a: [
      ["Tìm cho ra một điều chắc chắn", "Bạn đi cùng Descartes. Nghi ngờ với ông là một dụng cụ: gạt hết những gì lung lay để chạm tới đá nền. Trang Tử sẽ hỏi: sao bạn cần đá nền tới thế?"],
      ["Mỉm cười, và thôi bám vào một bên", "Bạn đi cùng Trang Tử. Là bướm thì bay cho trọn, là Chu thì sống cho trọn. Descartes sẽ hỏi: vậy bạn phân biệt khoa học với tưởng tượng bằng cách nào?"],
    ] },
    same: [
      "Cả hai dùng giấc mơ để làm lung lay điều hiển nhiên nhất: rằng ta đang thức.",
      "Cả hai nhận ra cùng một điều: trong mơ, ta không biết mình mơ. Cảm giác “rõ ràng là thật” không tự chứng minh được nó.",
      "Cả hai kể ở ngôi của chính mình. Người đọc phải tự làm lại thí nghiệm ấy.",
    ],
    rows: [
      ["Giấc mơ để làm gì?", "Để bớt chắc. Ranh giới giữa mình và vật không cứng như ta tưởng.", "Để tìm điều chắc. Nghi ngờ tới cùng thì còn lại “tôi đang nghĩ”."],
      ["Cái tôi thì sao?", "Có thể là Chu, có thể là bướm. Cái tôi cũng nằm trong dòng biến đổi.", "Là điểm tựa vững nhất. Mọi thứ khác được dựng lại từ đó."],
      ["Người ấy thấy gì?", "Nhẹ nhõm. Con bướm bay thoả thích.", "Choáng váng. Ông ví mình như rơi xuống vực nước sâu."],
      ["Rồi đi tới đâu?", "Tới *vật hoá*: muôn vật đổi sang nhau, kể cả sống và chết.", "Tới Thượng đế, toán học và thế giới vật chất, theo thứ tự ấy."],
    ],
    trap: "Dễ nói rằng Trang Tử “cũng hoài nghi như Descartes”. Nhưng ông không đặt ra bài toán chứng minh thế giới bên ngoài, và cũng viết rõ rằng Chu và bướm *hẳn phải có khác*. Còn Descartes thì không hề sống trong nghi ngờ: ông dùng nó một lần, để rồi bỏ nó.",
    ask: "Nếu sáng mai tỉnh dậy và thấy cả đời mình vừa rồi là giấc mơ, điều gì trong đó bạn vẫn muốn giữ?",
    src: [{ title: "Dreaming Philosophers: The Daoist and the Metaphysician, Kelly Inglis (Comparative Philosophy 14.1, 2023)", url: "https://scholarworks.sjsu.edu/comparativephilosophy/vol14/iss1/6" }, sep("zhuangzi", "Zhuangzi"), sep("descartes-epistemology", "Descartes’ Epistemology"), warn],
  },
  {
    id: "giu-quyen", a: "hanfei", b: "machiavelli", label: "same", img: ["idea-hanfei", "idea-machiavelli"],
    h: "Người tốt có giữ được nước không?", tag: "Hàn Phi và Machiavelli đều viết cho một ông vua, khi quê hương mình sắp mất. Cả hai đều bị gọi là tàn nhẫn.",
    time: "Cách nhau hơn mười bảy thế kỷ. Machiavelli không biết tới Hàn Phi.",
    pick: { q: "Bạn là cố vấn cho một người mới lên cầm quyền. Câu đầu tiên bạn nói là gì?", a: [
      ["Hãy dựng luật rõ ràng, rồi ngồi yên", "Bạn đi cùng Hàn Phi. Vua càng ít lộ ý, bộ máy càng chạy đều. Machiavelli sẽ nhắc: khi lũ tới, chẳng có bộ luật nào thay được một người dám hành động đúng lúc."],
      ["Hãy sẵn sàng đổi cách khi thời thế đổi", "Bạn đi cùng Machiavelli. Người cầm quyền cần *virtù* để đón *fortuna*. Hàn Phi sẽ nhắc: người như thế nghìn năm mới có một. Bạn định làm gì với ông vua tiếp theo?"],
    ] },
    same: [
      "Cả hai nhìn con người như họ đang sống, không như họ nên sống, và cho rằng lợi riêng dẫn dắt phần lớn việc làm.",
      "Cả hai bảo người cầm quyền phải giấu ý định của mình.",
      "Cả hai cho rằng lòng tốt không đủ để giữ nước, và đôi khi còn làm hại nước.",
      "Cả hai viết cho người cầm quyền, và chẳng mấy ai cảm ơn họ lúc còn sống.",
    ],
    rows: [
      ["Dựa vào gì?", "Dựa vào bộ máy: luật công khai, thưởng phạt, kiểm tra. Vua chỉ cần ở mức thường.", "Dựa vào tài của người cầm quyền, biết lúc nào làm sư tử, lúc nào làm cáo."],
      ["Quá khứ để làm gì?", "Đừng ôm gốc cây chờ thỏ. Thời đổi thì phép phải đổi.", "Hãy học La Mã. Con người không đổi nên lịch sử lặp lại."],
      ["Còn chế độ nào khác?", "Chỉ có vua. Ông không nghĩ tới lối nào khác.", "Có cộng hoà. Trong *Luận về Livy*, ông bênh vực nó và quý tự do của công dân."],
      ["Vua nên thế nào?", "Yên lặng, kín đáo, gần với *vô vi*.", "Táo bạo. Thà liều còn hơn dè dặt."],
    ],
    trap: "Gọi Hàn Phi là “Machiavelli của Trung Hoa” thì tiện, nhưng che mất điều hay nhất ở ông. Machiavelli hỏi người cầm quyền phải *làm gì*. Hàn Phi hỏi phải *dựng gì* để không còn cần tới người giỏi. Cũng đừng coi cả hai là người thích cái ác: cả hai đều thấy loạn lạc mới là điều tàn nhẫn nhất.",
    ask: "Nơi bạn làm việc chạy được là nhờ quy trình tốt, hay nhờ vài người tốt? Nếu những người ấy nghỉ thì sao?",
    src: [{ title: "Political Realism in the Chinese Warring States Period and the European Renaissance: Han Fei and Machiavelli, Kallinikos (Conatus, 2023)", url: "https://ejournals.epublishing.ekt.gr/index.php/Conatus/article/view/29669" }, sep("chinese-legalism", "Legalism in Chinese Philosophy"), sep("machiavelli", "Niccolò Machiavelli"), warn],
  },
];

/* Sổ tay các mối nối: [nhãn, phía Đông, id nếu có trang, phía Tây, id, năm, lời kể, nguồn] */
export const ledger = [
  ["met", "Khổng Tử", "confucius", "Leibniz", "leibniz", "1697", "Leibniz đọc các bản dịch của giáo sĩ dòng Tên và viết lời tựa cho *Novissima Sinica*. Ông cho rằng châu Âu hơn về toán và siêu hình học, còn Trung Hoa hơn về đạo đức đời thường, và mong hai bên trao đổi.", "https://philarchive.org/archive/NELGWL"],
  ["met", "Khổng Tử", "confucius", "Voltaire", "voltaire", "Thế kỷ 18", "Voltaire khen Khổng Tử để phê phán giáo hội ở nhà mình. Hình ảnh của ông về Trung Hoa đẹp hơn sự thật, vì nó sinh ra từ một cuộc tranh luận của người Pháp.", "https://cambridge.org/core/journals/pmla/article/voltaire-sinophile/DE2CB030CA23424F945D6A98E5EF6369"],
  ["met", "Lão Tử", "laozi", "Heidegger", "heidegger", "Khoảng 1946", "Heidegger cùng học giả Paul Hsiao ngồi dịch *Lão Tử* rồi bỏ dở. Tư tưởng ấy thấm vào ông tới đâu thì các học giả còn cãi nhau.", "https://www.grahamparkes.net/wp-content/uploads/2023/04/Parkes_-_Rising_Sun_over_Black_Forest.pdf"],
  ["maybe", "Các hiền giả Ấn Độ", "", "Pyrrho", "sextus", "Khoảng 325 TCN", "Pyrrho theo đoàn quân Alexander tới Ấn Độ và gặp những “hiền giả ở trần”. Có người thấy bóng dáng Phật giáo trong lối sống an nhiên của ông. Ta không biết các hiền giả ấy là ai, tin điều gì. Phái của ông được kể ở trang <a href=\"#sextus\">Sextus Empiricus</a>.", "https://plato.stanford.edu/entries/pyrrho/"],
  ["maybe", "Phật giáo", "", "Hume", "hume", "Thập niên 1730", "Hume viết rằng không tìm thấy cái tôi nào, nghe rất gần Phật giáo. Ông viết sách ấy ở La Flèche, nơi có một giáo sĩ từng sống ở Xiêm. Alison Gopnik cho rằng *có thể* ông đã nghe chuyện. Chưa ai tìm được bằng chứng trực tiếp.", "https://jesuitonlinebibliography.bc.edu/catalog/10474"],
];
