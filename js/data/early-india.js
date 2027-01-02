// Ấn Độ cổ đại: từ các Upanishad sớm tới thời Ashoka. Năm âm là trước Công nguyên.
// Niên đại Ấn Độ cổ rất khó chắc. Chỗ nào ước lượng đều nói rõ trong phần chữ.
// Ý nghĩa các trường: xem đầu tệp greek-depth.js.
const sep = (slug, title) => ({ title: `${title} (Stanford Encyclopedia of Philosophy)`, url: `https://plato.stanford.edu/entries/${slug}/` });
const iep = (slug, title) => ({ title: `${title} (Internet Encyclopedia of Philosophy)`, url: `https://iep.utm.edu/${slug}/` });
const wp = (slug, title) => ({ title: `${title} (Wikipedia)`, url: `https://en.wikipedia.org/wiki/${slug}` });
const BU3 = { title: "Bṛhadāraṇyaka Upanishad 3.8, Gārgī hỏi lần hai, bản dịch Max Müller", url: "https://sacred-texts.com/hin/sbe15/sbe15071.htm" };
const BU43 = { title: "Bṛhadāraṇyaka Upanishad 4.3, vua Janaka hỏi về ánh sáng, bản dịch Max Müller", url: "https://sacred-texts.com/hin/sbe15/sbe15075.htm" };
const BU44 = { title: "Bṛhadāraṇyaka Upanishad 4.4, bản dịch Max Müller", url: "https://sacred-texts.com/hin/sbe15/sbe15076.htm" };
const CU6 = { title: "Chāndogya Upanishad, quyển 6, bản dịch Max Müller", url: "https://www.miscellanie.com/allthetexts/hindu/Others/khandogya06.html" };
const DN2 = { title: "Sāmaññaphala Sutta, kinh Sa-môn quả (Trường bộ 2), bản dịch Thanissaro", url: "https://accesstoinsight.org/tipitaka/dn/dn.02.0.than.html" };
const SDS = { title: "Sarva-darśana-saṃgraha, chương 1, bản dịch Cowell và Gough (Project Gutenberg)", url: "https://gutenberg.org/files/34125/34125-h/34125-h.htm" };
const ACAR = (n, t) => ({ title: `Ācārāṅga Sūtra ${t}, bản dịch Hermann Jacobi`, url: `https://sacred-texts.com/jai/sbe22/sbe22${n}.htm` });

