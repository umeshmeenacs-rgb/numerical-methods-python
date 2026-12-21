# Program 8.9: Fitting y = a x^b - the log table computed step by step
import numpy as np

x = np.array([1., 2., 3., 4., 5.])
y = np.array([2.98, 4.26, 5.21, 6.10, 6.80])
X, Y = np.log10(x), np.log10(y)
n = len(x)
print("   x      y      X=log x    Y=log y     X^2       XY")
for row in zip(x, y, X, Y, X**2, X * Y):
    print("  " + "  ".join(f"{v:8.4f}" for v in row))
Sx, Sy, Sxx, Sxy = X.sum(), Y.sum(), (X**2).sum(), (X * Y).sum()
print(f"sums: {Sx:.4f} {Sy:.4f} {Sxx:.4f} {Sxy:.4f}")
B = (n * Sxy - Sx * Sy) / (n * Sxx - Sx**2)
A = (Sy - B * Sx) / n
print(f"Y = {A:.4f} + {B:.4f} X   =>   y = {10**A:.4f} x^{B:.4f}")
