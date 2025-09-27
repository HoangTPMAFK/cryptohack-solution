from Cryptodome.Cipher import DES3, DES
import os
import requests

def xor(b1: bytes, b2: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(b1, b2))

keys = [
    bytes.fromhex('0101010101010101'),
    bytes.fromhex('FEFEFEFEFEFEFEFE')
]

plaintext = os.urandom(16)

print(f'plaintext={plaintext.hex()}')
print()

for k in keys:
    cipher = DES.new(key=k, mode=DES.MODE_ECB)
    ciphertext = cipher.encrypt(plaintext)
    print(f'key={k.hex()}')
    print(f'ciphertext1={ciphertext.hex()}')
    ciphertext = cipher.encrypt(ciphertext)
    print(f'ciphertext2={ciphertext.hex()}')
    print()