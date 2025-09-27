from Crypto.Cipher import AES
import hashlib

with open ("keys.txt", "rb") as f:
    words = [w.strip() for w in f.readlines()]

hexEncryptedFlag = "c92b7734070205bdf6c0087a751466ec13ae15e6f1bcdd3f3a535ec0f4bbae66"

for w in words:
    try:
        key = hashlib.md5(w).digest()
        aes = AES.new(key, AES.MODE_ECB)
        flag = aes.decrypt(bytes.fromhex(hexEncryptedFlag))
        result = flag.decode("utf-8", errors="ignore")
        if ("crypto{" in result):
            print(result)
    except ValueError as e:
        print(str(e))