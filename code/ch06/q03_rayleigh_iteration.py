# Program 6.13: Rayleigh quotient iteration - cubic convergence for symmetric matrices
import numpy as np

A = np.array([[4., 1., 0.], [1., 3., 1.], [0., 1., 2.]])
x = np.array([1., 1., 1.]) / np.sqrt(3)
true = np.linalg.eigvalsh(A)
for k in range(1, 6):
    mu = x @ A @ x
    err = np.min(np.abs(true - mu))
    print(f"k={k}: Rayleigh quotient = {mu:.15f}, error = {err:.1e}")
    if err < 1e-15:
        break
    y = np.linalg.solve(A - mu * np.eye(3), x)   # shift = current estimate
    x = y / np.linalg.norm(y)
