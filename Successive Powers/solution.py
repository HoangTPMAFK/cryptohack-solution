from sympy import isprime

h = [588,665,216,113,642,4,836,114,851,492,819,237]

for p in range (max(h) + 1, 1000):
    if not isprime(p): continue
    for g in range (2, p):
        for i in range(len(h) - 1):
            if not ((g*h[i])%p == h[i+1]): 
                break
            elif i + 1 == (len(h) - 1):
                print('crypto{', str(p), ',', str(g), '}')