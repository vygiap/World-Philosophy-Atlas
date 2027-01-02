/* Trang bắt đầu và bản đồ: sáu câu hỏi lớn, mỗi câu đi qua nhiều thời kỳ.
   steps: [triết gia, câu trả lời của người ấy trong mạch này] */
export const threads = [
  { id: "co-that", c: "#f0a860", q: "Cái gì thật sự tồn tại?", name: "siêu hình học", en: "metaphysics", img: "idea-plato",
    eg: "Con số 7 có tồn tại không? Nó không nằm ở đâu cả, nhưng ta không bịa ra nó.",
    steps: [["thales", "Một thứ nằm dưới mọi thứ, và ta tìm ra được nó."], ["parmenides", "Chỉ cái không đổi mới thật có. Mắt ta thấy đổi thay, lý lẽ thì bảo không."], ["plato", "Cái không đổi là các Ý niệm. Vật quanh ta chỉ là bản sao."], ["aristotle", "Không cần thế giới thứ hai. Bản chất nằm ngay trong từng vật."], ["plotinus", "Mọi bậc thực tại tuôn ra từ một nguồn duy nhất."], ["avicenna", "Là gì và có tồn tại không là hai câu hỏi khác nhau."], ["ockham", "Chỉ có vật riêng lẻ. Cái chung là khái niệm trong đầu."], ["spinoza", "Tất cả là một thực thể, mang nhiều dạng."], ["berkeley", "Với vật ta cảm nhận, tồn tại nghĩa là được tri giác."], ["kant", "Ta chỉ biết thế giới như nó hiện ra với mình."], ["heidegger", "Ta đã quên hỏi chính chữ “là” nghĩa là gì."]] },
  { id: "biet", c: "#8fc7e8", q: "Làm sao tôi biết mình biết?", name: "nhận thức luận", en: "epistemology", img: "idea-descartes",
    eg: "Bạn có chắc lúc này mình không nằm mơ? Nhờ đâu mà chắc?",
    steps: [["protagoras", "Sự thật luôn là sự thật đối với ai đó."], ["socrates", "Bắt đầu bằng việc nhận ra mình chưa biết."], ["sextus", "Lý lẽ hai bên ngang nhau thì hãy ngưng phán đoán."], ["montaigne", "Tôi biết gì? Câu hỏi ấy khiến người ta bớt giết nhau."], ["descartes", "Nghi ngờ tới cùng thì còn lại một điều: tôi đang nghĩ."], ["locke", "Mọi ý niệm đến từ kinh nghiệm."], ["hume", "Nhưng kinh nghiệm không cho thấy sợi dây nhân quả."], ["kant", "Trí óc góp khuôn mẫu, giác quan góp chất liệu."], ["james", "Ý đúng là ý chịu được thử trong kinh nghiệm."], ["popper", "Ta không chứng minh được, chỉ loại dần cái sai."]] },
  { id: "song", c: "#f2d16b", q: "Sống thế nào là tốt?", name: "đạo đức học", en: "ethics", img: "idea-epicurus",
    eg: "Nếu nói dối làm bạn mình vui cả ngày, lời nói dối ấy có đúng không?",
    steps: [["socrates", "Đời không được xem xét thì không đáng sống."], ["aristotle", "Tốt là một thói quen, tập mà thành."], ["epicurus", "Thân không đau, lòng không lo, có bạn bè: thế là đủ."], ["epictetus", "Lo phần tuỳ ở ta, buông phần không tuỳ ở ta."], ["aquinas", "Lý trí đọc được luật tự nhiên trong chính mình."], ["kant", "Chỉ làm điều ta muốn ai cũng làm."], ["mill", "Chọn việc đem lại nhiều hạnh phúc nhất cho tất cả."], ["nietzsche", "Khoan đã: các giá trị ấy từ đâu ra, và chúng phục vụ ai?"], ["sartre", "Không có chỉ dẫn sẵn. Ta chọn, và chịu trách nhiệm."]] },
  { id: "chung", c: "#ef8a72", q: "Ta nên sống chung thế nào?", name: "triết học chính trị", en: "political philosophy", img: "idea-hobbes",
    eg: "Chia một cái bánh thế nào là công bằng, nếu có người đói hơn và có người đã nướng nó?",
    steps: [["plato", "Hãy để người hiểu điều thiện cầm quyền."], ["aristotle", "Con người là sinh vật của cộng đồng."], ["machiavelli", "Nhìn cách người ta cầm quyền thật, không phải nên thế nào."], ["hobbes", "Giao quyền cho một quyền lực chung để thoát nỗi sợ."], ["locke", "Chính quyền giữ quyền của dân. Phản bội thì bị thay."], ["rousseau", "Người dân cùng nhau mới là người cầm quyền."], ["wollstonecraft", "Vậy một nửa loài người đâu?"], ["marx", "Nhìn xem ai làm ra của cải và ai giữ nó."], ["arendt", "Tự do có thật khi người ta cùng nhau hành động."], ["rawls", "Chọn luật khi chưa biết mình sẽ ở vị trí nào."], ["nussbaum", "Hỏi xem từng người thật sự làm được gì."]] },
  { id: "thuong-de", c: "#c9b4f0", q: "Có Thượng đế không, và lý trí nói được gì?", name: "triết học tôn giáo", en: "philosophy of religion", img: "idea-anselm",
    eg: "Nếu có một đấng vừa tốt lành vừa toàn năng, vì sao trẻ em vẫn ốm đau?",
    steps: [["epicurus", "Nếu có thần linh, họ cũng chẳng bận tâm tới ta. Đừng sợ."], ["augustine", "Điều ác không phải một vật, mà là chỗ thiếu của điều thiện."], ["anselm", "Chỉ cần nghĩ kỹ về đấng lớn nhất là thấy Người phải tồn tại."], ["ibnrushd", "Kinh sách và chứng minh không thể trái nhau."], ["maimonides", "Ta chỉ nói được Thượng đế không phải là gì."], ["aquinas", "Từ thế giới này, lý trí lần ngược được tới nguồn của nó."], ["spinoza", "Thượng đế và Tự nhiên là một."], ["leibniz", "Thế giới này là tốt nhất trong các thế giới có thể có."], ["voltaire", "Hãy nói câu ấy với người dân Lisbon."], ["kierkegaard", "Đức tin là một bước nhảy, không phải kết luận."], ["nietzsche", "Thượng đế đã chết. Giờ ta sống bằng gì?"]] },
  { id: "toi", c: "#9fd6a0", q: "Tôi là ai?", name: "triết học về tâm trí và con người", en: "philosophy of mind, the self", img: "idea-hume",
    eg: "Mọi tế bào và ý nghĩ của bạn đã khác hồi năm tuổi. Vì sao đó vẫn là bạn?",
    steps: [["pythagoras", "Tôi là một linh hồn đi qua nhiều thân xác."], ["augustine", "Hãy quay vào trong. Tôi lầm, tức là tôi có."], ["avicenna", "Lơ lửng, không cảm thấy gì, tôi vẫn biết mình tồn tại."], ["pico", "Tôi là kẻ tự nặn ra mình."], ["descartes", "Tôi là một cái đang nghĩ, khác với thân thể."], ["locke", "Tôi là tôi chừng nào còn nhớ mình."], ["hume", "Nhìn vào trong, tôi chỉ gặp một dòng cảm giác."], ["hegel", "Tôi cần được người khác công nhận mới biết mình."], ["husserl", "Ý thức luôn là ý thức về một cái gì."], ["beauvoir", "Cái tôi ấy một phần do xã hội dựng nên."], ["foucault", "Cả chữ “bình thường” mà tôi dùng để đo mình cũng có lịch sử."]] },
];

