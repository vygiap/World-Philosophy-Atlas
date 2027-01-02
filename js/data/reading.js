/* Đọc tiếp: mỗi triết gia một hoặc hai cuốn, [tên sách, bản in hoặc nơi đọc, vì sao nên đọc, địa chỉ nếu đọc miễn phí].
   Bản tiếng Việt chỉ ghi khi đã thấy trong danh mục thư viện, trang báo hoặc nhà xuất bản. */
import { eastReading } from "./east.js";
const G = (n) => `https://www.gutenberg.org/ebooks/${n}`;
const FREE = "Tiếng Anh, đọc miễn phí ở Project Gutenberg";
const EN = "Tiếng Anh";
const PRE = ["The Presocratic Philosophers, G. S. Kirk, J. E. Raven và M. Schofield", `${EN}, Cambridge University Press`];
const PLATO = ["Plato chuyên khảo", "Tiếng Việt, Nxb Văn hoá Thông tin, 2008"];
const LAERTIUS = ["Lives of the Eminent Philosophers, Diogenes Laertius", `${EN}, có bản dịch của Pamela Mensch`];

export const reading = {
  thales: [[...PRE, "Gom mọi mảnh còn lại của các triết gia đầu tiên, kèm lời giải thích từng mảnh."]],
  pythagoras: [["Pythagoras and the Pythagoreans, Charles H. Kahn", EN, "Một cuốn ngắn, tách phần có chứng cứ khỏi phần truyền thuyết."]],
  heraclitus: [["The Art and Thought of Heraclitus, Charles H. Kahn", EN, "Đủ các mảnh viết của ông, mỗi mảnh một lời bàn."]],
  parmenides: [[...PRE, "Có bài thơ của Parmenides và các nghịch lý của Zeno thành Elea."]],
  protagoras: [[...PLATO, "Có đối thoại *Protagoras*: Socrates và Protagoras tranh luận xem đức hạnh có dạy được không."]],
  socrates: [[...PLATO, "Có *Apology*, lời Socrates tự biện hộ trước toà. Đây là chỗ bắt đầu dễ nhất của cả triết học Hy Lạp."], ["Apology, Plato", FREE, "Chỉ chừng hai giờ đọc.", G(1656)]],
  democritus: [[...PRE, "Chương về các nhà nguyên tử luận tóm gọn điều ta còn biết về ông."]],
  plato: [["Cộng hòa", "Tiếng Việt, Đỗ Khánh Hoan dịch, Nxb Thế giới, 2013", "Tác phẩm trung tâm. Nếu ít thời gian, hãy đọc quyển VII, nơi có hang động."], ["The Republic", FREE, "Bản dịch của Benjamin Jowett.", G(1497)]],
  aristotle: [["Đạo đức học của Nicomaque", "Tiếng Việt, Đức Hinh dịch, Nxb Giáo dục, 1996", "Sống tốt là gì, và ta tập thành người tốt ra sao."], ["Chính trị luận", "Tiếng Việt, Nông Duy Trường dịch, Nxb Thế giới, 2008", "Vì sao con người là sinh vật sống trong cộng đồng."]],

  epicurus: [[...LAERTIUS, "Quyển X chép lại ba bức thư của Epicurus. Hãy đọc thư gửi Menoeceus trước, chỉ vài trang."]],
  zeno: [[...LAERTIUS, "Quyển VII kể đời Zeno và tóm tắt học thuyết Khắc kỷ. Sách của chính ông đã mất."]],
  epictetus: [["The Enchiridion", FREE, "Cuốn sổ tay mỏng, mở đầu bằng việc phân biệt điều trong tầm tay với điều ngoài tầm tay.", G(45109)]],
  marcus: [["Suy tưởng", "Tiếng Việt, Tiết Hùng Thái dịch, Nxb Tri thức, 2024", "Đọc quyển nào trước cũng được. Mỗi đoạn là một lời ông tự nhắc mình."], ["Meditations", FREE, "", G(2680)]],
  sextus: [["Outlines of Scepticism", `${EN}, Julia Annas và Jonathan Barnes dịch`, "Quyển I là bản hướng dẫn cách nghi ngờ mà vẫn sống yên."]],
  plotinus: [["The Enneads", `${EN}, có bản dịch của Stephen MacKenna`, "Nên bắt đầu từ bài I.6 về cái đẹp, bài dễ vào nhất."]],

  augustine: [["The Confessions", FREE, "Chín quyển đầu kể đời ông. Quyển XI hỏi thời gian là gì.", G(3296)]],
  avicenna: [["Avicenna, Jon McGinnis", `${EN}, Oxford University Press`, "Một cuốn dẫn vào toàn bộ triết học của ông, có cả thí nghiệm người bay."]],
  anselm: [["Proslogion", `${EN}, có trong *The Major Works*, Oxford World’s Classics`, "Lập luận nổi tiếng nằm gọn trong chương 2 đến chương 4."]],
  ibnrushd: [["The Decisive Treatise", `${EN}, Charles E. Butterworth dịch`, "Bản luận ngắn của ông về việc triết học và tôn giáo có mâu thuẫn không."]],
  maimonides: [["The Guide of the Perplexed", `${EN}, Shlomo Pines dịch, University of Chicago Press`, "Đọc lời mở đầu và các chương về ngôn ngữ nói về Thượng đế ở phần I."]],
  aquinas: [["Aquinas: Selected Philosophical Writings", `${EN}, Oxford World’s Classics`, "Tuyển những đoạn quan trọng, dễ vào hơn nhiều so với cả bộ *Summa*."]],
  ockham: [["Philosophical Writings: A Selection", `${EN}, Philotheus Boehner dịch`, "Tuyển các bài về khái niệm phổ quát và về tri thức."]],

  pico: [["Oration on the Dignity of Man", EN, "Bài diễn từ ngắn. Đoạn nói về con người nằm ngay những trang đầu."]],
  erasmus: [["In Praise of Folly", FREE, "Nữ thần Điên rồ tự khen mình và chế giễu mọi người.", G(30201)]],
  machiavelli: [["Quân vương", "Tiếng Việt, Vũ Thái Hà dịch, Nxb Thế giới, 2013", "Mỏng và rõ. Chương 15 đến 18 là phần gây tranh cãi nhất."], ["The Prince", FREE, "", G(1232)]],
  copernicus: [["The Copernican Revolution, Thomas S. Kuhn", `${EN}, Harvard University Press`, "Kể vì sao dời Trái Đất khỏi tâm vũ trụ lại khó đến thế."]],
  montaigne: [["Essays", FREE, "Mở ở đâu cũng được. Hãy thử bài về những người ăn thịt người.", G(3600)]],

  bacon: [["The New Organon", EN, "Đọc các đoạn 38 đến 68 của quyển I, chỗ ông nói về bốn loại ngẫu tượng."]],
  hobbes: [["Leviathan", FREE, "Chương 13 tả cuộc sống khi không có nhà nước. Chương 17 là khế ước.", G(3207)]],
  descartes: [["Discourse on the Method", FREE, "Ông tự kể con đường nghi ngờ của mình. Câu *Tôi tư duy, nên tôi tồn tại* nằm ở phần IV.", G(59)], ["Meditations on First Philosophy", EN, "Sáu buổi suy ngẫm, đi lại con đường ấy kỹ hơn."]],
  spinoza: [["Ethics", FREE, "Viết như sách hình học nên khó. Thử đọc phần phụ lục của quyển I trước.", G(3800)]],
  locke: [["Khảo luận thứ hai về chính quyền", "Tiếng Việt, Lê Tuấn Huy dịch, Nxb Tri thức", "Quyền tự nhiên, tài sản và lý do người dân được thay chính quyền."], ["An Essay Concerning Human Understanding, tập 1", FREE, "Chương II.27 là chỗ ông hỏi điều gì làm tôi vẫn là tôi.", G(10615)]],
  leibniz: [["Philosophical Essays", `${EN}, Roger Ariew và Daniel Garber dịch, Hackett`, "Có *Monadology*, chín mươi đoạn ngắn tóm cả hệ thống của ông."]],

  berkeley: [["Three Dialogues between Hylas and Philonous", EN, "Hai người bạn đi dạo trong vườn và cãi nhau xem vật chất có tồn tại không. Dễ đọc và vui."]],
  voltaire: [["Candide", EN, "Cuốn truyện ngắn, buồn cười và cay đắng, đọc trong một buổi chiều."]],
  hume: [["An Enquiry Concerning Human Understanding", FREE, "Bản ông viết lại cho dễ đọc. Phần IV và V bàn về nhân quả.", G(9662)]],
  rousseau: [["Bàn về khế ước xã hội", "Tiếng Việt, Hoàng Thanh Đạm dịch, Nxb Lý luận chính trị", "Quyển I ngắn và chứa gần đủ ý chính."], ["The Social Contract & Discourses", FREE, "Có cả bài luận về bất bình đẳng.", G(46333)]],
  kant: [["Phê phán lý tính thực hành", "Tiếng Việt, Bùi Văn Nam Sơn dịch và chú giải, Nxb Tri thức, 2007", "Về đạo đức và tự do. Lời dẫn của dịch giả giúp được rất nhiều."], ["Phê phán lý tính thuần tuý", "Tiếng Việt, Bùi Văn Nam Sơn dịch và chú giải, Nxb Văn học, 2004", "Cuốn khó nhất trong danh sách. Hãy đọc hai lời tựa trước."], ["Fundamental Principles of the Metaphysic of Morals", FREE, "Cuốn mỏng nhất để hiểu mệnh lệnh tuyệt đối.", G(5682)]],
  wollstonecraft: [["A Vindication of the Rights of Woman", FREE, "Lời đề tặng và lời mở đầu đã nói gần đủ lập luận của bà.", G(3420)]],

  hegel: [["Hiện tượng học tinh thần", "Tiếng Việt, Bùi Văn Nam Sơn dịch và chú giải, Nxb Văn học, 2006", "Rất khó. Hãy tìm thẳng tới đoạn về chủ và nô."], ["Các nguyên lý của triết học pháp quyền", "Tiếng Việt, Bùi Văn Nam Sơn dịch và chú giải, Nxb Tri thức, 2010", "Gia đình, xã hội dân sự, nhà nước."]],
  schopenhauer: [["The World as Will and Idea, tập 1", FREE, "Quyển IV nói về khổ đau và lòng trắc ẩn.", G(38427)]],
  mill: [["Bàn về tự do", "Tiếng Việt, Nxb Tri thức, 2009", "Chương II là lời bênh vực tự do ngôn luận nổi tiếng nhất."], ["Utilitarianism", FREE, "Ngắn, rõ, trả lời từng lời phản bác. Bản tiếng Việt tên là *Thuyết công lợi*, 2019.", G(11224)]],
  kierkegaard: [["Fear and Trembling", EN, "Abraham và mũi dao, kể đi kể lại bốn cách khác nhau."]],
  marx: [["C. Mác và Ph. Ăng-ghen toàn tập", "Tiếng Việt, Nxb Chính trị quốc gia", "Nên đọc *Tuyên ngôn Cộng sản* trước, rồi bản thảo năm 1844 về lao động bị tha hoá."]],
  nietzsche: [["Zarathustra đã nói như thế", "Tiếng Việt, Nxb Văn học, 2008", "Viết như thơ. Đẹp, nhưng khó nếu đọc đầu tiên."], ["Beyond Good and Evil", FREE, "Những đoạn ngắn và sắc, nói thẳng hơn *Zarathustra*.", G(4363)]],

  james: [["Pragmatism", "Tiếng Anh, đọc miễn phí ở Standard Ebooks", "Tám bài giảng cho người không chuyên, bài thứ hai mở đầu bằng chuyện con sóc chạy quanh cây.", "https://standardebooks.org/ebooks/william-james/pragmatism"]],
  husserl: [["Husserl’s Phenomenology, Dan Zahavi", `${EN}, Stanford University Press`, "Một cuốn dẫn nhập ngắn, nên đọc trước khi mở sách của chính Husserl."]],
  russell: [["The Problems of Philosophy", FREE, "Một trong những cuốn nhập môn triết học hay nhất từng viết. Chương cuối nói triết học để làm gì.", G(5827)]],
  wittgenstein: [["Philosophical Investigations", EN, "Các đoạn 1 đến 80 có những trò chơi ngôn ngữ."], ["Wittgenstein: A Very Short Introduction, A. C. Grayling", `${EN}, Oxford University Press`, "Giải thích cả hai giai đoạn tư tưởng của ông."]],
  heidegger: [["Basic Writings", `${EN}, David Farrell Krell chủ biên`, "Có phần mở đầu của *Tồn tại và thời gian* và bài về kỹ thuật."]],
  popper: [["Sự nghèo nàn của thuyết sử luận", "Tiếng Việt, Nxb Tri thức, 2012", "Vì sao không ai đoán trước được lịch sử."], ["Conjectures and Refutations", EN, "Bài đầu kể ông tìm ra tiêu chuẩn có thể bị bác bỏ như thế nào."]],
  sartre: [["Thuyết hiện sinh là một thuyết nhân bản", "Tiếng Việt, Đinh Hồng Phúc dịch, Nxb Tri thức, 2018", "Một bài nói chuyện trước công chúng, ngắn và dễ đọc nhất của ông."]],
  arendt: [["Eichmann in Jerusalem", EN, "Tường thuật phiên toà, nơi có cụm từ *sự tầm thường của cái ác*."], ["The Human Condition", `${EN}, University of Chicago Press`, "Lao động, chế tác và hành động."]],
  beauvoir: [["Giới nữ", "Tiếng Việt, Nguyễn Trọng Định và Đoàn Ngọc Thanh dịch, Nxb Phụ nữ, 1996", "Bản tiếng Việt của *Le Deuxième Sexe*, cuốn trang này gọi là *Giới tính thứ hai*."]],
  rawls: [["Justice as Fairness: A Restatement", `${EN}, Harvard University Press`, "Ông tự tóm tắt và sửa lại lý thuyết của mình, ngắn hơn nhiều so với cuốn lớn năm 1971."]],
  foucault: [["Discipline and Punish", EN, "Bắt đầu bằng hai cảnh trừng phạt cách nhau tám mươi năm. Chương về Panopticon là trung tâm."], ["Dẫn luận về Foucault, Gary Gutting", "Tiếng Việt", "Một cuốn mỏng để biết ông quan tâm điều gì trước khi đọc chính ông."]],
  nussbaum: [["Creating Capabilities", `${EN}, Harvard University Press`, "Mở đầu bằng câu chuyện của Vasanti ở Ấn Độ, viết cho người đọc phổ thông."]],
  confucius: [["Luận ngữ, Nguyễn Hiến Lê dịch chú", "Tiếng Việt, Nxb Văn học, 2003", "Đọc mỗi ngày vài câu, như đọc thư của một người bạn già."], ["The Analects of Confucius, James Legge dịch", FREE, "Bản dịch cũ nhưng kỹ, có phần giải thích từng thiên.", G(3330)]],
  laozi: [["Đạo đức kinh, Thu Giang Nguyễn Duy Cần dịch", "Tiếng Việt, Nxb Văn học, 2001", "Tám mươi mốt chương rất ngắn. Nên đọc vài bản dịch cạnh nhau, vì mỗi bản là một cách hiểu."]],
  mozi: [["Mặc học (Mặc Tử và Biệt Mặc), Nguyễn Hiến Lê", "Tiếng Việt, Nxb Văn hoá, 1995", "Trình bày cả Mặc Tử lẫn các nhà logic về sau của phái Mặc."]],
  mencius: [["Tứ Thư, Trần Trọng Sâm và Kiều Bách Vũ Thuận", "Tiếng Việt, Nxb Quân đội nhân dân, 2003", "Có trọn sách *Mạnh Tử*. Bắt đầu từ thiên đầu, cuộc gặp với Lương Huệ vương."]],
  huishi: [["Disputers of the Tao, A. C. Graham", `${EN}, Open Court`, "Kể cả thời Bách gia như một cuộc tranh luận dài. Phần về Danh gia gỡ từng mệnh đề của Huệ Thi."]],
  zhuangzi: [["Trang Tử Nam Hoa kinh", "Tiếng Việt, Nxb Văn hoá, 2006", "Chỉ cần bảy thiên đầu là đủ cho nhiều năm."], ["Zhuangzi: The Inner Chapters, Robert Eno dịch", "Tiếng Anh, đọc miễn phí trên trang Indiana University", "Bản dịch có chú giải, viết cho sinh viên năm đầu.", "https://scholarworks.iu.edu/iuswrrest/api/core/bitstreams/5dc89a23-c6bf-4190-a1e4-6762dc5359cc/content"]],
  xunzi: [["Tuân Tử, Giản Chi và Nguyễn Hiến Lê", "Tiếng Việt, Nxb Văn hoá, 1994", "Có phần giới thiệu dài và bản dịch các thiên chính. Nên đọc thiên “Tính ác” và “Thiên luận” trước."]],
  hanfei: [["Hàn Phi tử, Phan Ngọc dịch", "Tiếng Việt, Nxb Văn học, 1990", "Mở thiên “Hai cái cán” và “Năm loại mọt” trước. Ông kể chuyện rất có duyên."]],
  ...eastReading,
};

