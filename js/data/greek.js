// Nội dung thời kỳ Hy Lạp cổ đại.
// Năm trước Công nguyên ghi bằng số dương (624 = 624 TCN).
// `fuzzy` đánh dấu đầu mút không chắc chắn: "b" = năm sinh, "d" = năm mất.
const SEP = "https://plato.stanford.edu/entries/";
const sep = (slug, title) => ({ title: `${title} (Stanford Encyclopedia of Philosophy)`, url: `${SEP}${slug}/` });
const wiki = { title: "Timeline of Western philosophers (Wikipedia), cho niên đại", url: "https://en.wikipedia.org/wiki/Timeline_of_Western_philosophers" };

export const philosophers = [
  {
    id: "thales", name: "Thales", greek: "Θαλῆς", born: 624, died: 546, fuzzy: "bd",
    dates: "Khoảng 624 – 546 TCN", place: "Miletus, nay thuộc bờ tây Thổ Nhĩ Kỳ", school: "Phái Miletus (Milesian)",
    tag: "Mọi thứ bắt đầu từ nước",
    lead: "Aristotle xem Thales là người đầu tiên đi tìm nguyên lý của tự nhiên ngay trong tự nhiên.",
    quote: { text: "Mọi vật đều đầy thần linh.", note: "Câu được gán cho Thales. Ông cũng được cho là đã nói đá nam châm có linh hồn, vì nó làm vật khác chuyển động." },
    think: { q: "Nếu phải chọn một thứ làm nền cho mọi vật, bạn chọn gì?", a: [
      ["Một chất có thật, như nước hay khí", "Bạn đứng cùng phái Miletus. Học trò trẻ hơn trong truyền thống này, Anaximenes, đổi nước thành khí và giải thích mọi thứ bằng sự loãng ra và đặc lại."],
      ["Một thứ vô định, không giống chất nào", "Đó là hướng của Anaximander, cũng người Miletus. Ông gọi nó là *apeiron*, cái không giới hạn."],
      ["Không có thứ nào cả", "Vậy bạn cần giải thích vì sao thế giới vẫn có trật tự. Heraclitus sẽ nói: trật tự nằm trong chính sự thay đổi."],
    ] },
    sources: [sep("presocratics", "Presocratic Philosophy"), wiki],
  },
  {
    id: "pythagoras", name: "Pythagoras", greek: "Πυθαγόρας", born: 570, died: 490, fuzzy: "bd",
    dates: "Khoảng 570 – 490 TCN", place: "Sinh ở Samos, lập cộng đồng ở Croton, nam Ý", school: "Phái Pythagoras (Pythagoreanism)",
    tag: "Linh hồn bất tử, vũ trụ hài hoà",
    lead: "Người đương thời biết tới Pythagoras như một bậc thầy về linh hồn và lối sống, hơn là một nhà toán học.",
    demo: "strings",
    quote: { text: "Dừng lại, đừng đánh nữa! Đó là linh hồn của một người bạn.", note: "Lời Pythagoras qua bài thơ giễu của Xenophanes, mảnh 7. Diễn ý từ bản tiếng Anh." },
    think: { q: "Vì sao toán học mô tả được thế giới tốt đến vậy?", a: [
      ["Vì thế giới vốn có cấu trúc toán học", "Đây là tinh thần của truyền thống Pythagoras: trật tự của vũ trụ là trật tự của tỷ lệ và hài hoà."],
      ["Vì con người chọn mô tả nó như vậy", "Aristotle gần với phía này hơn: với ông, các đối tượng toán học được tách ra từ vật cụ thể bằng tư duy."],
    ] },
    sources: [sep("pythagoras", "Pythagoras"), sep("presocratics", "Presocratic Philosophy")],
  },
  {
    id: "heraclitus", name: "Heraclitus", greek: "Ἡράκλειτος", born: 535, died: 475, fuzzy: "bd",
    dates: "Hoạt động khoảng 500 TCN", place: "Ephesus, nay thuộc Thổ Nhĩ Kỳ", school: "Tiền Socrates (Presocratic)",
    tag: "Cùng một dòng sông, nước luôn khác",
    lead: "Heraclitus thấy sự thay đổi ở khắp nơi, và thấy trong đó một trật tự chung mà ông gọi là *logos*.",
    quote: { text: "Với những ai bước xuống cùng một dòng sông, nước khác rồi nước khác nữa chảy qua.", note: "Mảnh B12. Dịch từ bản tiếng Anh." },
    think: { q: "Một con thuyền được thay dần từng tấm ván cho tới khi không còn tấm cũ nào. Nó còn là con thuyền ấy không?", a: [
      ["Còn, vì hình dạng và công dụng vẫn liên tục", "Gần với cách đọc mảnh văn về dòng sông: thứ bền vững tồn tại nhờ thay đổi chất liệu, như cơ thể bạn vậy."],
      ["Không, vì chẳng còn gì của con thuyền cũ", "Vậy bạn cũng không còn là bạn của nhiều năm trước? Câu đố này về sau được gọi là con thuyền của Theseus."],
    ] },
    sources: [sep("heraclitus", "Heraclitus"), wiki],
  },
  {
    id: "parmenides", name: "Parmenides", greek: "Παρμενίδης", born: 515, died: 450, fuzzy: "bd",
    dates: "Sinh khoảng 515 TCN", place: "Elea, nam Ý", school: "Phái Elea (Eleatic)",
    tag: "Cái có thật thì không đổi",
    lead: "Parmenides theo lý lẽ tới cùng, dù kết luận trái ngược với mọi điều mắt ta nhìn thấy.",
    quote: { text: "Không sinh ra và không mất đi, trọn vẹn và đồng nhất, đứng yên và hoàn hảo.", note: "Mảnh 8, dòng 3–4, tả “cái có”. Dịch từ bản tiếng Anh." },
    think: { q: "Giác quan nói thế giới luôn đổi. Lý lẽ nói thay đổi là không thể. Bạn tin bên nào?", a: [
      ["Tin lý lẽ", "Bạn đi cùng Parmenides và học trò ông là Zeno xứ Elea, người dựng các nghịch lý để cho thấy chuyển động dẫn tới mâu thuẫn."],
      ["Tin giác quan", "Vậy lý lẽ kia phải sai ở đâu đó. Tìm ra chỗ sai là việc mà Democritus, Plato và Aristotle đều thử làm, mỗi người một cách."],
    ] },
    sources: [sep("parmenides", "Parmenides"), wiki],
  },
  {
    id: "protagoras", name: "Protagoras", greek: "Πρωταγόρας", born: 490, died: 420, fuzzy: "bd",
    dates: "Khoảng 490 – 420 TCN", place: "Sinh ở Abdera, đi dạy khắp Hy Lạp, nhiều lần tới Athens", school: "Sophist",
    tag: "Con người là thước đo",
    lead: "Ông là sophist nổi tiếng nhất: một người thầy đi từ thành phố này sang thành phố khác, dạy người ta nói, cãi và cùng nhau lo việc nước.",
    quote: { text: "Con người là thước đo của mọi vật: của những gì có, rằng chúng có, và của những gì không có, rằng chúng không có.", note: "Câu mở đầu cuốn *Sự thật*, nay chỉ còn đoạn này. Plato và Sextus Empiricus chép lại." },
    think: { q: "Cùng một ly nước, bạn thấy ấm, người bạn thấy lạnh. Ai đúng?", a: [
      ["Cả hai đều đúng, mỗi người theo cảm nhận của mình", "Protagoras gật đầu. Nhưng thử đổi câu hỏi: một người bảo nước này uống được, người kia bảo có độc. Cả hai còn cùng đúng không?"],
      ["Cứ lấy nhiệt kế mà đo", "Nhiệt kế cho biết nước bao nhiêu độ. Còn ấm hay lạnh thì vẫn là ấm hay lạnh *với ai đó*. Với công bằng, với cái đẹp, ta có chiếc nhiệt kế nào không?"],
    ] },
    sources: [sep("protagoras", "Protagoras"), sep("sophists", "The Sophists"), wiki],
  },
  {
    id: "socrates", name: "Socrates", greek: "Σωκράτης", born: 469, died: 399, fuzzy: "",
    dates: "469 – 399 TCN", place: "Athens", school: "Cổ điển (Classical)",
    tag: "Hãy xem xét đời mình",
    lead: "Socrates không viết gì. Ông chỉ hỏi, và những câu hỏi ấy đổi hướng triết học từ trời sao sang đời sống con người.",
    quote: { text: "Cuộc đời không được xem xét thì không đáng sống.", note: "Plato, *Biện hộ của Socrates* (Apology), 38a." },
    think: { q: "Can đảm là gì?", a: [
      ["Là không bỏ chạy khi gặp nguy hiểm", "Socrates sẽ hỏi: một người lính rút lui có tính toán để thắng trận thì hèn nhát sao? Trong đối thoại *Laches* của Plato, định nghĩa này không đứng vững."],
      ["Là không biết sợ", "Ông sẽ hỏi: đứa trẻ không biết nguy hiểm là gì thì có can đảm không? Có vẻ can đảm cần một sự hiểu biết nào đó."],
      ["Là biết điều gì đáng sợ, điều gì không", "Khá hơn nhiều. Nhưng nếu thế, can đảm có khác gì hiểu biết về điều tốt và điều xấu nói chung? Và cuộc trò chuyện lại tiếp tục."],
    ] },
    sources: [sep("socrates", "Socrates")],
  },
  {
    id: "democritus", name: "Democritus", greek: "Δημόκριτος", born: 460, died: 370, fuzzy: "bd",
    dates: "Sinh khoảng 460 TCN", place: "Abdera, bắc Hy Lạp", school: "Nguyên tử luận (Atomism)",
    tag: "Chỉ có nguyên tử và khoảng không",
    lead: "Cùng với Leucippus, Democritus cho rằng vạn vật là những hạt không thể chia nhỏ, chuyển động trong khoảng không.",
    quote: { text: "Theo quy ước thì có ngọt, có đắng, có nóng, có lạnh, có màu sắc; trong thực tại chỉ có nguyên tử và khoảng không.", note: "Mảnh B9. Dịch từ bản tiếng Anh." },
    think: { q: "Khi không ai nhìn, quả táo có màu đỏ không?", a: [
      ["Có, màu đỏ nằm ở quả táo", "Democritus không đồng ý. Theo ông, quả táo chỉ có nguyên tử với hình dạng và cách xếp đặt. Màu đỏ xuất hiện khi chúng gặp mắt ta."],
      ["Không, màu đỏ cần có người nhìn", "Bạn gần với Democritus. Hai nghìn năm sau, Locke quay lại đúng câu hỏi này khi phân biệt phẩm chất sơ cấp và thứ cấp."],
    ] },
    sources: [sep("democritus", "Democritus"), sep("presocratics", "Presocratic Philosophy"), wiki],
  },
  {
    id: "plato", name: "Plato", greek: "Πλάτων", born: 429, died: 347, fuzzy: "b",
    dates: "Khoảng 429 – 347 TCN", place: "Athens", school: "Học viện (Academy)",
    tag: "Thế giới ta thấy chỉ là bóng",
    lead: "Với Plato, những gì ta thấy chỉ là bản sao chưa trọn của các *Ý niệm* (Forms) vĩnh cửu như cái Đẹp và cái Thiện.",
    demo: "cave",
    quote: { text: "Chừng nào triết gia chưa làm vua, hay vua chưa thật sự thành triết gia, thì thành bang chưa hết khổ nạn.", note: "*Cộng hoà*, quyển V, 473c–d. Diễn ý rút gọn." },
    think: { q: "Người vừa ra khỏi hang và thấy mặt trời có nên quay lại không?", a: [
      ["Nên, để giúp những người còn ở trong", "Plato đồng ý: triết gia phải trở lại cai quản thành bang, dù họ chỉ muốn ở ngoài chiêm ngưỡng."],
      ["Không, họ sẽ bị cười nhạo, thậm chí bị hại", "Plato biết rõ nguy cơ này. Thầy ông là Socrates đã bị chính thành bang của mình xử tử."],
    ] },
    sources: [sep("plato", "Plato"), { title: "Plato: The Republic (Internet Encyclopedia of Philosophy)", url: "https://iep.utm.edu/republic/" }, { title: "Platonic Academy (Wikipedia)", url: "https://en.wikipedia.org/wiki/Platonic_Academy" }],
  },
  {
    id: "aristotle", name: "Aristotle", greek: "Ἀριστοτέλης", born: 384, died: 322, fuzzy: "",
    dates: "384 – 322 TCN", place: "Sinh ở Stagira, dạy học ở Athens", school: "Tiêu dao (Peripatetic)",
    tag: "Bắt đầu từ thế giới trước mắt",
    lead: "Aristotle học Plato gần hai mươi năm, rồi tìm bản chất của sự vật ngay trong chính sự vật.",
    demo: "mean",
    quote: { text: "Mọi người đều phải chết. Socrates là người. Vậy Socrates phải chết.", note: "Ví dụ quen thuộc dùng để dạy tam đoạn luận của Aristotle, không phải trích nguyên văn." },
    think: { q: "Điều gì làm cho một con dao là con dao tốt?", a: [
      ["Nó cắt tốt", "Đúng lối nghĩ của Aristotle: cái tốt của một vật gắn với việc nó sinh ra để làm. Ông hỏi tiếp: vậy việc riêng của con người là gì? Ông trả lời: sống theo lý trí."],
      ["Nó giống với hình mẫu con dao hoàn hảo", "Cách nghĩ này gần Plato hơn. Aristotle sẽ hỏi: hình mẫu ấy ở đâu, nếu không nằm trong những con dao thật?"],
    ] },
    sources: [sep("aristotle", "Aristotle"), { title: "Aristotle (Internet Encyclopedia of Philosophy)", url: "https://iep.utm.edu/aristotle/" }],
  },
];