/* Điều gì đi từ thời này sang thời kia, theo thứ tự tám thời kỳ */
export const bridges = [
  ["Từ thành phố ra thế giới", "Alexander chết năm 323 TCN, các thành bang mất quyền tự chủ. Câu hỏi của Plato là thành phố tốt trông ra sao. Câu hỏi mới là một người có thể sống yên ra sao khi không còn quyết định được số phận thành phố."],
  ["Từ vườn và cổng vòm vào tu viện", "Plotinus đọc lại Plato, rồi Augustine đọc các nhà Plato. Cái Một trở thành một cách nghĩ về Thiên Chúa. Trong khi đó, phần lớn Aristotle được giữ và bàn tiếp bằng tiếng Syria, tiếng Ả Rập, rồi mới trở lại châu Âu."],
  ["Từ trường học về lại sách gốc", "Người ta chán lối tranh luận của kinh viện và đi tìm bản Hy Lạp, Latin nguyên gốc. Máy in đưa sách ra khỏi tu viện. Con người, không chỉ linh hồn, trở thành đề tài."],
  ["Từ sách cũ sang nền móng mới", "Bản in cho thấy các bậc thầy cổ đại cãi nhau. Trái Đất rời khỏi tâm vũ trụ. Chiến tranh tôn giáo tàn phá châu Âu. Nếu không còn ai để tin, phải bắt đầu lại từ điều chắc chắn."],
  ["Từ phòng làm việc ra quảng trường", "Newton cho thấy lý trí và quan sát giải được bầu trời. Người thế kỷ 18 hỏi: vậy sao không dùng chúng cho luật pháp, tôn giáo và trường học? Khế ước của Hobbes và Locke thành vũ khí chống vua."],
  ["Từ lý trí sang lịch sử", "Cách mạng Pháp hứa tự do rồi dựng máy chém. Kant nói trí óc định hình thế giới. Hegel thêm rằng chính trí óc ấy cũng có lịch sử. Sau ông, Marx, Kierkegaard và Nietzsche mỗi người phá hệ thống một kiểu."],
  ["Từ những hệ thống lớn sang công cụ", "Hai cuộc thế chiến, trại tập trung và bom nguyên tử làm người ta nghi ngờ mọi lời hứa lớn. Logic mới, khoa học mới và những tiếng nói trước đây bị bỏ ngoài buộc triết học đi vào từng vấn đề cụ thể."],
];

