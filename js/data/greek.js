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
    body: [
      ["Câu hỏi của ông", "Các nhà thơ trước đó giải thích thế giới bằng chuyện kể về thần linh. Thales hỏi theo cách khác: có một thứ nào làm nền cho tất cả hay không? Thứ nền tảng ấy về sau được gọi là *archē*, tức nguyên lý đầu tiên."],
      ["Câu trả lời: nước", "Thales không để lại cuốn sách nào, nên ta biết ông qua lời người khác. Aristotle đoán lý do ông chọn nước: sự sống sinh ra, được nuôi dưỡng và lớn lên đều cần nước."],
      ["Vì sao vẫn đáng nhớ", "Câu trả lời đã cũ, nhưng cách hỏi thì còn nguyên. Tự nhiên là một trật tự có thể hiểu được, và ta có thể tranh luận về nó. Học giả ngày nay cho rằng chuyện ông tiên đoán nhật thực năm 585 TCN gần như chắc chắn không có thật."],
    ],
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
    body: [
      ["Linh hồn đi qua nhiều kiếp", "Pythagoras dạy rằng linh hồn bất tử và đầu thai sang thân xác khác. Nhà thơ Xenophanes giễu ông: thấy người ta đánh một con chó con, ông xin dừng tay, vì nhận ra trong tiếng kêu của nó linh hồn một người bạn."],
      ["Một cộng đồng sống có kỷ luật", "Khoảng năm 530 TCN ông rời Samos tới Croton. Ở đó ông lập một cộng đồng có nghi lễ và quy tắc riêng. Chuyện phái này cấm ăn đậu nổi tiếng, nhưng ngay các tác giả cổ đại cũng cãi nhau về nó."],
      ["Còn định lý Pythagoras?", "Không có bằng chứng rằng ông đã chứng minh định lý mang tên mình, và người Babylon đã biết quy tắc này từ trước. Những người nối tiếp như Philolaus và Archytas mới đưa truyền thống đi sâu vào con số."],
    ],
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
    body: [
      ["Dòng sông", "Người ta hay kể rằng theo ông, không ai tắm hai lần trên một dòng sông. Mảnh văn đáng tin hơn nói khác đi: sông vẫn là sông ấy, còn nước thì luôn mới. Chính nhờ nước chảy mà sông còn là sông."],
      ["Các mặt đối lập cần nhau", "Ông viết rằng chiến tranh là cha của muôn loài, và xung đột chính là công lý. Dây đàn chỉ ngân khi bị kéo về hai phía. Theo ông, căng thẳng giữa các mặt đối lập giữ cho thế giới đứng vững."],
      ["Ngọn lửa", "Ông ví thế giới với ngọn lửa luôn sống: lúc nào cũng cháy, lúc nào cũng đổi, mà vẫn giữ hình dạng. Lửa vừa là chất, vừa là hình ảnh của một trật tự không đứng yên."],
    ],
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
    body: [
      ["Cuộc gặp nữ thần", "Ông viết triết học bằng thơ. Một cỗ xe đưa ông tới nơi ở của Đêm, và một nữ thần không tên chỉ cho ông hai con đường tìm hiểu: con đường của *cái có* và con đường của *cái không có*. Con đường thứ hai không đi được, vì không thể nghĩ hay nói về cái không có."],
      ["Từ đó suy ra điều gì?", "Nếu cái có được sinh ra, nó phải đến từ cái không có, mà điều đó thì không thể. Vậy cái có không sinh, không diệt, trọn vẹn và đứng yên. Ông ví nó với một quả cầu tròn đều từ tâm ra mọi phía."],
      ["Một thách thức cho người sau", "Từ đây, ai muốn nói về thay đổi đều phải trả lời Parmenides. Các nhà nguyên tử luận tìm lối ra bằng nguyên tử và khoảng không. Plato cũng mang ơn ông khi nghĩ về những gì vĩnh cửu."],
    ],
    quote: { text: "Không sinh ra và không mất đi, trọn vẹn và đồng nhất, đứng yên và hoàn hảo.", note: "Mảnh 8, dòng 3–4, tả “cái có”. Dịch từ bản tiếng Anh." },
    think: { q: "Giác quan nói thế giới luôn đổi. Lý lẽ nói thay đổi là không thể. Bạn tin bên nào?", a: [
      ["Tin lý lẽ", "Bạn đi cùng Parmenides và học trò ông là Zeno xứ Elea, người dựng các nghịch lý để cho thấy chuyển động dẫn tới mâu thuẫn."],
      ["Tin giác quan", "Vậy lý lẽ kia phải sai ở đâu đó. Tìm ra chỗ sai là việc mà Democritus, Plato và Aristotle đều thử làm, mỗi người một cách."],
    ] },
    sources: [sep("parmenides", "Parmenides"), wiki],
  },
  {
    id: "socrates", name: "Socrates", greek: "Σωκράτης", born: 469, died: 399, fuzzy: "",
    dates: "469 – 399 TCN", place: "Athens", school: "Cổ điển (Classical)",
    tag: "Hãy xem xét đời mình",
    lead: "Socrates không viết gì. Ông chỉ hỏi, và những câu hỏi ấy đổi hướng triết học từ trời sao sang đời sống con người.",
    body: [
      ["Người đi hỏi", "Cha ông là thợ đá, mẹ ông là bà đỡ. Ông từng cầm khiên ra trận cho Athens. Ở quảng trường, ông hỏi người ta can đảm là gì, yêu là gì, công bằng là gì, rồi hỏi tiếp cho tới khi họ nhận ra mình chưa thật sự biết."],
      ["Phiên toà năm 399 TCN", "Ông bị buộc tội bất kính với thần linh của thành bang và làm hư thanh niên. Toà tuyên án tử hình. Ông bình thản uống chén độc cần."],
      ["Ảnh hưởng", "Ta biết Socrates chủ yếu qua Plato và Xenophon, nên khó tách con người thật khỏi nhân vật. Dù vậy, gần như mọi trường phái cổ đại đều nhận ông là người mở đường hoặc là hình mẫu, trừ phái Epicurus."],
    ],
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
    body: [
      ["Trả lời Parmenides", "Từng nguyên tử giống với cái có của Parmenides: không sinh, không diệt, không đổi. Thứ thay đổi chỉ là cách chúng tụ lại và tách ra. Muốn vậy phải có khoảng không để chúng di chuyển."],
      ["Vị ngọt nằm ở đâu?", "Nguyên tử chỉ khác nhau ở hình dạng, kích thước và cách sắp xếp. Ngọt, đắng, nóng, lạnh và màu sắc nảy sinh khi chúng chạm vào giác quan ta. Những lớp nguyên tử mỏng bong ra từ vật và đập vào mắt, nhờ đó ta nhìn thấy."],
      ["Triết gia hay cười", "Người xưa gọi ông là triết gia hay cười. Ông coi điều tốt là sự vui vẻ an nhiên (*euthymia*), có được nhờ sống chừng mực và bớt sợ hãi."],
    ],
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
    body: [
      ["Học trò của Socrates", "Plato viết triết học bằng đối thoại, và Socrates thường là nhân vật chính. Ranh giới giữa ý của thầy và ý của trò tới nay vẫn khó vạch. Khoảng năm 387 TCN, ông lập Học viện ở Athens."],
      ["Ý niệm", "Có nhiều vật đẹp, mỗi vật đẹp một kiểu và rồi đều phai tàn. Nhưng nhờ đâu ta gọi tất cả là *đẹp*? Plato trả lời: nhờ chính cái Đẹp, một Ý niệm không đổi, chỉ nắm được bằng lý trí."],
      ["Linh hồn và thành bang", "Trong *Cộng hoà* (Republic), linh hồn có ba phần: lý trí, khí phách và ham muốn. Thành bang cũng có ba tầng lớp tương ứng. Công bằng là khi mỗi phần làm đúng việc của mình, dưới sự dẫn dắt của hiểu biết."],
    ],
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
    body: [
      ["Từ Học viện tới Lyceum", "Mười bảy tuổi ông tới Athens học ở Học viện và ở lại cho tới khi Plato mất năm 347 TCN. Năm 343 ông dạy cậu bé sau này là Alexander Đại đế. Năm 335 ông mở trường riêng, trường Lyceum, nghiên cứu từ sinh vật, logic tới kịch nghệ."],
      ["Bốn nguyên nhân", "Muốn hiểu một bức tượng, hãy hỏi bốn câu. Nó làm bằng gì? Bằng đồng. Hình dạng nào khiến nó là bức tượng này? Ai tạo ra nó? Người đúc tượng. Và nó để làm gì? Để tôn vinh ai đó. Hiểu một vật là trả lời được cả bốn."],
      ["Logic", "Ông xây dựng lý thuyết về suy luận đúng. Mọi người đều phải chết, Socrates là người, vậy Socrates phải chết. Suy luận này đúng nhờ hình thức của nó, dù bạn thay Socrates bằng bất kỳ ai."],
    ],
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
  { from: "socrates", to: "plato", kind: "follow", note: "Plato là học trò Socrates và đưa thầy vào hầu hết các đối thoại." },
  { from: "democritus", to: "aristotle", kind: "oppose", note: "Aristotle phê phán nguyên tử luận của Democritus." },
  { from: "plato", to: "aristotle", kind: "follow", note: "Aristotle học ở Học viện của Plato, rồi lấy chính thầy làm đối tượng phê phán." },
];

