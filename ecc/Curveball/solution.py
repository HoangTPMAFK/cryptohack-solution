from fastecdsa.point import Point
from fastecdsa.curve import P256
import json

# Bing's public key từ challenge
B_x = 0x3B827FF5E8EA151E6E51F8D0ABF08D90F571914A595891F9998A5BD49DFA3531
B_y = 0xAB61705C502CA0F7AA127DEC096B2BBDC9BD3B4281808B3740C320810888592A
B = Point(B_x, B_y, curve=P256)

# order của nhóm
order = P256.q

# chọn private key d (không = ±1). d = 2 là đủ đơn giản.
d = 2
# tính nghịch đảo modulo order
inv_d = pow(d, -1, order)

# tính generator g sao cho d*g = B
g = B * inv_d   # note: fastecdsa hỗ trợ Point * scalar

payload = {
    "private_key": int(d),
    "host": "www.bing.com",
    "curve": "secp256r1",
    "generator": [int(g.x), int(g.y)]
}

print(json.dumps(payload))
