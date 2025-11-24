from PIL import Image
import numpy as np

# đọc ảnh trắng–đen
img = Image.open("anh.png")
data = np.array(img, dtype=np.int16)  # ép sang int16 tránh overflow

# mã hóa (cộng 50 modulo 256)
encoded = (data + 50) % 256

# lưu ảnh mã hóa
Image.fromarray(encoded.astype(np.uint8), "L").save("anh_mahoa.png")
print("Đã mã hóa → anh_mahoa.png")