const people = [
  {
    id: "uddalaka", name: "Uddālaka Āruṇi", native: "Uddālaka Āruṇi · tiếng Sanskrit", lang: "sa-Latn", born: -700, died: -600, fuzzy: "bd", noAge: true,
    dates: "Nhân vật trong các Upanishad sớm, khoảng thế kỷ 7 – 6 TCN", place: "Xứ Kuru-Pañcāla, miền bắc Ấn Độ", school: "Upanishad",
    tag: "Con không thấy, nhưng nó có đó",
    lead: "Cậu con trai đi học mười hai năm, về nhà tự phụ vì đã thuộc hết kinh. Người cha chỉ hỏi một câu mà cậu không trả lời được. Rồi ông dạy lại từ đầu, bằng đất sét, hạt đa và một nhúm muối.",
    quote: { text: "Con không thấy nó đấy thôi, con ạ. Nhưng nó vẫn ở đó.", note: "*Chāndogya Upanishad* 6.13, sau khi cậu con nếm nước muối." },
    think: { q: "Nhẫn, vòng, dây chuyền đều đúc từ một thỏi vàng. Cái nào thật hơn: chiếc nhẫn hay vàng?", a: [
      ["Vàng. Nhẫn chỉ là hình dáng tạm thời", "Uddālaka đứng về phía bạn. Ông nói hình dạng khác nhau chủ yếu là chuyện tên gọi, còn sự thật là đất sét, là đồng, là sắt. Nhưng nếu vậy, bạn và người bên cạnh có khác nhau thật không, hay cũng chỉ khác nhau ở cái tên?"],
      ["Chiếc nhẫn. Tôi đeo nhẫn, không đeo “vàng”", "Hình dạng làm được những việc mà chất liệu chưa nắn không làm được. Nhiều học phái Ấn Độ về sau sẽ cãi đúng chỗ này: khi cái nhẫn ra đời, có thứ gì mới xuất hiện không, hay nó đã nằm sẵn trong vàng?"],
    ] },
    sources: [iep("upanisad", "The Upaniṣads"), CU6],
    depth: {
      ctx: {
        h: "Khi thuộc lòng chưa phải là hiểu",
        p: [
          "Suốt nhiều thế kỷ, tri thức quý nhất ở miền bắc Ấn Độ là thuộc các thánh ca Veda và làm đúng nghi lễ cúng tế. Sai một âm là hỏng cả lễ. Con trai nhà Bà-la-môn đi ở với thầy từ nhỏ để học thuộc. Khoảng thế kỷ 7 TCN, một số người trong chính giới ấy bắt đầu hỏi điều khác: đằng sau nghi lễ, cái gì làm cho thế giới là thế giới?",
          "Những cuộc hỏi đáp ấy được truyền miệng rồi gom lại thành các Upanishad. Uddālaka xuất hiện ở nhiều chỗ. Có lúc ông là thầy, có lúc là học trò. Khi một nhà vua hỏi con ông năm câu về chuyện sau cái chết mà cả hai cha con đều bí, ông tới tận nơi xin học vua, dù theo lệ thì người Bà-la-môn mới là thầy.",
        ],
        ev: [[-700, "Khoảng thời gian này, những phần cổ nhất của các Upanishad bắt đầu hình thành. Niên đại chỉ là ước lượng."], [-650, "Khoảng này là lúc người ta thường đặt thế hệ của Uddālaka. Không có năm sinh, năm mất."], [-500, "Muộn nhất khoảng này, *Chāndogya Upanishad* đã có hình dạng gần như ta đọc ngày nay."]],
        so: "Con ông mang về một cái đầu đầy chữ mà không biết những chữ ấy nói về cái gì. Câu hỏi của người cha vì thế không phải là “con thuộc bao nhiêu”, mà là: có điều gì, biết được nó thì hiểu được mọi thứ khác? Ta không biết cuộc trò chuyện này có thật đã diễn ra hay không. Người soạn Upanishad có thể đã mượn tên một người thầy nổi tiếng.",
      },
      ideas: [
        { h: "Biết một hòn đất sét", p: "Người cha hỏi: con đã xin thầy dạy cho điều mà nhờ nó, cái chưa nghe thành đã nghe, cái chưa biết thành đã biết chưa? Cậu con ngạc nhiên: làm gì có thứ như vậy.",
          steps: ["Nhìn cái nồi, cái bát, viên gạch. Chúng khác nhau, nhưng đều là đất sét.", "Biết rõ đất sét thì, theo một nghĩa nào đó, ta đã biết mọi thứ làm bằng đất sét. Chỗ khác nhau là hình dạng và tên gọi.", "Vậy cả thế giới này thì sao? Nếu lần ngược về tới lúc đầu, phải có một cái mà mọi vật từ đó ra.", "Cái ấy không thể là hư không, vì từ cái không có thì làm sao sinh ra cái có? Ông gọi nó đơn giản là *sat*, cái đang có."],
          why: "Ông chuyển câu hỏi từ “thần nào làm ra thế giới” sang “thế giới làm bằng gì và từ đâu mà thành”. Ông cũng đưa ra lý do, không chỉ kể chuyện. Câu “từ không thì không thể ra có” về sau trở thành một trong những đề tài tranh luận dài nhất của triết học Ấn Độ.",
          doubt: "Từ đất sét nhảy tới cả vũ trụ là một bước rất xa. Ta đã thấy thợ gốm nắn đất thành nồi, nhưng chưa ai thấy *sat* biến thành thế giới. Và cho dù mọi vật cùng một gốc, điều đó chưa chứng tỏ rằng sự khác nhau giữa chúng là không quan trọng." },
        { h: "Muối trong nước", p: "Cha bảo con thả một nhúm muối vào nước rồi sáng hôm sau mang lại. Muối đã tan. Cha bảo: nếm ở trên đi, nếm ở giữa, nếm dưới đáy.",
          steps: ["Mắt không thấy muối đâu. Nếu chỉ tin mắt, ta sẽ nói không còn muối.", "Nhưng nếm chỗ nào cũng mặn. Vậy muối vẫn có, và có ở khắp nơi trong nước.", "Hạt đa cũng thế. Bổ đôi hạt ra không thấy gì, mà từ chỗ “không thấy gì” ấy mọc lên cả cây đa.", "Nên có những thứ không thấy được mà vẫn có thật, và ta biết nhờ dấu vết của chúng. Cái tinh tế nằm trong mọi vật cũng như vậy."],
          why: "Đây là một lối lý luận bằng thí nghiệm nhỏ: làm, quan sát, rồi rút ra. Nó dạy ta tách hai điều hay bị lẫn: *không thấy* và *không có*.",
          doubt: "Với muối, lưỡi kiểm tra được. Với “cái tinh tế” trong mọi vật, phép nếm nào sẽ kiểm tra? Phái Cārvāka sẽ hỏi đúng như thế: một khi không giác quan nào chạm tới, sao ta phân biệt được một thứ vô hình với một thứ tưởng tượng?" },
        { h: "Con là cái đó", p: "Sau mỗi thí dụ, người cha lặp lại một câu, tất cả chín lần: *tat tvam asi*, thường được dịch là “con là cái đó”.",
          steps: ["Sông chảy ra biển rồi không còn biết “ta là sông này, ta là sông kia”. Ong góp mật từ nhiều cây, mật không còn nhớ mình từ cây nào.", "Khi ngủ say, con cũng thôi là người này người nọ. Cha gọi đó là trở về với *sat*.", "Cái tinh tế làm nên cây đa, con sông, con ong cũng làm nên con.", "Vậy điều sâu nhất trong con không tách khỏi điều sâu nhất trong mọi vật. Con là như thế."],
          why: "Câu này trở thành một trong những câu được bình giải nhiều nhất của văn minh Ấn Độ. Nó mở ra ý nghĩ rằng hiểu thế giới và hiểu chính mình có thể là cùng một việc.",
          doubt: "Ngay cả nghĩa của câu cũng chưa ngã ngũ. Xét ngữ pháp, học giả Joel Brereton và nhiều người theo ông cho rằng nên dịch là “con cũng như thế đó”. Các trường phái Vedānta về sau rút ra từ ba chữ ấy những kết luận trái ngược: hoàn toàn là một, là một phần, hoặc không hề là một. Và chính Uddālaka không dùng chữ *brahman* trong lời dạy này." },
      ],
      impact: {
        before: "Người có học là người thuộc thánh ca và làm đúng nghi lễ.", after: "Người có học còn phải hiểu điều nằm dưới mọi hình dạng và tên gọi, kể cả nằm trong chính mình.",
        ripples: [["Cùng thời", "Yājñavalkya", "được một bản văn gọi là học trò của ông, rồi đi xa hơn: cái tôi là người biết, không phải một thứ để biết."], ["Các thế kỷ sau", "Phái Sāṃkhya", "giữ ý rằng kết quả đã nằm sẵn trong nguyên nhân, như cái nồi trong đất sét."], ["Khoảng thế kỷ 8", "Śaṅkara", "đọc *tat tvam asi* thành sự đồng nhất trọn vẹn giữa cái tôi và Brahman."], ["Thế kỷ 13", "Madhva", "tách chữ theo cách khác và đọc ngược hẳn lại: con *không phải* là cái đó."]],
      },
      src: [wp("Uddalaka_Aruni", "Uddalaka Aruni"), wp("Tat_Tvam_Asi", "Tat Tvam Asi, các cách đọc")],
    },
  },
  {
    id: "yajnavalkya", name: "Yājñavalkya và Gārgī", native: "Yājñavalkya · Gārgī Vācaknavī", lang: "sa-Latn", born: -680, died: -580, fuzzy: "bd", noAge: true,
    dates: "Nhân vật trong các Upanishad sớm, khoảng thế kỷ 7 – 6 TCN", place: "Xứ Videha, nay thuộc Bihar và Nepal", school: "Upanishad",
    tag: "Ai đang nhìn qua mắt bạn?",
    lead: "Vua treo giải một nghìn con bò sừng đeo vàng cho người thông thái nhất. Chưa ai kịp tranh luận, Yājñavalkya đã bảo học trò dắt bò về. Tám người đứng lên chất vấn ông. Người hỏi sắc nhất là một phụ nữ.",
    quote: { text: "Nhờ cái gì mà biết được chính người đang biết?", note: "*Bṛhadāraṇyaka Upanishad* 2.4.14, lời Yājñavalkya nói với vợ là Maitreyī." },
    think: { q: "Camera quay được mọi thứ trong phòng, trừ chính nó. Bạn nghĩ về bản thân mình thì sao: bạn có bao giờ nhìn thấy “người đang nhìn” không?", a: [
      ["Không. Cứ quay lại nhìn thì nó thành cái bị nhìn", "Yājñavalkya lập luận đúng như vậy: người thấy không thể bị thấy, người biết không thể bị biết như một đồ vật. Nên ông chỉ nói về nó bằng cách gạt đi: không phải cái này, không phải cái kia."],
      ["Có thể chẳng có “người nhìn” nào, chỉ có việc nhìn", "Đây gần với câu trả lời của Đức Phật, đưa ra sau đó vài thế hệ. Tìm mãi không thấy thì có hai cách hiểu: nó vượt ngoài tầm tìm, hoặc nó không có. Phần lớn triết học Ấn Độ chia nhau ở ngã ba này."],
    ] },
    sources: [iep("upanisad", "The Upaniṣads"), BU3, BU43, BU44],
    depth: {
      ctx: {
        h: "Một cuộc thi tài ở triều đình Janaka",
        p: [
          "Videha nằm ở phía đông, xa vùng đất cũ của nghi lễ Veda. Vua Janaka thích mời các nhà thông thái tới tranh luận và thưởng hậu. Với người Bà-la-môn, đây là sân khấu để giành tiếng tăm và bò. Với nhà vua, đây là cách làm cho triều đình của mình sáng lên bên cạnh các xứ miền tây.",
          "Giữa các bậc thầy có Gārgī Vācaknavī. Bà hỏi hai lần. Lần đầu bà hỏi dồn: thế giới dệt trên nước, vậy nước dệt trên gì, rồi thứ ấy dệt trên gì nữa, cho tới khi Yājñavalkya cảnh báo rằng hỏi quá thì vỡ đầu. Bà im. Rồi bà trở lại, ví hai câu hỏi sắp tới của mình với hai mũi tên trong tay một chiến binh. Nghe xong câu trả lời, chính bà là người tuyên bố với cử toạ rằng không ai thắng nổi ông. Một người khác không chịu dừng, và chuyện kể rằng đầu ông ta vỡ thật.",
        ],
        ev: [[-650, "Khoảng này là lúc người ta thường đặt cuộc tranh luận ở triều đình Janaka. Không có bằng chứng ngoài kinh văn."], [-600, "*Bṛhadāraṇyaka Upanishad* dần thành hình quanh thời gian này. Có học giả đặt sớm hơn, có người đặt muộn hơn."], [-500, "Đạo Phật và đạo Jain sắp xuất hiện, cũng ở vùng phía đông này."]],
        so: "Nghi lễ hứa cho người ta bò, con cái và cõi trời. Maitreyī, vợ ông, hỏi thẳng: nếu cả trái đất đầy của cải này là của em, em có nhờ thế mà bất tử không? Ông đáp là không. Bà nói vậy thì em cần nó làm gì. Cả cuộc đi tìm cái tôi của ông bắt đầu từ chỗ của cải và nghi lễ không trả lời được câu ấy.",
      },
      ideas: [
        { h: "Ánh sáng cuối cùng", p: "Vua Janaka hỏi: con người sống nhờ ánh sáng nào? Yājñavalkya trả lời từng bước, và mỗi lần nhà vua lại lấy đi một ngọn đèn.",
          steps: ["Ban ngày, ta đi lại và làm việc nhờ mặt trời. Mặt trời lặn thì còn mặt trăng. Trăng khuất thì còn lửa.", "Lửa cũng tắt thì sao? Trong bóng tối, ta nghe một tiếng gọi và đi theo tiếng ấy. Vậy còn lời nói.", "Tiếng nói cũng im thì sao? Ta vẫn biết mình đang ở đó, và trong giấc mơ ta vẫn thấy cả một thế giới không có mặt trời nào chiếu.", "Vậy có một ánh sáng không đến từ bên ngoài. Chính cái tôi là ánh sáng của con người."],
          why: "Ông phát hiện ra ý thức như một đề tài. Mọi thứ ta biết đều hiện ra *cho* một ai đó, và cái “cho” ấy không giống bất cứ thứ gì đang hiện ra. Cách bỏ dần từng thứ để xem còn lại gì cũng là một phương pháp, không phải lời thơ.",
          doubt: "Giấc mơ có thật sự tự phát sáng, hay chỉ xào lại điều mắt từng thấy ban ngày? Người theo phái Cārvāka sẽ thêm: tắt thân xác đi, thử xem ánh sáng ấy còn không." },
        { h: "Không phải thế này, không phải thế kia", p: "Người ta xin ông chỉ cho thấy cái tôi, như chỉ một con bò, một con ngựa. Ông từ chối, và giải thích vì sao không thể.",
          steps: ["Để thấy một vật, phải có người thấy và cái được thấy, hai bên khác nhau.", "Nếu tôi muốn thấy chính người đang thấy, tôi phải biến nó thành cái được thấy. Nhưng khi ấy nó không còn là người thấy nữa.", "Vậy không thể chỉ vào người thấy, cũng như ngón tay không tự chỉ vào đầu của chính nó.", "Muốn nói về nó, chỉ còn cách gạt đi những gì nó không phải: *neti neti*, không phải thế này, không phải thế kia."],
          why: "Đây là một trong những lập luận rõ sớm nhất cho thấy chủ thể không phải một đồ vật trong thế giới. Ai từng thử mô tả “tôi” mà chỉ kể ra được tên, nghề, thân thể, ký ức đều gặp lại khó khăn này.",
          doubt: "Từ chỗ không chỉ ra được, có suy ra được là có một cái tôi bất tử không? Lập luận cho thấy nó không giống đồ vật. Nó chưa cho thấy nó sống mãi, càng chưa cho thấy chỉ có một cái tôi chung cho mọi người." },
        { h: "Làm thế nào thì thành thế ấy", p: "Giữa cuộc tranh luận, một người hỏi: khi thân xác đã tan vào đất, gió, lửa, thì con người ở đâu? Yājñavalkya nắm tay người ấy: chuyện này không nói giữa đám đông được. Họ ra ngoài, và điều hai người bàn là hành động, *karma*.",
          steps: ["Nghi lễ từng hứa rằng cúng đúng cách thì được quả tốt.", "Ông mở rộng lời hứa ấy ra mọi việc làm: người làm điều tốt trở nên tốt, người làm điều xấu trở nên xấu.", "Việc làm từ đâu mà ra? Muốn thế nào thì quyết thế ấy, quyết thế nào thì làm thế ấy, làm thế nào thì gặt thế ấy.", "Vậy gốc của vòng sống chết là lòng ham muốn. Ai không còn ham muốn gì nữa thì không còn bị kéo đi."],
          why: "Tương lai của một người được gắn với tính cách mà người ấy tự tạo ra, không với dòng dõi hay với ông thầy cúng. Gần như mọi học phái Ấn Độ về sau, kể cả những người chống Upanishad, đều phải nói rõ mình nghĩ gì về karma.",
          doubt: "Karma dễ bị dùng ngược: thấy ai khổ thì bảo tại kiếp trước. Nó cũng đòi phải có một cái gì mang món nợ từ đời này sang đời khác. Ông chưa nói rõ cái ấy hoạt động ra sao, và những người sau cãi nhau chính vì chỗ này." },
      ],
      impact: {
        before: "Hỏi về con người là hỏi về dòng dõi, nghi lễ và cõi trời được hứa.", after: "Hỏi về con người là hỏi ai đang thấy, đang biết, và ham muốn đưa người ấy đi đâu.",
        ripples: [["Khoảng thế kỷ 5 TCN", "Đức Phật", "giữ karma nhưng bác bỏ một cái tôi thường hằng đứng sau nó."], ["Khoảng thế kỷ 8", "Śaṅkara", "xây cả hệ thống Bất nhị trên những đoạn về người thấy không thể bị thấy."], ["Thế kỷ 17", "Dara Shikoh", "hoàng tử Mughal, cho dịch năm mươi Upanishad sang tiếng Ba Tư năm 1657."], ["1814", "Schopenhauer", "đọc bản Latin dịch lại từ tiếng Ba Tư ấy và mê sách này suốt đời."]],
      },
      src: [wp("Yajnavalkya", "Yajnavalkya"), wp("Gargi_Vachaknavi", "Gargi Vachaknavi")],
    },
  },
  {
    id: "mahavira", name: "Mahāvīra", native: "Vardhamāna Mahāvīra", lang: "sa-Latn", born: -499, died: -427, fuzzy: "bd", noAge: true,
    dates: "599 – 527 TCN theo truyền thống phái Áo trắng. Nhiều sử gia đặt ông muộn hơn, tới thế kỷ 5 TCN", place: "Gần Vaiśālī, nay thuộc Bihar", school: "Đạo Jain (Kỳ-na)",
    tag: "Sinh vật nào cũng muốn sống",
    lead: "Ông bỏ nhà quyền quý, sống lang thang hơn mười hai năm, để mặc côn trùng đốt và chó cắn mà không đánh trả. Ông tin rằng mỗi lần làm đau một sinh vật, dù nhỏ tới đâu, ta tự trói thêm một vòng dây vào mình.",
    quote: { text: "Mọi sinh vật đều thích sống, ưa vui, ghét đau, tránh bị huỷ diệt. Với tất cả, sự sống là quý.", note: "*Ācārāṅga Sūtra* 1.2.3, một trong những kinh cổ nhất của đạo Jain." },
    think: { q: "Một ổ kiến nằm ngay chỗ bạn định xây bếp. Bạn làm gì?", a: [
      ["Dời bếp đi chỗ khác", "Mahāvīra sẽ gật đầu. Người tu Jain còn đi xa hơn: quét đường trước khi bước, lọc nước trước khi uống. Nhưng bếp ở chỗ khác cũng có sinh vật. Sống là đã chạm vào sự sống khác, nên câu hỏi là bớt được tới đâu."],
      ["Xây thôi. Tôi đâu cố ý hại chúng", "Bạn đứng gần Đức Phật: điều quyết định là chủ ý. Theo kinh Phật, hai bên từng tranh luận đúng chỗ này: người Jain coi việc làm của thân là nặng nhất, còn Đức Phật coi ý nghĩ là nặng nhất. Nhưng đừng vội yên tâm. Đã biết có ổ kiến ở đó mà vẫn đổ móng thì có còn là vô ý không?"],
    ] },
    sources: [sep("jaina-philosophy", "Jaina Philosophy"), ACAR("12", "1.2.3"), ACAR("20", "1.4.1"), ACAR("28", "1.5.5")],
    depth: {
      ctx: {
        h: "Thời của những người bỏ nhà",
        p: [
          "Ở vùng trung lưu sông Hằng, nhiều người rời gia đình để sống bằng khất thực và đi tìm lối thoát khỏi vòng sinh tử. Họ được gọi chung là *śramaṇa*, sa-môn, nghĩa là người nỗ lực. Họ không nhận uy quyền của Veda và chê việc giết thú để cúng tế. Kinh Phật kể tên sáu vị thầy nổi tiếng thời ấy. Mahāvīra là một, dưới cái tên Ni-kiền-tử (Nigaṇṭha Nātaputta).",
          "Ông sinh trong giới chiến binh quý tộc, ra đi khoảng ba mươi tuổi. Cha mẹ ông được kể là theo Pārśva, một bậc thầy sống trước ông, nên người Jain coi ông là người làm mới lại một con đường cũ, không phải người lập đạo. Có sáu năm ông đi cùng Makkhali Gosāla. Rồi Gosāla chia tay và dạy điều ngược lại: mọi sự đã định sẵn, cố gắng cũng vô ích, như cuộn chỉ ném ra thì cứ lăn cho tới hết.",
        ],
        ev: [[-469, "Khoảng ba mươi tuổi, ông bỏ nhà ra đi. Năm này tính theo niên đại muộn."], [-457, "Sau hơn mười hai năm khổ hạnh, ông được tin là đã đạt tới cái biết trọn vẹn."], [-427, "Ông mất ở Pāvā. Kinh Phật kể rằng khi ấy Đức Phật còn sống."], [-300, "Khoảng thế kỷ 4 – 3 TCN, *Ācārāṅga Sūtra* bắt đầu thành hình. Hai phái Áo trắng và Áo trời về sau không thống nhất kinh nào còn giữ đúng lời ông."]],
        so: "Nếu Gosāla đúng thì mọi việc tu tập đều thừa. Nếu thầy cúng đúng thì giết một con dê có thể đưa người ta lên trời. Mahāvīra chống cả hai: việc làm của ta có sức nặng thật, và sức nặng ấy tính theo nỗi đau ta gây ra cho kẻ khác, không theo nghi lễ.",
      },
      ideas: [
        { h: "Như với ngươi, với nó cũng vậy", p: "*Ahiṃsā*, không làm hại, là lời nguyện đầu tiên của người tu Jain. Kinh *Ācārāṅga* không chỉ ra lệnh mà còn đưa lý do.",
          steps: ["Tôi biết chắc một điều về mình: tôi không muốn bị đau, không muốn chết.", "Nhìn một sinh vật khác né tránh đòn đánh, tôi thấy chính điều ấy ở nó.", "Kinh viết: với ngươi thế nào thì với kẻ ngươi định giết cũng thế ấy.", "Vậy không có lý do nào để nỗi đau của tôi được tính mà nỗi đau của nó thì không. Mọi loài đang thở, đang sống, đang cảm nhận đều không nên bị giết, bị hành hạ hay bị xua đuổi."],
          why: "Vòng tròn đạo đức được mở hết cỡ, tới cả côn trùng, cây cỏ, thậm chí những sinh thể li ti trong đất và nước. Ít truyền thống nào theo ý này triệt để và lâu bền đến thế. Người Jain nhiều đời ăn chay và tránh những nghề phải sát sinh.",
          doubt: "Đi tới cùng thì sống cũng không được, vì ăn và thở đều làm chết sinh vật khác. Đạo Jain trả lời bằng nhiều mức lời nguyện cho người tu và người tại gia. Trong truyền thống ấy, vài người già hoặc bệnh nặng chọn nhịn ăn tới chết theo nghi thức. Việc này tới nay vẫn gây tranh cãi về đạo đức và pháp luật." },
        { h: "Nghiệp là một thứ bụi bám vào linh hồn", p: "Nhiều người nói tới karma. Người Jain giải thích nó theo cách riêng: karma là một loại vật chất rất mịn.",
          steps: ["Mỗi sinh vật có một linh hồn, *jīva*, tự nó vốn sáng và biết trọn vẹn.", "Khi ta hành động với giận dữ hay tham lam, những hạt karma bị hút vào. Các đam mê giống như chất keo làm bụi dính lại.", "Linh hồn phủ bụi thì nặng và mờ, nên phải đi hết kiếp này sang kiếp khác.", "Vậy có hai việc phải làm: chặn không cho bụi mới vào bằng lối sống không gây hại, và cạo bụi cũ bằng khổ hạnh. Sạch hẳn thì linh hồn tự do."],
          why: "Ở đây không cần một vị thần cầm cân thưởng phạt. Hậu quả đến theo cơ chế, như bụi bám vào vải ướt. Trách nhiệm vì thế nằm trọn nơi người làm, và không ai tha thứ thay được.",
          doubt: "Làm sao một thứ vật chất dính được vào linh hồn phi vật chất? Các nhà Jain về sau phải bàn rất nhiều về điểm này. Kinh Phật thì có một câu hỏi châm chọc dành cho người khổ hạnh: các vị có biết mình đã làm gì ở kiếp trước, và còn bao nhiêu nghiệp phải trả không?" },
        { h: "Hỏi theo mặt nào?", p: "Có người hỏi: thế giới là vĩnh hằng hay không vĩnh hằng? Kinh *Bhagavatī* kể Mahāvīra không chọn bên nào và cũng không im lặng.",
          steps: ["Xét theo chỗ thế giới chưa bao giờ thôi tồn tại, thì nó vĩnh hằng.", "Xét theo chỗ nó cứ qua hết chu kỳ suy tới chu kỳ thịnh, thì nó không vĩnh hằng.", "Hai câu ấy không chọi nhau, vì mỗi câu trả lời cho một cách hỏi khác nhau.", "Nên trước khi cãi đúng sai, hãy nói rõ mình đang xét theo mặt nào."],
          why: "Từ cách trả lời này, các triết gia Jain đời sau dựng nên thuyết *anekāntavāda*: thực tại có nhiều mặt, và mọi câu nói chỉ đúng *theo một cách nào đó*. Họ còn liệt kê được bảy cách khẳng định về cùng một vật.",
          doubt: "Thuyết đầy đủ là công trình của nhiều thế kỷ sau, không nên gán hết cho Mahāvīra. Đối thủ như Śaṅkara chê rằng nói một vật vừa có vừa không thì chẳng còn nói gì. Người Jain đáp: vừa có vừa không, nhưng xét theo *hai mặt khác nhau*. Còn cách hiểu thuyết này như một lời dạy khoan dung thì phần lớn là của thế kỷ 20." },
      ],
      impact: {
        before: "Giết thú đúng nghi lễ là việc thiêng, có thể đưa người ta lên trời.", after: "Giết hại là giết hại, dù nhân danh điều gì. Nỗi đau của con vật cũng được tính.",
        ripples: [["Khoảng thế kỷ 2 – 5", "Umāsvāti", "được coi là người gom tư tưởng Jain vào một cuốn sách ngắn, *Tattvārtha Sūtra*."], ["Thế kỷ 8", "Śaṅkara", "phê phán rằng thuyết nhiều mặt dẫn tới mâu thuẫn và nghi ngờ không dứt."], ["Thế kỷ 20", "Gandhi", "lớn lên ở vùng có nhiều người Jain, và đưa *ahiṃsā* từ lời nguyện của người tu vào tranh đấu chính trị."]],
      },
      src: [wp("Mahavira", "Mahavira"), { title: "Devadaha Sutta, câu hỏi cho người khổ hạnh (Trung bộ 101)", url: "https://accesstoinsight.org/tipitaka/mn/mn.101.than.html" }, wp("%C4%80j%C4%ABvika", "Ājīvika, phái của Gosāla"), wp("Anekantavada", "Anekantavada"), { title: "Central Philosophy of Jainism, đoạn Mahāvīra trả lời Jamāli (Jain eLibrary)", url: "https://jainqq.org/pagetext/Central_Philosophy_of_Jainism_Anekanta_Vada/001129/28" }],
    },
  },
  {
    id: "buddha", name: "Đức Phật", native: "Siddhattha Gotama · tiếng Pali", lang: "pi-Latn", born: -485, died: -405, fuzzy: "bd", noAge: true,
    dates: "Mất khoảng năm 405 TCN theo nhiều học giả ngày nay. Cách tính cũ: khoảng 560 – 480 TCN", place: "Xứ Thích-ca, vùng biên giới Nepal và Ấn Độ ngày nay", school: "Đạo Phật",
    tag: "Khổ có nguyên nhân, nên có thể chấm dứt",
    lead: "Ông không hỏi ai tạo ra thế giới. Ông hỏi vì sao ta cứ khổ, kể cả khi đang có điều mình muốn. Câu trả lời dẫn ông tới một ý lạ: thứ mà ta ra sức bảo vệ nhất, cái tôi, tìm kỹ thì không thấy đâu.",
    quote: { text: "Xưa cũng như nay, ta chỉ nói về khổ và sự chấm dứt khổ.", note: "*Trung bộ kinh* 22, kinh Ví dụ con rắn." },
    think: { q: "Thay một bánh xe, rồi thay trục, rồi thay thùng xe. Cỗ xe ở đâu trong những thứ ấy?", a: [
      ["Không ở đâu cả. “Xe” là tên gọi cho các bộ phận ráp lại", "Một nữ tu tên Vajirā đã dùng đúng hình ảnh này trong kinh Phật: ráp các phần lại thì gọi là xe, cũng như khi có đủ năm nhóm thân tâm thì ta gọi là “một người”. Tên gọi ấy có ích. Rắc rối bắt đầu khi ta tưởng đằng sau nó còn một vật gì nữa."],
      ["Xe là cách các phần làm việc cùng nhau", "Khá gần với cách đạo Phật giải thích con người: không phải một vật, mà là một chuỗi quá trình nâng đỡ nhau. Vì thế người hôm nay và người mười năm trước, theo lời kinh, không hẳn là một mà cũng không phải khác."],
    ] },
    sources: [sep("buddha", "Buddha"), { title: "Anattalakkhaṇa Sutta, kinh Vô ngã tướng (Tương ưng bộ 22.59)", url: "https://accesstoinsight.org/tipitaka/sn/sn22/sn22.059.mend.html" }],
    depth: {
      ctx: {
        h: "Những thành phố mới và những câu hỏi cũ",
        p: [
          "Khi ông sống, vùng sông Hằng đang đổi rất nhanh. Các tiểu quốc do hội đồng quý tộc cai trị, như xứ Thích-ca quê ông, lần lượt bị các vương quốc lớn nuốt mất. Vua Ajātasattu xứ Magadha giết cha để lên ngôi. Theo kinh kể, một đêm trăng ông vua ấy không yên trong lòng, đi hỏi hết thầy này tới thầy khác, và cuối cùng tới gặp Đức Phật.",
          "Ông sinh trong một gia đình giàu và có thế lực, bỏ nhà khi đã có vợ và con trai nhỏ. Ông theo học những người tu khổ hạnh, nhịn ăn tới kiệt sức, rồi kết luận rằng hành xác cũng vô ích như hưởng lạc. Ông tìm ra con đường ở giữa. Sau đó ông đi dạy khoảng bốn mươi lăm năm, cho vua, cho người buôn, cho cả người thuộc đẳng cấp thấp nhất. Chuyện ông ra bốn cửa thành gặp người già, người bệnh, người chết và người tu là truyền thuyết về sau mới gắn vào đời ông.",
        ],
        ev: [[-456, "Khoảng hai mươi chín tuổi, ông rời nhà đi tu. Các mốc ở đây tính theo niên đại muộn và tuổi do truyền thống kể."], [-450, "Khoảng ba mươi lăm tuổi, ông giác ngộ rồi giảng bài đầu tiên ở vườn Nai, gần Varanasi."], [-445, "Theo truyền thống, khoảng năm năm sau, dì ông là Mahāpajāpatī xin lập đoàn nữ tu đầu tiên."], [-405, "Ông mất ở Kusinārā, khoảng tám mươi tuổi. Lời cuối được kể lại: mọi thứ do duyên hợp đều phải tan, hãy gắng lên."]],
        so: "Khi nhà cửa, vương quốc và cả dòng họ đều có thể mất trong một đời người, lời khuyên “giữ cho chắc” không còn đủ. Ông hỏi sâu hơn: có phải chính việc nắm giữ làm ta khổ? Lời ông được truyền miệng nhiều thế kỷ trước khi chép xuống, nên học giả khó chắc câu nào đúng nguyên văn. Những ý chính dưới đây có mặt rộng rãi trong các kinh cổ.",
      },
      ideas: [
        { h: "Chẩn đoán của một thầy thuốc", p: "Bài giảng đầu tiên nói về bốn sự thật. Chúng xếp theo thứ tự mà một người thầy thuốc hay dùng: bệnh gì, vì đâu, có khỏi được không, uống thuốc nào.",
          steps: ["Có *khổ* (dukkha). Không chỉ đau đớn, mà cả nỗi bất an rằng điều đang vui rồi sẽ hết.", "Khổ không từ trên trời rơi xuống. Nó sinh ra từ lòng khao khát: muốn có, muốn giữ, muốn đẩy đi. Khao khát lại sống nhờ một sự hiểu lầm về mình và về thế giới.", "Cái gì có điều kiện mà sinh thì hết điều kiện sẽ hết. Dầu cạn thì đèn tắt.", "Vậy khổ có thể chấm dứt, bằng một lối sống gồm tám phần: hiểu, nghĩ, nói, làm, kiếm sống, cố gắng, chú tâm và định tâm cho đúng."],
          why: "Ông biến nỗi khổ từ số phận thành một chuyện có nguyên nhân để tìm hiểu. Điều này gắn với một ý lớn hơn, *duyên khởi*: có cái này thì có cái kia, cái này diệt thì cái kia diệt. Không cần thần linh ra lệnh, cũng không phải ngẫu nhiên.",
          doubt: "Có phải mọi khao khát đều xấu? Thiếu nó, ai còn sáng tác, yêu đương, chống bất công? Người bênh vực đáp rằng ông nhắm vào sự bám víu, không nhắm vào việc quan tâm. Ranh giới giữa hai điều ấy không dễ vẽ, và ai đói vì bị cướp ruộng thì cần thêm cách chữa khác." },
        { h: "Tìm cái tôi mà không thấy", p: "Ông chia những gì làm nên một người thành năm nhóm: thân xác, cảm giác, nhận biết, các thôi thúc của tâm, và ý thức. Rồi ông xét từng nhóm với hai câu hỏi.",
          steps: ["Câu thứ nhất: nó có ở mãi không? Thân đổi, cảm giác đổi, ý nghĩ đổi từng lúc. Không nhóm nào thường hằng.", "Câu thứ hai: nó có nghe lời tôi không? Nếu thân này thật là *tôi*, tôi đã bảo được nó “hãy thế này, đừng thế kia”. Nhưng nó cứ ốm, cứ già.", "Cái tôi mà người ta tin thì phải vừa thường còn vừa tự chủ. Năm nhóm đều không được như thế.", "Nên với mỗi nhóm hãy thấy: cái này không phải của tôi, không phải là tôi, không phải tự ngã của tôi."],
          why: "Gọi là *vô ngã* (anattā). Nếu không có một cái tôi cố định để bảo vệ, phần lớn sự tham, giận, sợ của ta mất chỗ bám. Đây là một lập luận mà hệ quả của nó là một cách sống.",
          doubt: "Nếu không có ai, thì ai tái sinh, ai chịu quả của việc mình làm? Đạo Phật đáp: như ngọn lửa truyền từ cây đèn này sang cây đèn kia, có sự nối tiếp mà không có vật gì đi qua. Các phái Ấn Độ khác không chịu, và cuộc tranh luận kéo dài hơn một nghìn năm. Ngày nay cũng có học giả cho rằng ông chỉ nói năm nhóm không phải là tôi, chứ chưa nói không có cái tôi nào hết." },
        { h: "Mũi tên độc và chiếc bè", p: "Một nhà sư tên Māluṅkyaputta doạ bỏ tu nếu thầy không trả lời: thế giới có vĩnh hằng không, có bờ không, linh hồn và thân xác là một hay hai, người giác ngộ chết rồi còn hay mất?",
          steps: ["Hãy nghĩ tới người bị trúng mũi tên tẩm độc. Người ấy không cho rút tên ra chừng nào chưa biết ai bắn, cao hay thấp, cung làm bằng gì.", "Người ấy sẽ chết trước khi nghe hết câu trả lời.", "Thế giới có vĩnh hằng hay không thì vẫn có sinh, già, chết, sầu khổ. Ông dạy cách chữa cái đó.", "Chính lời dạy cũng chỉ là phương tiện, như chiếc bè để qua sông. Qua rồi mà còn đội bè trên đầu đi tiếp thì là dại."],
          why: "Ông cho rằng có những câu hỏi nên để xuống, và một học thuyết được đo bằng việc nó giúp ta làm gì. Ngay cả lời ông cũng không được ngoại lệ. Ông còn khuyên dân Kālāma đừng tin chỉ vì nghe đồn, vì kinh sách, vì suy luận suông, hay vì “ông ấy là thầy ta”.",
          doubt: "Im lặng có thể là khôn ngoan, cũng có thể là né tránh. Có cách đọc khác: những câu hỏi ấy sai ngay từ cách đặt, như hỏi ngọn lửa đã tắt đi về hướng nào. Cũng đừng biến lời khuyên dân Kālāma thành “cứ tin điều mình thích”. Ông bảo phải xem việc ấy gây hại hay đem lại lợi ích, và người hiểu biết nói gì về nó." },
      ],
      impact: {
        before: "Tìm giải thoát là tìm ra cái tôi bất biến ở trong mình.", after: "Tìm giải thoát là thấy rõ không có gì trong mình là bất biến, và thôi bám vào nó.",
        ripples: [["Thế kỷ 3 TCN", "Vua Ashoka", "theo đạo Phật sau một cuộc chiến đẫm máu, khắc lời khuyên bớt sát sinh lên đá khắp đế chế."], ["Khoảng thế kỷ 2", "Nāgārjuna", "mở rộng ý “không có gì tự mình mà có” từ cái tôi sang mọi sự vật."], ["Khoảng thế kỷ 1 trở đi", "Trung Hoa", "đón đạo Phật, dịch kinh suốt nhiều thế kỷ và sinh ra những tông phái của riêng mình."], ["1956", "B. R. Ambedkar", "cùng hàng trăm nghìn người thuộc đẳng cấp bị khinh rẻ quy y đạo Phật để thoát khỏi chế độ đẳng cấp."]],
      },
      src: [{ title: "Cūḷamālukya Sutta, ví dụ mũi tên độc (Trung bộ 63)", url: "https://www.aimwell.org/culamalukya.html" }, { title: "Upāli Sutta, tranh luận với người Jain về chủ ý (Trung bộ 56)", url: "https://dhammatalks.org/suttas/MN/MN56.html" }, { title: "Vajirā Sutta, ví dụ cỗ xe (Tương ưng bộ 5.10)", url: "https://dhammatalks.org/suttas/SN/SN5_10.html" }, { title: "Alagaddūpama Sutta, ví dụ chiếc bè (Trung bộ 22)", url: "https://dhammatalks.org/suttas/MN/MN22.html" }, { title: "Kinh Kālāma (Tăng chi bộ 3.65)", url: "https://accesstoinsight.org/tipitaka/an/an03/an03.065.than.html" }, { title: "The dates of the Buddha (The Open University)", url: "https://www.open.edu/openlearn/history-the-arts/culture/religious-studies/the-dates-the-buddha" }, wp("Eight_Garudhammas", "Tám điều cho nữ tu, và những nghi ngờ về chuyện này")],
    },
  },
  {
    id: "carvaka", name: "Phái Cārvāka", native: "Cārvāka · Lokāyata", lang: "sa-Latn", born: -480, died: -300, fuzzy: "bd", noAge: true,
    dates: "Ý duy vật có từ thời Đức Phật, với Ajita Kesakambala. Học phái mang tên Cārvāka rõ nét từ khoảng thế kỷ 6 – 8", place: "Nhiều nơi ở Ấn Độ", school: "Duy vật, còn gọi là Thuận Thế",
    tag: "Chưa ai trở về kể lại",
    lead: "Họ không tin kiếp sau, không tin linh hồn, không tin thầy cúng. Sách của họ đã mất. Ta biết về họ chủ yếu nhờ những người ghét họ, nên trang này phải đọc với đôi mắt ngờ vực mà chính họ sẽ thích.",
    quote: { text: "Kẻ ngu hay người khôn, khi thân tan rã thì đều dứt hẳn. Chết rồi, họ không còn.", note: "Lời của Ajita Kesakambala, do kinh Phật kể lại: *Trường bộ kinh* 2, kinh Sa-môn quả." },
    think: { q: "Một người rất đáng tin kể rằng có cuộc sống sau khi chết. Bạn tin không?", a: [
      ["Tin được, nếu người ấy đáng tin", "Phái Cārvāka hỏi lại: người ấy biết bằng cách nào? Nếu chỉ nghe người khác kể, ta chỉ có một chuỗi dài những người tin nhau. Nhưng hãy để ý: bạn cũng tin năm sinh của mình qua lời kể. Bỏ hết lời kể thì còn biết được bao nhiêu?"],
      ["Không. Phải có gì kiểm tra được", "Bạn đứng cùng phía với họ. Kinh Phật kể chuyện ông Pāyāsi dặn người thân sắp chết: nếu có cõi khác thì về báo cho tôi. Không ai về. Nhà sư đáp lại rằng không ai về chưa chứng tỏ là không có. Ai phải đưa bằng chứng đây?"],
    ] },
    sources: [iep("indmat", "Lokāyata/Cārvāka, Indian Materialism"), DN2, SDS],
    depth: {
      ctx: {
        h: "Một học phái chỉ còn trong lời đối thủ",
        p: [
          "Trong số sáu vị thầy mà vua Ajātasattu tìm tới có Ajita Kesakambala, người mặc áo dệt bằng tóc. Ông nói rằng bố thí, cúng tế chẳng đem lại quả gì, con người do bốn yếu tố hợp thành, và chết là hết. Chuyện nhà quý tộc Pāyāsi có trong kinh Phật, và một chuyện rất giống có trong kinh Jain: ông cho bịt kín một tử tội trong chum để rình xem linh hồn bay ra chỗ nào. Đó có lẽ là chuyện dựng để tranh luận, nhưng nó cho thấy lối nghĩ này đủ mạnh để người khác phải đáp lại.",
          "Về sau có một học phái hẳn hoi, với bộ kinh mang tên Bṛhaspati và nhiều nhà bình giải. Tất cả đã mất, chỉ còn các câu rời trong sách người khác. Bản tóm tắt hay được đọc nhất nằm trong một cuốn sách thế kỷ 14, *Sarva-darśana-saṃgraha*, do một người theo Vedānta viết. Ông đặt họ ở chương đầu để bác bỏ trước tiên.",
        ],
        ev: [[-450, "Khoảng này, Ajita Kesakambala dạy rằng chết là hết. Kinh Phật kể ông như một vị thầy có đông người theo."], [800, "Khoảng thế kỷ 8 – 9, Jayarāśi viết *Tattvopaplava-siṃha*, sách hoài nghi mọi nguồn hiểu biết. Học giả còn cãi nhau ông có thuộc phái này không."], [1350, "Khoảng thế kỷ 14, *Sarva-darśana-saṃgraha* tóm tắt học thuyết của họ để bác bỏ."], [1578, "Theo sử của triều Mughal, vua Akbar mở cuộc tranh luận giữa các tôn giáo, và có người theo phái này tham dự."], [1940, "Sách của Jayarāśi được in lần đầu, từ một bản lá cọ tìm thấy năm 1926."]],
        so: "Khi gần như ai cũng nói về nghiệp và kiếp sau, người ta có thể dùng kiếp sau để đòi lễ vật, để giải thích vì sao kẻ này sang kẻ kia hèn. Những người duy vật hỏi câu mà ít ai dám hỏi: các ông biết điều đó bằng cách nào?",
      },
      ideas: [
        { h: "Ý thức như men rượu", p: "Nếu chỉ có đất, nước, lửa, gió, thì ý nghĩ từ đâu ra? Họ trả lời bằng một việc ai cũng thấy trong bếp.",
          steps: ["Gạo, men, nước để riêng thì không thứ nào làm say.", "Trộn lại, ủ đúng cách, sức làm say xuất hiện. Không ai bảo có một linh hồn của rượu nhập vào.", "Cơ thể cũng vậy. Các yếu tố kết hợp đúng cách thì ý thức nảy sinh.", "Thân tan thì cách kết hợp ấy cũng hết, và ý thức hết theo. Ta chưa từng gặp ý thức nào mà không có thân."],
          why: "Họ thấy rằng cái toàn thể có thể có tính chất mà không bộ phận nào có. Nhờ ý ấy, người ta có thể nói về tâm trí mà không cần tới linh hồn. Câu hỏi làm sao vật chất sinh ra ý thức tới nay vẫn còn nguyên.",
          doubt: "Sức làm say là một thứ quan sát từ bên ngoài. Cảm giác đau thì có một bên trong, chỉ người đau mới biết. Các đối thủ còn hỏi: xác người vừa chết vẫn đủ các yếu tố, sao không còn ý thức? Họ có thể đáp rằng cách kết hợp đã hỏng, và khi ấy phải nói rõ thế nào là kết hợp đúng." },
        { h: "Thấy khói, có chắc là có lửa?", p: "Các phái khác nói ta biết nhờ tri giác, suy luận và lời của người đáng tin. Theo bản tóm tắt thế kỷ 14, phái Cārvāka chỉ nhận tri giác, và họ nhắm thẳng vào suy luận.",
          steps: ["Thấy khói trên núi, ta suy ra có lửa. Suy luận ấy dựa vào một luật: *ở đâu có khói, ở đó có lửa*.", "Nhưng ai đã thấy mọi đám khói, ở mọi nơi, cả trong quá khứ và tương lai? Mắt không cho ta chữ “mọi”.", "Nói rằng ta suy ra luật ấy bằng một suy luận khác thì lại phải hỏi luật của suy luận đó, và cứ thế không dừng.", "Dựa vào lời người khác cũng vậy, vì phải suy luận rằng người ấy đáng tin. Nên suy luận cho ta điều thường đúng, không cho ta điều chắc chắn."],
          why: "Họ chỉ ra chỗ yếu của mọi quy luật rút từ kinh nghiệm. Các nhà logic Ấn Độ về sau phải bỏ rất nhiều công để trả lời họ, và nhờ thế lý thuyết suy luận của Ấn Độ trở nên tinh tế.",
          doubt: "Nói “chỉ tri giác mới đáng tin” thì câu ấy có do tri giác mà biết không? Họ cũng dùng lý lẽ để bác lý lẽ. Có thể đối thủ đã làm cho họ cực đoan hơn sự thật. Theo nhà nghiên cứu Ramkrishna Bhattacharya, họ vẫn nhận suy luận trong những việc đời thường kiểm tra được, và chỉ bác nó khi người ta dùng nó để chứng minh linh hồn hay kiếp sau." },
        { h: "Ai được lợi khi ta tin?", p: "Với nghi lễ, họ dùng một thứ vũ khí khác: tiếng cười.",
          steps: ["Người ta bảo con vật bị giết trong lễ tế được lên thẳng cõi trời.", "Vậy sao người chủ lễ không đem chính cha mình ra tế?", "Nếu lời hứa ấy không ai dám áp dụng cho người mình thương, có lẽ chính người hứa cũng không tin.", "Hãy hỏi xem ai sống nhờ lời hứa ấy. Câu trả lời của họ: thầy cúng."],
          why: "Họ dạy ta hỏi về lợi ích đằng sau một niềm tin, và thử áp một quy tắc vào trường hợp khó chịu nhất. Họ cũng nói rằng niềm vui có lẫn phiền thì vẫn đáng nhận, như người ta ăn cá dù cá có xương.",
          doubt: "Biết ai được lợi chưa chứng tỏ điều ấy sai. Và nếu chết là hết thì vì sao nên sống tử tế? Đối thủ gán cho họ câu nổi tiếng “cứ ăn bơ sữa, dù phải vay nợ”. Bhattacharya cho thấy chỉ cuốn sách thế kỷ 14 mới chép như vậy. Ở những sách khác, vế sau là “không gì thoát khỏi cái chết”. Có lẽ họ chưa bao giờ khuyên ai quỵt nợ." },
      ],
      impact: {
        before: "Kiếp sau, nghiệp và linh hồn là nền chung, ít ai hỏi dựa vào đâu.", after: "Ai muốn nói về kiếp sau cũng phải chuẩn bị câu trả lời cho người hỏi: làm sao ông biết?",
        ripples: [["Khoảng thế kỷ 6 – 7", "Các nhà logic Phật giáo", "phải chứng minh tái sinh bằng lập luận, vì có đối thủ không nhận kinh điển làm bằng chứng."], ["Khoảng thế kỷ 14", "Gaṅgeśa", "xếp người nghi ngờ suy luận vào hàng đối thủ phải trả lời trước, khi bàn về luật “có khói thì có lửa”."], ["Thế kỷ 20 – 21", "Các học giả Ấn Độ", "gom lại từng câu còn sót để trả cho họ một tiếng nói công bằng hơn."]],
      },
      src: [sep("jayaraasi", "Jayarāśi"), wp("Payasi", "Payasi"), wp("Charvaka", "Charvaka"), wp("Ajita_Kesakambali", "Ajita Kesakambali"), { title: "Ramkrishna Bhattacharya, Cārvāka/Lokāyata: những hiểu lầm thường gặp", url: "https://carvaka4india.blogspot.com/2012/08/carvaka-lokayata-some-common.html" }],
    },
  },
];

