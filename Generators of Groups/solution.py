p = 28151
Zp_star = set(range(1, p))

def is_generator(g, p):
    powers = set()
    for i in range(1, p):
        powers.add(pow(g, i, p))
    return powers == Zp_star

for g in Zp_star:
    if is_generator(g, p):
        print(f"{g} là phần tử sinh")
