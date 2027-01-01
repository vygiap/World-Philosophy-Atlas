// Tư tưởng kể bằng cảnh: mỗi bước lý lẽ ứng với một chỗ máy quay dừng lại.
// idea: thứ tự trong depth.ideas; cams: [x, y, độ phóng] theo ảnh; caps: tiêu đề từng bước.
export const stories = {
  hegel: { idea: 0, img: "idea-hegel", cams: [[.5, .5, 1], [.37, .6, 2.1], [.68, .76, 2], [.62, .3, 1.9], [.5, .1, 1.5]], caps: ["Đi tới cùng thì thấy chỗ thiếu", "Mặt trái lên tiếng", "Va nhau, rồi rộng hơn", "Cầu thang chưa hết"] },
  schopenhauer: { idea: 0, img: "idea-schopenhauer", cams: [[.5, .5, 1], [.45, .24, 1.6], [.405, .33, 2.6], [.4, .62, 2], [.5, .9, 1.35]], caps: ["Thế giới như ta nhìn thấy", "Một vật ta biết từ bên trong", "Bên trong là muốn", "Cùng một dòng chảy dưới mọi vật"] },
  mill: { idea: 1, img: "idea-mill", cams: [[.5, .5, 1], [.36, .36, 2], [.83, .66, 2.1], [.49, .62, 2.4], [.5, .4, 1.08]], caps: ["Một lý do duy nhất để ép buộc", "Khuyên thì được, ép thì không", "Trong vòng tròn này, tôi là chủ", "Nhiều vòng tròn, nhiều cách sống"] },
  kierkegaard: { idea: 1, img: "idea-kierkegaard", cams: [[.5, .5, 1], [.19, .6, 2.2], [.48, .5, 2.3], [.58, .5, 2.7], [.74, .36, 1.6]], caps: ["Đảo thứ nhất: khoảnh khắc", "Đảo thứ hai: lời hứa", "Mép vực", "Không có cầu"] },
  marx: { idea: 0, img: "idea-marx", cams: [[.5, .5, 1], [.53, .32, 1.7], [.2, .88, 2.2], [.41, .86, 2.7], [.66, .86, 1.9]], caps: ["Thứ làm ra đứng dậy thành kẻ lạ", "Làm để sống, không phải sống để làm", "Xa lạ với chính mình", "Xa lạ với người bên cạnh"] },
  nietzsche: { idea: 0, img: "idea-nietzsche", cams: [[.5, .5, 1], [.55, .72, 2.3], [.385, .36, 1.7], [.42, .84, 2.1], [.5, .3, 1.12]], caps: ["Một sự kiện, không phải một chứng minh", "Ngôi nhà dựng trên nền ấy", "Vết nứt dưới chân", "Hư vô, hay chân trời mở?"] },
};
// Cảnh đi kèm từng sức đẩy của thế kỷ 19
export const originArt = { factory: "marx", kantshadow: "kant", history: "hegel", faith19: "idea-nietzsche", romantic: "nietzsche" };