export const era = {
  id: "an-do-co-dai", title: "Ấn Độ cổ đại", scene: "forest", art: "sanchi", min: -720, max: -240,
  lede: "Cái tôi là gì, và làm sao thoát khỏi khổ? Dưới gốc cây, bên bờ sông Hằng, trong triều đình của những ông vua ham nghe tranh luận, năm câu trả lời lần lượt ra đời, và không câu nào chịu câu nào.",
  people,
  events: [
    { y: -700, t: "Các Upanishad đầu tiên", d: "Khoảng thời gian này, người ta bắt đầu hỏi về ý nghĩa đằng sau nghi lễ. Mọi năm tháng trước thời Alexander ở Ấn Độ đều là ước lượng." },
    { y: -650, t: "Cuộc tranh luận ở triều đình Janaka", d: "Yājñavalkya trả lời tám người chất vấn, trong đó có Gārgī. Chuyện chỉ có trong kinh văn." },
    { y: -500, t: "Thành phố mọc lên bên sông Hằng", d: "Khoảng thế kỷ 6 – 5 TCN, đô thị, người buôn và các vương quốc lớn cùng xuất hiện. Nhiều người bỏ nhà đi tu." },
    { y: -450, t: "Đức Phật giảng bài đầu tiên", d: "Ở vườn Nai gần Varanasi, trước năm người bạn tu cũ. Năm này tính theo niên đại muộn." },
    { y: -427, t: "Mahāvīra mất ở Pāvā", d: "Theo một cách tính hiện đại. Truyền thống Jain đặt việc này sớm hơn cả trăm năm." },
    { y: -405, t: "Đức Phật mất", d: "Cũng là năm ước lượng. Học trò nhóm họp để cùng đọc lại lời thầy, vì chưa có gì được chép ra." },
    { y: -326, t: "Alexander tới vùng Punjab", d: "Quân ông dừng lại rồi quay về. Nhờ sử Hy Lạp, niên đại Ấn Độ từ đây bắt đầu có chỗ dựa." },
    { y: -268, t: "Ashoka lên ngôi", d: "Khoảng năm này. Sau cuộc chiến đẫm máu ở Kalinga, ông theo đạo Phật và cho khắc lời khuyên của mình lên đá." },
    { y: -257, t: "Ashoka tặng hang đá cho phái Ājīvika", d: "Phái này tin mọi sự đã định sẵn. Ông vua theo đạo Phật vẫn đục hang cho họ trú mưa, ở đồi Barabar." },
  ],
  origins: {
    h: "Vì sao người ta bỏ nhà đi tìm?", p: "Trong vài thế kỷ, rất nhiều người ở cùng một vùng rời gia đình để hỏi về cái chết và cái tôi. Dưới đây là năm điều có thể đã góp phần, kèm lý do để dè dặt.",
    items: [
      { id: "sacrifice", label: "Nghi lễ và câu hỏi về nghi lễ", p: "Tôn giáo Veda đặt việc cúng tế ở giữa đời sống. Cúng đúng thì mưa thuận, con đông, chết được lên trời. Có những sách rất dài chỉ để giải thích ý nghĩa của từng động tác.", so: "Giải thích mãi thì người ta bắt đầu hỏi: nếu điều quan trọng là *hiểu* nghi lễ, có cần làm nghi lễ nữa không?", but: "Upanishad không quay lưng hẳn với nghi lễ. Phần lớn người thời ấy vẫn cúng như cũ." },
      { id: "cities", label: "Thành phố và người lạ", p: "Ở trung lưu sông Hằng, đô thị lớn dần lên, với người buôn, thợ thủ công và tiền kim loại. Người ta sống cạnh những người không cùng họ, không cùng lệ.", so: "Khi lệ làng không còn trả lời được hết, câu hỏi “sống thế nào” trở thành chuyện của từng người. Người buôn giàu có cũng nuôi được nhiều thầy tu.", but: "Niên đại khảo cổ của các đô thị còn bàn cãi. Câu hỏi của Yājñavalkya có lẽ đã có trước khi thành phố đông đúc." },
      { id: "sramana", label: "Sa-môn", p: "Người đi tu sống bằng khất thực, không gia đình, không nghề. Họ đi từ nơi này sang nơi khác, tranh luận với nhau ở các khu vườn và nhà nghỉ ngoài thành.", so: "Họ không phải bảo vệ nghi lễ nào, nên có thể nói điều thầy cúng không thể nói. Đạo Phật, đạo Jain và phái Ājīvika đều từ đây mà ra.", but: "Học giả chưa đồng ý họ từ đâu tới. Johannes Bronkhorst cho rằng nghiệp và tái sinh vốn là của văn hoá riêng ở phía đông. Người khác, như Alexander Wynne, cho rằng chúng lớn lên ngay trong truyền thống Veda." },
      { id: "kings", label: "Vua thích nghe tranh luận", p: "Kinh văn nào cũng có cảnh một ông vua ngồi nghe các thầy đối đáp, từ Janaka tới Ajātasattu. Người thắng được bò, vàng, vườn cây.", so: "Ý tưởng phải đứng vững trước mặt đối thủ. Người ta học cách đặt câu hỏi, đưa thí dụ, chỉ ra chỗ tự mâu thuẫn.", but: "Ta chỉ có bản kể của bên thắng. Trong kinh của phái nào thì thầy của phái ấy luôn thắng." },
      { id: "memory", label: "Học bằng trí nhớ", p: "Không có sách. Kinh được thuộc lòng, đọc chung, kiểm tra lẫn nhau. Vì thế có nhiều đoạn lặp lại và nhiều danh sách đánh số: bốn sự thật, năm nhóm, tám phần.", so: "Hình thức ấy giữ được lời rất lâu, và biến triết học thành việc của cả một cộng đồng cùng đọc.", but: "Cũng vì thế mà ta khó tách lời người thầy khỏi lời các thế hệ sau. Với thời này, “ông ấy nói” luôn nghĩa là “người ta nhớ rằng ông ấy nói”." },
    ],
  },
  explorer: {
    h: "Cái tôi là gì?", p: "Năm câu trả lời cho cùng một câu hỏi. Chọn một người để nghe lý lẽ.",
    items: [
      { id: "salt", who: "uddalaka", label: "Như muối tan trong nước", text: "Điều sâu nhất trong con cũng là điều sâu nhất trong mọi vật. Con không thấy nó, nhưng nếm chỗ nào cũng có." },
      { id: "seer", who: "yajnavalkya", label: "Người thấy, không bao giờ bị thấy", text: "Tắt hết mặt trời, trăng, lửa và tiếng nói, vẫn còn một ánh sáng. Đừng tìm nó như tìm một đồ vật." },
      { id: "dust", who: "mahavira", label: "Một linh hồn phủ bụi", text: "Mỗi sinh vật có một linh hồn riêng, vốn sáng. Việc làm gây hại khiến bụi nghiệp bám vào. Phủi sạch thì tự do." },
      { id: "chariot", who: "buddha", label: "Một cỗ xe ráp từ nhiều phần", text: "Xét từng phần của thân và tâm, không phần nào ở mãi, không phần nào chịu nghe lời. “Tôi” là một tên gọi tiện dùng." },
      { id: "ferment", who: "carvaka", label: "Như men trong rượu", text: "Các yếu tố hợp lại đúng cách thì có ý thức. Tan ra thì hết. Chưa ai gặp một ý nghĩ không có thân." },
    ],
  },
  turns: { as: "slips", items: [
    [["uddalaka", "yajnavalkya"], "Quay vào trong"],
    [["mahavira", "buddha"], "Bỏ nhà ra đi"],
    [["carvaka"], "Nếu không có kiếp sau"],
  ] },
  sel: "buddha",
  lone: { mahavira: "Mahāvīra nối tiếp một dòng tu khổ hạnh có trước ông, truyền thống Jain gắn với tên Pārśva. Các sa-môn cùng thời đáp lại ông nhiều hơn là ông đáp lại ai trên trang này.", uddalaka: "Uddālaka không đứng ở điểm khởi đầu. Trước ông là nhiều thế kỷ thánh ca Veda, trong đó đã có bài thơ hỏi rằng lúc đầu, trước cả có và không có, thì có gì." },
  spot: { uddalaka: [0, .3], yajnavalkya: [.24, .72], mahavira: [.56, .06], buddha: [.66, .58], carvaka: [1, .3] },
  links: [
    { from: "uddalaka", to: "yajnavalkya", kind: "follow", note: "Một đoạn kinh gọi Yājñavalkya là học trò của Uddālaka. Trong cuộc tranh luận ở triều đình Janaka, chính người thầy lại đứng lên chất vấn trò, rồi im lặng." },
    { from: "yajnavalkya", to: "buddha", kind: "oppose", note: "Cả hai đều thấy không thể chỉ ra cái tôi. Yājñavalkya kết luận nó vượt ngoài mọi vật. Đức Phật kết luận đừng bám vào nó nữa." },
    { from: "mahavira", to: "buddha", kind: "oppose", note: "Cả hai bỏ nhà và chống việc giết thú tế lễ. Đức Phật từng thử khổ hạnh rồi bỏ, và đặt chủ ý lên trên việc làm của thân." },
    { from: "uddalaka", to: "carvaka", kind: "oppose", note: "Cả hai giải thích thế giới bằng cái làm nên nó. Với Uddālaka, cái ấy là một thực tại tinh tế không thấy được. Với phái Cārvāka, chỉ có những yếu tố mà giác quan gặp được." },
    { from: "yajnavalkya", to: "carvaka", kind: "oppose", note: "Yājñavalkya từng nói “sau khi chết không còn nhận biết”, và giải thích rằng khi ấy không còn hai bên để biết nhau. Phái Cārvāka được kể là trích đúng câu ấy để nói: chết là hết." },
    { from: "mahavira", to: "carvaka", kind: "oppose", note: "Với Mahāvīra, linh hồn có ở cả loài vật nhỏ nhất. Với phái Cārvāka, không có linh hồn ở đâu hết." },
    { from: "buddha", to: "carvaka", kind: "oppose", note: "Cả hai bác bỏ linh hồn bất tử. Nhưng Đức Phật gọi “chết là hết” là một cực đoan phải tránh, vì việc làm vẫn để lại hậu quả." },
  ],
};

