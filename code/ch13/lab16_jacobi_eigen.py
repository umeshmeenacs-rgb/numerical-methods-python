# Lab 16: all eigenvalues of a symmetric matrix (check with numpy)
import numpy as np
A = np.array([[2., -1., 0.], [-1., 2., -1.], [0., -1., 2.]])
print("eigenvalues =", np.round(np.linalg.eigvalsh(A), 6))
