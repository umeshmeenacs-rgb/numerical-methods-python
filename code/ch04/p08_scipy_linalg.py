# Program 4.8: Professional tools in scipy.linalg, and why not to use inv()
import time
import numpy as np
from scipy import linalg

A = np.array([[1., 1., 1.], [2., 3., 4.], [3., 2., 5.]])
P, L, U = linalg.lu(A)                  # A = P L U, with partial pivoting
print("P =\n", P); print("L =\n", np.round(L, 4)); print("U =\n", np.round(U, 4))

lu, piv = linalg.lu_factor(A)           # factor once ...
for b in [np.array([6., 20., 22.]), np.array([0., 1., 0.])]:
    print("solve with factors:", np.round(linalg.lu_solve((lu, piv), b), 6))   # ... solve many times

rng = np.random.default_rng(1)
n = 1500
M = rng.standard_normal((n, n)); rhs = rng.standard_normal(n)
t = time.perf_counter(); x1 = np.linalg.solve(M, rhs); t1 = time.perf_counter() - t
t = time.perf_counter(); x2 = np.linalg.inv(M) @ rhs; t2 = time.perf_counter() - t
print(f"\nn = {n}: solve {t1:.3f} s, inv-then-multiply {t2:.3f} s")
print("residual |Mx - b| solve:", f"{np.linalg.norm(M @ x1 - rhs):.1e}",
      " inv:", f"{np.linalg.norm(M @ x2 - rhs):.1e}")
