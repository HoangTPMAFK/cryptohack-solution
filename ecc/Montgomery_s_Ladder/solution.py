# Tham số đường cong Montgomery (Curve25519)
A = 486662
B = 1
n = 2**255 - 19

def add_point(P, Q):
    x1, y1 = P
    x2, y2 = Q
    a = (y2 - y1) * pow((x2 - x1), -1, n) % n
    x3 = (B * a * a - A - x1 - x2) % n
    y3 = (a * (x1 - x3) - y1) % n
    return (x3, y3)

def double_point(P):
    x1, y1 = P
    a = (3 * x1 * x1 + 2 * A * x1 + 1) * pow(2 * B * y1, -1, n) % n
    x2 = (B * a * a - A - 2 * x1) % n
    y2 = (a * (x1 - x2) - y1) % n
    return (x2, y2)

def montgomery_binary(P, k):
    R0 = P
    R1 = double_point(P)
    for bit in bin(k)[2:]:
        if bit == '1':
            R0 = add_point(R0, R1)
            R1 = double_point(R1)
        else:
            R0 = double_point(R0)
            R1 = add_point(R1, R0)
    return R0

def generate_point_from_x(x):
    y_square = (x**3 + A * x**2 + x) % n
    # Kiểm tra xem có phải quadratic residue không
    if pow(y_square, (n - 1) // 2, n) == 1:
        y1 = pow(y_square, (n + 1) // 4, n)
        y2 = (-y1) % n
        return (x, y1), (x, y2)
    return None

# Sinh điểm G từ x = 9
G_candidates = generate_point_from_x(9)
print("Các nghiệm y với x=9:", G_candidates)

if G_candidates:
    for G in G_candidates:
        print("Thử với G =", G)
        P = montgomery_binary(G, 0x1337c0decafe)
        print("Kết quả:", P)
