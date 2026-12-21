# Lab 34: Conjugate gradient for a 4x4 symmetric positive definite system
import numpy as np
A = np.array([[4., 1, 0, 0], [1, 4, 1, 0], [0, 1, 4, 1], [0, 0, 1, 4]]); b = np.array([5., 6, 6, 5])
x = np.zeros(4); r = b - A @ x; p = r.copy(); rr = r @ r
for k in range(1, 5):
    Ap = A @ p; alpha = rr / (p @ Ap); x += alpha * p; r -= alpha * Ap
    print(f"k={k}: x = {np.round(x, 6)}, |r| = {np.sqrt(r @ r):.2e}")
    if np.sqrt(r @ r) < 1e-12: break
    p = r + (r @ r) / rr * p; rr = r @ r
