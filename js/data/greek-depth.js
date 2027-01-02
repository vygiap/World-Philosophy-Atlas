// Chiều sâu cho từng triết gia Hy Lạp: bối cảnh, tư tưởng lớn, điều đã thay đổi.
// ctx.ev    = [năm TCN, sự kiện]; tuổi của triết gia được tính tự động.
// ctx.so    = cách người đời sau nối bối cảnh với tư tưởng. Đây là diễn giải, không phải dữ kiện.
// ideas     = luận điểm, từng bước lý lẽ, chỗ quan trọng, và chỗ còn bị phản bác.
// ripples   = [thời điểm, ai hoặc điều gì, nối tiếp ra sao].
const SEP = "https://plato.stanford.edu/entries/";
const sep = (slug, title) => ({ title: `${title} (Stanford Encyclopedia of Philosophy)`, url: `${SEP}${slug}/` });
const wp = (slug, title) => ({ title: `${title} (Wikipedia)`, url: `https://en.wikipedia.org/wiki/${slug}` });
const ionia = { title: "Ionia (World History Encyclopedia)", url: "https://www.worldhistory.org/ionia/" };
const democracy = { title: "Athenian Democracy (World History Encyclopedia)", url: "https://www.worldhistory.org/Athenian_Democracy/" };
const thirty = wp("Thirty_Tyrants", "Thirty Tyrants");

