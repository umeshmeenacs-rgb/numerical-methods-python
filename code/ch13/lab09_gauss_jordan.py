# Lab 9: matrix inverse by Gauss-Jordan
import numpy as np
A = np.array([[1., 1., 3.], [1., 3., -3.], [-2., -4., -4.]]); n = 3
M = np.hstack([A, np.eye(n)])
for k in range(n):
    p = k + np.argmax(abs(M[k:, k])); M[[k, p]] = M[[p, k]]; M[k] /= M[k, k]
    for i in range(n):
        if i != k: M[i] -= M[i, k] * M[k]
print("inverse =\n", np.round(M[:, n:], 4))
