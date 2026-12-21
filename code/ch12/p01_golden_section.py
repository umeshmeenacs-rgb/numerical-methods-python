# Program 12.1: Golden-section search for the minimum of f(x) = x^4 - 3x^3 + 2 on [0, 4]
import math

f = lambda x: x**4 - 3 * x**3 + 2
phi = (math.sqrt(5) - 1) / 2            # 0.618...

def golden(f, a, b, tol=1e-6):
    c = b - phi * (b - a)
    d = a + phi * (b - a)
    fc, fd = f(c), f(d)
    k = 0
    print(f"{'k':>3} {'a':>10} {'b':>10} {'b - a':>10}")
    while b - a > tol:
        k += 1
        if fc < fd:                     # minimum lies in [a, d]
            b, d, fd = d, c, fc
            c = b - phi * (b - a); fc = f(c)
        else:                           # minimum lies in [c, b]
            a, c, fc = c, d, fd
            d = a + phi * (b - a); fd = f(d)
        if k <= 6 or b - a <= tol:
            print(f"{k:3d} {a:10.6f} {b:10.6f} {b - a:10.2e}")
    return (a + b) / 2, k

x, k = golden(f, 0, 4)
print(f"Minimum at x = {x:.6f} (exact 9/4 = 2.25), f = {f(x):.6f}, {k} iterations, "
      f"{k + 2} function evaluations")
