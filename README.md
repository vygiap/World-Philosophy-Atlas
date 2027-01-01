# World-Philosophy-Atlas

Atlas Triết học: website tương tác bằng tiếng Việt về lịch sử triết học phương Tây, theo trục thời gian.
Có tám thời kỳ, từ Hy Lạp cổ đại tới nay. Mỗi thời kỳ lấy phong cách từ mỹ thuật của chính nó.

## Chạy thử

Website là các tệp tĩnh, không cần cài đặt hay build:

```
python3 -m http.server 8000
```

rồi mở <http://localhost:8000>.

## Cấu trúc

- `js/data/eras.js`: danh sách thời kỳ. Trường `tradition` dành cho việc mở rộng sang Trung Quốc, Ấn Độ.
- `js/data/`: mỗi thời kỳ một tệp, gồm triết gia, bối cảnh, lý lẽ, sự kiện, mối ảnh hưởng và nguồn. Riêng Hy Lạp có thêm `greek-depth.js`; chú thích về ý nghĩa các trường nằm ở đầu tệp này.
- `js/app.js`: dựng trang và điều hướng. Thời kỳ nào có trong mảng `ready` thì mở được.
- `js/demos.js`: các trò thử.
- `js/data/stories.js`: tư tưởng kể bằng cảnh, mỗi bước một chỗ máy quay dừng lại. `js/sketches.js`: hình nhỏ cho các tư tưởng khác.
- `js/live.js`: khói, lá, sao, đèn chuyển động nhẹ trong cảnh. Tự tắt khi máy chọn giảm chuyển động.
- `js/scenes.js`: danh sách cảnh và lời mô tả ảnh. Ảnh nằm trong `img/`.
- `js/figures.js`: chân dung (gốm Hy Lạp dạng SVG, các thời kỳ sau là ảnh `img/bust-*.webp`).
- `css/style.css`: mỗi thời kỳ có một bộ màu và viền riêng, chọn bằng `data-art`.

## Thêm một thời kỳ

1. Tạo `js/data/<tên>.js` theo mẫu một tệp có sẵn.
2. Thêm vào `ready` trong `js/app.js`, và vào `js/data/eras.js` nếu chưa có.
3. Thêm bộ màu `[data-art=…]` trong `css/style.css`, lời mô tả ảnh trong `js/scenes.js`.

## Dựng lại hình

```
pip install bpy pillow numpy
cd art
python modern.py 1800 1125 40 modern sartre   # cảnh 3D, ra art/out/
python towebp.py modern sartre                # đổi sang WebP trong img/
```

Cảnh của từng thời kỳ: `scenes.py` (Hy Lạp), `rome.py`, `medieval.py`, `renaissance.py`, `baroque.py` (thế kỷ 17), `enlight.py`, `industry.py` (thế kỷ 19), `modern.py` (thế kỷ 20).

Phong cách mới (`fresh: true` trong dữ liệu thời kỳ, hiện có ở Thế kỷ 19): `ideas.py` dựng cảnh cho từng tư tưởng, `portraits19.js` rồi `portraits19.py` vẽ và in chân dung nửa người.
Chân dung: `faces.js` tả khuôn mặt, `mosaic.py` và `styles.py` vẽ lại theo lối khảm, kính màu, khắc đồng, sơn dầu, gốm jasper, thạch bản và áp phích.

Phông chữ Alegreya và Alegreya Sans dùng giấy phép SIL Open Font License, xem `fonts/`.
