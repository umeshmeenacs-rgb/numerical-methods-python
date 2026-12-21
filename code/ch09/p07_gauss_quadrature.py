# Program 9.7: Gauss-Legendre quadrature
import math
import numpy as np

def gauss_legendre(f, a, b, n):
    t, w = np.polynomial.legendre.leggauss(n)      # nodes and weights on [-1, 1]
    x = (b - a) / 2 * t + (a + b) / 2              # map to [a, b]
    return (b - a) / 2 * (w * f(x)).sum()

print("Nodes and weights on [-1, 1]:")
for n in [2, 3]:
    t, w = np.polynomial.legendre.leggauss(n)
    print(f"  n={n}: nodes {np.round(t, 6)}, weights {np.round(w, 6)}")

exact = math.pi / 4
f = lambda x: 1 / (1 + x**2)
for n in [2, 3, 4, 5, 6]:
    v = gauss_legendre(f, 0, 1, n)
    print(f"{n}-point Gauss: {v:.10f}   error = {abs(v - exact):.2e}")