export const depth = {
  thales: {
    ctx: {
      h: "Bến cảng nơi các câu chuyện gặp nhau",
      p: [
        "Miletus là một trong những thành phố Hy Lạp giàu nhất thời ấy. Tàu của nó đi lại giữa Ai Cập, Lưỡng Hà và Biển Đen, và nó lập nhiều thuộc địa dọc đường. Người Miletus gặp đủ loại thần linh, đủ loại chuyện kể về nguồn gốc thế giới, cùng với toán học Ai Cập và thiên văn Babylon.",
        "Thành phố cũng sống cạnh các đế quốc. Vương quốc Lydia ở ngay phía đông, rồi Ba Tư nuốt Lydia và cả vùng Ionia. Sử gia Herodotus kể rằng Thales từng khuyên các thành phố Ionia lập một hội đồng chung để tự vệ. Họ không nghe.",
      ],
      ev: [[585, "Nhật thực xảy ra giữa trận đánh của quân Lydia và quân Media. Hai bên hoảng sợ rồi giảng hoà."], [560, "Croesus lên ngôi ở Lydia và buộc các thành phố Ionia thần phục, nhưng để họ khá tự chủ."], [546, "Ba Tư hạ Lydia, rồi lần lượt chiếm vùng Ionia."]],
      so: "Khi mỗi dân tộc bạn buôn bán cùng lại kể một chuyện khác về cách thế giới ra đời, bạn dễ hỏi: bỏ hết các câu chuyện đi thì còn lại gì để giải thích? Giàu có cũng cho một số người thì giờ để hỏi. Nhưng nhiều thành phố khác cũng giàu mà không có Thales, nên đây là điều kiện thuận lợi hơn là nguyên nhân.",
    },
    ideas: [
      { h: "Thế giới tự giải thích được", p: "Nhà thơ Hesiod kể nguồn gốc thế giới như một gia phả thần linh. Thales đi tìm một thứ nằm ngay trong thế giới, làm nền cho mọi thứ khác. Về sau người ta gọi nó là *archē*, nguyên lý đầu tiên.",
        steps: ["Mọi vật quanh ta sinh ra, biến đổi rồi mất đi.", "Nhưng không thứ gì tự dưng hiện ra từ hư không.", "Vậy phải có một thứ nền tảng mà mọi vật từ đó sinh ra và trở về.", "Hạt giống, thức ăn và sự sống đều cần ẩm. Thứ nền tảng ấy có lẽ là nước."],
        why: "Đằng sau vẻ muôn hình muôn vẻ có một sự thống nhất, và trí óc con người tìm ra được nó. Mọi ngành khoa học về sau đều đặt cược vào niềm tin này.",
        doubt: "Thales không để lại chữ nào. Lý lẽ trên do Aristotle dựng lại hơn hai trăm năm sau, và chính Aristotle cũng nói mình đang phỏng đoán." },
      { h: "Một câu trả lời có thể bị cãi lại", p: "Không ai bác bỏ được một câu chuyện thần thoại, người ta chỉ kể một chuyện khác. Còn câu “mọi thứ là nước” thì có thể sai, và người cùng thành phố đã nói ngay là nó sai.",
        steps: ["Anaximander hỏi: nếu nền tảng là nước thì cái khô và cái nóng, vốn đối lập với nước, từ đâu ra?", "Ông đề nghị một thứ không có tính chất xác định, gọi là *apeiron*.", "Anaximenes lại chọn khí. Khí loãng ra thành lửa, đặc lại thành gió, mây, nước, đất, đá."],
        why: "Chỉ trong vài thế hệ, người sau tôn trọng người trước bằng cách sửa lời người trước. Triết gia Karl Popper coi truyền thống phê phán ấy là món quà lớn nhất của người Ionia.",
        doubt: "Ranh giới giữa thần thoại và lý lẽ không sắc nét như ta hay kể. Chính Thales được cho là đã nói mọi vật đầy thần linh. Chuyện ông tiên đoán nhật thực năm 585 TCN gần như chắc chắn không chính xác." },
    ],
    impact: {
      before: "Muốn biết vì sao có động đất, người ta hỏi thần nào đang giận.", after: "Người ta có thể hỏi thế giới làm bằng gì và vận hành ra sao, rồi tranh luận xem câu trả lời nào có lý hơn.",
      ripples: [["Thế kỷ 6 TCN", "Anaximander và Anaximenes", "giữ nguyên câu hỏi, thay câu trả lời."], ["Thế kỷ 4 TCN", "Aristotle", "mở đầu lịch sử triết học bằng tên Thales, và cách kể này còn theo ta đến giờ."], ["Ngày nay", "Vật lý hiện đại", "vẫn tìm vài thành phần và quy luật cơ bản đứng sau mọi vật. Đây là sự giống nhau về câu hỏi, không phải ảnh hưởng trực tiếp."]],
    },
    src: [ionia, { title: "The Merits of the Milesians (Philosophy Now)", url: "https://philosophynow.org/issues/69/The_Merits_of_the_Milesians" }, wp("Eclipse_of_Thales", "Eclipse of Thales")],
  },

  pythagoras: {
    ctx: {
      h: "Rời một bạo chúa, tới miền đất mới",
      p: [
        "Samos thời Pythagoras là một đảo giàu, do Polycrates cai trị như một bạo chúa. Theo một nguồn cổ, khoảng bốn mươi tuổi ông thấy không chịu nổi nữa và bỏ đi. Ông tới Croton, một thuộc địa Hy Lạp ở nam Ý nổi tiếng về lực sĩ và thầy thuốc.",
        "Các thành phố mới ở miền tây chưa có nếp cũ vững chắc, nên một lối sống mới dễ có chỗ. Nhiều người theo Pythagoras giữ chức vụ lớn ở Croton. Khoảng năm 510 TCN, phe chống đối nổi dậy và tấn công họ. Ông lánh sang Metapontum và mất ở đó.",
      ],
      ev: [[535, "Polycrates nắm quyền ở Samos, khoảng năm này."], [530, "Pythagoras tới Croton, khoảng năm này."], [510, "Croton phá huỷ thành phố láng giềng Sybaris. Cũng khoảng lúc ấy, những người theo Pythagoras bị tấn công."]],
      so: "Với người Hy Lạp thời Homer, chết là thành một cái bóng mờ nhạt dưới âm phủ, dù bạn sống tốt hay xấu. Trong một thế kỷ nhiều biến động, lời hứa rằng linh hồn còn đi tiếp, và cách sống bây giờ có ý nghĩa cho về sau, hẳn rất có sức hút. Nó cũng gắn những người xa quê thành một cộng đồng.",
    },
    ideas: [
      { h: "Bạn là linh hồn của bạn", p: "Pythagoras dạy rằng linh hồn bất tử và đầu thai sang những thân xác khác, kể cả thân con vật.",
        steps: ["Nếu linh hồn người bạn cũ có thể ở trong một con chó, thì thân xác không phải là điều làm nên người ấy.", "Vậy con người thật của ta là linh hồn, còn thân xác chỉ là nơi nó ở tạm.", "Mọi loài có linh hồn đều là họ hàng với nhau.", "Cho nên cách ta ăn, nói, im lặng và cư xử là việc hệ trọng."],
        why: "Đây là một trong những lần sớm nhất ở Hy Lạp có người tách “con người thật” khỏi thân xác. Ý này đi qua Plato rồi thấm vào cách phương Tây nghĩ về linh hồn.",
        doubt: "Nếu không nhớ gì về kiếp trước, thì theo nghĩa nào người đó vẫn là bạn? Locke sẽ hỏi đúng câu này vào thế kỷ 17." },
      { h: "Cái đẹp có tỷ lệ của nó", p: "Truyền thống mang tên ông tìm ra rằng những quãng nhạc nghe êm tai ứng với tỷ lệ của các số nhỏ: 2 : 1, 3 : 2, 4 : 3. Bạn có thể tự nghe ở phần dưới.",
        steps: ["Êm tai tưởng là chuyện cảm giác.", "Nhưng sau cảm giác ấy có một tỷ lệ chính xác giữa độ dài các dây đàn.", "Có thể những trật tự khác, như chuyển động của các vì sao, cũng có con số đứng sau."],
        why: "Con số không chỉ để đếm hàng hoá. Nó cho thấy cấu trúc mà mắt và tai không tự nhận ra. Ngày nay ta viết định luật tự nhiên bằng toán học và ít khi thấy điều đó lạ lùng đến mức nào.",
        doubt: "Nguồn sớm gắn phát hiện này với Hippasus và Philolaus, không phải với chính Pythagoras. Cũng không có bằng chứng nào rằng ông đã chứng minh định lý mang tên mình. Người Babylon đã biết quy tắc ấy từ trước." },
    ],
    impact: {
      before: "Triết lý là điều để biết. Con số là thứ để đếm.", after: "Triết lý có thể là một lối sống chung, có kỷ luật. Con số có thể là chìa khoá để hiểu trật tự của thế giới.",
      ripples: [["Cuối thế kỷ 5 TCN", "Philolaus", "đưa giới hạn, tỷ lệ và con số vào lời giải thích về vũ trụ."], ["Thế kỷ 4 TCN", "Plato", "nhắc đến Pythagoras như người lập ra một lối sống, và cho toán học một chỗ trọng yếu trong việc dạy triết gia."], ["1619", "Johannes Kepler", "viết *Sự hài hoà của thế giới* (Harmonices Mundi). Ông vẫn tìm hài hoà trong vũ trụ, nhưng đặt nền ở hình học thay cho con số thuần tuý."]],
    },
    src: [wp("Crotone", "Crotone"), wp("Cylon_of_Croton", "Cylon of Croton"), sep("kepler", "Johannes Kepler")],
  },

  heraclitus: {
    ctx: {
      h: "Một thành phố giữa hai thế giới",
      p: [
        "Ephesus là thành phố lớn của vùng Ionia, nổi tiếng với đền thờ nữ thần Artemis. Suốt đời Heraclitus, nó nằm dưới quyền Ba Tư. Ông thuộc dòng dõi quý tộc, và người ta kể rằng ông nhường tước “vua” theo nghi lễ cho em trai.",
        "Khi ông trưởng thành, các thành phố Ionia nổi dậy chống Ba Tư và thua. Miletus, quê của Thales, bị tàn phá năm 494 TCN. Trong nhà cũng không yên: dân Ephesus đuổi Hermodorus, người mà Heraclitus cho là giỏi nhất trong họ. Ông viết rằng người lớn ở đó nên treo cổ hết đi và để thành phố lại cho trẻ con.",
      ],
      ev: [[499, "Các thành phố Ionia nổi dậy chống Ba Tư."], [498, "Quân nổi dậy đốt Sardis, rồi bị đánh tan gần Ephesus."], [494, "Ba Tư phá Miletus. Theo Herodotus, phần lớn đàn ông bị giết, phụ nữ và trẻ em thành nô lệ."]],
      so: "Ông viết “chiến tranh là cha của muôn loài” khi chung quanh đang có chiến tranh thật. Ta không biết chắc mảnh văn nào viết vào lúc nào, nên không thể nói cuộc nổi dậy sinh ra tư tưởng ấy. Nhưng một người thấy thành phố đổi chủ, luật lệ đổi thay và đám đông đuổi người giỏi có lý do để hỏi: giữa tất cả những thứ ấy, điều gì còn đứng vững?",
    },
    ideas: [
      { h: "Còn là mình nhờ thay đổi", p: "Người ta hay tóm Heraclitus bằng câu “không ai tắm hai lần trên một dòng sông”. Mảnh văn đáng tin hơn nói một điều tinh tế hơn: sông vẫn là sông ấy, còn nước thì luôn mới.",
        steps: ["Một dòng sông mà nước ngừng chảy thì thành ao, không còn là sông.", "Vậy sự thay đổi của nước không phá huỷ dòng sông. Nó làm nên dòng sông.", "Ngọn lửa cũng thế. Cơ thể bạn cũng thế.", "Cho nên có những thứ chỉ giữ được mình bằng cách không ngừng đổi."],
        why: "Thông thường ta nghĩ cái bền là cái đứng yên. Ông cho thấy cái bền có thể là một quá trình. Sinh học ngày nay cũng mô tả cơ thể sống như vậy.",
        doubt: "Plato đọc ông triệt để hơn: mọi thứ đều trôi, không gì ở lại. Nếu thế thật thì ta không thể gọi tên hay biết chắc điều gì. Học giả vẫn tranh luận xem ông nghĩ theo nghĩa nào." },
      { h: "Các mặt đối lập thuộc về nhau", p: "Nước biển vừa trong lành nhất vừa độc nhất: cá uống được, người thì không. Con đường đi lên cũng là con đường đi xuống.",
        steps: ["Ta quen tách đôi: ngày và đêm, sống và chết, chiến tranh và hoà bình.", "Nhưng mỗi bên chỉ có nghĩa nhờ bên kia, và bên này luôn chuyển thành bên kia.", "Dây cung chỉ dùng được vì nó bị kéo về hai phía.", "Trật tự chung trong những căng thẳng ấy, ông gọi là *logos*."],
        why: "Xung đột không nhất thiết là trục trặc cần xoá bỏ. Nó có thể là thứ giữ cho toàn bộ đứng vững. Và *logos* là của chung, dù phần đông sống như thể mỗi người có một hiểu biết riêng.",
        doubt: "Aristotle cho rằng ông vi phạm luật mâu thuẫn: một vật không thể vừa thế này vừa không thế này. Người bênh ông đáp rằng nước biển trong lành và độc theo hai phương diện khác nhau, nên không có mâu thuẫn." },
    ],
    impact: {
      before: "Câu hỏi là thế giới làm từ thứ gì.", after: "Câu hỏi thành: điều gì giữ cho thế giới là một trật tự, khi mọi thứ trong nó đều đổi?",
      ripples: [["Thế kỷ 4 TCN", "Plato", "nhận rằng thế giới cảm giác luôn trôi, nên đi tìm đối tượng của hiểu biết ở nơi khác."], ["Từ thế kỷ 3 TCN", "Zeno xứ Citium và phái Khắc kỷ", "lấy lửa và *logos* của ông làm nền cho vật lý của mình: cả vũ trụ thấm một lý tính chung."], ["Thế kỷ 19", "Hegel", "thấy ở ông người đi trước của phép biện chứng, nơi đối lập đẩy tư tưởng đi tới."], ["Thế kỷ 20", "Triết học quá trình", "cho rằng thực tại gồm những diễn biến, không phải những vật đứng yên."]],
    },
    src: [wp("Ionian_Revolt", "Ionian Revolt")],
  },

  parmenides: {
    ctx: {
      h: "Thành phố của những người chạy nạn",
      p: [
        "Khoảng năm 545 TCN, quân Ba Tư vây Phocaea ở bờ đông biển Aegea. Dân thành phố lên thuyền bỏ đi. Sau nhiều năm lênh đênh, họ lập Elea ở bờ tây nước Ý. Parmenides sinh ra ở đó khoảng hai mươi năm sau.",
        "Một thành phố mới phải tự đặt luật cho mình. Một nguồn cổ nói chính Parmenides đã soạn luật cho Elea. Nam Ý lúc này cũng có nhiều người theo Pythagoras. Nói cách khác, ông sống ở nơi mà việc lập luận và phân xử là chuyện sống còn.",
      ],
      ev: [[510, "Phái Pythagoras bị tấn công ở Croton, cũng thuộc nam Ý."], [480, "Người Hy Lạp thắng Ba Tư ở Salamis. Cùng thời gian này, người Hy Lạp ở Sicily thắng Carthage."], [450, "Theo đối thoại của Plato, Parmenides khoảng 65 tuổi tới Athens và trò chuyện với Socrates còn trẻ. Có thể Plato tưởng tượng ra cuộc gặp này."]],
      so: "Bài thơ của ông đầy ngôn ngữ toà án: nữ thần Công lý giữ cửa, cái có bị “xiềng” trong giới hạn, và người nghe phải *phán xử bằng lý lẽ*. Có thể một người làm luật đã đem sự chặt chẽ ấy vào triết học. Đó là một gợi ý hấp dẫn, nhưng ta không có bằng chứng trực tiếp.",
    },
    ideas: [
      { h: "Từ “có” suy ra cả thế giới", p: "Parmenides viết một bài thơ, trong đó một nữ thần chỉ cho ông hai con đường tìm hiểu: con đường của *cái có* và con đường của *cái không có*.",
        steps: ["Bạn không thể nghĩ về cái hoàn toàn không có. Nghĩ tới là đã nghĩ tới một cái gì.", "Nếu cái có được sinh ra, nó phải đến từ cái không có. Điều đó vừa bị loại.", "Nếu nó mất đi, nó phải thành cái không có. Cũng bị loại.", "Vậy cái có không sinh, không diệt, trọn vẹn và đứng yên, như một quả cầu tròn đều."],
        why: "Đây là chuỗi suy luận dài đầu tiên còn lại của triết học phương Tây. Ông không kể, không đoán. Ông bắt đầu từ một điều khó chối cãi rồi đi từng bước, và kết luận có sức nặng dù nghe rất lạ.",
        doubt: "Từ “có” mang nhiều nghĩa: tồn tại, là thế này, là thật. Khi nói “phòng này không có voi”, ta đâu nghĩ tới hư vô. Nhiều người cho rằng lý lẽ trượt từ nghĩa này sang nghĩa kia. Học giả còn bất đồng cả việc ông có thật sự chối bỏ thế giới ta thấy hay không." },
      { h: "Khi mắt và lý lẽ cãi nhau", p: "Nữ thần dặn ông đừng để thói quen kéo mình theo “con mắt không mục đích và cái tai ù vang”, mà hãy phán xử bằng lý lẽ.",
        steps: ["Giác quan bảo mọi thứ đang đổi.", "Lý lẽ bảo thay đổi là không thể.", "Một trong hai phải nhường. Parmenides chọn lý lẽ."],
        why: "Lần đầu tiên câu hỏi “thế giới là gì” kéo theo câu hỏi “ta dựa vào đâu để biết”. Cuộc tranh luận giữa lý trí và kinh nghiệm, từ Plato tới Descartes và Kant, bắt đầu từ chỗ này.",
        doubt: "Chính ông lại viết cả một phần dài về bầu trời, và là một trong những người đầu tiên nói trăng sáng nhờ phản chiếu mặt trời. Người không tin mắt mình đã nhìn trời rất kỹ." },
    ],
    impact: {
      before: "Mỗi người nêu một chất làm nền rồi kể thế giới từ đó ra đời thế nào.", after: "Trước khi kể, phải chứng minh thay đổi là có thể. Ai muốn nói về tự nhiên đều phải trả lời Parmenides trước.",
      ripples: [["Thế kỷ 5 TCN", "Zeno xứ Elea", "dựng các nghịch lý, như Achilles không đuổi kịp con rùa, để bênh thầy."], ["Thế kỷ 5 TCN", "Democritus và các nhà nguyên tử luận", "giữ cái có không đổi, nhưng chia nó thành vô số hạt và thêm khoảng không."], ["Thế kỷ 4 TCN", "Plato", "cho các Ý niệm những nét của cái có: không sinh, không đổi, chỉ nắm được bằng lý trí."], ["Từ đó về sau", "Siêu hình học", "môn học hỏi “có” nghĩa là gì. Parmenides được xem là một người khai sinh ra nó."]],
    },
    src: [wp("Velia", "Velia")],
  },

  protagoras: {
    ctx: {
      h: "Khi lời nói bắt đầu có giá",
      p: [
        "Ở Athens dân chủ, việc nước được quyết định bằng lời nói trước đám đông. Ra toà cũng vậy: không có luật sư, mỗi người tự bênh vực mình. Ai nói giỏi thì được nghe. Nhưng trường học thời ấy chỉ dạy chữ, nhạc và thể dục.",
        "Các sophist lấp chỗ trống đó. Họ đi dạy khắp nơi và lấy tiền công, điều làm nhiều gia đình cũ khó chịu. Protagoras là người thân với Pericles, và năm 444 TCN được giao soạn luật cho Thurii, thuộc địa mới ở nam Ý. Plutarch kể hai ông từng cãi nhau trọn một ngày: một người bị ngọn lao ném trúng trong cuộc thi, vậy lỗi ở ngọn lao, ở người ném, hay ở người tổ chức?",
      ],
      ev: [[480, "Hạm đội Hy Lạp thắng Ba Tư ở Salamis. Abdera, quê ông, vừa nằm trên đường quân Ba Tư đi qua."], [444, "Pericles giao cho ông soạn luật cho Thurii."], [431, "Chiến tranh Peloponnesus bắt đầu."], [430, "Dịch bệnh ở Athens. Năm sau Pericles mất."]],
      so: "Một người đi qua nhiều thành phố thấy mỗi nơi có luật và thần linh riêng, và nơi nào cũng tin mình đúng. Người ấy lại sống bằng nghề dạy tranh luận. Dễ hiểu vì sao câu hỏi của ông không còn là “thế giới thật ra ra sao” mà là “nó ra sao với ta, và ta cùng quyết thế nào”.",
    },
    ideas: [
      { h: "Con người là thước đo", p: "Parmenides bảo đừng tin giác quan, vì nó trái với lý lẽ. Protagoras hỏi ngược lại: bỏ cái hiện ra với ta đi thì ta còn đứng ở đâu để nói về thế giới?",
        steps: ["Cùng một cơn gió, người này thấy lạnh, người kia thì không.", "Hỏi cơn gió *tự nó* lạnh hay không thì chẳng ai trả lời được, vì ai trả lời cũng đang cảm nhận.", "Vậy gió lạnh với người thấy lạnh, và không lạnh với người không thấy lạnh. Cả hai đều nói đúng.", "Điều gì hiện ra với ai thì là thật với người ấy. Con người là thước đo."],
        why: "Lần đầu người biết được đặt vào giữa bức tranh. Từ đây, ai nói về sự thật cũng phải trả lời thêm một câu: sự thật đối với ai?",
        doubt: "Plato gài bẫy: nếu ý kiến nào cũng đúng, thì ý kiến “Protagoras sai” cũng đúng. Người bênh ông đáp rằng nó chỉ đúng *với người nghĩ như thế*. Nhưng nếu vậy, hai người có còn đang cãi nhau về cùng một điều không?" },
      { h: "Chuyện gì cũng có hai lý lẽ", p: "Ông dạy học trò lập luận cho cả hai phía của một vấn đề. Người ta tố ông làm cho lý lẽ yếu thành mạnh.",
        steps: ["Về mọi chuyện đều có hai lý lẽ chống nhau.", "Chỉ nghe một bên thì bên ấy luôn có vẻ đúng.", "Vậy hãy tập bênh phía mình không theo, cho tới khi nó đứng vững.", "Sau đó hẵng chọn lý lẽ *tốt hơn*, như thầy thuốc giúp người bệnh đi từ trạng thái xấu sang trạng thái tốt hơn."],
        why: "Toà án, nghị trường và lớp học của ta đều dựa vào thói quen này: nghe đủ hai bên rồi mới quyết.",
        doubt: "Nếu không có điều đúng chung, “tốt hơn” là tốt hơn theo thước nào? Người nói giỏi cũng có thể thắng dù mình sai. Đây là nỗi sợ khiến Plato dành cả đời chống các sophist." },
      { h: "Ai cũng có phần trong việc nước", p: "Trong đối thoại mang tên ông, Plato để Protagoras kể một thần thoại về buổi đầu của loài người.",
        steps: ["Prometheus cho con người lửa và nghề nghiệp. Nhưng khi tụ lại, họ hại nhau, rồi lại tản ra và chết dần.", "Zeus sai Hermes đem xuống lòng tôn trọng và ý thức về lẽ phải.", "Hermes hỏi: chia cho vài người, như nghề y, hay chia cho tất cả?", "Cho tất cả. Một thành phố không đứng được nếu chỉ vài người có chúng."],
        why: "Đây là một trong những lời biện hộ cổ nhất cho nền dân chủ. Đóng giày thì hỏi thợ giày, nhưng về công bằng thì ai cũng có quyền góp lời. Và vì đức hạnh học được, giáo dục là việc của cả thành phố.",
        doubt: "Ta chỉ biết bài nói này qua Plato, đối thủ của ông. Trước đó Socrates đã hỏi vặn: nếu đức hạnh dạy được, sao cha giỏi lại có con hư? Protagoras đáp rằng ai cũng được dạy đức hạnh, chỉ là năng khiếu mỗi người mỗi khác." },
    ],
    impact: {
      before: "Người khôn ngoan nói cho ta biết thế giới thật ra thế nào.", after: "Người ta phải hỏi thêm: thật đối với ai, và vì sao tôi nên tin lý lẽ này hơn lý lẽ kia?",
      ripples: [["Thế kỷ 4 TCN", "Plato", "viết *Protagoras* và *Theaetetus* để trả lời ông. Ý niệm của Plato là lời đáp cho câu “con người là thước đo”."], ["Thế kỷ 4 TCN", "Aristotle", "bênh nguyên tắc không mâu thuẫn để chống ông: một điều không thể vừa đúng vừa sai."], ["Khoảng năm 200", "Sextus Empiricus", "chép lại lời ông, rồi tự tách mình ra: người hoài nghi ngưng phán đoán, còn Protagoras thì khẳng định."]],
    },
    src: [wp("Protagoras", "Protagoras")],
  },
  socrates: {
    ctx: {
      h: "Lớn lên trong vinh quang, chết sau thất bại",
      p: [
        "Socrates lớn lên khi Athens ở đỉnh cao. Đền Parthenon đang được dựng. Mọi công dân nam có thể lên tiếng ở đại hội, và nhiều chức vụ chọn bằng bốc thăm. Nhưng công dân chỉ chiếm khoảng 10 đến 20% dân số. Phụ nữ, nô lệ và người ngoại quốc đứng ngoài.",
        "Trong nền dân chủ ấy, nói giỏi là có quyền lực. Các *sophist* đi khắp nơi dạy thuật hùng biện và thu tiền rất cao. Rồi chiến tranh với Sparta kéo dài 27 năm, kèm một trận dịch mà theo một số ước tính đã giết tới một phần ba dân thành.",
        "Athens thua năm 404 TCN. Sparta dựng lên nhóm Ba mươi bạo chúa, giết khoảng 1.500 người không xét xử. Cầm đầu là Critias, từng theo học Socrates. Dân chủ được lập lại năm sau. Bốn năm sau nữa, Socrates ra toà.",
      ],
      ev: [[447, "Athens khởi công đền Parthenon."], [430, "Dịch bệnh bùng phát ở Athens, năm thứ hai của chiến tranh."], [424, "Socrates cầm khiên trong trận thua ở Delium. Đồng đội khen ông bình tĩnh lúc rút lui."], [406, "Đại hội công dân đòi xử chung các vị tướng trong một lần, trái luật. Socrates đang trực và phản đối tới cùng. Sáu người vẫn bị xử tử."], [404, "Nhóm Ba mươi ra lệnh cho ông đi bắt Leon xứ Salamis. Ông bỏ về nhà."], [399, "Ông bị kết án tử hình."]],
      so: "Một thành phố đầy người biết cách thuyết phục, nhưng ít ai dừng lại hỏi điều mình đang thuyết phục có đúng không. Thành phố ấy đã bỏ phiếu cho những quyết định mà sau đó chính nó hối tiếc. Câu hỏi “công bằng là gì” của Socrates không hề trừu tượng với người vừa sống qua các năm đó. Nó cũng giúp ta hiểu, dù không biện minh, vì sao nhiều người sợ ông.",
    },
    ideas: [
      { h: "Biết rằng mình không biết", p: "Một người bạn hỏi đền Delphi có ai khôn hơn Socrates không. Lời đáp là không có ai. Ông thấy lạ, nên đi hỏi những người nổi tiếng hiểu biết.",
        steps: ["Một người tin chắc mình biết, ví dụ, can đảm là gì.", "Socrates hỏi thêm vài điều mà chính người ấy cũng đồng ý.", "Ghép lại, những điều ấy mâu thuẫn với câu trả lời đầu tiên.", "Người ấy không mất kiến thức nào cả. Người ấy chỉ mất ảo tưởng là mình đã biết."],
        why: "Cách hỏi này gọi là *elenchus*. Nó không cần thầy, sách hay thần linh. Bạn chỉ cần thành thật xem các niềm tin của mình có đi được với nhau không. Nhận ra mình không biết là lúc việc tìm hiểu bắt đầu.",
        doubt: "Hỏi như vậy cho thấy điều gì sai, nhưng có dẫn ta tới điều đúng không? Nhiều đối thoại kết thúc mà chưa có câu trả lời. Ta cũng không chắc đâu là Socrates thật và đâu là Socrates của Plato." },
      { h: "Thà chịu điều bất công còn hơn làm điều bất công", p: "Trong ngục, bạn ông là Crito thu xếp cho ông trốn. Ông từ chối, và giải thích bằng lý lẽ.",
        steps: ["Điều quan trọng không phải là sống, mà là sống tốt.", "Làm điều bất công làm hỏng linh hồn, tức phần quan trọng nhất của mình.", "Người ta có thể lấy của tôi tài sản hay mạng sống, nhưng chỉ tôi mới làm hỏng được linh hồn mình.", "Vậy không bao giờ được làm điều bất công, kể cả để trả đũa."],
        why: "Đạo lý quen thuộc thời ấy là giúp bạn, hại thù. Ông bác bỏ hẳn việc trả đũa. Giá trị của một người chuyển từ danh tiếng và thành công sang tình trạng bên trong của người ấy.",
        doubt: "Ông còn cho rằng không ai cố ý làm điều xấu, người ta làm xấu vì hiểu sai điều tốt. Aristotle phản đối: ta vẫn hay biết rõ điều nên làm mà không làm. Bạn đã từng như thế chưa?" },
      { h: "Không ai cố tình làm điều xấu", p: "Ta hay nói: biết là sai mà vẫn làm. Socrates cho rằng câu ấy không thể đúng.",
        steps: ["Ai cũng muốn điều tốt cho mình.", "Làm điều bất công là làm hại chính linh hồn mình, tức là hại mình nặng nhất.", "Không ai muốn tự hại mình khi *thật sự* hiểu như thế.", "Vậy người làm điều xấu là người chưa hiểu. Đức hạnh là một loại hiểu biết."],
        why: "Nếu cái xấu đến từ chỗ không hiểu, thì cần dạy hơn là trả thù. Và đức hạnh trở thành điều có thể đem ra bàn, hỏi, học, chứ không chỉ do dòng dõi hay thói quen.",
        doubt: "Người nghiện biết thuốc lá hại mình mà vẫn châm điếu nữa. Aristotle nói thẳng rằng ý này trái với điều ai cũng thấy. Socrates có thể đáp: đó là biết bằng miệng, chưa phải là hiểu." },
    ],
    impact: {
      before: "Triết học chủ yếu hỏi về bầu trời và vật chất. Đức hạnh là điều học theo truyền thống.", after: "“Tôi nên sống thế nào?” trở thành câu hỏi của triết học, và truyền thống cũng phải trả lời nó.",
      ripples: [["Thế kỷ 4 TCN", "Plato, Xenophon và các học trò", "viết những cuộc trò chuyện của ông. Cái chết của ông thành một câu hỏi lớn cho triết học chính trị."], ["Từ thế kỷ 3 TCN", "Zeno xứ Citium, phái Khắc kỷ và phái Hoài nghi", "cùng nhận ông là hình mẫu, dù rất khác nhau."], ["1963", "Martin Luther King", "nhắc tới Socrates trong *Thư từ nhà tù Birmingham*, khi bảo vệ việc bất tuân luật bất công."], ["Ngày nay", "Lối dạy Socrates", "thầy hỏi để trò tự tìm ra, thay cho việc đọc câu trả lời."]],
    },
    src: [democracy, sep("sophists", "The Sophists"), thirty, { title: "The Plague at Athens, 430–427 BCE (World History Encyclopedia)", url: "https://www.worldhistory.org/article/939/the-plague-at-athens-430-427-bce/" }],
  },

  democritus: {
    ctx: {
      h: "Một cảng giàu ở rìa thế giới Hy Lạp",
      p: [
        "Abdera do người thành phố Teos lập nên. Họ bỏ quê đi khi Ba Tư chiếm Ionia, đúng làn sóng tị nạn đã sinh ra Elea của Parmenides. Nằm trên đường buôn bán với xứ Thrace, Abdera giàu lên nhanh và là một trong những thành viên đóng góp nhiều nhất cho liên minh của Athens.",
        "Người cùng thành phố với ông là Protagoras, sophist nổi tiếng nhất, người nói rằng con người là thước đo của mọi vật. Chuyện cổ kể Democritus đi rất nhiều nơi, nhưng khó biết phần nào là thật. Ông sống cùng thời với Socrates, nên gọi ông là “tiền Socrates” thật ra không đúng lắm.",
      ],
      ev: [[431, "Chiến tranh Peloponnesus bắt đầu. Abdera đứng về phía Athens."], [404, "Athens đầu hàng Sparta."], [399, "Socrates bị xử tử."]],
      so: "Thế kỷ 5 TCN là lúc người Hy Lạp say sưa với câu hỏi: điều gì có sẵn trong tự nhiên, và điều gì chỉ do con người quy ước với nhau? Người đi buôn thấy mỗi nơi có một luật và một phong tục. Democritus đưa đúng cặp từ ấy vào vật lý: vị ngọt là quy ước, nguyên tử mới là thực tại.",
    },
    ideas: [
      { h: "Khoảng không cũng có thật", p: "Cùng với thầy là Leucippus, ông tìm cách giữ lý lẽ của Parmenides mà vẫn cứu được thế giới đang chuyển động.",
        steps: ["Parmenides có lý: cái thật sự có thì không tự sinh ra, không mất đi.", "Nhưng rõ ràng có chuyển động. Muốn chuyển động phải có chỗ trống.", "Vậy “cái không có”, tức khoảng không, cũng tồn tại theo cách của nó.", "Có vô số hạt không thể chia nhỏ. Sinh ra là chúng tụ lại, mất đi là chúng rời ra."],
        why: "Chỉ với hình dạng, cách sắp xếp và chuyển động, ông giải thích mọi thứ mà không cần một ý đồ nào. Thế giới không được làm ra *để* phục vụ điều gì.",
        doubt: "Ông không có thí nghiệm nào. Nguyên tử của ông cũng khác nguyên tử ngày nay, vốn có thể bị tách ra. Aristotle hỏi: nếu không có mục đích, vì sao tự nhiên lại đều đặn đến thế?" },
      { h: "Cuộc cãi nhau giữa trí óc và giác quan", p: "Quả táo đỏ, ngọt và mát. Với Democritus, những điều ấy chỉ nảy sinh khi nguyên tử của quả táo gặp nguyên tử của bạn.",
        steps: ["Cùng một món, người khoẻ thấy ngọt, người ốm thấy đắng.", "Vậy vị ngọt không nằm trong bản thân món ăn.", "Thực tại chỉ có nguyên tử và khoảng không.", "Nhưng ta biết về nguyên tử bằng cách nào, nếu không khởi đi từ chính những gì giác quan cho thấy?"],
        why: "Ông tự nêu câu hỏi khó nhất cho mình. Trong một mảnh văn, các giác quan nói với trí óc: “Hỡi trí óc khốn khổ, ngươi lấy bằng chứng từ chúng ta rồi lại quật ngã chúng ta sao? Chúng ta ngã là ngươi cũng ngã.” Khoa học đến nay vẫn sống giữa hai phía đó.",
        doubt: "Dù mô tả hết các nguyên tử của quả táo, ta đã nói được *cảm giác* thấy màu đỏ là thế nào chưa? Triết học ngày nay gọi đây là vấn đề khó của ý thức." },
    ],
    impact: {
      before: "Sau lời giải thích về thế giới thường có một ý đồ hay một sức mạnh thần linh.", after: "Có thể hình dung cả vũ trụ, kể cả linh hồn, chỉ gồm hạt vật chất chuyển động. Chủ nghĩa duy vật có bản phác thảo đầy đủ đầu tiên.",
      ripples: [["Khoảng 306 TCN", "Epicurus", "mở trường ở Athens, dùng nguyên tử luận để giúp người ta bớt sợ thần linh và cái chết."], ["Thế kỷ 1 TCN", "Lucretius", "viết nguyên tử luận thành thơ Latin. Bài thơ gần như bị quên, rồi được tìm lại năm 1417."], ["Thế kỷ 17", "Gassendi, Boyle và Locke", "dùng lại ý tưởng về hạt và về phẩm chất chỉ có trong cảm nhận, khi khoa học mới ra đời."], ["Ngày nay", "Nguyên tử của hoá học và vật lý", "giữ cái tên, nhưng dựa trên bằng chứng và chia được."]],
    },
    src: [wp("Abdera,_Thrace", "Abdera, Thrace"), sep("atomism-ancient", "Ancient Atomism"), { title: "Các mảnh văn về nguyên tử luận, có mảnh B125 (Manchester University)", url: "https://users.manchester.edu/Facstaff/SSNaragon/Online/texts/316/Presocratics/Atomism.pdf" }],
  },

  plato: {
    ctx: {
      h: "Chàng quý tộc bỏ chính trị",
      p: [
        "Plato sinh ra giữa chiến tranh, trong một gia đình quyền thế. Con đường tự nhiên của ông là chính trị. Khi Athens thua trận, họ hàng ông là Critias cầm đầu nhóm Ba mươi bạo chúa, còn Charmides là một trong mười người được nhóm này cử cai quản cảng Piraeus. Họ mời ông tham gia. Ông chờ xem, rồi kinh hoàng trước những gì họ làm.",
        "Dân chủ trở lại, ông lại hy vọng. Nhưng chính nền dân chủ ấy giết Socrates, người mà ông coi là công chính nhất thời đó. *Bức thư thứ bảy*, được cho là của Plato, kết luận: các thành bang sẽ chưa hết khổ chừng nào người yêu hiểu biết thật sự chưa nắm quyền.",
        "Ông thử điều đó ngoài đời. Ba lần ông tới Syracuse ở Sicily. Hai lần sau, ông cố dạy vị vua trẻ nơi này thành người cai trị tốt, và thất bại. Thứ còn lại là ngôi trường ông lập ở Athens.",
      ],
      ev: [[404, "Athens thua trận. Người thân của Plato ở trong nhóm Ba mươi bạo chúa."], [399, "Nền dân chủ vừa phục hồi xử tử Socrates."], [387, "Sau chuyến đi Sicily đầu tiên, ông lập Học viện, khoảng năm này."], [367, "Ông trở lại Syracuse để dạy vua trẻ Dionysius II, rồi bị giữ chân ở đó."]],
      so: "Trong một đời người, ông thấy cả chế độ của số ít lẫn chế độ của số đông đều giết người vô tội. Nên ông không hỏi “ai nên cai trị, phe nào”, mà hỏi “công bằng *là gì*”, với mong muốn có một câu trả lời không đổi theo lá phiếu hay thời thế. Học giả còn tranh cãi bức thư có thật do ông viết hay không.",
    },
    ideas: [
      { h: "Ý niệm: thứ ta nhắm tới mà chưa từng thấy", p: "Bạn chưa từng thấy một đường tròn hoàn hảo. Đường nào vẽ ra cũng lệch một chút. Vậy bạn biết nó lệch so với cái gì?",
        steps: ["Ta nhận ra mọi vật bằng nhau, mọi hình tròn, mọi việc công bằng quanh ta đều chưa trọn vẹn.", "Muốn thấy chúng thiếu sót, ta phải có trong đầu một chuẩn mực trọn vẹn.", "Chuẩn mực ấy không đến từ mắt, vì mắt chỉ gặp những thứ chưa trọn.", "Vậy có những đối tượng chỉ lý trí nắm được: cái Bằng, cái Đẹp, cái Thiện. Ông gọi chúng là *Ý niệm* (Forms)."],
        why: "Ông nối hai người đi trước lại với nhau. Thế giới ta thấy trôi đi như Heraclitus nói, còn thế giới của hiểu biết đứng yên như Parmenides nói. Nhờ đó ông giải thích được vì sao ta có thể *sai* về điều công bằng, chứ không chỉ khác ý kiến nhau.",
        doubt: "Chính Plato nêu phản bác sắc nhất trong đối thoại *Parmenides*. Nếu các vật lớn đều lớn nhờ cái Lớn, mà cái Lớn cũng lớn, thì lại cần một cái Lớn nữa, cứ thế mãi. Ông không bao giờ giấu chỗ yếu này." },
      { h: "Thành bang là linh hồn viết chữ to", p: "Để tìm công bằng trong một con người, *Cộng hoà* (Republic) đi tìm nó ở nơi dễ thấy hơn, tức trong cả một thành phố.",
        steps: ["Đang khát, bạn vẫn có thể tự bảo mình đừng uống. Vậy trong bạn có nhiều hơn một phần.", "Có ba phần: lý trí, khí phách và ham muốn.", "Người công bằng là người có ba phần ấy hoà hợp, với lý trí dẫn dắt.", "Thành phố cũng vậy: nên để người hiểu điều tốt cầm lái, không phải người được hoan hô nhiều nhất."],
        why: "Công bằng thành một dạng sức khoẻ của tâm hồn, nên đáng có ngay cả khi không ai biết. Ông còn rút ra một điều gây sốc ở thời mình: phụ nữ có năng lực thì cũng phải được học và cầm quyền như đàn ông.",
        doubt: "Ai kiểm tra các triết gia cầm quyền? Thành phố của ông kiểm duyệt thơ ca và xoá bỏ gia đình riêng trong giới cai trị. Karl Popper, viết trong Thế chiến II, coi ông là tổ tiên của tư tưởng toàn trị. Người khác đọc *Cộng hoà* như một thí nghiệm tư tưởng về linh hồn." },
      { h: "Học là nhớ lại, và trên hết là cái Thiện", p: "Nếu Ý niệm không đến từ mắt, ta biết chúng bằng cách nào? Plato trả lời bằng một cậu bé nô lệ và một cái hang.",
        steps: ["Trong *Meno*, Socrates chỉ đặt câu hỏi, mà cậu bé chưa từng học hình học tự tìm ra cách vẽ hình vuông gấp đôi.", "Vậy điều ấy đã có trong cậu. Plato gọi việc học là *nhớ lại* (recollection).", "Trong *Cộng hoà*, ông kể về những người bị xích trong hang, tưởng bóng trên vách là thật. Một người được cởi trói, quay lại, đi ra ngoài.", "Thứ cuối cùng người ấy nhìn được là mặt trời. Đó là hình ảnh của cái Thiện: nhờ nó mà mọi điều khác hiểu được và có giá trị."],
        why: "Dạy học không phải là đổ kiến thức vào đầu, mà là giúp cả con người quay về phía ánh sáng. Và hiểu biết cao nhất với ông không phải là biết nhiều điều, mà là biết điều gì đáng có.",
        doubt: "Các câu hỏi của Socrates có thật sự không mớm lời không? Còn cái Thiện thì ông nhận rằng mình chỉ nói được bằng hình ảnh, không định nghĩa được. Aristotle hỏi: biết cái Thiện ấy thì người thợ dệt dệt khéo hơn ở chỗ nào?" },
    ],
    impact: {
      before: "Có những người khôn ngoan, mỗi người hỏi một loại câu hỏi.", after: "Có một môn học tên là *triết học*, nối đạo đức, chính trị, tri thức và thực tại thành một cuộc tìm hiểu có phương pháp.",
      ripples: [["Thế kỷ 3", "Plotinus", "biến Ý niệm thành một hệ thống tâm linh, về sau gọi là phái Tân Plato."], ["386", "Augustine", "đọc các tác giả theo Plato và dùng họ để suy nghĩ về Thượng đế và linh hồn."], ["Thế kỷ 17", "Kepler", "coi hình học là khuôn mẫu mà thế giới được dựng theo."], ["1929", "A. N. Whitehead", "viết rằng triết học châu Âu, nói chung, là một chuỗi chú thích cho Plato."]],
    },
    src: [{ title: "Bức thư thứ bảy, bản tiếng Anh (Internet Classics Archive, MIT)", url: "https://classics.mit.edu/Plato/seventh_letter.html" }, thirty, sep("kepler", "Johannes Kepler")],
  },

  aristotle: {
    ctx: {
      h: "Người ngoài, giữa Athens và Macedonia",
      p: [
        "Aristotle sinh ở Stagira, miền bắc. Cha ông là thầy thuốc của vua Macedonia. Ông sống phần lớn đời mình ở Athens nhưng không bao giờ là công dân của nó. Trong đời ông, Macedonia từ một vương quốc ở rìa trở thành kẻ làm chủ thế giới Hy Lạp.",
        "Năm 338 TCN, vua Philip đánh bại Athens và Thebes ở Chaeronea. Các thành bang vẫn còn, nhưng quyền quyết định lớn không còn ở họ. Con trai Philip là Alexander, từng học Aristotle vài năm, tiến quân tới tận Ấn Độ.",
        "Khi Alexander mất, Athens nổi dậy chống Macedonia. Aristotle bị ngờ vực vì các mối quen biết của mình nên rời thành phố. Tương truyền ông nói không muốn để Athens phạm tội với triết học lần thứ hai.",
      ],
      ev: [[367, "Ông tới học ở Học viện của Plato."], [347, "Plato mất. Aristotle rời Athens, sau đó nghiên cứu sinh vật biển ở đảo Lesbos."], [343, "Vua Philip mời ông dạy cậu con trai Alexander."], [338, "Macedonia thắng ở Chaeronea."], [335, "Ông mở trường Lyceum ở Athens."], [323, "Alexander mất. Ông rời Athens và qua đời năm sau."]],
      so: "Nghề của cha có lẽ đã tập cho ông thói quen nhìn kỹ từng cơ thể, và ông đem thói quen đó vào triết học. Là người ngoài, ông so sánh các thành bang như một nhà nghiên cứu hơn là một công dân bênh vực thành phố mình. Điều lạ là ông viết rằng con người chỉ sống trọn vẹn trong thành bang, đúng lúc thời của thành bang độc lập sắp hết, mà hầu như không bàn tới đế quốc của học trò mình.",
    },
    ideas: [
      { h: "Hạt sồi đã là cây sồi, theo một nghĩa", p: "Plato đặt bản chất của sự vật ở một cõi khác. Aristotle cho rằng bản chất nằm trong chính sự vật, và nhờ vậy gỡ được câu đố của Parmenides.",
        steps: ["Parmenides nói: cái mới không thể đến từ cái không có.", "Nhưng hạt sồi không phải là hư không. Nó chưa *thật sự* là cây sồi, mà *có khả năng* thành cây sồi.", "Thay đổi là khi khả năng trở thành hiện thực. Chất liệu còn lại, hình thức thì mới.", "Vậy muốn hiểu một vật, hãy hỏi bốn câu: nó làm bằng gì, hình thức của nó là gì, ai hay điều gì tạo ra nó, và nó để làm gì."],
        why: "Thế giới thay đổi lại trở thành thứ có thể hiểu biết được. Nghiên cứu con cá hay phôi gà trong trứng không còn là việc thấp kém, mà chính là triết học.",
        doubt: "Câu hỏi “để làm gì” hợp với trái tim hay con dao. Nhưng mưa rơi để làm gì? Khoa học thế kỷ 17 bỏ mục đích khỏi vật lý, và Darwin giải thích vì sao sinh vật *trông như* được tạo ra có mục đích." },
      { h: "Hạnh phúc là một việc để làm", p: "Ai cũng nói mình muốn *eudaimonia*, thường được dịch là hạnh phúc. Aristotle hỏi nó thật ra gồm những gì.",
        steps: ["Ta muốn tiền để làm việc khác. Nhưng ta muốn hạnh phúc vì chính nó.", "Một nghệ sĩ sáo giỏi là người làm tốt việc riêng của mình. Việc riêng của con người là sống và hành động theo lý trí.", "Vậy hạnh phúc là hoạt động ấy, làm cho tốt, trong cả một đời. Nó không phải một cảm giác thoáng qua.", "Ta thành người can đảm nhờ làm những việc can đảm, cho tới khi tìm đúng mức giữa hèn nhát và liều lĩnh."],
        why: "Đạo đức không bắt đầu bằng lệnh cấm mà bằng câu hỏi: một đời người nở hoa trông ra sao? Tính cách là thứ luyện được, như một nghề. Và vì ta là “sinh vật của thành bang”, không ai sống tốt được một mình.",
        doubt: "Ông cho rằng có những người sinh ra để làm nô lệ, và phụ nữ không nên cầm quyền. Lý lẽ của ông ở đây rất yếu, và nó cho thấy một bộ óc lớn vẫn có thể lầm điều thời mình quen thuộc với điều tự nhiên." },
      { h: "Lý lẽ có hình dạng", p: "Ông là người đầu tiên nghiên cứu suy luận một cách hệ thống, tách khỏi chuyện đang bàn.",
        steps: ["Mọi A là B. Mọi B là C. Vậy mọi A là C.", "Thay A, B, C bằng gì cũng được. Nếu hai câu đầu đúng, câu cuối chắc chắn đúng.", "Vậy tính đúng đắn của suy luận nằm ở hình thức, không ở nội dung."],
        why: "Lý lẽ không còn chỉ là tài ăn nói. Lần đầu tiên có một cách chung để kiểm tra lập luận của bất kỳ ai. Việc tách hình thức khỏi nội dung ấy, qua một chặng đường rất dài, cũng là nền của máy tính.",
        doubt: "Tam đoạn luận chỉ nắm được một phần của suy luận. Ví dụ, nó khó diễn tả câu “mọi người đều yêu một ai đó”. Phải đến Frege năm 1879 logic mới bước hẳn qua khuôn khổ này." },
    ],
    impact: {
      before: "Muốn có hiểu biết chắc chắn, hãy quay khỏi thế giới luôn đổi này.", after: "Hãy quan sát, phân loại, tìm nguyên nhân. Tri thức chia thành các ngành, từ logic, sinh học, chính trị đến phê bình kịch, và cách chia ấy còn trong trường đại học hôm nay.",
      ripples: [["Thế kỷ 11 và 12", "Ibn Sina và Ibn Rushd", "phát triển và chú giải ông trong thế giới Hồi giáo. Bản dịch tác phẩm của họ góp phần đưa ông trở lại Tây Âu."], ["1255", "Đại học Paris", "buộc sinh viên đọc mọi tác phẩm của Aristotle mà người ta biết."], ["Thế kỷ 13", "Thomas Aquinas", "nối ông với đức tin Kitô giáo, và gọi ông đơn giản là “Triết gia”."], ["Thế kỷ 17", "Galileo và khoa học mới", "phải phản bác vật lý của ông để đi tiếp."], ["Từ 1958", "Đạo đức học đức hạnh", "quay lại câu hỏi của ông: nên trở thành người thế nào, thay vì chỉ nên tuân theo luật nào."]],
    },
    src: [sep("aristotle-politics", "Aristotle’s Political Theory"), { title: "Chaeronea, 338 BCE (Livius)", url: "https://www.livius.org/articles/battle/chaeronea-338-bce/" }, sep("arabic-islamic-influence", "Influence of Arabic and Islamic Philosophy on the Latin West")],
  },
};

