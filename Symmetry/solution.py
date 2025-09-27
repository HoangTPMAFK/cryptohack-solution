import requests
import string

url = "https://aes.cryptohack.org/symmetry/encrypt/"
flag = "crypto{"
encryptedFlag = "ff7a5408b3ee8f7ba169b827f716f8a71f335b80cdf581f4ef73958f99b2152c4f"
iv = "37605e877302ebf1f737ab027f1105b0"
chars = list("_" + string.ascii_lowercase + string.digits + "}" + string.ascii_uppercase + string.punctuation)
while "}" not in flag:
    for c in chars:
        response = requests.get(url+flag.encode().hex()+c.encode().hex()+"/"+iv).json()
        if response["ciphertext"] in encryptedFlag:
            flag += c
            print(flag)
print("flag="+flag)

