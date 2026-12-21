# Program 5.1: The Jacobi method
import numpy as np

def jacobi(A, b, x0=None, tol=1e-6, max_iter=200, show=True):
    n = len(b)
    x = np.zeros(n) if x0 is None else x0.astype(float)
    D = np.diag(A)
    R = A - np.diagflat(D)                 # off-diagonal part
    if show:
        print(f"{'k':>3}" + "".join(f"{'x' + str(i + 1):>12}" for i in range(n)) + f"{'change':>12}")
    for k in range(1, max_iter + 1):
        x_new = (b - R @ x) / D            # every component uses the OLD x
        change = np.max(np.abs(x_new - x))
        if show:
            print(f"{k:3d}" + "".join(f"{v:12.6f}" for v in x_new) + f"{change:12.2e}")
        x = x_new
        if change < tol:
            return x, k
    return x, max_iter

A = np.array([[10., 1., 1.],
              [2., 10., 1.],
              [2., 2., 10.]])
b = np.array([12., 13., 14.])
x, k = jacobi(A, b)
print(f"Jacobi: x = {np.round(x, 6)} after {k} iterations")
