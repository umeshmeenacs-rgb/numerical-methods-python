# Lab 33: Crout's method for 4x - 2y + z = 11, -2x + 4y - 2z = -16, x - 2y + 4z = 17
import numpy as np
A = np.array([[4., -2., 1.], [-2., 4., -2.], [1., -2., 4.]]); b = np.array([11., -16., 17.])
n = 3; L = np.zeros((n, n)); U = np.eye(n)
for j in range(n):
    for i in range(j, n): L[i, j] = A[i, j] - L[i, :j] @ U[:j, j]
    for k in range(j + 1, n): U[j, k] = (A[j, k] - L[j, :j] @ U[:j, k]) / L[j, j]
print("L =\n", np.round(L, 4)); print("U =\n", np.round(U, 4))
print("x =", np.round(np.linalg.solve(U, np.linalg.solve(L, b)), 6))