// Người đời sau, sẽ nối khi các thời kỳ tiếp theo hoàn thành.
export const later = {
  heraclitus: "phái Khắc kỷ", democritus: "Epicurus", socrates: "Zeno xứ Citium và Kierkegaard",
  plato: "Plotinus và Schopenhauer", aristotle: "Avicenna, Thomas Aquinas và Hannah Arendt",
};

export const events = [
  { y: 585, t: "Nhật thực mà người xưa kể rằng Thales đã tiên đoán" },
  { y: 530, t: "Pythagoras tới Croton, khoảng năm này" },
  { y: 507, t: "Cải cách của Cleisthenes mở đường cho nền dân chủ Athens" },
  { y: 490, t: "Trận Marathon: Athens đẩy lùi quân Ba Tư" },
  { y: 480, t: "Trận Salamis: hải quân Hy Lạp thắng Ba Tư" },
  { y: 447, t: "Athens khởi công đền Parthenon" },
  { y: 431, t: "Chiến tranh Peloponnesus giữa Athens và Sparta bắt đầu" },
  { y: 404, t: "Athens đầu hàng Sparta" },
  { y: 399, t: "Socrates bị xử tử" },
  { y: 387, t: "Plato lập Học viện, khoảng năm này" },
  { y: 347, t: "Plato mất, Aristotle rời Athens" },
  { y: 335, t: "Aristotle mở trường Lyceum" },
  { y: 323, t: "Alexander Đại đế qua đời" },
];

export const stuff = [
  { id: "water", who: "thales", label: "Nước", text: "Sự sống cần nước để sinh ra và lớn lên. Vậy nước là khởi đầu." },
  { id: "number", who: "pythagoras", label: "Con số", text: "Một, hai, ba, bốn cộng lại thành mười. Truyền thống Pythagoras thấy trong những con số ấy sự hài hoà của vũ trụ." },
  { id: "fire", who: "heraclitus", label: "Lửa", text: "Lửa giữ hình dạng nhờ không ngừng thay đổi. Thế giới cũng vậy." },
  { id: "one", who: "parmenides", label: "Cái Một", text: "Cái có thì không sinh, không diệt, không đổi, tròn đầy như quả cầu. Thay đổi chỉ là vẻ ngoài." },
  { id: "atom", who: "democritus", label: "Nguyên tử", text: "Những hạt không thể chia nhỏ, đủ mọi hình dạng, móc vào nhau rồi tách ra trong khoảng không." },
];
