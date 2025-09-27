from base64 import b64decode
from base64 import b64encode
import requests

from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

iv = "8835ec6720f7d033e76d2a5cc88493c9"
ciphertext = "06dd278c0efc0a9df970cb0c3f06d76cf9c562317d2f02961e439a271883441a"

url = "https://aes.cryptohack.org/flipping_cookie/check_admin/"
newIv = bytearray.fromhex(iv)
newIv[6] ^= 0x12
newIv[7] ^= 0x13
newIv[8] ^= 0x19
newIv[9] ^= 0x16
newIv[10] ^= 0x5e
response = requests.get(url+ciphertext+"/"+newIv.hex()).json()
print(response['flag'])


