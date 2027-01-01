# World-Philosophy-Atlas

Atlas Triết học: website tương tác bằng tiếng Việt về lịch sử triết học phương Tây, theo trục thời gian.
Hiện có thời kỳ mẫu là Hy Lạp cổ đại với tám triết gia.

## Chạy thử

Website là các tệp tĩnh, không cần cài đặt hay build:

```
python3 -m http.server 8000
```

rồi mở <http://localhost:8000>.

## Cấu trúc

- `js/data/eras.js`: danh sách thời kỳ. Trường `tradition` dành cho việc mở rộng sang Trung Quốc, Ấn Độ.
- `js/data/greek.js`: toàn bộ nội dung, niên đại, mối ảnh hưởng và nguồn của thời kỳ Hy Lạp.
- `js/figures.js`: hình minh hoạ SVG theo lối gốm Hy Lạp.
- `js/demos.js`: các trò thử (dây đàn, cái hang, điểm giữa).
- `js/app.js`: dựng trang và điều hướng.

Phông chữ Alegreya và Alegreya Sans dùng giấy phép SIL Open Font License, xem `fonts/`.
