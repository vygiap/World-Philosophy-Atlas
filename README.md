# World-Philosophy-Atlas

Atlas Triết Học: website tương tác bằng tiếng Việt về lịch sử triết học, gồm cánh Tây, cánh Đông và các trang đối thoại giữa hai bên.
Cánh Tây có tám thời kỳ, từ Hy Lạp cổ đại tới nay. Cánh Đông đã có Ấn Độ cổ đại, Bách gia Trung Hoa, Ấn Độ thời kinh điển, Hán tới Đường, Vedānta, Tống, Minh, Thanh và Gặp phương Tây. Mỗi thời kỳ lấy phong cách từ mỹ thuật của chính nó.

## Chạy thử

Website là các tệp tĩnh, không cần cài đặt hay build:

```
python3 -m http.server 8000
```

rồi mở <http://localhost:8000>.

## Cấu trúc

- `js/data/eras.js`: danh sách thời kỳ. Trường `tradition` chia hai cánh: `west` và `east`.
- `js/data/`: mỗi thời kỳ một tệp, gồm triết gia, bối cảnh, lý lẽ, sự kiện, mối ảnh hưởng và nguồn. Riêng Hy Lạp có thêm `greek-depth.js`; chú thích về ý nghĩa các trường nằm ở đầu tệp này.
- `js/app.js`: dựng trang và điều hướng. Thời kỳ nào có trong mảng `ready` thì mở được.
- `js/demos.js`: các trò thử.
- `js/data/stories.js`: tư tưởng kể bằng cảnh, mỗi bước một chỗ máy quay dừng lại. `js/sketches.js`: hình nhỏ cho các tư tưởng khác.
- `js/live.js`: khói, lá, sao, đèn chuyển động nhẹ trong cảnh. Tự tắt khi máy chọn giảm chuyển động.
- `js/scenes.js`: danh sách cảnh và lời mô tả ảnh. Ảnh nằm trong `img/`.
- `js/figures.js`: chân dung (gốm Hy Lạp dạng SVG, các thời kỳ sau là ảnh `img/bust-*.webp`).
- `js/data/east.js`: danh sách thời kỳ phương Đông mang sẵn phần đi kèm (cốt lõi, sách đọc tiếp, từ điển, sơ đồ người trước người sau).
- `js/data/core.js`: ba điều cốt lõi về mỗi triết gia, và tóm lược của từng thời kỳ.
- `js/meet.js`: trang đối thoại Đông và Tây, và dải nối trên trang triết gia. Dữ liệu ở `js/data/dialogues.js`, kiểu dáng ở `css/meet.css`. Mỗi mối nối mang một nhãn: đã gặp, còn tranh cãi, cùng câu hỏi. Đang tạm cất: đổi `meetOpen` trong `js/meet.js` thành `true` để mở lại.
- Chữ Hán dùng phông `Han`, đã cắt còn những chữ có trong trang. Khi thêm chữ mới, lấy Noto Serif TC độ đậm 600 rồi cắt lại bằng `pyftsubset --text-file` thành `fonts/han-subset-600.woff2`.
- `js/pages.js`: trang bắt đầu, bản đồ tám thời kỳ phương Tây, từ điển, và nút chạm xem nghĩa. Dữ liệu nằm ở `js/data/guide.js` và `js/data/glossary.js`.
- `js/self.js`: trang "Bản đồ tư tưởng của bạn" (`#cua-ban`), đang chơi thử nên chưa có lối vào từ thanh trên. Tình huống, lập trường kèm nguồn và các cặp mâu thuẫn ở `js/data/self.js`, kiểu dáng ở `css/self.css`, cảnh 3D ở `art/tinhhuong.py`.
- `js/data/reading.js`: sách đọc tiếp cho từng triết gia, và nguồn thứ hai.
- `css/style.css`: khung chung, màu và viền của mỗi thời kỳ, chọn bằng `data-art`. `css/eras.css`: bố cục riêng của từng thời kỳ.

## Thêm một thời kỳ

1. Tạo `js/data/<tên>.js` theo mẫu một tệp có sẵn.
2. Thêm vào `ready` trong `js/app.js`, và vào `js/data/eras.js` nếu chưa có.
3. Thêm bộ màu `[data-art=…]` trong `css/style.css`, lời mô tả ảnh trong `js/scenes.js`.
4. Thêm cảnh kể tư tưởng trong `js/data/stories.js`, hình nhỏ trong `js/sketches.js`, phần cốt lõi trong `js/data/core.js`, sách đọc tiếp trong `js/data/reading.js`.

## Dựng lại hình

```
pip install bpy pillow numpy
cd art
python modern.py 1800 1125 40 modern sartre   # cảnh 3D, ra art/out/
python towebp.py modern sartre                # đổi sang WebP trong img/
```

Cảnh của từng thời kỳ: `scenes.py` (Hy Lạp), `rome.py`, `medieval.py`, `renaissance.py`, `baroque.py` (thế kỷ 17), `enlight.py`, `industry.py` (thế kỷ 19), `modern.py` (thế kỷ 20), `hundred.py` (Bách gia Trung Hoa) và `india.py` (Ấn Độ cổ đại), `kinhdien.py` (Ấn Độ thời kinh điển), `handuong.py` (Hán tới Đường), `vedanta.py` (Vedānta và Tân luận lý), `tongminh.py` (Tống, Minh, Thanh), `cando.py` (Gặp phương Tây), bảy tệp sau gồm cả cảnh kể tư tưởng.

Cảnh kể tư tưởng chính của từng triết gia: `ideas.py` (thế kỷ 19) và `ideas_*.py` cho các thời kỳ khác, dùng chung nhân vật trong `cast.py`. Cảnh của sáu người thêm sau (Protagoras, Maimonides, Berkeley, James, Popper, Nussbaum) nằm trong `six.py`.
Chân dung: `portraits_*.js` vẽ hình nửa người bằng SVG, rồi `portraits.py` in lại theo lối khảm, kính màu, khắc gỗ, sơn dầu, khắc đồng, áp phích, tranh lụa, phù điêu, bích hoạ, đồng đúc, thuỷ mặc hoặc nhãn diêm. Hy Lạp và thế kỷ 19 có tệp `.py` riêng.

## Về nội dung

Mỗi trang ghi nguồn ở cuối. Trích dẫn dịch từ các bản tiếng Anh, phần ghi chú nói rõ chỗ nào là dịch ý hoặc rút gọn. Mỗi tư tưởng kèm một phản bác đáng kể.

Phông chữ Alegreya và Alegreya Sans dùng giấy phép SIL Open Font License, xem `fonts/`. Chữ Hán là Noto Serif TC, cũng theo giấy phép ấy.
