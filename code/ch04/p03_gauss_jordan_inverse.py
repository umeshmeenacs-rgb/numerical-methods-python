# Program 4.3: Gauss-Jordan elimination and the inverse of a matrix
import numpy as np

def gauss_jordan_inverse(A):
    """Reduce [A | I] to [I | A^-1] with partial pivoting."""
    n = A.shape[0]
    M = np.hstack([A.astype(float), np.eye(n)])
    for k in range(n):
        p = k + np.argmax(np.abs(M[k:, k]))
        M[[k, p]] = M[[p, k]]
        M[k] /= M[k, k]                    # make the pivot 1
        for i in range(n):
            if i != k:
                M[i] -= M[i, k] * M[k]     # make the rest of the column 0
    return M[:, n:]

A = np.array([[2, 1, 1],
              [1, 3, 2],
              [1, 0, 0]])
Ainv = gauss_jordan_inverse(A)
print("A^-1 =\n", np.round(Ainv, 6))
print("A @ A^-1 =\n", np.round(A @ Ainv, 12))
print("NumPy inverse agrees:", np.allclose(Ainv, np.linalg.inv(A)))
