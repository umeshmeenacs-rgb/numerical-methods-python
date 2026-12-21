# Program 4.16: QR factorisation by (modified) Gram-Schmidt
import numpy as np

def qr_mgs(A):
    A = A.astype(float).copy(); m, n = A.shape
    Q, R = np.zeros((m, n)), np.zeros((n, n))
    for j in range(n):
        v = A[:, j]
        for i in range(j):
            R[i, j] = Q[:, i] @ v
            v = v - R[i, j] * Q[:, i]              # remove the component along q_i
        R[j, j] = np.linalg.norm(v)
        Q[:, j] = v / R[j, j]
    return Q, R

A = np.array([[1., 1., 0.], [1., 0., 1.], [0., 1., 1.]])
Q, R = qr_mgs(A)
print("Q =\n", np.round(Q, 4)); print("R =\n", np.round(R, 4))
print("Q^T Q = I:", np.allclose(Q.T @ Q, np.eye(3)), "  Q R = A:", np.allclose(Q @ R, A))
x = np.linalg.solve(R, Q.T @ np.array([2., 3., 4.]))
print("Solution of A x = [2, 3, 4] via R x = Q^T b:", np.round(x, 6))
