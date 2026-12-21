# Program 7.3: Lagrange interpolation
import numpy as np

def lagrange(x, y, xp):
    """Value at xp of the polynomial through the points (x_i, y_i)."""
    n = len(x)
    total = 0.0
    for i in range(n):
        L = 1.0
        for j in range(n):
            if j != i:
                L *= (xp - x[j]) / (x[i] - x[j])
        total += y[i] * L
    return total

x = [0, 1, 3]
y = [1, 3, 55]
print("Points:", list(zip(x, y)))
for xp in [0, 1, 2, 3]:
    print(f"P({xp}) = {lagrange(x, y, xp):g}")

import sympy as sp
t = sp.symbols("x")
P = sum(y[i] * sp.prod([(t - x[j]) / sp.Integer(x[i] - x[j]) for j in range(3) if j != i]) for i in range(3))
print("Interpolating polynomial:", sp.expand(P))

# Unequally spaced data: estimate log10(301) from a table
xs = [300, 304, 305, 307]
ys = [np.log10(v) for v in xs]
est = lagrange(xs, ys, 301)
print(f"\nlog10(301) by Lagrange = {est:.7f}, true = {np.log10(301):.7f}")
