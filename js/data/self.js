/* "Bản đồ tư tưởng của bạn": các tình huống khó xử, lập trường của từng triết gia và những cặp câu trả lời va nhau.
   says: [triết gia, { lựa chọn: điểm }, loại, lời, tên nguồn, địa chỉ]
     điểm 1 là cùng phía, .5 là gần; lựa chọn không có tên trong đó là khác phía.
     loại "gan": người ấy bàn đúng chuyện này hoặc một chuyện rất giống; "suy": chỉ có nguyên tắc, áp vào đây là diễn giải.
   but: câu hỏi vặn lại, hiện ngay sau khi chọn. */
export const cases = [
  { id: "ba", img: "th-ba", name: "Bà hỏi", alt: "Bà ngồi trên giường trong nắng chiều, người cháu ngồi cạnh, tay giấu tờ kết quả xét nghiệm.",
    p: "Bà vừa đi khám về. Bác sĩ nói riêng với bạn: bệnh nặng, chữa không khỏi. Bà nhìn bạn và hỏi: “Bà có bệnh gì nặng không cháu?”", q: "Bạn trả lời thế nào?",
    opts: {
      A: ["Nói thật, ngay lúc ấy", "Bà hỏi thẳng. Mình không nhìn bà mà nói dối được.", "Bác sĩ dặn rằng cú sốc có thể làm bà yếu đi rất nhanh. Bạn vẫn nói chứ?"],
      B: ["“Không sao đâu bà.”", "Nói dối, để những tháng còn lại của bà được nhẹ lòng.", "Về sau bà biết chuyện, và bảo: “Bà còn bao nhiêu việc muốn làm.” Bạn nói gì?"],
      C: ["“Bà muốn cháu kể tới đâu?”", "Không nói dối, nhưng để bà chọn nghe gì và nghe lúc nào.", "Bà đáp: “Cứ nói hết đi, bây giờ.” Câu hỏi của bạn chỉ hoãn được một lúc."] },
    says: [
      ["kant", { A: 1, C: .5 }, "suy", "Nói thật là bổn phận với mọi người, dù điều đó gây bất lợi cho ai đi nữa, và lòng tốt không phải ngoại lệ. Nhưng ông cấm nói dối chứ không bắt ta nói ra mọi điều mình biết.", "Về cái gọi là quyền nói dối vì lòng nhân ái (1797)", "https://en.wikipedia.org/wiki/On_a_Supposed_Right_to_Tell_Lies_from_Benevolent_Motives"],
      ["augustine", { A: 1, C: .5 }, "gan", "Ông bàn một chuyện rất giống: người bệnh nặng hỏi tin đứa con đã mất. Ông thú nhận mình xao lòng, rồi vẫn kết luận rằng không bao giờ được nói dối.", "Chống lại sự nói dối, mục 36 và 37", "https://www.newadvent.org/fathers/1313.htm"],
      ["mill", { B: 1, C: .5 }, "gan", "Ông coi việc nói thật gần như thiêng liêng, nhưng có ngoại lệ. Một ví dụ của ông chính là giấu tin xấu với người đang bệnh nặng.", "Thuyết công lợi, chương 2", "https://www.gutenberg.org/files/11224/11224-h/11224-h.htm"],
      ["plato", { B: .5 }, "suy", "Lời nói dối có khi hữu ích như một vị thuốc, nên chỉ thầy thuốc được dùng, người thường thì không. Ông có thể để bác sĩ giấu bà, nhưng sẽ hỏi bạn lấy quyền gì.", "Cộng hoà, 389b", "https://pressbooks.library.torontomu.ca/republic/chapter/book-3/"],
      ["buddha", { C: 1, A: .5 }, "suy", "Theo kinh này, Đức Phật chỉ nói điều vừa thật vừa có ích. Nếu điều ấy khó nghe thì vẫn nói, nhưng chọn đúng lúc.", "Kinh Vương tử Vô Uý (Trung bộ 58)", "https://accesstoinsight.org/tipitaka/mn/mn.058.than.html"],
    ] },
  { id: "em", img: "th-duong", name: "Đêm ấy", alt: "Đêm sau mưa, người em ngồi bên vệ đường cạnh chiếc xe máy, người anh đứng cầm điện thoại.",
    p: "Em trai bạn lái xe đâm gãy chân một người rồi bỏ chạy. Người ấy đã vào viện và qua cơn nguy hiểm. Không ai thấy biển số. Em chỉ kể với bạn.", q: "Bạn làm gì?",
    opts: {
      A: ["Báo công an", "Người nằm viện kia cũng là con, là em của ai đó.", "Em bạn bị bắt. Bố mẹ hỏi ai đã báo. Bạn trả lời sao?"],
      B: ["Giữ kín cho em", "Việc ấy người ngoài làm được, còn mình là người nhà.", "Một người khác bị bắt oan vì chuyện này. Bạn còn giữ kín không?"],
      C: ["Buộc em tự đi đầu thú", "Mình không tố cáo, nhưng cũng không che. Mình đi cùng em.", "Em bạn không chịu đi. Hết tuần này bạn làm gì?"] },
    says: [
      ["socrates", { A: 1, C: 1 }, "gan", "Ai làm điều sai thì nên tự tìm tới quan toà như tìm tới thầy thuốc. Với người nhà cũng vậy: hãy đưa việc ấy ra ánh sáng, vì che đi là để linh hồn họ bệnh thêm.", "Gorgias, 480", "https://cts.perseids.org/read/greekLit/tlg0059/tlg023/perseus-eng2/480"],
      ["hanfei", { A: 1 }, "gan", "Ông kể chuyện một người báo quan việc cha mình trộm cừu, rồi bị xử chết vì bất hiếu. Từ đó ở nước ấy không ai báo việc gian nữa. Phép nước và tình nhà chống nhau, và ông chọn phép nước.", "Hàn Phi Tử, thiên Ngũ đố", "https://vishvasa.github.io/notes/economics/state-level/government/legalism/articles/han-feizi-misc/07_THE_FIVE_VERMIN"],
      ["mozi", { A: 1 }, "suy", "Ông muốn mọi người nghe điều thiện hay điều không thiện đều báo lên trên. Theo ông, thiên hạ loạn vì ai cũng chỉ thương người phe mình.", "Mặc Tử, thiên Thượng đồng", "https://chinesenotes.com/mozi/mozi011.html"],
      ["confucius", { B: 1, C: .5 }, "gan", "Có người khoe xứ mình có kẻ ngay thẳng, cha trộm cừu thì con ra làm chứng. Ông đáp: ở chỗ tôi, cha che cho con, con che cho cha, sự ngay thẳng nằm trong đó. Nhưng một con cừu nhẹ hơn một người gãy chân.", "Luận ngữ 13.18", "https://www.gutenberg.org/ebooks/3330"],
      ["mencius", { B: 1 }, "gan", "Nếu cha của vua Thuấn giết người thì sao? Ông đáp: quan toà cứ việc bắt, còn Thuấn sẽ bỏ ngôi, cõng cha trốn ra bờ biển. Luật vẫn đúng, nhưng người con không đứng về phía nó.", "Mạnh Tử 7A35", "https://chinesenotes.com/mengzi/mengzi013.html"],
    ] },
  { id: "lu", img: "th-lu", name: "Chuyến thuyền cuối", alt: "Nước lũ ngập tới mái nhà. Chiếc thuyền ở giữa, mẹ đứng trên mái bên phải, ba người lạ trên mái bên trái.",
    p: "Nước lên nhanh, thuyền chỉ kịp đi một chuyến nữa. Trên mái nhà bên phải là mẹ bạn. Trên mái nhà bên trái là ba người bạn không quen.", q: "Bạn chèo về đâu?",
    opts: {
      A: ["Về phía mẹ", "Mẹ không phải là một trong bốn người. Mẹ là mẹ.", "Ba người kia là ba đứa trẻ. Có con số nào làm bạn đổi ý không?"],
      B: ["Về phía ba người", "Ai trong họ cũng là mẹ, là con của một người khác.", "Mẹ nhìn thấy bạn quay mũi thuyền. Bạn muốn nói gì với mẹ?"],
      C: ["Không lẽ nào quyết hộ mình", "Mình sẽ chọn, rồi mang theo lựa chọn ấy. Đừng ai bảo nó hiển nhiên đúng.", "Nước vẫn đang lên. Nếu không lẽ nào quyết hộ, bạn chèo về đâu?"] },
    says: [
      ["mencius", { A: 1 }, "suy", "Có người theo Mặc Tử bảo rằng tình thương không chia thân sơ. Ông hỏi lại: anh ta thật sự thương cháu mình y như con nhà hàng xóm sao? Tình thương chỉ có một gốc, và nó bắt đầu từ trong nhà.", "Mạnh Tử 3A5", "https://warpweftandway.com/episode-28-of-this-is-the-way-mencius-against-mohist-impartialism/"],
      ["augustine", { A: 1 }, "suy", "Mọi người đáng được yêu như nhau. Nhưng ta không giúp hết được, nên hãy lo trước cho người mà hoàn cảnh đã đặt gần ta, như thể đã rút thăm.", "Về học thuyết Kitô giáo, quyển 1, chương 28", "https://www.logoslibrary.org/augustine/doctrine/128.html"],
      ["mill", { B: 1, A: .5 }, "suy", "Giữa hạnh phúc của mình và của người khác, ta phải công bằng như một người ngoài cuộc có lòng tốt. Nhưng ông cũng viết rằng ưu tiên người nhà là thường tình, nếu không vi phạm bổn phận nào khác.", "Thuyết công lợi, chương 2 và 5", "https://www.gutenberg.org/files/11224/11224-h/11224-h.htm"],
      ["mozi", { B: 1 }, "suy", "Hãy lo cho cha mẹ người khác như cho cha mẹ mình, và chọn điều lợi cho nhiều người. Nhưng ông cũng trọng chữ hiếu, nên ca này vẫn còn cãi được.", "Mặc Tử, thiên Kiêm ái", "https://iep.utm.edu/mozi/"],
      ["sartre", { C: 1 }, "gan", "Một học trò hỏi ông: ở lại với mẹ, hay đi theo kháng chiến? Ông đáp rằng không học thuyết nào trả lời hộ được. “Anh tự do, vậy hãy chọn.”", "Thuyết hiện sinh là một thuyết nhân bản (1946)", "https://www.marxists.org/reference/archive/sartre/works/exist/sartre.htm"],
    ] },
  { id: "so", img: "th-so", name: "Cuốn sổ", alt: "Quán cà phê buổi tối, hai người bạn ngồi đối diện, cuốn sổ tiết kiệm đỏ nằm giữa bàn.",
    p: "Bạn thân nhờ bạn giữ hộ cuốn sổ tiết kiệm. Hôm nay người ấy xin lại để dồn hết vào một mối làm ăn. Bạn đã xem giấy tờ và tin chắc sẽ mất trắng. Người ấy tỉnh táo, đã nghe hết lý lẽ của bạn, và vẫn quyết.", q: "Bạn làm gì với cuốn sổ?",
    opts: {
      A: ["Trả sổ", "Tiền của người ấy, đời của người ấy. Mình đã nói hết rồi.", "Sáu tháng sau người ấy trắng tay và hỏi: “Sao lúc đó không cản mình?”"],
      B: ["“Mình chưa tìm thấy sổ.”", "Giữ lại vài tuần. Thà bị giận còn hơn nhìn bạn trắng tay.", "Nếu người ấy đúng, và vì bạn mà lỡ mất cơ hội thì sao?"],
      C: ["Trả sổ, nhưng chưa thôi", "Ngồi lại hỏi tiếp, tới khi người ấy tự trả lời được những câu khó.", "Người ấy bảo: “Đừng hỏi nữa, mệt lắm.” Bạn dừng ở đâu?"] },
    says: [
      ["mill", { A: 1, C: 1 }, "suy", "Điều tốt cho chính người ấy không đủ làm lý do để ép. Ta được can, được lý lẽ, được năn nỉ, nhưng không được cưỡng.", "Bàn về tự do, chương 1", "https://www.econlib.org/library/Mill/mlLbty.html"],
      ["kant", { A: 1, C: .5 }, "suy", "Không ai được bắt tôi hạnh phúc theo cách của họ. Ông viết câu này về nhà nước: cai trị dân như cha với con là kiểu chuyên chế nặng nhất.", "Về câu nói quen thuộc (1793), phần 2", "https://users.sussex.ac.uk/~sefd0/tx/tp2.htm"],
      ["confucius", { A: 1, C: .5 }, "gan", "Về tình bạn, ông dặn: hết lòng khuyên và khéo dẫn dắt, không được thì thôi, đừng tự chuốc lấy nhục.", "Luận ngữ 12.23", "https://www.gutenberg.org/ebooks/3330"],
      ["sartre", { A: 1 }, "suy", "Không ai chọn thay được. Tìm người để hỏi ý cũng đã là một cách chọn, và chính người ấy chịu trách nhiệm về nó.", "Thuyết hiện sinh là một thuyết nhân bản (1946)", "https://www.marxists.org/reference/archive/sartre/works/exist/sartre.htm"],
      ["mencius", { C: 1 }, "gan", "Lấy điều tốt mà trách nhau là đạo bạn bè. Ông nói thêm rằng giữa cha con thì đừng, vì dễ làm mất tình.", "Mạnh Tử 4B30", "https://en.wikisource.org/wiki/The_Chinese_Classics/Volume_2/The_Works_of_Mencius/chapter08"],
      ["socrates", { C: 1 }, "suy", "Ông đi khắp Athens hỏi từng người sao lo tiền bạc mà không lo cho linh hồn. Ai bảo mình có lo, ông ở lại hỏi tiếp.", "Biện hộ, 29d tới 30a", "https://www.gutenberg.org/ebooks/1656"],
      ["plato", { B: 1 }, "suy", "Ai chưa tự cai quản được mình thì để điều khôn ngoan dẫn dắt từ bên ngoài vẫn hơn. Nhưng ông sẽ hỏi: điều gì chứng tỏ bạn khôn ngoan hơn bạn mình?", "Cộng hoà, 590d", "https://cts.perseids.org/read/greekLit/tlg0059/tlg030/perseus-eng2/9.589-9.590"],
      ["hanfei", { B: 1 }, "suy", "Ông ví dân với trẻ nhỏ: khóc khi bị nặn nhọt, vì không biết đau một chút là để lợi về sau. Ông nói về vua với dân, không nói về bạn bè.", "Hàn Phi Tử, thiên Hiển học", "https://vishvasa.github.io/notes/economics/state-level/government/legalism/articles/han-feizi-misc/08_EMINENCE_IN_LEARNING"],
    ] },
];

