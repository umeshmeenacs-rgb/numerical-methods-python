# Program 5.4: Successive over-relaxation (SOR) and the choice of omega
import numpy as np

def sor(A, b, omega, tol=1e-8, max_iter=10000):
    n = len(b)
    x = np.zeros(n)
    for k in range(1, max_iter + 1):
        x_old = x.copy()
        for i in range(n):
            s = A[i, :i] @ x[:i] + A[i, i + 1:] @ x[i + 1:]
            x_gs = (b[i] - s) / A[i, i]
            x[i] = (1 - omega) * x[i] + omega * x_gs     # blend old value and GS value
        if np.max(np.abs(x - x_old)) < tol:
            return x, k
    return x, max_iter

n = 30
A = 2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)    # matrix from u'' = f
b = np.ones(n) / (n + 1) ** 2
omega_opt = 2 / (1 + np.sin(np.pi / (n + 1)))
print(f"Theoretical best omega = {omega_opt:.4f}")
print(" omega   iterations")
for omega in [1.0, 1.25, 1.5, 1.75, 1.8, round(omega_opt, 4), 1.9, 1.95]:
    x, k = sor(A, b, omega)
    print(f"{omega:6.4f}   {k:6d}")
