from Crypto.Cipher import ARC4
import requests

def xor(b1: bytes, b2: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(b1, b2))

# Key đã biết bắt đầu bằng 'crypto{'
known_prefix = b"crypto{w1R3d_equ1v4l3nt_pr1v4cy?!}"
secret_decr = list(known_prefix)   # Khởi tạo với bytes đã biết

# Bắt đầu brute-force từ vị trí tiếp theo
for A in range(len(known_prefix), 50):
    probs = [0] * 256
    for v in range(256):
        plaintext = 'A' * (A + 3)
        nonce = bytes([A + 3, 255, v])
        url = f"https://aes.cryptohack.org/oh_snap/send_cmd/{plaintext.encode().hex()}/{nonce.hex()}"
        ciphertext_hex = requests.get(url).json()['error'].split('Unknown command: ')[1]
        keystream = xor(plaintext.encode(), bytes.fromhex(ciphertext_hex))

        key = nonce + bytes(secret_decr)  # Key gồm nonce + phần key đã biết
        Sbox = [i for i in range(256)]
        j = 0
        for i in range(A + 3):
            j = (j + Sbox[i] + key[i % len(key)]) % 256
            Sbox[i], Sbox[j] = Sbox[j], Sbox[i]
            if i == 1:
                o0, o1 = Sbox[0], Sbox[1]

        i = A + 3
        if Sbox[1] < i and Sbox[1] + Sbox[Sbox[1]] == A + 3:
            if (o0 != Sbox[0] or o1 != Sbox[1]):
                continue
            key_byte = (keystream[0] - j - Sbox[i]) % 256
            probs[key_byte] += 1

    secret_decr.append(probs.index(max(probs)))
    print(bytes(secret_decr))
