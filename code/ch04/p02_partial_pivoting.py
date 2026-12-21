# Program 4.2: Why we pivot. A tiny pivot destroys the answer.
import numpy as np

def solve(A, b, pivot):
    A = A.astype(float).copy(); b = b.astype(float).copy()
    n = len(b)
    for k in range(n - 1):
        if pivot:                                  # bring the largest |a_ik| to row k
            p = k + np.argmax(np.abs(A[k:, k]))
            if p != k:
                A[[k, p]] = A[[p, k]]
                b[[k, p]] = b[[p, k]]
        for i in range(k + 1, n):
            m = A[i, k] / A[k, k]
            A[i, k:] -= m * A[k, k:]
            b[i] -= m * b[k]
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (b[i] - A[i, i + 1:] @ x[i + 1:]) / A[i, i]
    return x

eps = 1e-17
A = np.array([[eps, 1.0],
              [1.0, 1.0]])
b = np.array([1.0, 2.0])
print("True solution is very close to x = 1, y = 1")
print("Without pivoting:", solve(A, b, pivot=False))
print("With pivoting   :", solve(A, b, pivot=True))
print("np.linalg.solve :", np.linalg.solve(A, b))
