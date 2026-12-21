# Program 5.7: Large sparse systems with scipy.sparse
import time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve, cg

n = 200_000
main = 2.0 * np.ones(n)
off = -1.0 * np.ones(n - 1)
A = sparse.diags([off, main, off], [-1, 0, 1], format="csr")
b = np.ones(n) / (n + 1) ** 2

print(f"n = {n}: stored non-zeros = {A.nnz}, "
      f"a full matrix would need {n * n * 8 / 1e9:.0f} GB")
t = time.perf_counter()
x = spsolve(A, b)
print(f"spsolve time {time.perf_counter() - t:.3f} s, residual {np.linalg.norm(A @ x - b):.1e}")

# Conjugate gradient: an iterative method for symmetric positive definite systems
m = 2000
Am = sparse.diags([-np.ones(m - 1), 2.0 * np.ones(m), -np.ones(m - 1)], [-1, 0, 1], format="csr")
bm = np.ones(m) / (m + 1) ** 2
iters = []
x_cg, info = cg(Am, bm, rtol=1e-10, maxiter=5000, callback=lambda xk: iters.append(1))
print(f"CG on n = {m}: {len(iters)} iterations, residual {np.linalg.norm(Am @ x_cg - bm):.1e}")
