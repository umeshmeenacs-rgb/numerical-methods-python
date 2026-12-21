# Program 4.11: Crout's method (U has a unit diagonal)
import numpy as np

def crout(A):
    n = A.shape[0]
    L, U = np.zeros((n, n)), np.eye(n)
    for j in range(n):
        for i in range(j, n):                       # column j of L
            L[i, j] = A[i, j] - L[i, :j] @ U[:j, j]
        for k in range(j + 1, n):                   # row j of U
            U[j, k] = (A[j, k] - L[j, :j] @ U[:j, k]) / L[j, j]
    return L, U

A = np.array([[2., 3., 1.], [1., 2., 3.], [3., 1., 2.]])
b = np.array([9., 6., 8.])
L, U = crout(A)
print("L =\n", np.round(L, 4)); print("U =\n", np.round(U, 4))
print("L @ U == A:", np.allclose(L @ U, A))
x = np.linalg.solve(U, np.linalg.solve(L, b))
print("x =", np.round(x, 6), " = [35/18, 29/18, 5/18]")
