# Program 4.1: Gauss elimination with back substitution, showing every stage
import numpy as np

def gauss_eliminate(A, b, show=True):
    """Solve A x = b by Gauss elimination without pivoting."""
    A = A.astype(float).copy()
    b = b.astype(float).copy()
    n = len(b)
    for k in range(n - 1):                 # k = pivot column
        for i in range(k + 1, n):          # rows below the pivot
            m = A[i, k] / A[k, k]          # multiplier
            A[i, k:] -= m * A[k, k:]
            b[i] -= m * b[k]
        if show:
            print(f"After eliminating column {k + 1}:")
            print(np.column_stack([A, b]))
    return back_substitute(A, b)

def back_substitute(U, c):
    """Solve the upper-triangular system U x = c from the last row upwards."""
    n = len(c)
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (c[i] - U[i, i + 1:] @ x[i + 1:]) / U[i, i]
    return x

A = np.array([[1, 1, 1],
              [2, 3, 4],
              [3, 2, 5]])
b = np.array([6, 20, 22])
x = gauss_eliminate(A, b)
print("Solution x =", x)
print("Check A x  =", A @ x)
