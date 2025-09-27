from math import gcd
from sympy import mod_inverse

a = 1
b = 1
x1 = 0
y1 = 1
N = 510143758735509025530880200653196460532653147

class Point :
    def __init__(self, x, y):
        self.x = x
        self.y = y

def add2Points(a, b, x1, y1, x2, y2, n):
    try:
        computeLambda = (y1 - y2) % n * mod_inverse((x1 - x2), n)
    except ValueError as e:
        print(gcd((x1 - x2), n), " ", n // gcd((x1 - x2), n))
        return Point(0, 0)
    x3 = (computeLambda**2 - (x1 + x2)) % n
    y3 = computeLambda*(x1 - x3) - y1
    return Point(N, N)

def addDoublePoints(a, b, x1, y1, n):
    try:
        computeLambda = ((3*(x1**2) + a) % n * mod_inverse((2 * y1), n)) % n
    except ValueError as e:
        print(gcd((2 * x1), n), " ", n // gcd((2 * x1)))
        return Point(N, N)
    x3 = computeLambda**2 - 2 * x1
    return Point(x3, computeLambda*(x1 - x3) - y1)

points = [Point(N, N), Point(0, 1)]

for i in range (2, N):
    if i % 2 == 0:
        point = addDoublePoints(1, 1, points[i//2].x, points[i//2].y, N)
        points.append(point)
    else:
        point = add2Points(1, 1, points[i - 1].x, points[i - 1].y, 0, 1, N)
        points.append(point)