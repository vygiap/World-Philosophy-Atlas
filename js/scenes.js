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
  cave2: "Hình nộm con ngựa và chậu lửa phía sau bức tường thấp",
};

// eager: ảnh nằm ở đầu trang, tải ngay
export const scene = (id, eager = false, sizes = "100vw") =>
  `<img class="scene-img" src="img/${id}-1800.webp" srcset="img/${id}-900.webp 900w, img/${id}-1800.webp 1800w" sizes="${sizes}" width="1800" height="1125" alt="${alt[id]}" ${eager ? 'fetchpriority="high"' : 'loading="lazy"'}>`;