/* Những cặp câu trả lời dựa trên hai lẽ khó đi cùng nhau. a, b: [số tình huống, các lựa chọn] */
export const clashes = [
  { a: [0, "B"], b: [3, "AC"], h: "Quyết thay cho bà, nhưng không quyết thay cho bạn",
    p: "Người bạn được sống với lựa chọn của mình, kể cả khi sai. Bà thì không được biết để mà chọn.",
    q: "Khác nhau ở đâu: vì bà yếu, vì bà là người nhà, hay vì bà không còn cách nào chữa?",
    who: "Mill cũng đứng đúng chỗ này. Ông cho phép giấu tin xấu với người bệnh nặng, và cũng viết rằng không được ép ai chỉ vì điều tốt cho chính họ." },
  { a: [0, "AC"], b: [3, "B"], h: "Không dối bà, nhưng dối bạn",
    p: "Với bà, bạn giữ lời nói thật dù nó nặng nề. Với người bạn, bạn nói dối để che chở.",
    q: "Mất tiền đáng để nói dối hơn mất bình yên sao? Hay vì lần này lời nói dối còn kịp cứu vãn điều gì?",
    who: "Kant sẽ không chịu cả hai lý do: với ông, lòng tốt không biến lời nói dối thành được phép." },
  { a: [1, "A"], b: [2, "A"], h: "Công bằng với em, thiên vị với mẹ",
    p: "Ở chuyện người em, tình thân không đổi được điều đúng. Ở chuyến thuyền, tình thân quyết định tất cả.",
    q: "Cứu người nhà có khác với che cho người nhà không? Vậy tình thân được phép nặng tới đâu?",
    who: "Mill gợi một lối: ưu tiên người nhà là thường tình, miễn là không vi phạm một bổn phận khác. Mạnh Tử thì chọn người nhà ở cả hai chuyện." },
  { a: [1, "B"], b: [2, "B"], h: "Che cho em, nhưng không cứu mẹ trước",
    p: "Khi em gây tai nạn, người nhà đứng trên người lạ. Khi nước lên, ba người lạ đứng trên mẹ.",
    q: "Có phải vì con số không? Nếu thế, em bạn phải làm bao nhiêu người bị thương thì bạn mới báo?",
    who: "Mặc Tử và Mạnh Tử kéo bạn về hai phía: một người không chia thân sơ, một người bắt đầu từ trong nhà." },
  { a: [0, "A"], b: [1, "B"], h: "Thật với bà, kín miệng vì em",
    p: "Với bà, bạn không để tình thương che mất sự thật. Với em, bạn để.",
    q: "Có phải im lặng nhẹ hơn nói dối? Nếu công an hỏi thẳng bạn thì sao?",
    who: "Augustine có phân biệt giấu điều thật với nói dối, nhưng khi bị hỏi thẳng thì ông không cho nói dối." },
  { a: [0, "B"], b: [1, "A"], h: "Giấu bà, nhưng không giấu công an",
    p: "Với bà, sự nhẹ lòng đứng trên sự thật. Với em, sự thật phải ra ánh sáng dù cả nhà đau.",
    q: "Có phải vì lần sau có một người bị hại đang chờ? Vậy sự thật quan trọng vì chính nó, hay vì người cần nó?",
    who: "Đây là câu chia đôi Kant và Mill: sự thật là bổn phận, hay là một lối đi tốt cho mọi người." },
  { a: [0, "A"], b: [2, "B"], h: "Không tính hậu quả, rồi lại đếm người",
    p: "Với bà, bạn nói thật dù chuyện gì xảy ra. Với chiếc thuyền, hậu quả quyết định: ba nhiều hơn một.",
    q: "Khi nào thì được đếm, khi nào thì không?",
    who: "Ở câu đầu bạn nghĩ gần Kant, ở câu sau gần Mill. Nhiều người sống như thế, và triết học còn đang tìm cách nói rõ ranh giới." },
];
// thứ tự quanh vòng tròn
export const circle = ["kant", "confucius", "mill", "socrates", "mencius", "hanfei", "sartre", "plato", "augustine", "mozi", "buddha"];
