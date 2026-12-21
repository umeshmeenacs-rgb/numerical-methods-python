# Program 4.12: Determinant by elimination and inverse from LU
import numpy as np
from scipy.linalg import lu_factor, lu_solve

def det_by_elimination(A):
    A = A.astype(float).copy(); n = len(A); sign = 1.0
    for k in range(n - 1):
        p = k + np.argmax(np.abs(A[k:, k]))
        if A[p, k] == 0:
            return 0.0
        if p != k:
            A[[k, p]] = A[[p, k]]; sign = -sign       # each row swap changes the sign
        for i in range(k + 1, n):
            A[i, k:] -= A[i, k] / A[k, k] * A[k, k:]
    return sign * np.prod(np.diag(A))

A = np.array([[2., 1., 1., 0.], [4., 3., 3., 1.], [8., 7., 9., 5.], [6., 7., 9., 8.]])
print("det by elimination :", round(det_by_elimination(A), 10))
print("np.linalg.det      :", round(np.linalg.det(A), 10))
lu = lu_factor(A)
Ainv = np.column_stack([lu_solve(lu, e) for e in np.eye(4)])   # solve A x = e_j for each column
print("inverse from LU:\n", np.round(Ainv, 4))
print("A @ Ainv = I:", np.allclose(A @ Ainv, np.eye(4)))
