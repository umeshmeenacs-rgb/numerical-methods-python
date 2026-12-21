# Program 5.2: The Gauss-Seidel method
import numpy as np

def gauss_seidel(A, b, x0=None, tol=1e-6, max_iter=200, show=True):
    n = len(b)
    x = np.zeros(n) if x0 is None else x0.astype(float)
    if show:
        print(f"{'k':>3}" + "".join(f"{'x' + str(i + 1):>12}" for i in range(n)) + f"{'change':>12}")
    for k in range(1, max_iter + 1):
        x_old = x.copy()
        for i in range(n):                 # each new value is used at once
            s = A[i, :i] @ x[:i] + A[i, i + 1:] @ x[i + 1:]
            x[i] = (b[i] - s) / A[i, i]
        change = np.max(np.abs(x - x_old))
        if show:
            print(f"{k:3d}" + "".join(f"{v:12.6f}" for v in x) + f"{change:12.2e}")
        if change < tol:
            return x, k
    return x, max_iter

A = np.array([[10., 1., 1.],
              [2., 10., 1.],
              [2., 2., 10.]])
b = np.array([12., 13., 14.])
x, k = gauss_seidel(A, b)
print(f"Gauss-Seidel: x = {np.round(x, 6)} after {k} iterations")
