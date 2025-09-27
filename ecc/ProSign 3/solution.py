from ecdsa.ecdsa import Public_key, Private_key, Signature, generator_192
from random import randrange
from Crypto.Util.number import inverse
from Crypto.Util.number import bytes_to_long, long_to_bytes
import hashlib
import socket
import json

host = 'socket.cryptohack.org'
port = 13381

g = generator_192
n = g.order()

def sign(secret, n):
        pubkey = Public_key(g, g * secret)
        privkey = Private_key(pubkey, secret)
        msg = f"unlock"
        hsh = hashlib.sha1(msg.encode()).digest()
        sig = privkey.sign(bytes_to_long(hsh), n)
        return {"option": "verify", "msg": msg, "r": hex(sig.r), "s": hex(sig.s)}


with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sender:
    sender.connect((host, port))
    sender.recv(1024)
    payload = {"option":"sign_time"}
    sender.sendall(json.dumps(payload).encode("utf-8"))
    data = sender.recv(1024)
    data = json.loads(data)
    r = bytes.fromhex(data['r'][2:])
    r = bytes_to_long(r)
    s = bytes.fromhex(data['s'][2:])
    s = bytes_to_long(s)
    h = bytes_to_long(hashlib.sha1(data['msg'].encode()).digest())
    for k in range(1, 60):
        x = (inverse(r, n) * (s*k - h)) % n
        payload = sign(x, k)
        sender.sendall(json.dumps(payload).encode("utf-8"))
        data = sender.recv(1024)
        if b'crypto{' in data:
            print("Received", repr(data))