from Cryptodome.Cipher import AES
from Cryptodome.Util.Padding import pad, unpad
from hashlib import sha256
from Cryptodome.Util.number import getPrime, GCD, bytes_to_long, long_to_bytes, inverse
from random import randint

FLAG = b'crypto{????????????????????????????????}'

p, q = 10699940648196411028170713430726559470427113689721202803392638457920771439452897032229838317321639599506283870585924807089941510579727013041135771337631951, 11956676387836512151480744979869173960415735990945471431153245263360714040288733895951317727355037104240049869019766679351362643879028085294045007143623763
n = p * q

# Alice side
v = (p * randint(1, n)) % n
k_A = randint(1, n) # k_A = n // a
while GCD(k_A, n) != 1:
    k_A = randint(1, n)
vka = (v * k_A) % n # v * n // a mod n = v * n * a^-1 mod n

# Bob side
k_B = randint(1, n) # k_B = n // b
while GCD(k_B, n) != 1:
    k_B = randint(1, n)
vkakb = (vka * k_B) % n  # v * n * a^-1 * n // b mod n = a^-1 * b^-1 mod n

# Alice side
vkb = (vkakb * inverse(k_A, n)) % n 

# Bob side
v_s = (vkb * inverse(k_B, n)) % n

# Alice side
key = sha256(long_to_bytes(v)).digest()
cipher = AES.new(key, AES.MODE_ECB)
m = pad(FLAG, 16)
c = cipher.encrypt(m).hex()

out = ""
out += f"p, q = ({p}, {q}) \n"
out += f"vka = {vka} \n"
out += f"vkakb = {vkakb} \n"
out += f"vkb = {vkb} \n"
out += f"c = '{c}' \n"
with open("out.txt", "w") as f:
    f.write(out)
