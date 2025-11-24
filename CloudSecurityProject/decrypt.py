from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

ENCRYPTED_FILE = "data_encrypted.bin"
KEY_FILE = "key.bin"
IV_FILE = "iv.bin"
DECRYPTED_FILE = "data_decrypted.txt"

with open(KEY_FILE, "rb") as kf: key = kf.read()
with open(IV_FILE, "rb") as ivf: iv = ivf.read()
with open(ENCRYPTED_FILE, "rb") as ef: encrypted_data = ef.read()

cipher = Cipher(algorithms.AES(key), modes.CFB(iv), backend=default_backend())
decryptor = cipher.decryptor()
decrypted = decryptor.update(encrypted_data) + decryptor.finalize()

with open(DECRYPTED_FILE, "wb") as df: df.write(decrypted)

print("==> Giải mã hoàn tất. Dữ liệu đã được khôi phục.")