/* Các đường đọc gợi ý */
export const tours = [
  ["Một buổi tối", "Năm người, đủ để thấy triết học thay đổi cách hỏi ra sao.", ["socrates", "descartes", "kant", "nietzsche", "beauvoir"]],
  ["Khi lòng không yên", "Những người coi triết học là cách chữa lành.", ["epicurus", "epictetus", "marcus", "montaigne", "kierkegaard"]],
  ["Vì sao xã hội như thế này", "Từ hang động của Plato tới câu hỏi ai bị bỏ quên.", ["plato", "hobbes", "rousseau", "marx", "rawls", "nussbaum"]],
  ["Khoa học đến từ đâu", "Từ giọt nước của Thales tới tiêu chuẩn của Popper.", ["thales", "aristotle", "copernicus", "bacon", "hume", "popper"]],
  ["Ai đang đọc dòng này?", "Cái tôi là gì? Bốn câu trả lời của Ấn Độ cổ đại, rồi một câu của Hume.", ["uddalaka", "yajnavalkya", "buddha", "carvaka", "hume"]],
  ["Sang phương Đông", "Một câu hỏi, thiên hạ loạn thì làm gì, và năm câu trả lời.", ["confucius", "mozi", "laozi", "zhuangzi", "hanfei"]],
  ["Đông gặp Tây", "Ba cặp đôi, đọc xong từng cặp thì mở trang <a href=\"#doi-thoai\">đối thoại</a> của họ.", ["confucius", "aristotle", "zhuangzi", "descartes", "hanfei", "machiavelli"]],
];
