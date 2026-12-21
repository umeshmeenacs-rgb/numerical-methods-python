# Program 6.4: Jacobi's rotation method for symmetric matrices
import numpy as np

def jacobi_eigen(A, tol=1e-12, max_rot=100):
    A = A.astype(float).copy()
    n = A.shape[0]
    V = np.eye(n)
    for rot in range(1, max_rot + 1):
        off = np.abs(np.triu(A, 1))
        p, q = np.unravel_index(np.argmax(off), off.shape)   # largest off-diagonal entry
        if off[p, q] < tol:
            return np.diag(A), V, rot - 1
        theta = 0.5 * np.arctan2(2 * A[p, q], A[q, q] - A[p, p])
        c, s = np.cos(theta), np.sin(theta)
        R = np.eye(n)
        R[p, p] = c; R[q, q] = c; R[p, q] = s; R[q, p] = -s
        A = R.T @ A @ R                       # zero out A[p, q]
        V = V @ R
        if rot <= 3:
            print(f"Rotation {rot}: zero entry ({p + 1},{q + 1})\n{np.round(A, 6)}")
    return np.diag(A), V, max_rot

A = np.array([[1., np.sqrt(2), 2.],
              [np.sqrt(2), 3., np.sqrt(2)],
              [2., np.sqrt(2), 1.]])
vals, V, k = jacobi_eigen(A)
print(f"\nEigenvalues after {k} rotations:", np.round(np.sort(vals), 8))
print("NumPy eigvalsh                :", np.round(np.linalg.eigvalsh(A), 8))
