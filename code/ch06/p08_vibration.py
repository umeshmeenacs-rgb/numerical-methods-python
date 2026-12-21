# Program 6.8: Natural frequencies of a two-storey building (mass-spring model)
# m1 x1'' = -k1 x1 + k2 (x2 - x1),  m2 x2'' = -k2 (x2 - x1)
# Trying x = v cos(w t) gives K v = w^2 M v, an eigenvalue problem.
import numpy as np
from scipy.linalg import eigh

m1, m2 = 2000.0, 1500.0          # kg
k1, k2 = 4.0e6, 3.0e6            # N/m
M = np.diag([m1, m2])
K = np.array([[k1 + k2, -k2],
              [-k2, k2]])
w2, modes = eigh(K, M)            # generalized symmetric eigenproblem
w = np.sqrt(w2)
for i in range(2):
    v = modes[:, i] / np.max(np.abs(modes[:, i]))
    print(f"Mode {i + 1}: omega = {w[i]:7.3f} rad/s, f = {w[i] / (2 * np.pi):6.3f} Hz, "
          f"shape = {np.round(v, 4)}")
