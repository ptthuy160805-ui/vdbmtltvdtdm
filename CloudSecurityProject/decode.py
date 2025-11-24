from PIL import Image
import numpy as np

# đọc ảnh mã hóa
img = Image.open("anh_mahoa.png")
data = np.array(img, dtype=np.int16)  # ép sang int16

# giải mã (trừ 50 modulo 256)
decoded = (data - 50) % 256

# lưu ảnh giải mã
Image.fromarray(decoded.astype(np.uint8), "L").save("anh_giaima.png")
print("Đã giải mã → anh_giaima.png")
