# Lab 25: Romberg and 3-point Gauss quadrature
import numpy as np
f = lambda x: np.exp(-x * x)
R = [[0.5 * (f(0) + f(1))]]
for i in range(1, 5):
    h = 1 / 2**i
    R.append([R[-1][0] / 2 + h * f(h * np.arange(1, 2**i, 2)).sum()])
    for k in range(1, i + 1): R[i].append(R[i][k-1] + (R[i][k-1] - R[i-1][k-1]) / (4**k - 1))
t, w = np.polynomial.legendre.leggauss(3)
print(f"Romberg integral of exp(-x^2) on [0,1] = {R[4][4]:.6f}")
print(f"3-point Gauss integral of 1/x on [1,2] = {0.5 * (w / (0.5 * t + 1.5)).sum():.6f}, ln 2 = {np.log(2):.6f}")
