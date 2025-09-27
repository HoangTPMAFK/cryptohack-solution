from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
from base64 import b64encode, b64decode


class AESCipher:
    def __init__(self, key):
        self.key = key

    def encrypt(self, data):
        iv = get_random_bytes(AES.block_size)
        cipher = AES.new(self.key, AES.MODE_CBC, iv)
        return b64encode(iv + cipher.encrypt(pad(data.encode('utf-8'), AES.block_size)))

    def decrypt(self, data):
        raw = b64decode(data)
        cipher = AES.new(self.key, AES.MODE_CBC, raw[:AES.block_size])
        return unpad(cipher.decrypt(raw[AES.block_size:]), AES.block_size)


def bitFlip(pos, xor_byte, data):
    raw = bytearray(b64decode(data))
    raw[pos] ^= xor_byte
    return b64encode(bytes(raw))


if __name__ == '__main__':

    key = b'Sixteen byte key'
    msg = "Buy 1000 lots of waffles abc123123123abc123123123abc123123123"

    print('Original Message:', msg)

    ctx = AESCipher(key).encrypt(msg).decode('utf-8')
    raw_hex = b64decode(ctx).hex()
    print('Ciphertext      :', raw_hex)

    original = b"waffles"
    desired = b"bunchas"

    # 'w' nằm ở offset 18 trong plaintext → nằm ở byte 2 trong block P₂ → cần sửa byte 18 trong ciphertext
    block_size = 16
    plaintext_offset = msg.index("waffles")  # usually 18
    byte_in_block = plaintext_offset % block_size  # 2
    flip_offset = block_size + byte_in_block  # 16 + 2 = 18

    for i in range(len(original)):
        xor = original[i] ^ desired[i]
        ctx = bitFlip(flip_offset + i, xor, ctx)

    print('Message...      :', AESCipher(key).decrypt(ctx).decode('utf-8'))