// Vì sao triết học nảy sinh ở đây, vào lúc này?
export const origins = [
  { id: "polis", label: "Thành bang tự quản", p: "Thế giới Hy Lạp không có một hoàng đế. Nó gồm hàng trăm thành bang (*polis*), mỗi nơi tự đặt luật của mình. Ở quảng trường và toà án, người ta phải thuyết phục nhau bằng lời.", so: "Quen hỏi “luật này có lý không”, người ta có thể hỏi tiếp “lời giải thích này về thế giới có lý không”.", but: "Nhiều thành bang có tranh luận công khai mà không có triết gia nào. Sparta là một ví dụ." },
  { id: "sea", label: "Biển và người lạ", p: "Người Hy Lạp sống quanh Địa Trung Hải và Biển Đen. Họ buôn bán với Ai Cập, Lydia, Phoenicia, và học được nhiều từ toán học Ai Cập và thiên văn Babylon.", so: "Gặp nhiều cách nghĩ khác nhau, ta dễ nhận ra cách nghĩ của mình không phải cách duy nhất. Xenophanes viết rằng người Ethiopia tả thần linh da đen, còn người Thrace tả thần linh tóc đỏ.", but: "Triết học Hy Lạp không ra đời từ chỗ trống. Ấn Độ và Trung Quốc cũng có những nhà tư tưởng lớn cùng khoảng thời gian này." },
  { id: "script", label: "Chữ viết dễ học", p: "Khoảng thế kỷ 8 TCN, người Hy Lạp mượn bảng chữ cái của người Phoenicia và thêm nguyên âm. Chữ viết không còn là nghề riêng của một số ít thư lại.", so: "Khi lời của người trước nằm yên trên trang giấy, ta có thể đọc lại, so sánh và chỉ ra chỗ mâu thuẫn.", but: "Phần đông người Hy Lạp vẫn không biết đọc. Socrates không viết gì, và Plato còn nghi ngờ sách vở." },
  { id: "coin", label: "Tiền đúc", p: "Thế kỷ 7 và 6 TCN, tiền đúc xuất hiện ở Lydia và lan nhanh qua các thành phố Ionia, đúng vùng đất của những triết gia đầu tiên.", so: "Học giả Richard Seaford cho rằng tiền tập cho người ta nghĩ tới một thứ trừu tượng đứng sau mọi món hàng, giống như một nguyên lý đứng sau mọi vật.", but: "Đây là giả thuyết gây tranh cãi. Người phê bình nói ông chưa cho thấy tiền đã đi vào lý lẽ của các triết gia bằng cách nào." },
  { id: "gods", label: "Tôn giáo không có giáo điều", p: "Người Hy Lạp thờ nhiều thần và rất coi trọng nghi lễ. Nhưng họ không có sách thánh chung hay một giới tư tế nắm quyền giải thích thế giới.", so: "Nghĩ khác về nguồn gốc vũ trụ thì không nhất thiết phải chống lại cả một thiết chế.", but: "Tự do ấy có giới hạn. Socrates bị xử tử với tội danh bất kính." },
  { id: "slave", label: "Thì giờ, và ai trả giá", p: "Muốn suy nghĩ cả ngày, phải có người khác làm việc thay. Kinh tế của nhiều thành bang dựa vào nô lệ, và phụ nữ hầu như bị gạt khỏi đời sống chung.", so: "Điều này giúp giải thích vì sao chín cái tên ở trang này đều là đàn ông tự do. Những người khác cũng suy nghĩ, nhưng ít ai ghi lại.", but: "Plato vẫn lập luận rằng phụ nữ có thể cầm quyền, và theo truyền thống, Học viện của ông từng nhận học trò nữ." },
];
