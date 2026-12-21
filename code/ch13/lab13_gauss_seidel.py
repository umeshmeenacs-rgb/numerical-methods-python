# Lab 13: Gauss-Seidel iteration after reordering for diagonal dominance
import numpy as np
A = np.array([[27., 6., -1.], [6., 15., 2.], [1., 1., 54.]]); b = np.array([85., 72., 110.])
x = np.zeros(3)
for k in range(1, 100):
    old = x.copy()
    for i in range(3): x[i] = (b[i] - A[i, :i] @ x[:i] - A[i, i+1:] @ x[i+1:]) / A[i, i]
    if max(abs(x - old)) < 1e-4: break
print(f"x = {np.round(x, 4)} after {k} iterations")
