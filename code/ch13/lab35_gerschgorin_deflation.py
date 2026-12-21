# Lab 35: Gerschgorin discs and deflation for a symmetric matrix
import numpy as np
A = np.array([[6., 2., 1.], [2., 3., 1.], [1., 1., 1.]])
for i in range(3):
    r = abs(A[i]).sum() - abs(A[i, i]); print(f"disc {i+1}: centre {A[i, i]}, radius {r}")
x = np.ones(3)
for _ in range(100): x = A @ x; x /= np.linalg.norm(x)
l1 = x @ A @ x; B = A - l1 * np.outer(x, x); y = np.array([1., -1, 0])
for _ in range(200): y = B @ y; y /= np.linalg.norm(y)
print(f"lambda1 = {l1:.6f}, lambda2 = {y @ B @ y:.6f}, lambda3 (trace) = {np.trace(A) - l1 - y @ B @ y:.6f}")
print("numpy:", np.round(np.linalg.eigvalsh(A)[::-1], 6))
