# Program 6.11: Faddeev-LeVerrier method - characteristic polynomial, inverse and determinant
import numpy as np

A = np.array([[2., -1., 0.], [-1., 2., -1.], [0., -1., 2.]])
n = A.shape[0]
M = np.eye(n)
c = [1.0]
for k in range(1, n + 1):
    AM = A @ M
    ck = -np.trace(AM) / k
    c.append(ck)
    if k < n:
        M_prev = M
        M = AM + ck * np.eye(n)
print("Characteristic polynomial coefficients (lambda^3 + c1 lambda^2 + ...):", np.round(c, 6))
print("Roots:", np.round(np.sort(np.roots(c)), 6))
print("det(A) = (-1)^n c_n =", (-1)**n * c[-1])
Ainv = -M / c[-1]
print("A^-1 =\n", np.round(Ainv, 4))
