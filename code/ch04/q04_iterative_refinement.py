# Program 4.15: Iterative refinement - improving a computed solution with its residual
import numpy as np
from scipy.linalg import hilbert, lu_factor, lu_solve

n = 6
A = hilbert(n).astype(np.float32)                 # work in single precision on purpose
x_true = np.ones(n)
b64 = hilbert(n) @ x_true                       # exact right-hand side (double)
b = b64.astype(np.float32)
lu = lu_factor(A)
x = lu_solve(lu, b).astype(np.float64)
print(f"step 0: error = {np.max(np.abs(x - x_true)):.2e}")
for k in range(1, 5):
    r = b64 - hilbert(n) @ x       # residual in HIGHER precision
    d = lu_solve(lu, r.astype(np.float32))          # correction, reusing the factors
    x = x + d
    print(f"step {k}: error = {np.max(np.abs(x - x_true)):.2e}")
