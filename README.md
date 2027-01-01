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
- `js/data/greek.js`: niên đại, trích dẫn, câu hỏi, sự kiện, mối ảnh hưởng và nguồn của thời kỳ Hy Lạp.
- `js/data/greek-depth.js`: bối cảnh xã hội, lý lẽ từng bước và ảnh hưởng của từng triết gia.
- `js/figures.js`: hình minh hoạ SVG theo lối gốm Hy Lạp.
- `img/`, `js/scenes.js`: các cảnh 3D đã dựng sẵn. Mã dựng bằng Blender nằm trong `art/`, xem bên dưới.
- `js/demos.js`: các trò thử (dây đàn, cái hang, điểm giữa).
- `js/app.js`: dựng trang và điều hướng.

## Dựng lại cảnh 3D

```
pip install bpy
python art/scenes.py 1800 1125 30 hero thales
```

Ảnh PNG ra ở `art/out/`. Website dùng bản WebP rộng 1800 và 900 px trong `img/`.

Phông chữ Alegreya và Alegreya Sans dùng giấy phép SIL Open Font License, xem `fonts/`.
