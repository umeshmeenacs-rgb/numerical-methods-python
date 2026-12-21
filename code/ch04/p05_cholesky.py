# Program 4.5: Cholesky decomposition A = L L^T of a symmetric positive definite matrix
import numpy as np

def cholesky(A):
    n = A.shape[0]
    L = np.zeros((n, n))
    for j in range(n):
        s = A[j, j] - L[j, :j] @ L[j, :j]
        if s <= 0:
            raise ValueError("matrix is not positive definite")
        L[j, j] = np.sqrt(s)
        for i in range(j + 1, n):
            L[i, j] = (A[i, j] - L[i, :j] @ L[j, :j]) / L[j, j]
    return L

A = np.array([[4., 2., 2.],
              [2., 10., 7.],
              [2., 7., 21.]])
L = cholesky(A)
print("L =\n", L)
print("L @ L.T equals A:", np.allclose(L @ L.T, A))
print("NumPy's cholesky agrees:", np.allclose(L, np.linalg.cholesky(A)))
b = np.array([8., 19., 30.])
y = np.linalg.solve(L, b)          # forward step (L is triangular)
x = np.linalg.solve(L.T, y)        # backward step
print("Solution of A x = b:", np.round(x, 10))
