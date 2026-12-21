# Program 6.12: The second eigenvalue by deflation (symmetric matrix)
import numpy as np

def power(A, x, iters=200):
    for _ in range(iters):
        y = A @ x
        x = y / np.linalg.norm(y)
    return x @ A @ x, x

A = np.array([[4., 1., 0.], [1., 3., 1.], [0., 1., 2.]])
l1, v1 = power(A, np.array([1., 1., 1.]))
B = A - l1 * np.outer(v1, v1)              # Hotelling deflation: removes lambda_1
l2, v2 = power(B, np.array([1., 0., -1.]))
print(f"lambda_1 = {l1:.6f}, v1 = {np.round(v1, 4)}")
print(f"lambda_2 = {l2:.6f}, v2 = {np.round(v2, 4)}")
print("numpy eigvalsh:", np.round(np.linalg.eigvalsh(A)[::-1], 6))
