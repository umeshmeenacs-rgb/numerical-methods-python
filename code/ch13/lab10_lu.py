# Lab 10: Doolittle LU decomposition and solution
import numpy as np
A = np.array([[2., 3., 1.], [1., 2., 3.], [3., 1., 2.]]); b = np.array([9., 6., 8.])
n = 3; L = np.eye(n); U = np.zeros((n, n))
for i in range(n):
    for j in range(i, n): U[i, j] = A[i, j] - L[i, :i] @ U[:i, j]
    for j in range(i + 1, n): L[j, i] = (A[j, i] - L[j, :i] @ U[:i, i]) / U[i, i]
y = np.linalg.solve(L, b); x = np.linalg.solve(U, y)
print("L =\n", np.round(L, 4)); print("U =\n", np.round(U, 4)); print("x =", np.round(x, 6))
