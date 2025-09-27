import socket
import json

def xor(b1: bytes, b2: bytes) -> bytes:
    return bytes([a ^ b2[i % len(b2)] for i, a in enumerate(b1)])

host = 'socket.cryptohack.org'
port = 13421

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
s.connect((host, port))
data = s.recv(4096)
payload = {"option": "encrypt"}
message = json.dumps(payload) + "\n"
s.sendall(message.encode())

data = s.recv(4096)
print("Server:", data.decode())
ct = json.loads(data.decode())['ct']
b1 = ct[32:64]
new_b1 = b1
b2 = ct[64:]
iv = ct[:32]
new_iv = iv
print(ct)
print('Original IV: \t\t' + iv)
print('Original block 1: \t' + b1)
iv = bytes.fromhex(iv)
b1 = bytes.fromhex(b1)

step = 0
padding_length = 1
plaintext = ''
intermadiate = []
is_attacking_iv = False
while step < 256:
    if not is_attacking_iv:
        new_b1 = bytearray.fromhex(new_b1)
        new_b1[16 - padding_length] = (new_b1[16 - padding_length] + 1) % 256
        new_b1 = new_b1.hex()
        payload = {"option": "unpad", "ct": iv.hex()+new_b1+b2}
    else:
        new_iv = bytearray.fromhex(new_iv)
        new_iv[16 - padding_length] = (new_iv[16 - padding_length] + 1) % 256
        new_iv = new_iv.hex()
        payload = {"option": "unpad", "ct": new_iv+b1.hex()}
    message = json.dumps(payload) + "\n"
    s.sendall(message.encode())
    data = s.recv(4096)
    result = json.loads(data.decode())['result']
    step += 1
    if (result):
        if not is_attacking_iv:
            if (padding_length == 16):
                payload = {"option": "unpad", "ct": iv.hex()+new_b1+b2}
                message = json.dumps(payload) + "\n"
                s.sendall(message.encode())
                data = s.recv(4096)
                check = json.loads(data.decode())['result']
                if (check):
                    print("Block 1 done")
                    new_b1 = bytearray.fromhex(new_b1)
                    plaintext = chr(new_b1[16 - padding_length] ^ (padding_length) ^ b1[16 - padding_length]) + plaintext
                else:
                    print("Block 1 error")
                padding_length = 1
                is_attacking_iv = True
                new_iv = iv.hex()
            else:
                new_b1 = bytearray.fromhex(new_b1)
                plaintext = chr(new_b1[16 - padding_length] ^ (padding_length) ^ b1[16 - padding_length]) + plaintext
                for i in range(16 - padding_length, 16):
                    new_b1[i] = new_b1[i] ^ (padding_length) ^ (padding_length + 1)
                padding_length += 1
                new_b1 = new_b1.hex()
                print(iv.hex() + new_b1 + b2 + " success")
        else:
            new_iv = bytearray.fromhex(new_iv)
            if (padding_length == 16):
                plaintext = chr(new_iv[16 - padding_length] ^ (padding_length) ^ iv[16 - padding_length]) + plaintext
                payload = {"option": "check", "message": plaintext}
                message = json.dumps(payload) + "\n"
                s.sendall(message.encode())
                data = s.recv(4096)
                print("Server:", data.decode())
            else:
                plaintext = chr(new_iv[16 - padding_length] ^ (padding_length) ^ iv[16 - padding_length]) + plaintext
                for i in range(16 - padding_length, 16):
                    new_iv[i] = new_iv[i] ^ (padding_length) ^ (padding_length + 1)
                padding_length += 1
                new_iv = new_iv.hex()
                print(new_iv + b1.hex() + b2 + " success")
        step = 0
        print("plaintext: "+plaintext)
s.close()