/* Sách đọc cho cả hành trình, hiện ở trang bắt đầu */
export const overview = [
  ["Lược sử triết học, Nigel Warburton", "Tiếng Việt, Nxb Thế giới, 2021", "Bốn mươi chương ngắn, mỗi chương một hai triết gia. Nên đọc cuốn này đầu tiên."],
  ["Câu chuyện triết học, Will Durant", "Tiếng Việt, Trí Hảo và Bửu Đích dịch, Nxb Đà Nẵng, 2000", "Kể đời và tư tưởng của các tên tuổi lớn bằng giọng văn lôi cuốn."],
  ["Lịch sử triết học, tập 1, Johannes Hirschberger", "Tiếng Việt, Nxb Tri thức, 2020", "Kỹ hơn, dành cho lúc bạn muốn đi sâu vào thời cổ đại và trung cổ."],
];

/* Nguồn thứ hai cho những người trước đây chỉ có một: đã đối chiếu năm tháng và ý chính */
const iep = (slug) => ({ title: "Internet Encyclopedia of Philosophy", url: `https://iep.utm.edu/${slug}/` });
const wiki = (slug) => ({ title: "Wikipedia", url: `https://en.wikipedia.org/wiki/${slug}` });
export const second = {
  augustine: iep("augustine-overview"), erasmus: iep("erasmus"), machiavelli: iep("machiave"), montaigne: iep("montaigne"), pico: wiki("Giovanni_Pico_della_Mirandola"),
  bacon: iep("francis-bacon"), hobbes: iep("hobmoral"), spinoza: iep("spinoza"), leibniz: iep("leib-ove"), voltaire: wiki("Voltaire"), rousseau: iep("rousseau"), wollstonecraft: wiki("Mary_Wollstonecraft"),
  hegel: iep("hegelsoc"), schopenhauer: iep("schopenh"), kierkegaard: iep("kierkega"), marx: wiki("Karl_Marx"), heidegger: wiki("Martin_Heidegger"), arendt: iep("hannah-arendt"), beauvoir: iep("simone-de-beauvoir"),
};
