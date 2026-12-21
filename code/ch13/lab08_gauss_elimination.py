# Lab 8: Gauss elimination with partial pivoting
import numpy as np
A = np.array([[2., 1., 1.], [3., 2., 3.], [1., 4., 9.]]); b = np.array([10., 18., 16.])
n = 3; M = np.column_stack([A, b])
for k in range(n - 1):
    p = k + np.argmax(abs(M[k:, k])); M[[k, p]] = M[[p, k]]
    for i in range(k + 1, n): M[i] -= M[i, k] / M[k, k] * M[k]
x = np.zeros(n)
for i in range(n - 1, -1, -1): x[i] = (M[i, -1] - M[i, i+1:n] @ x[i+1:]) / M[i, i]
print("x =", np.round(x, 6))
