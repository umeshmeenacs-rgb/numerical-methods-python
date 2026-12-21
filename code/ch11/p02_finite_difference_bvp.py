# Program 11.2: Finite difference method for  y'' = y + x,  y(0) = y(1) = 0
# Exact solution: y = sinh(x)/sinh(1) - x
import numpy as np

exact = lambda x: np.sinh(x) / np.sinh(1) - x

def fd_solve(n):
    """n equal intervals; unknowns y_1 .. y_(n-1)."""
    h = 1.0 / n
    x = np.linspace(0, 1, n + 1)
    m = n - 1
    # (y_(i-1) - 2 y_i + y_(i+1))/h^2 = y_i + x_i  ->  y_(i-1) - (2 + h^2) y_i + y_(i+1) = h^2 x_i
    A = np.diag(-(2 + h * h) * np.ones(m)) + np.diag(np.ones(m - 1), 1) + np.diag(np.ones(m - 1), -1)
    b = h * h * x[1:-1]
    y = np.zeros(n + 1)
    y[1:-1] = np.linalg.solve(A, b)
    return x, y

x, y = fd_solve(4)
print("h = 0.25:")
for xi, yi in zip(x, y):
    print(f"  x = {xi:.2f}   y = {yi:.6f}   exact = {exact(xi):.6f}")
print("\n   n    max error    ratio")
prev = None
for n in [4, 8, 16, 32, 64]:
    x, y = fd_solve(n)
    e = np.max(np.abs(y - exact(x)))
    print(f"{n:4d}   {e:.3e}   {prev / e if prev else float('nan'):6.2f}")
    prev = e
