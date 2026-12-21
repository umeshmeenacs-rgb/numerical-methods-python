# Program 6.15: Mode shapes of a three-storey building
import numpy as np
from scipy.linalg import eigh

m, k = 1000.0, 2.0e6
M = m * np.eye(3)
K = k * np.array([[2., -1., 0.], [-1., 2., -1.], [0., -1., 1.]])
w2, modes = eigh(K, M)
for i in range(3):
    v = modes[:, i] / modes[np.argmax(abs(modes[:, i])), i]
    print(f"mode {i + 1}: f = {np.sqrt(w2[i]) / (2 * np.pi):6.3f} Hz, shape (floors 1-3) = {np.round(v, 4)}")
