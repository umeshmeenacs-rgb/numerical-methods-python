# Program 9.5: How the error falls when n doubles
import math
import numpy as np

def trap(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h * (y[0] / 2 + y[1:-1].sum() + y[-1] / 2)

def simp(f, a, b, n):
    x = np.linspace(a, b, n + 1); y = f(x); h = (b - a) / n
    return h / 3 * (y[0] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum() + y[-1])

f, exact = np.sin, 2.0                 # integral of sin x from 0 to pi
print("   n    trapezoid error   ratio   Simpson error   ratio")
prev_t = prev_s = None
for n in [4, 8, 16, 32, 64]:
    et = abs(trap(f, 0, math.pi, n) - exact)
    es = abs(simp(f, 0, math.pi, n) - exact)
    rt = f"{prev_t / et:6.2f}" if prev_t else "      "
    rs = f"{prev_s / es:6.2f}" if prev_s else "      "
    print(f"{n:4d}   {et:15.3e}  {rt}   {es:13.3e}  {rs}")
    prev_t, prev_s = et, es
print("Ratios near 4 mean error ~ h^2; ratios near 16 mean error ~ h^4.")
