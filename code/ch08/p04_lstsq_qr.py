# Program 8.4: The matrix view of least squares: normal equations, QR and lstsq
import numpy as np

x = np.array([1., 2., 3., 4., 5., 6.])
y = np.array([2.4, 3.1, 4.8, 5.2, 6.9, 7.3])
A = np.column_stack([np.ones_like(x), x])          # design matrix: columns 1, x
c1 = np.linalg.solve(A.T @ A, A.T @ y)             # normal equations A^T A c = A^T y
Q, R = np.linalg.qr(A)
c2 = np.linalg.solve(R, Q.T @ y)                   # QR: R c = Q^T y
c3, *_ = np.linalg.lstsq(A, y, rcond=None)
print("normal equations:", np.round(c1, 6))
print("QR              :", np.round(c2, 6))
print("np.linalg.lstsq :", np.round(c3, 6))

# Why QR is preferred: cond(A^T A) = cond(A)^2
xs = np.linspace(0, 1, 20)
V = np.vander(xs, 10, increasing=True)              # degree-9 polynomial fit
print(f"\ncond(A)     = {np.linalg.cond(V):.2e}")
print(f"cond(A^T A) = {np.linalg.cond(V.T @ V):.2e}  (about the square)")
