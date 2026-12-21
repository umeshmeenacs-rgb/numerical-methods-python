# Lab 2: sum the Maclaurin series of sin x until the next term is below 1e-10
import math
x, term, s, n = 1.0, 1.0, 0.0, 0
term = x
while abs(term) >= 1e-10:
    s += term; n += 1
    term *= -x * x / ((2 * n) * (2 * n + 1))
print(f"sin(1) by series = {s:.12f} using {n} terms; math.sin(1) = {math.sin(1):.12f}")
