from gmpy2 import invert, gcd, mpz

a = 1
b = 1
x1 = mpz(0)
y1 = mpz(1)
N = mpz(f"{510143758735509025530880200653196460532653147}")

class Point :
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f"P({self.x}, {self.y})"

def add2Points(a, b, x1, y1, x2, y2, n):
    try:
        computeLambda = (y1 - y2) % n * invert((x1 - x2), n)
    except ZeroDivisionError as e:
        print(gcd((x1 - x2), n), " * ", n // gcd((x1 - x2), n), " = ", N)
        return Point(N, N)
    x3 = (computeLambda**2 - (x1 + x2)) % n
    x3 %= N
    y3 = computeLambda*(x1 - x3) - y1
    y3 %= N
    return Point(x3, y3)

def addDoublePoints(a, b, x1, y1, n):
    try:
        computeLambda = ((3*(x1**2) + a) % n * invert((2 * y1), n)) % n
    except ZeroDivisionError as e:
        print(gcd((2 * y1), n), " - ", n // gcd((2 * y1), n), " = ", N)
        return Point(N, N)
    x3 = computeLambda**2 - 2 * x1
    x3 %= N
    y3 = computeLambda*(x1 - x3) - y1
    y3 %= N
    return Point(x3, y3)

point = Point(0, 1)
print("P(0, 1) mod " + str(N))
point = addDoublePoints(1, 1, point.x, point.y, N)
while point.x != N and point.y != N:
    point = add2Points(1, 1, point.x, point.y, 0, 1, N)