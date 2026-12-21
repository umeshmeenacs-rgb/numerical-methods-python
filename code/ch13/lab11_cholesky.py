# Lab 11: Cholesky factorisation and solution
import numpy as np
A = np.array([[4., 2., 14.], [2., 17., -5.], [14., -5., 83.]]); b = np.array([14., -101., 155.])
L = np.linalg.cholesky(A)
print("L =\n", np.round(L, 4)); print("x =", np.round(np.linalg.solve(L.T, np.linalg.solve(L, b)), 6))
