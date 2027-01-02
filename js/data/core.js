/* Phần cốt lõi: ba điều cần nhớ về mỗi triết gia, và tóm lược của từng thời kỳ.
   Câu đầu của mỗi người cũng hiện ở trang thời kỳ, nên phải tự đứng được một mình. */
import { eastCore, eastEraCore } from "./east.js";
export const core = {
  thales: [
    "Thế giới có một nguyên lý nằm ngay trong nó, và trí óc con người tìm ra được. Với Thales, đó là nước.",
    "Điều đáng nhớ là cách hỏi, không phải chữ “nước”: giải thích tự nhiên bằng tự nhiên.",
    "Một câu trả lời như thế có thể bị cãi lại và sửa đi. Truyền thống phê phán bắt đầu từ đó.",
  ],
  pythagoras: [
    "Linh hồn bất tử và đi từ thân xác này sang thân xác khác, nên cách sống là việc hệ trọng.",
    "Truyền thống mang tên ông thấy con số và tỷ lệ nằm sau cái đẹp, từ âm nhạc tới bầu trời.",
    "Phần toán học phần lớn do người đi sau. Chính ông nổi tiếng trước hết như một bậc thầy về lối sống.",
  ],
  heraclitus: [
    "Mọi thứ luôn đổi, và có những thứ chỉ còn là mình nhờ không ngừng đổi, như một dòng sông.",
    "Các mặt đối lập cần nhau. Căng thẳng giữa chúng giữ cho thế giới đứng vững.",
    "Sự thay đổi ấy không hỗn loạn. Nó theo một trật tự chung mà ông gọi là *logos*.",
  ],
  parmenides: [
    "Cái có thì có, cái không có thì không thể nghĩ tới. Từ đó suy ra cái có thật không sinh, không diệt, không đổi.",
    "Khi lý lẽ và giác quan trái nhau, ông theo lý lẽ tới cùng.",
    "Ai muốn nói về thay đổi sau ông đều phải chứng minh rằng thay đổi là có thể.",
  ],
  protagoras: [
    "Con người là thước đo của mọi vật: sự thật luôn là sự thật đối với ai đó.",
    "Về chuyện gì cũng có hai lý lẽ chống nhau, nên hãy tập nghe và bênh cả hai phía.",
    "Ai cũng có phần trong lẽ phải, vì vậy ai cũng có quyền góp lời vào việc nước.",
  ],
  socrates: [
    "Hãy xem xét đời mình. Nhận ra mình chưa biết là bước đầu của hiểu biết.",
    "Ông hỏi cho tới khi các niềm tin của một người tự va vào nhau. Cách hỏi ấy gọi là *elenchus*.",
    "Đức hạnh là hiểu biết, và hại người là hại chính linh hồn mình. Nên thà chịu bất công còn hơn làm điều bất công.",
  ],
  democritus: [
    "Chỉ có nguyên tử và khoảng không. Mọi vật là các hạt tụ lại rồi rời ra.",
    "Màu, mùi, vị không nằm trong các hạt ấy. Chúng nảy sinh khi vật gặp giác quan ta.",
    "Nhờ vậy thế giới giải thích được mà không cần một mục đích nào đứng sau.",
  ],
  plato: [
    "Những gì ta thấy luôn đổi và chưa trọn. Hiểu biết thật nhắm tới các *Ý niệm* không đổi, như cái Công bằng và cái Thiện.",
    "Linh hồn có ba phần, và công bằng là khi ba phần hoà hợp dưới sự dẫn dắt của lý trí.",
    "Thành bang cũng vậy, nên người hiểu điều tốt phải là người cầm lái.",
  ],
  aristotle: [
    "Bản chất của sự vật nằm ngay trong sự vật. Muốn hiểu thì quan sát, rồi hỏi bốn loại nguyên nhân.",
    "Hạnh phúc là hoạt động theo lý trí và đức hạnh trong cả một đời. Đức hạnh luyện được bằng thói quen.",
    "Ông cũng lập ra logic: lý lẽ đúng nhờ hình thức của nó, dù đang bàn về chuyện gì.",
  ],
  epicurus: [
    "Niềm vui là điều tốt, nhưng niềm vui lớn nhất chỉ là thân không đau và lòng không lo.",
    "Cái chết không là gì đối với ta, vì khi nó tới thì không còn ai để cảm nhận.",
    "Vậy hãy bớt những ham muốn không có điểm dừng, và sống giản dị cùng bạn bè.",
  ],
  zeno: [
    "Chỉ đức hạnh là thật sự tốt. Sức khoẻ, tiền bạc, danh tiếng thì đáng chọn nhưng không quyết định đời ta tốt hay xấu.",
    "Cảm xúc mạnh chứa một phán đoán, nên sửa phán đoán sai thì cảm xúc cũng đổi.",
    "Mọi người cùng có lý trí, nên đều là công dân của một thành phố chung.",
  ],
  epictetus: [
    "Hãy phân biệt việc tuỳ ở ta với việc không tuỳ ở ta, rồi đặt hết tâm sức vào phần thứ nhất.",
    "Ta khổ vì phán đoán của mình về sự việc nhiều hơn vì chính sự việc.",
    "Giữa ấn tượng và phản ứng có một khoảng hở. Tự do nằm ở đó.",
  ],
  marcus: [
    "Làm điều đúng ngay bây giờ, không cần được khen và không cần được nhớ.",
    "Nhìn đời mình từ trên cao thì danh vọng và oán giận nhỏ lại.",
    "Con người sinh ra để làm việc cùng nhau, nên bình thản không phải là quay lưng với người khác.",
  ],
  sextus: [
    "Với mỗi lý lẽ thường có một lý lẽ ngang sức chống lại, nên hãy ngưng phán đoán.",
    "Mọi chứng minh đều dễ rơi vào một trong ba lối cụt: lùi mãi, quay vòng, hoặc dừng tuỳ tiện.",
    "Khi thôi bám vào câu trả lời thì sự bình thản tự đến. Ta vẫn sống được theo điều hiện ra và theo phong tục.",
  ],
  plotinus: [
    "Mọi thứ tuôn ra từ một nguồn hoàn toàn đơn giản: cái Một, rồi Trí tuệ, rồi Linh hồn, rồi thế giới ta thấy.",
    "Cái ác không phải một sức mạnh riêng. Nó là sự thiếu vắng điều tốt.",
    "Muốn trở về nguồn thì quay vào trong, vì tầng cao nhất chưa bao giờ rời hẳn linh hồn ta.",
  ],
  augustine: [
    "Muốn tìm sự thật, hãy quay vào bên trong. Ngay cả khi lầm, tôi vẫn chắc rằng mình hiện hữu.",
    "Cái ác đến từ ý chí quay khỏi điều tốt cao hơn. Biết điều đúng chưa đủ, ý chí bị chia rẽ cần tới ân sủng.",
    "Thời gian được đo trong tâm trí, bằng trí nhớ, chú ý và chờ đợi.",
  ],
  avicenna: [
    "Một vật *là gì* và nó *có tồn tại hay không* là hai chuyện khác nhau.",
    "Mọi vật quanh ta có thể đã không có, nên cả chuỗi phải dựa vào một điều tất yếu tự nó mà có.",
    "Thí nghiệm người bay cho thấy ta biết mình có mà không cần cảm nhận thân thể.",
  ],
  anselm: [
    "Tin trước rồi tìm hiểu, và lý lẽ có thể đi rất xa chỉ bằng suy nghĩ.",
    "Thiên Chúa là điều mà ta không thể nghĩ ra gì lớn hơn. Theo ông, điều ấy không thể chỉ có trong ý nghĩ.",
    "Lý lẽ này bị phản bác từ đầu, nhưng nó buộc mọi người phải nói rõ “tồn tại” nghĩa là gì.",
  ],
  ibnrushd: [
    "Sự thật không chống lại sự thật. Khi kinh sách có vẻ trái với điều đã chứng minh, hãy đọc kinh theo nghĩa bóng.",
    "Học triết học là bổn phận của người có khả năng, và học từ ai cũng được.",
    "Vật là thứ nó là nhờ điều nó làm được. Bỏ nhân quả thì không còn hiểu biết.",
  ],
  maimonides: [
    "Người tin vẫn phải nghĩ: hãy tách rõ điều đã chứng minh, điều có lý và điều mình tin.",
    "Về Thượng đế, ta chỉ nói đúng được Ngài *không* là gì. Nói thêm là đã hình dung ra một con người thật to.",
    "Luật đạo nào cũng có lý do, nên học hỏi cũng là một phần của đời sống đạo.",
  ],
  aquinas: [
    "Lý trí và đức tin cùng đến từ một nguồn, nên không thể thật sự chống nhau.",
    "Từ những gì ta thấy trong thế giới, lý trí đi được tới Thiên Chúa bằng năm con đường.",
    "Con người đọc được luật tự nhiên bằng lý trí, nên có một thước đo cao hơn luật của vua.",
  ],
  ockham: [
    "Chỉ có những vật riêng lẻ. Cái phổ quát như “tính ngựa” là khái niệm trong tâm trí ta.",
    "Đừng khẳng định có thêm thứ gì nếu không có lý do để tin. Đó là lưỡi dao cạo.",
    "Người có quyền cao nhất, kể cả giáo hoàng, cũng có thể sai và phải chịu giới hạn.",
  ],
  pico: [
    "Con người không có chỗ sẵn trong vạn vật, nên phải tự nặn lấy mình.",
    "Ta có thể sa xuống như loài vật hoặc đi lên như thiên thần, tuỳ hạt giống mình nuôi.",
    "Mỗi truyền thống lớn nắm một phần sự thật. Đích đến của ông là hợp nhất với Thiên Chúa, không phải tự do kiểu hiện đại.",
  ],
  erasmus: [
    "Hãy quay về bản gốc và tự đọc, vì cả sách lẫn người đọc đều có thể nhầm.",
    "Về những điều khó, được quyền nói “có lẽ”. Khoan dung lớn lên từ đó.",
    "Con người được dạy mới thành người, và dạy bằng sự dịu dàng thì mới có tác dụng.",
  ],
  machiavelli: [
    "Muốn hiểu chính trị, hãy nhìn cách người ta sống thật, không phải cách họ nên sống.",
    "Người cai trị có khi phải học cách không tốt. Vận may quyết định chừng một nửa, phần còn lại tuỳ sự chuẩn bị.",
    "Trong một nước tự do, xung đột giữa dân và giới quyền thế có thể sinh ra luật tốt.",
  ],
  copernicus: [
    "Trái đất quay quanh mình và quanh mặt trời. Một phần điều ta thấy trên trời là chuyển động của chính ta.",
    "Ông tin mô hình của mình đúng thật, không chỉ tiện để tính toán.",
    "Bài học cho triết học: phải xét lại điều mình thấy từ chỗ mình đứng.",
  ],
  montaigne: [
    "Tôi biết gì? Hỏi như thế tốt hơn là giết nhau vì điều mình tin chắc.",
    "Ta hay gọi là man rợ những gì chỉ khác phong tục của mình.",
    "Nghiên cứu thành thật một đời bình thường, chính đời mình, cũng là nghiên cứu con người.",
  ],
  bacon: [
    "Muốn biết thiên nhiên thì phải hỏi nó bằng quan sát và thí nghiệm có phương pháp.",
    "Trước hết hãy dè chừng bốn ngẫu tượng trong đầu mình, và coi trọng những trường hợp trái ngược.",
    "Khoa học là việc chung của nhiều người, để làm nhẹ bớt nỗi khổ của con người.",
  ],
  hobbes: [
    "Không có quyền lực chung thì con người sống trong nghi kỵ và sợ hãi, dù phần lớn không ham đánh nhau.",
    "Vì vậy họ giao ước với nhau, trao quyền cho một nhà nước đủ mạnh để giữ hoà bình.",
    "Quyền cai trị do con người lập ra, không do trời ban. Ông dùng ý này để bênh vực quyền lực tuyệt đối.",
  ],
  descartes: [
    "Nghi ngờ tới cùng thì còn lại một điều chắc chắn: tôi đang nghĩ, nên tôi tồn tại.",
    "Từ đó ông dựng lại hiểu biết, nhờ một Thiên Chúa không lừa dối bảo đảm cho điều rõ ràng và rành mạch.",
    "Tâm trí và thân thể là hai thứ khác nhau. Hai bên tác động lên nhau ra sao thì ông chưa giải thích ổn.",
  ],
  spinoza: [
    "Chỉ có một thực thể duy nhất, gọi là Thiên Chúa hay Tự nhiên đều được. Mọi vật là những dạng của nó.",
    "Thân và tâm là một điều nhìn theo hai cách, và mọi việc đều có nguyên nhân tất yếu.",
    "Tự do không phải là thoát khỏi nguyên nhân mà là hiểu được chúng. Nhà nước phải để người ta tự do suy nghĩ.",
  ],
  locke: [
    "Tâm trí lúc đầu như tờ giấy trắng. Mọi ý niệm đều đến từ kinh nghiệm.",
    "Ai cũng có quyền tự nhiên về mạng sống, tự do và của cải.",
    "Chính quyền được dân uỷ thác để bảo vệ các quyền ấy. Phản bội thì dân có quyền thay.",
  ],
  leibniz: [
    "Không gì xảy ra mà không có lý do đầy đủ, kể cả việc có thế giới này.",
    "Thực tại gồm những đơn vị không có phần, gọi là đơn tử. Mỗi đơn tử phản chiếu cả vũ trụ từ góc nhìn của mình.",
    "Thiên Chúa chọn thế giới tốt nhất trong các thế giới có thể. Tốt nhất không có nghĩa là không có điều xấu.",
  ],
  berkeley: [
    "Với những vật ta cảm nhận, tồn tại là được tri giác. “Vật chất” đứng sau chúng là một chữ rỗng.",
    "Một ý niệm chỉ giống được một ý niệm khác, nên ta không so được nó với vật thật.",
    "Thế giới vẫn đều đặn vì luôn có một tâm trí thấy nó. Với ông, đó là Thượng đế.",
  ],
  voltaire: [
    "Đừng tin những hệ thống đẹp mà bằng chứng không đỡ nổi, nhất là khi chúng biện hộ cho đau khổ.",
    "Ai cũng có thể sai, nên không được giết nhau vì ý kiến. Đó là gốc của khoan dung.",
    "Triết gia có thể viết cho mọi người và đứng ra chống một bất công cụ thể.",
  ],
  hume: [
    "Ta không thấy sợi dây buộc nguyên nhân với kết quả. Ta chỉ quen chờ việc này theo sau việc kia.",
    "Tin rằng tương lai giống quá khứ là nhờ thói quen, không nhờ lý lẽ.",
    "Cái tôi là một bó cảm nhận, và đạo đức bắt nguồn từ cảm xúc hơn là từ lý trí.",
  ],
  rousseau: [
    "Con người sinh ra tự do và vốn tốt. Chính xã hội dựng nên bất bình đẳng và làm họ hư đi.",
    "Muốn sống chung mà vẫn tự do thì mọi người phải cùng đặt ra luật, theo ý chí chung.",
    "Trẻ em cần lớn lên theo nhịp của mình, học bằng trải nghiệm trước khi học bằng sách.",
  ],
  kant: [
    "Trí óc không chỉ nhận mà còn định hình thế giới ta kinh nghiệm, bằng không gian, thời gian và nhân quả.",
    "Vì vậy ta biết được sự vật như chúng hiện ra, không biết được vật tự nó.",
    "Trong đạo đức, hãy theo nguyên tắc mà bạn muốn nó thành luật chung, và luôn coi con người là mục đích.",
  ],
  wollstonecraft: [
    "Phụ nữ có lý trí như đàn ông, nên phải có cùng quyền được học và tự quyết định.",
    "Vẻ yếu đuối của họ là kết quả của cách nuôi dạy, không phải bản tính.",
    "Sự lệ thuộc làm hỏng cả người dưới lẫn người trên, trong gia đình cũng như trong nhà nước.",
  ],
  hegel: [
    "Ý tưởng và xã hội lớn lên bằng cách gặp mâu thuẫn của chính mình rồi vượt qua nó.",
    "Ta chỉ trở thành mình khi được một người khác, cũng tự do, công nhận.",
    "Lịch sử là con đường con người dần biết rằng ai cũng tự do, và xây những thiết chế cho tự do ấy.",
  ],
  schopenhauer: [
    "Bên dưới thế giới ta thấy là một ý chí mù loà, luôn muốn và không bao giờ đủ. Vì thế đời nhiều đau khổ.",
    "Nghệ thuật, nhất là âm nhạc, cho ta những giờ ngừng muốn.",
    "Mọi sinh vật cùng một ý chí, nên lòng thương là gốc của đạo đức.",
  ],
  mill: [
    "Việc đúng là việc làm tăng hạnh phúc cho tất cả, và hạnh phúc khác nhau cả về chất.",
    "Xã hội chỉ được ép buộc một người để ngăn họ gây hại cho người khác.",
    "Tự do cho ý kiến lạ, cho cá tính và cho phụ nữ là điều kiện để mọi người lớn lên.",
  ],
  kierkegaard: [
    "Với những điều hệ trọng nhất, câu hỏi là *tôi* sống với nó ra sao. Không hệ thống nào chọn hộ được.",
    "Từ cách sống này sang cách sống khác phải có một bước nhảy. Lo âu là dấu hiệu ta tự do.",
    "Đức tin không phải chuyện đương nhiên. Nó khó, và mỗi người đứng một mình trước nó.",
  ],
  marx: [
    "Cách con người sản xuất và chia nhau của cải định hình luật pháp, chính trị và cả ý tưởng của họ.",
    "Theo ông, lợi nhuận đến từ phần lao động không được trả, và người làm thuê trở nên xa lạ với việc mình làm.",
    "Xã hội có giai cấp có thể thay đổi bằng đấu tranh. Ông nói rất ít về thứ sẽ thay thế nó.",
  ],
  nietzsche: [
    "Thượng đế đã chết: niềm tin từng làm nền cho các giá trị châu Âu không còn đứng vững.",
    "Giá trị có lịch sử và do con người tạo ra, nên phải hỏi chúng phục vụ ai.",
    "Việc còn lại là tạo ra giá trị mới và nói vâng với đời này, tới mức muốn sống lại nó mãi mãi.",
  ],
  james: [
    "Ý tưởng đúng là ý tưởng chịu được thử: nó dẫn ta đi tới nơi và khớp với những gì ta biết.",
    "Ý thức là một dòng chảy, không phải một túi ý niệm rời.",
    "Khi một lựa chọn sống động, hệ trọng và không thể hoãn, ta có quyền tin trước khi biết chắc.",
  ],
  husserl: [
    "Trước khi giải thích thế giới, hãy mô tả thật kỹ nó hiện ra với ý thức như thế nào.",
    "Ý thức luôn hướng về một cái gì. Muốn thấy rõ điều đó, hãy tạm đặt câu hỏi “có thật không” vào ngoặc.",
    "Khoa học mọc lên từ thế giới đời sống, và mất nghĩa khi quên mất gốc ấy.",
  ],
  russell: [
    "Hãy chia nhỏ vấn đề và tìm hình thức logic nằm dưới lớp áo ngữ pháp.",
    "Nghịch lý ông tìm ra năm 1901 cho thấy nền móng của toán học cần được xây lại.",
    "Triết học đáng học vì nó giải thoát ta khỏi thành kiến, kể cả khi không cho câu trả lời chắc chắn.",
  ],
  wittgenstein: [
    "Lúc đầu ông cho rằng câu có nghĩa là bức tranh của một sự việc. Về sau ông thấy nghĩa của từ nằm ở cách dùng.",
    "Ngôn ngữ là nhiều trò chơi gắn với đời sống chung, nên không thể có thứ tiếng chỉ mình tôi hiểu.",
    "Nhiều câu đố triết học tan đi khi ta đưa từ ngữ về chỗ nó vẫn làm việc hằng ngày.",
  ],
  heidegger: [
    "Triết học đã quên hỏi “là” nghĩa là gì. Muốn hỏi lại, hãy bắt đầu từ lối hiện hữu của chính con người.",
    "Ta luôn đã ở trong một thế giới của công việc và người khác, không đứng ngoài mà ngắm nó.",
    "Nhận ra cái chết là của riêng mình, ta có thể thôi sống như “người ta” sống.",
  ],
  popper: [
    "Khoa học không chứng minh mình đúng. Nó đưa ra những điều có thể sai, rồi tìm cách bác bỏ.",
    "Đừng hỏi ai nên cai trị. Hãy hỏi làm sao thay được người cai trị tồi mà không đổ máu.",
    "Không ai biết trước lịch sử, nên hãy sửa xã hội từng việc một và xem mình sai ở đâu.",
  ],
  sartre: [
    "Con người hiện hữu trước, rồi mới tự làm nên mình bằng những việc mình làm.",
    "Không ai và không hoàn cảnh nào chọn thay hoàn toàn được, nên ta phải chịu trách nhiệm.",
    "Giả vờ rằng mình không có lựa chọn là nguỵ tín, tức là tự lừa mình.",
  ],
  arendt: [
    "Điều ác lớn có thể đi qua tay những người bình thường đã thôi suy nghĩ.",
    "Chính trị là nơi những người khác nhau cùng nói và cùng làm, không chỉ là cai trị.",
    "Mỗi người sinh ra là một khởi đầu mới, nên thế giới luôn có thể khác đi.",
  ],
  beauvoir: [
    "Người ta không sinh ra là phụ nữ mà trở thành phụ nữ, qua cách xã hội nuôi dạy và nhìn họ.",
    "Đàn ông được coi là chuẩn, còn phụ nữ bị coi là Cái Khác. Bất công nằm ngay ở chỗ ấy.",
    "Muốn mình tự do thì phải muốn người khác cũng tự do, và phải đổi hoàn cảnh đang trói họ.",
  ],
  rawls: [
    "Luật công bằng là luật ta sẽ chọn khi chưa biết mình sẽ sinh ra ở vị trí nào.",
    "Khi ấy ta chọn các quyền tự do ngang nhau, cơ hội công bằng, và chỉ chấp nhận chênh lệch có lợi nhất cho người ở đáy.",
    "Người khác niềm tin vẫn sống chung được nếu cùng ủng hộ những nguyên tắc ấy vì lý do của mình.",
  ],
  foucault: [
    "Nhiều điều ta coi là tự nhiên, như nhà tù hay “bình thường”, có ngày sinh và có thể khác đi.",
    "Quyền lực hiện đại không chỉ cấm. Nó đi qua sự quan sát, chuẩn mực và hồ sơ, khiến ta tự canh mình.",
    "Quyền lực và tri thức nuôi nhau. Nhưng ở đâu có quyền lực, ở đó cũng có kháng cự.",
  ],
  nussbaum: [
    "Muốn biết xã hội có công bằng không, hãy hỏi: từng người thật sự làm được gì, và trở thành người thế nào?",
    "Cảm xúc không mù. Nó chứa phán đoán về điều gì quan trọng với đời ta.",
    "Công lý phải tính tới cả người khuyết tật, người ở nước khác và loài vật, những ai không có sức mặc cả.",
  ],
  confucius: [
    "Muốn người khác sống đúng thì hãy tự sống đúng trước. Gương sáng đi xa hơn hình phạt.",
    "*Nhân* là lòng hướng về người khác, *lễ* là cách tỏ lòng ấy ra. Thiếu một bên thì bên kia hỏng.",
    "Ai chịu học cũng có thể thành quân tử. Phẩm giá đến từ việc tự rèn, không đến từ dòng máu.",
  ],
  laozi: [
    "Làm quá tay thường sinh ra chính điều ta muốn tránh. Bớt cưỡng ép, mọi vật tự tìm được lối của nó.",
    "Cái trống, cái mềm, cái thấp có sức mạnh riêng, và ta hay bỏ qua vì chỉ nhìn cái đầy, cái cứng, cái cao.",
    "Đạo là lối đi chung của trời đất. Lời nói nào về nó cũng chỉ là gần đúng.",
  ],
  mozi: [
    "Một việc là đúng khi nó có lợi cho mọi người, không phải vì cha ông vẫn làm thế.",
    "Loạn sinh ra vì ta chỉ thương người phe mình. Hãy quan tâm tới người khác mà không chia phe.",
    "Ý kiến nào cũng phải qua phép thử mà ai cũng kiểm tra được.",
  ],
  mencius: [
    "Ai cũng có sẵn mầm thiện. Ta giật mình khi thấy đứa trẻ sắp rơi xuống giếng, trước cả khi kịp tính toán.",
    "Mầm thì phải nuôi. Người ta hoá xấu vì bị bỏ mặc, như ngọn núi bị đốn trụi cây.",
    "Dân quý hơn vua. Kẻ cầm quyền tàn bạo đã tự làm mất ngôi của mình.",
  ],
  huishi: [
    "Xa và gần, giống và khác đều tuỳ vào chỗ đứng và cỡ nhìn của người nói.",
    "Từ đó ông đi tới lời khuyên: hãy quan tâm tới muôn vật, vì trời đất là một thể.",
    "Lý lẽ của ông đã mất. Mọi cách giải thích mười mệnh đề đều là dựng lại.",
  ],
  zhuangzi: [
    "Phải và trái luôn được nói từ một chỗ đứng. Biết vậy, ta bớt cứng và học được cách đổi chỗ nhìn.",
    "Ranh giới giữa mình và vật, mơ và thức, sống và chết có lẽ không chắc như ta tưởng.",
    "Có thứ hiểu biết nằm trong tay người làm lâu, không nói ra thành quy tắc được.",
  ],
  xunzi: [
    "Ta sinh ra chưa tốt. Điều thiện là công trình của việc học, như gỗ cong được nắn cho thẳng.",
    "Lễ do con người đặt ra để ham muốn không vét cạn của cải và người ta sống chung được.",
    "Trời có lối đi riêng, không thưởng cũng không phạt ai. Trị hay loạn là việc của con người.",
  ],
  hanfei: [
    "Đừng trông vào người tốt. Hãy dựng luật lệ khiến người thường cũng phải làm đúng.",
    "Ai nắm thưởng và phạt thì người ấy nắm quyền. Xét việc thì so lời nói với kết quả.",
    "Hoàn cảnh đổi thì cách làm phải đổi. Nhưng ông không tìm được cách ràng buộc chính nhà vua.",
  ],
  ...eastCore,
};

