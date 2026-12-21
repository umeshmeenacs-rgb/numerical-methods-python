# Program 11.4: Laplace's equation on a square with a sparse direct solver
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve

def laplace_square(m, top=100.0):
    """m x m interior points; top edge at `top`, other edges at 0."""
    I = sparse.identity(m)
    T = sparse.diags([np.ones(m - 1), -4 * np.ones(m), np.ones(m - 1)], [-1, 0, 1])
    S = sparse.diags([np.ones(m - 1), np.ones(m - 1)], [-1, 1])
    A = (sparse.kron(I, T) + sparse.kron(S, I)).tocsr()      # five-point stencil
    b = np.zeros(m * m)
    b[:m] -= top                       # first block row touches the top edge
    u = spsolve(A, b)
    return u.reshape(m, m)

for m in [3, 19, 99]:
    U = laplace_square(m)
    c = U[m // 2, m // 2]
    print(f"{m:3d} x {m:<3d} interior points ({m * m:5d} unknowns): centre = {c:.6f}")
print("First row of the 3 x 3 solution:", np.round(laplace_square(3)[0], 4))
