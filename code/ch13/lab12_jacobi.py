# Lab 12: Jacobi iteration
import numpy as np
A = np.array([[20., 1., -2.], [3., 20., -1.], [2., -3., 20.]]); b = np.array([17., -18., 25.])
x = np.zeros(3); D = np.diag(A); R = A - np.diag(D)
for k in range(1, 100):
    xn = (b - R @ x) / D
    if max(abs(xn - x)) < 1e-4: break
    x = xn
print(f"x = {np.round(xn, 4)} after {k} iterations")