export const eraCore = {
  "hy-lap": {
    ask: "Thế giới làm từ gì, điều gì đứng vững khi mọi thứ đổi thay, và ta nên sống thế nào?",
    left: "Một thói quen: nêu câu trả lời cùng với lý lẽ, rồi để người khác cãi lại. Cả logic, đạo đức học, siêu hình học và triết học chính trị đều bắt đầu ở đây.",
  },
  "la-ma": {
    ask: "Làm sao sống bình an khi thế giới bên ngoài không nằm trong tay ta?",
    left: "Ý rằng triết học là một lối sống cần tập luyện, ý về một cộng đồng chung của mọi người có lý trí, và con đường đưa Plato vào các tôn giáo lớn.",
  },
  "trung-co": {
    ask: "Đức tin và lý trí có đi cùng nhau được không?",
    left: "Trường đại học và lối tranh luận chặt chẽ, phân biệt giữa bản chất và tồn tại, ý về luật tự nhiên. Thời này cũng cho thấy triết học phương Tây lớn lên nhờ cả người Hồi giáo và người Do Thái.",
  },
  "phuc-hung": {
    ask: "Con người là gì, và ở đâu trong vạn vật?",
    left: "Con người và cái nhìn của con người trở thành đề tài. Cùng lúc ấy, không ai còn chắc nên tin vào đâu. Thế kỷ sau phải đi tìm một nền móng mới.",
  },
  "the-ky-17": {
    ask: "Ta có thể biết chắc điều gì, và dựa vào đâu: lý trí hay kinh nghiệm?",
    left: "Câu hỏi “làm sao tôi biết?” đứng lên hàng đầu. Triết học còn nhận thêm hai món khó: tâm trí liên hệ với thân thể ra sao, và quyền cai trị chính đáng nhờ đâu.",
  },
  "khai-sang": {
    ask: "Lý trí và tự do của con người đi được tới đâu?",
    left: "Nhân quyền, khoan dung, chủ quyền của nhân dân và ý tự chủ. Cả những lời hứa ấy lẫn những người bị bỏ ra ngoài chúng đều còn là việc của chúng ta.",
  },
  "the-ky-19": {
    ask: "Lịch sử, xã hội và mỗi cá nhân đang đi về đâu?",
    left: "Lý trí không còn được coi là đứng ngoài thời gian. Từ đây phải tính tới lịch sử, kinh tế, ham muốn và vô thức khi muốn hiểu con người nghĩ gì.",
  },
  "the-ky-20": {
    ask: "Ý nghĩa đến từ đâu: trải nghiệm, ngôn ngữ, lựa chọn hay quyền lực?",
    left: "Không còn một hệ thống chung cho mọi người. Thay vào đó là những công cụ: phân tích lời nói, mô tả trải nghiệm, lần lại lịch sử của điều tưởng là hiển nhiên, và hỏi ai bị bỏ quên.",
  },
  "bach-gia": {
    ask: "Thiên hạ loạn, lấy gì để có trật tự?",
    left: "Tám câu trả lời còn sống tới nay: gương sáng, bớt cưỡng ép, lợi ích chung, lòng trắc ẩn, đổi cỡ nhìn, đổi chỗ đứng, lễ nghi, luật lệ. Về sau nhà Hán tôn Nho gia lên hàng đầu mà vẫn dùng cách của Pháp gia, còn Đạo gia giữ chỗ cho những ai muốn lùi lại một bước.",
  },
  ...eastEraCore,
};
