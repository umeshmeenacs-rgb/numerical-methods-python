# Program 4.6: The Thomas algorithm for tridiagonal systems
import numpy as np

def thomas(a, d, c, b):
    """Solve a tridiagonal system. a: sub-diagonal (n-1), d: diagonal (n),
    c: super-diagonal (n-1), b: right-hand side (n). Uses about 8n operations."""
    n = len(d)
    cp, bp = np.zeros(n - 1), np.zeros(n)
    cp[0] = c[0] / d[0]
    bp[0] = b[0] / d[0]
    for i in range(1, n):                       # forward sweep
        denom = d[i] - a[i - 1] * cp[i - 1]
        if i < n - 1:
            cp[i] = c[i] / denom
        bp[i] = (b[i] - a[i - 1] * bp[i - 1]) / denom
    x = np.zeros(n)
    x[-1] = bp[-1]
    for i in range(n - 2, -1, -1):              # back substitution
        x[i] = bp[i] - cp[i] * x[i + 1]
    return x

# The system -x_(i-1) + 2 x_i - x_(i+1) = 1 arises from u'' = -1 (Chapter 11)
n = 6
a = -np.ones(n - 1); c = -np.ones(n - 1); d = 2 * np.ones(n); b = np.ones(n)
x = thomas(a, d, c, b)
print("Thomas solution :", np.round(x, 6))
A = np.diag(d) + np.diag(a, -1) + np.diag(c, 1)
print("Full solver     :", np.round(np.linalg.solve(A, b), 6))
