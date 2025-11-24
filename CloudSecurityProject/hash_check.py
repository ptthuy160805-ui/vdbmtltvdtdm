import hashlib

def file_hash(filename):
    with open(filename, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

hash_original = file_hash("data.txt")
hash_decrypted = file_hash("data_decrypted.txt")

print("Hash dữ liệu gốc:      ", hash_original)
print("Hash dữ liệu giải mã:  ", hash_decrypted)

if hash_original == hash_decrypted:
    print("==> Dữ liệu toàn vẹn. Không bị thay đổi.")
else:
    print("==> CẢNH BÁO: Dữ liệu đã bị thay đổi!")