// kind: "follow" = học hỏi, tiếp nối; "oppose" = phản bác, vượt qua
export const links = [
  { from: "pythagoras", to: "heraclitus", kind: "oppose", note: "Heraclitus chê Pythagoras học rộng mà không hiểu." },
  { from: "heraclitus", to: "parmenides", kind: "oppose", note: "Parmenides có thể đã viết để đáp lại Heraclitus. Học giả còn tranh luận điều này." },
  { from: "heraclitus", to: "plato", kind: "follow", note: "Plato tiếp nhận ý thế giới cảm giác luôn biến đổi." },
  { from: "parmenides", to: "democritus", kind: "oppose", note: "Nguyên tử luận trả lời Parmenides: có những hạt không đổi, và có khoảng không để chúng chuyển động." },
  { from: "parmenides", to: "plato", kind: "follow", note: "Plato dựa vào Parmenides khi nghĩ về cái vĩnh cửu, không đổi." },
  { from: "parmenides", to: "aristotle", kind: "oppose", note: "Aristotle tìm cách gỡ các câu đố của Parmenides và Zeno về thay đổi." },
  { from: "heraclitus", to: "protagoras", kind: "follow", note: "Plato ghép hai ông lại: nếu mọi thứ luôn đổi thì mỗi người chỉ nói được về điều đang hiện ra với mình." },
  { from: "parmenides", to: "protagoras", kind: "oppose", note: "Parmenides bảo đừng tin điều hiện ra. Protagoras trả lời: ngoài điều hiện ra với ta, ta có gì khác để đo?" },
  { from: "protagoras", to: "socrates", kind: "oppose", note: "Trong đối thoại của Plato, hai ông cãi nhau xem đức hạnh có dạy được không, và cuối buổi gần như đổi chỗ cho nhau." },
  { from: "protagoras", to: "plato", kind: "oppose", note: "Nếu con người là thước đo, sẽ không ai sai. Plato dựng Ý niệm lên để có một chiếc thước không đổi theo người đo." },
  { from: "socrates", to: "plato", kind: "follow", note: "Plato là học trò Socrates và đưa thầy vào hầu hết các đối thoại." },
  { from: "democritus", to: "aristotle", kind: "oppose", note: "Aristotle phê phán nguyên tử luận của Democritus." },
  { from: "plato", to: "aristotle", kind: "follow", note: "Aristotle học ở Học viện của Plato, rồi lấy chính thầy làm đối tượng phê phán." },
];

