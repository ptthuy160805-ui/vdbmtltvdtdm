from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import os, shutil

DATA_FILE = "data.txt"
ENCRYPTED_FILE = "data_encrypted.bin"
KEY_FILE = "key.bin"
IV_FILE = "iv.bin"
CLOUD_FOLDER = "CloudStorage"

key = os.urandom(32)
iv = os.urandom(16)

with open(KEY_FILE, "wb") as kf: kf.write(key)
with open(IV_FILE, "wb") as ivf: ivf.write(iv)

with open(DATA_FILE, "rb") as f: data = f.read()

cipher = Cipher(algorithms.AES(key), modes.CFB(iv), backend=default_backend())
encryptor = cipher.encryptor()
encrypted = encryptor.update(data) + encryptor.finalize()

with open(ENCRYPTED_FILE, "wb") as ef: ef.write(encrypted)

if not os.path.exists(CLOUD_FOLDER): os.mkdir(CLOUD_FOLDER)
shutil.copy(ENCRYPTED_FILE, CLOUD_FOLDER)

print("==> Mã hóa hoàn tất. File mã hóa đã được lưu và tải lên cloud giả lập.")
