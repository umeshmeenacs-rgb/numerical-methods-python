# Program 11.10: Poisson's equation u_xx + u_yy = -2 on the unit square, u = 0 on the boundary
# h = 1/3 gives 4 interior points, all equal by symmetry.
import numpy as np

h = 1 / 3
# Each interior point: u_left + u_right + u_up + u_down - 4 u = h^2 * g = -2 h^2
A = np.array([[-4, 1, 1, 0], [1, -4, 0, 1], [1, 0, -4, 1], [0, 1, 1, -4.]])
b = np.full(4, -2 * h * h)
print("h = 1/3:", np.round(np.linalg.solve(A, b), 6))
# Finer grids with a sparse solver: value at the centre
from scipy import sparse
from scipy.sparse.linalg import spsolve
for m in [3, 7, 15, 31, 63]:
    hh = 1 / (m + 1)
    T = sparse.diags([np.ones(m - 1), -4 * np.ones(m), np.ones(m - 1)], [-1, 0, 1])
    S = sparse.diags([np.ones(m - 1), np.ones(m - 1)], [-1, 1])
    L = (sparse.kron(sparse.identity(m), T) + sparse.kron(S, sparse.identity(m))).tocsr()
    u = spsolve(L, np.full(m * m, -2 * hh * hh)).reshape(m, m)
    print(f"m = {m:2d} interior points per side: centre value = {u[m // 2, m // 2]:.6f}")
print("series solution value at the centre: 0.147353")
