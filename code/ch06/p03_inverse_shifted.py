# Program 6.3: Inverse and shifted inverse power methods
import numpy as np
from scipy.linalg import lu_factor, lu_solve

def inverse_power(A, shift, x0, tol=1e-12, max_iter=100):
    """Eigenvalue of A closest to `shift`."""
    n = A.shape[0]
    lu = lu_factor(A - shift * np.eye(n))      # factor once, reuse every step
    x = x0 / np.linalg.norm(x0)
    mu_old = 0.0
    for k in range(1, max_iter + 1):
        y = lu_solve(lu, x)                     # y = (A - shift I)^-1 x
        x = y / np.linalg.norm(y)
        mu = x @ A @ x                          # Rayleigh quotient for A
        if abs(mu - mu_old) < tol:
            return mu, x, k
        mu_old = mu
    return mu, x, max_iter

A = np.array([[2., -1., 0.], [-1., 2., -1.], [0., -1., 2.]])
x0 = np.array([1., 0.5, 0.2])
for shift, what in [(0.0, "smallest eigenvalue"), (1.9, "eigenvalue nearest 1.9"),
                    (3.5, "eigenvalue nearest 3.5")]:
    mu, x, k = inverse_power(A, shift, x0)
    print(f"shift {shift:3.1f} -> {what:24s}: {mu:.10f} in {k} iterations")
print("All eigenvalues (NumPy):", np.round(np.linalg.eigvalsh(A), 10))