// d = vì sao sự kiện này đáng để ý khi đọc triết học
export const events = [
  { y: 585, t: "Nhật thực chấm dứt một trận đánh giữa Lydia và Media", d: "Người xưa kể rằng Thales đã tiên đoán nó. Học giả ngày nay không tin, nhưng câu chuyện cho thấy ông nổi tiếng vì điều gì." },
  { y: 546, t: "Ba Tư chiếm vùng Ionia", d: "Quê hương của triết học mất tự chủ. Nhiều người ra đi, và mang cách nghĩ mới tới nam Ý và xứ Thrace." },
  { y: 530, t: "Pythagoras tới Croton, khoảng năm này", d: "Triết học có thêm một trung tâm ở phía tây." },
  { y: 507, t: "Cải cách của Cleisthenes mở đường cho nền dân chủ Athens", d: "Lời nói trước đám đông bắt đầu quyết định việc nước." },
  { y: 494, t: "Ba Tư phá huỷ Miletus", d: "Thành phố của Thales không bao giờ lấy lại được vị thế cũ." },
  { y: 480, t: "Hải quân Hy Lạp thắng Ba Tư ở Salamis", d: "Athens bước ra từ chiến tranh với hạm đội mạnh, sự tự tin và rất nhiều tiền." },
  { y: 447, t: "Athens khởi công đền Parthenon", d: "Thành phố thành nơi thu hút nghệ sĩ, sophist và triết gia khắp nơi." },
  { y: 431, t: "Chiến tranh Peloponnesus giữa Athens và Sparta bắt đầu", d: "Nó kéo dài 27 năm và lôi cả thế giới Hy Lạp vào." },
  { y: 430, t: "Dịch bệnh ở Athens", d: "Thầy thuốc bó tay, người chăm người bệnh cũng chết. Nhiều niềm tin cũ lung lay." },
  { y: 404, t: "Athens đầu hàng, nhóm Ba mươi bạo chúa lên nắm quyền", d: "Critias, người cầm đầu, là họ hàng của Plato và từng theo học Socrates." },
  { y: 399, t: "Socrates bị xử tử", d: "Nền dân chủ vừa phục hồi kết án ông. Plato dành phần đời còn lại để hỏi vì sao chuyện ấy có thể xảy ra." },
  { y: 387, t: "Plato lập Học viện, khoảng năm này", d: "Triết học có một mái trường, và ngôi trường ấy tồn tại khoảng ba thế kỷ." },
  { y: 347, t: "Plato mất, Aristotle rời Athens", d: "Người học trò giỏi nhất không kế tục ngôi trường." },
  { y: 338, t: "Macedonia đánh bại Athens và Thebes ở Chaeronea", d: "Các thành bang không còn tự quyết những việc lớn." },
  { y: 335, t: "Aristotle mở trường Lyceum", d: "Ở đó người ta nghiên cứu từ logic, chính trị tới sinh vật." },
  { y: 323, t: "Alexander Đại đế qua đời", d: "Văn hoá Hy Lạp đã lan tới Ai Cập và châu Á. Một thời kỳ mới của triết học bắt đầu." },
];

export const stuff = [
  { id: "water", who: "thales", label: "Nước", text: "Sự sống cần nước để sinh ra và lớn lên. Vậy nước là khởi đầu." },
  { id: "number", who: "pythagoras", label: "Con số", text: "Một, hai, ba, bốn cộng lại thành mười. Truyền thống Pythagoras thấy trong những con số ấy sự hài hoà của vũ trụ." },
  { id: "fire", who: "heraclitus", label: "Lửa", text: "Lửa giữ hình dạng nhờ không ngừng thay đổi. Thế giới cũng vậy." },
  { id: "one", who: "parmenides", label: "Cái Một", text: "Cái có thì không sinh, không diệt, không đổi, tròn đầy như quả cầu. Thay đổi chỉ là vẻ ngoài." },
  { id: "atom", who: "democritus", label: "Nguyên tử", text: "Những hạt không thể chia nhỏ, đủ mọi hình dạng, móc vào nhau rồi tách ra trong khoảng không." },
];
