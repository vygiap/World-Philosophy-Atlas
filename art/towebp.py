"""Đổi ảnh dựng xong thành WebP hai cỡ: python towebp.py TEN [TEN...] (đọc art/out, ghi img/)"""
import os, sys
from PIL import Image
here = os.path.dirname(os.path.abspath(__file__))
for name in sys.argv[1:]:
    im = Image.open(f"{here}/out/{name}.png").convert("RGB")
    for w in (1800, 900):
        im.resize((w, w * 5 // 8), Image.LANCZOS).save(f"{here}/../img/{name}-{w}.webp", quality=84, method=5)
    print(name, im.size)