/* Phần đi kèm. Khi thời kỳ này có tranh và được mở trong js/app.js, các mục dưới đây nhập vào
   core.js, reading.js, glossary.js và kin.js. Trước đó tools/draft.mjs dùng chúng cho bản đọc thử. */
export const extra = {
  ask: "Cái tôi là gì, và làm sao thoát khỏi khổ?",
  left: "Ba chữ mà mọi cuộc tranh luận về sau ở Ấn Độ đều phải nhắc tới: *ātman* (cái tôi), *karma* (việc làm và hậu quả), *mokṣa* (giải thoát). Người sau có thể nhận hay bác, nhưng không thể bỏ qua. Cùng với chúng là một thói quen: trước khi nói điều mình tin, hãy kể lại cho đúng lời của người phản đối.",
  core: {
    uddalaka: ["Mọi vật khác nhau ở hình dạng và tên gọi, nhưng cùng từ một cái *có* mà ra, như nồi và bát cùng là đất sét.", "Không thấy không có nghĩa là không có. Muối tan rồi, nếm vẫn mặn.", "Cái sâu nhất trong ta không tách rời cái sâu nhất trong muôn vật: *tat tvam asi*."],
    yajnavalkya: ["Người đang thấy không thể trở thành một vật bị thấy, nên chỉ có thể nói cái tôi *không phải* là gì.", "Khi mọi ánh sáng bên ngoài đã tắt, vẫn còn ý thức soi sáng cho ta.", "Ta trở thành điều ta làm, và điều ta làm bắt đầu từ điều ta ham muốn."],
    mahavira: ["Sinh vật nào cũng muốn sống và sợ đau như ta, nên làm hại chúng là điều nặng nhất.", "Mỗi việc làm gây hại để lại một lớp bụi trên linh hồn. Không ai phủi thay cho ta được.", "Nhiều câu hỏi cần được hỏi lại: xét theo mặt nào? Hai câu trả lời trái nhau có thể cùng đúng, mỗi câu ở một mặt."],
    buddha: ["Khổ sinh ra từ sự bám víu. Hiểu được nguyên nhân thì có thể chấm dứt nó.", "Xét kỹ thân và tâm, không có phần nào thường còn hay hoàn toàn nghe lời ta. Cái tôi cố định là một sự hiểu lầm.", "Lời dạy là chiếc bè để qua sông, không phải để đội trên đầu."],
    carvaka: ["Ý thức nảy ra từ thân xác, như men say nảy ra từ gạo ủ. Thân tan thì nó hết.", "Kinh nghiệm không cho ta chữ “mọi”. Quy luật nào rút ra từ kinh nghiệm cũng có thể sai.", "Trước một lời hứa về kiếp sau, hãy hỏi: làm sao ông biết, và ai được lợi khi tôi tin?"],
  },
  work: { uddalaka: [-650, "Khoảng thế kỷ 7 TCN"], yajnavalkya: [-640, "Khoảng thế kỷ 7 TCN"], mahavira: [-457, "Khoảng thế kỷ 5 TCN"], buddha: [-450, "Khoảng 450 TCN"], carvaka: [-440, "Từ khoảng thế kỷ 5 TCN"] },
  tone: { uddalaka: "ffff", yajnavalkya: "offf", mahavira: "fof", buddha: "ffff", carvaka: "oof" },
  reading: {
    uddalaka: [["Lịch sử triết học Ấn Độ: kinh văn của các trường phái, Doãn Chính", "Tiếng Việt, Nxb Đại học Quốc gia Hà Nội, 2005", "Một cuốn dày hơn sáu trăm trang, có cả phần kinh văn. Dùng được cho toàn bộ thời kỳ này."], ["Upaniṣads, Patrick Olivelle dịch", "Tiếng Anh, Oxford World’s Classics", "Bản dịch hiện đại, chú thích rõ. Mở *Chāndogya*, quyển 6 trước."]],
    yajnavalkya: [["The Upanishads, Part II, Max Müller dịch", "Tiếng Anh, đọc miễn phí ở Sacred Texts", "Đọc *Bṛhadāraṇyaka* quyển 3 và 4: cuộc thi tài, rồi những đêm trò chuyện với vua Janaka.", "https://sacred-texts.com/hin/sbe15/sbe15071.htm"]],
    mahavira: [["The Jains, Paul Dundas", "Tiếng Anh, Routledge", "Cuốn dẫn nhập học thuật được dùng nhiều, thẳng thắn về điều ta biết và không biết."], ["Jaina Sutras, Part I, Hermann Jacobi dịch", "Tiếng Anh, đọc miễn phí ở Sacred Texts", "Có *Ācārāṅga Sūtra*. Câu văn ngắn, gắt, rất khác giọng kinh Phật.", "https://sacred-texts.com/jai/sbe22/sbe2212.htm"]],
    buddha: [["Những lời Phật dạy, Tỳ khưu Bodhi tuyển, Bình Anson dịch", "Tiếng Việt, đọc ở Internet Archive", "Tuyển các bài kinh cổ theo chủ đề, có lời dẫn cho từng chương. Nên bắt đầu từ đây.", "https://archive.org/details/nhungloiphatday"], ["Kinh Trung bộ, Thích Minh Châu dịch", "Tiếng Việt, đọc song ngữ ở Thư viện Hoa Sen", "Mở kinh số 22 (chiếc bè) và số 63 (mũi tên độc) trước.", "https://thuvienhoasen.org/a38059/kinh-trung-bo-the-middle-length-discourses-of-the-buddha-song-ngu-viet-anh-"]],
    carvaka: [["Studies on the Cārvāka/Lokāyata, Ramkrishna Bhattacharya", "Tiếng Anh, Anthem Press", "Gom các câu còn sót và gỡ từng điều người ta hay gán cho phái này."]],
  },
  terms: [
    ["Ahiṃsā", "non-violence", "Không làm hại sinh vật nào, bằng việc làm, lời nói hay ý nghĩ. Lời nguyện đầu tiên của người tu Jain, và là một điều răn chung của nhiều truyền thống Ấn Độ.", ["mahavira", "buddha"], ["không hại"]],
    ["Ājīvika", "Ajivikas", "Phái của Makkhali Gosāla, tin rằng mọi sự đã được định sẵn. Từng đông người theo dưới thời Maurya, nay không còn kinh sách nào của chính họ.", ["mahavira"]],
    ["Anekāntavāda", "many-sidedness", "Thuyết của các triết gia Jain: thực tại có nhiều mặt, nên mỗi câu nói chỉ đúng theo một mặt nào đó.", ["mahavira"]],
    ["Ātman", "self", "Chữ Sanskrit chỉ cái tôi sâu nhất của một người, khác với thân thể, tên tuổi và tính nết.", ["uddalaka", "yajnavalkya"], ["tự ngã"]],
    ["Brahman", "brahman", "Trong Upanishad, thực tại nền tảng của mọi sự. Đừng lẫn với Bà-la-môn (brahmin), giới tư tế, hay Brahmā, một vị thần.", ["yajnavalkya"]],
    ["Duyên khởi", "dependent arising", "Tiếng Pali: paṭicca-samuppāda. Mọi sự sinh ra nhờ điều kiện và hết khi điều kiện hết.", ["buddha"]],
    ["Karma (nghiệp)", "karma", "Nghĩa đen là việc làm. Về sau chỉ việc làm cùng hậu quả của nó, kéo dài qua nhiều kiếp. Mỗi học phái hiểu một cách.", ["yajnavalkya", "mahavira", "buddha"], ["karma", "nghiệp"]],
    ["Neti neti", "not thus, not thus", "“Không phải thế này, không phải thế kia.” Cách nói về cái tôi bằng việc gạt đi những gì nó không phải.", ["yajnavalkya"]],
    ["Sa-môn", "śramaṇa", "Người bỏ nhà sống khất thực để tìm giải thoát, không theo uy quyền của Veda.", ["mahavira", "buddha"]],
    ["Upanishad", "Upaniṣads", "Những bản văn khép lại kho kinh Veda, ghi các cuộc hỏi đáp về cái tôi và thực tại. Các bản cổ nhất có từ khoảng thế kỷ 7 – 6 TCN.", ["uddalaka", "yajnavalkya"]],
    ["Veda", "Vedas", "Kho thánh ca và sách nghi lễ cổ nhất của Ấn Độ, truyền miệng qua nhiều thế kỷ.", ["uddalaka", "carvaka"]],
    ["Vô ngã", "non-self, anattā", "Không có cái tôi thường hằng nào nằm sau thân và tâm. Một trong những ý đặc trưng nhất của đạo Phật.", ["buddha"]],
  ],
};
