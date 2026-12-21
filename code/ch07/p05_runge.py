# Program 7.5: Runge's phenomenon - more points is not always better
import numpy as np
from scipy.interpolate import BarycentricInterpolator

f = lambda x: 1 / (1 + 25 * x**2)
xx = np.linspace(-1, 1, 2001)
print("  n   max error (equally spaced)   max error (Chebyshev points)")
for n in [5, 10, 15, 20]:
    xe = np.linspace(-1, 1, n + 1)
    xc = np.cos((2 * np.arange(n + 1) + 1) * np.pi / (2 * n + 2))   # Chebyshev nodes
    pe = BarycentricInterpolator(xe, f(xe))(xx)
    pc = BarycentricInterpolator(xc, f(xc))(xx)
    print(f"{n:3d}   {np.max(np.abs(pe - f(xx))):24.4f}   {np.max(np.abs(pc - f(xx))):26.4f}")
