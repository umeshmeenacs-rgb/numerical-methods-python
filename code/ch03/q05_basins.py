# Program 3.18: Basins of attraction of Newton's method for z^3 - 1 = 0
import numpy as np

roots = np.array([1, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3)])
x = np.linspace(-1.5, 1.5, 400)
Z = x[None, :] + 1j * x[:, None]
for _ in range(40):
    Z = Z - (Z**3 - 1) / (3 * Z**2)
which = np.argmin(np.abs(Z[..., None] - roots[None, None, :]), axis=2)
for k in range(3):
    print(f"Fraction of starting points that reach root {k + 1}: {np.mean(which == k):.3f}")
print("(By symmetry each root attracts one third of the plane, but the boundaries are fractal.)")
