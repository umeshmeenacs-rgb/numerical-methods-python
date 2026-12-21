# Program 9.9: Double integrals - trapezoidal rule in 2-D and scipy.integrate.dblquad
import numpy as np
from scipy import integrate

f = lambda x, y: np.exp(-(x**2 + y**2))       # integral over [0,1] x [0,1]
def trap2d(f, a, b, c, d, n):
    x = np.linspace(a, b, n + 1); y = np.linspace(c, d, n + 1)
    X, Y = np.meshgrid(x, y, indexing="ij")
    w = np.ones(n + 1); w[0] = w[-1] = 0.5
    W = np.outer(w, w)
    return (b - a) / n * (d - c) / n * (W * f(X, Y)).sum()

exact, _ = integrate.dblquad(lambda y, x: f(x, y), 0, 1, 0, 1)
for n in [4, 8, 16, 32]:
    v = trap2d(f, 0, 1, 0, 1, n)
    print(f"2-D trapezoid n={n:2d}: {v:.8f}   error = {abs(v - exact):.2e}")
print(f"dblquad              : {exact:.8f}")
