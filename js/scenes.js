// Cảnh minh hoạ dựng 3D. Mã dựng cảnh nằm trong thư mục art/.
const alt = {
  hero: "Đền Hy Lạp trên vách đá ven biển lúc hoàng hôn, phía trước là một chiếc bình gốm vẽ hình các triết gia",
  thales: "Bến cảng ban đêm với cột đá, chậu lửa, thuyền buồm và mặt trăng trên biển",
  pythagoras: "Mười quả cầu đồng xếp thành tam giác trên sàn đá, cạnh một hộp dây đàn",
  heraclitus: "Ngọn lửa trong chậu đồng giữa dòng sông lúc chạng vạng",
  parmenides: "Quả cầu phát sáng giữa vòng cột đá dưới trời sao",
  socrates: "Chén gốm trên ghế đá trong phòng giam, một luồng nắng chiếu qua cửa sổ",
  democritus: "Quả táo tạo thành từ hàng nghìn hạt nhiều hình dạng đang tan ra",
  plato: "Một người chống gậy bước về phía cửa hang đầy ánh sáng",
  aristotle: "Hành lang cột đá đầy nắng, trên ghế có cuộn giấy và bình gốm",
  cave1: "Ba người ngồi nhìn bóng con ngựa trên vách hang",
  rome: "Cầu dẫn nước La Mã nhiều tầng vòm trong nắng chiều, trước mặt là thông tán dù và bách",
  epicurus: "Bàn đá trong vườn với bánh mì, sung và bình gốm, sau lưng là tường đỏ và cây ô liu",
  zeno: "Xác thuyền trên bãi biển lúc hoàng hôn, hàng hoá vương vãi, xa xa là đền trên vách đá",
  epictetus: "Ngọn đèn đất nung trên bàn gỗ trong phòng tối, cạnh một đoạn xích và chiếc nạng",
  marcus: "Doanh trại La Mã trong tuyết ban đêm, phía trước là bàn viết có đèn và bảng sáp",
  sextus: "Cán cân đồng đứng thăng bằng giữa một quả cầu đen và một quả cầu trắng",
  plotinus: "Đài phun nước ba tầng, ánh sáng tràn từ quả cầu trên đỉnh xuống dưới trời sao",
  gothic: "Lòng nhà thờ Gothic với cột cao, vòm nhọn, cửa kính màu và vệt nắng chiếu xiên",
  augustine: "Cuốn sách mở và mấy quả lê trên ghế đá, sau lưng là cây lê trĩu quả và vịnh biển",
  avicenna: "Sân cung điện Ba Tư lúc chạng vạng với vòm gạch men xanh, hai tháp và hồ nước",
  anselm: "Hòn đảo xanh giữa biển lặng, có đền tròn nhỏ và một con thuyền đang tới",
  ibnrushd: "Rừng cột đá cẩm thạch và vòm sọc đỏ trắng trong đại thánh đường Córdoba",
  aquinas: "Bàn viết của tu sĩ với năm ngọn nến, sách chép tay, bút lông ngỗng, trước cửa kính màu",
  ockham: "Căn phòng tu viện trống trơn, chỉ có một chiếc ghế đẩu, một cuốn sách và vệt nắng",
  florence: "Quảng trường lát gạch ô vuông theo phối cảnh, cuối tầm mắt là nhà thờ mái vòm đỏ kiểu Florence",
  pico: "Chiếc thang gỗ dựng trên đồi cỏ, vươn lên tận mây, dưới chân có một người đứng nhìn",
  erasmus: "Xưởng in thế kỷ 16 với máy in gỗ và những tờ giấy mới in phơi trên dây",
  machiavelli: "Dòng sông dữ cuốn theo gỗ trôi dưới trời giông, bên bờ là con đê đá và thành phố",
  copernicus: "Mô hình hành tinh bằng đồng với mặt trời sáng ở giữa, trước cửa vòm nhìn ra trời sao",
  montaigne: "Thư viện hình tròn trong tháp với kệ sách cong, bàn viết và vệt nắng từ cửa sổ",
  cave2: "Hình nộm con ngựa và chậu lửa phía sau bức tường thấp",
};

// eager: ảnh nằm ở đầu trang, tải ngay
export const scene = (id, eager = false, sizes = "100vw") =>
  `<img class="scene-img" src="img/${id}-1800.webp" srcset="img/${id}-900.webp 900w, img/${id}-1800.webp 1800w" sizes="${sizes}" width="1800" height="1125" alt="${alt[id]}" ${eager ? 'fetchpriority="high"' : 'loading="lazy"'}>`;
