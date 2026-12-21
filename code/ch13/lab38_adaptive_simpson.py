# Lab 38: Adaptive Simpson integration of 1/(1 + 100 x^2) on [-1, 1]
import math
f = lambda x: 1 / (1 + 100 * x * x)
count = [0]
def S(a, b): return (b - a) / 6 * (f(a) + 4 * f((a + b) / 2) + f(b))
def adapt(a, b, whole, tol):
    m = (a + b) / 2; l, r = S(a, m), S(m, b); count[0] += 1
    if abs(l + r - whole) < 15 * tol: return l + r + (l + r - whole) / 15
    return adapt(a, m, l, tol / 2) + adapt(m, b, r, tol / 2)
I = adapt(-1, 1, S(-1, 1), 1e-8)
print(f"integral = {I:.10f}, exact = {0.2 * math.atan(10):.10f}, subdivisions tested = {count[0]}")
