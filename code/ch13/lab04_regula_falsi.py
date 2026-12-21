# Lab 4: regula falsi for x e^x - 2 = 0 on [0, 1]
import math
f = lambda x: x * math.exp(x) - 2
a, b, c_old = 0.0, 1.0, 0.0
for k in range(1, 100):
    c = (a * f(b) - b * f(a)) / (f(b) - f(a))
    if abs(c - c_old) < 1e-6: break
    if f(a) * f(c) < 0: b = c
    else: a = c
    c_old = c
print(f"root = {c:.6f} after {k} iterations")
