# Program 5.10: The conjugate gradient method from scratch
import numpy as np

def conjugate_gradient(A, b, tol=1e-10):
    x = np.zeros(len(b))
    r = b - A @ x            # residual
    p = r.copy()             # first search direction
    rr = r @ r
    for k in range(1, len(b) + 1):
        Ap = A @ p
        alpha = rr / (p @ Ap)          # best step along p
        x = x + alpha * p
        r = r - alpha * Ap
        rr_new = r @ r
        print(f"  k={k}: x = {np.round(x, 6)}, |r| = {np.sqrt(rr_new):.2e}")
        if np.sqrt(rr_new) < tol:
            return x, k
        p = r + (rr_new / rr) * p      # new direction, conjugate to the old ones
        rr = rr_new
    return x, len(b)

A = np.array([[4., -1., 0.], [-1., 4., -1.], [0., -1., 4.]])
b = np.array([2., 4., 10.])
x, k = conjugate_gradient(A, b)
print(f"CG finished in {k} steps (n = 3); exact solution {np.linalg.solve(A, b)}")
