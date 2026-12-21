# Program 7.6: Natural cubic spline from scratch, checked against SciPy
import numpy as np
from scipy.interpolate import CubicSpline

def natural_spline(x, y):
    """Return the second derivatives M_i of the natural cubic spline (M_0 = M_n = 0)."""
    n = len(x) - 1
    h = np.diff(x)
    A = np.zeros((n - 1, n - 1))
    r = np.zeros(n - 1)
    for i in range(1, n):
        if i > 1:
            A[i - 1, i - 2] = h[i - 1]
        A[i - 1, i - 1] = 2 * (h[i - 1] + h[i])
        if i < n - 1:
            A[i - 1, i] = h[i]
        r[i - 1] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    M = np.zeros(n + 1)
    M[1:n] = np.linalg.solve(A, r)          # tridiagonal system (Chapter 4)
    return M

def spline_eval(x, y, M, xp):
    i = min(max(np.searchsorted(x, xp) - 1, 0), len(x) - 2)
    h = x[i + 1] - x[i]
    a, b = x[i + 1] - xp, xp - x[i]
    return (M[i] * a**3 + M[i + 1] * b**3) / (6 * h) + \
           (y[i] / h - M[i] * h / 6) * a + (y[i + 1] / h - M[i + 1] * h / 6) * b

x = np.array([0., 1., 2., 3.])
y = np.array([1., 2., 33., 244.])
M = natural_spline(x, y)
print("Second derivatives M =", M)
cs = CubicSpline(x, y, bc_type="natural")
for xp in [0.5, 1.5, 2.5]:
    print(f"S({xp}) = {spline_eval(x, y, M, xp):.6f}   SciPy: {float(cs(xp)):.6f}")
