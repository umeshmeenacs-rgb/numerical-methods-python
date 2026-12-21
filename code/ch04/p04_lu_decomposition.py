# Program 4.4: LU decomposition (Doolittle) and solving with it
import numpy as np

def doolittle(A):
    """Return L (unit lower triangular) and U with A = L U (no pivoting)."""
    n = A.shape[0]
    L, U = np.eye(n), np.zeros((n, n))
    for i in range(n):
        for j in range(i, n):              # row i of U
            U[i, j] = A[i, j] - L[i, :i] @ U[:i, j]
        for j in range(i + 1, n):          # column i of L
            L[j, i] = (A[j, i] - L[j, :i] @ U[:i, i]) / U[i, i]
    return L, U

def forward_substitute(L, b):
    y = np.zeros(len(b))
    for i in range(len(b)):
        y[i] = (b[i] - L[i, :i] @ y[:i]) / L[i, i]
    return y

def back_substitute(U, y):
    n = len(y)
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - U[i, i + 1:] @ x[i + 1:]) / U[i, i]
    return x

A = np.array([[1., 1., 1.],
              [2., 3., 4.],
              [3., 2., 5.]])
L, U = doolittle(A)
print("L =\n", L)
print("U =\n", U)
print("L @ U equals A:", np.allclose(L @ U, A))

# One factorisation, many right-hand sides
for b in [np.array([6., 20., 22.]), np.array([1., 0., 0.])]:
    y = forward_substitute(L, b)
    x = back_substitute(U, y)
    print(f"b = {b} -> y = {y}, x = {np.round(x, 6)}")
print("det(A) = product of U's diagonal =", np.prod(np.diag(U)))
