# Program 4.7: Ill-conditioned systems and the condition number
import numpy as np
from scipy.linalg import hilbert

# A nearly singular 2x2 system: two almost parallel lines
A = np.array([[1.0, 1.0],
              [1.0, 1.0001]])
b1 = np.array([2.0, 2.0001])
b2 = np.array([2.0, 2.0002])          # change b by 0.0001
print("cond(A) =", round(np.linalg.cond(A)))
print("x for b1:", np.linalg.solve(A, b1))
print("x for b2:", np.linalg.solve(A, b2))

# Hilbert matrices: the classic ill-conditioned family
print("\n n    cond(H_n)     relative error of solution")
for n in [4, 6, 8, 10, 12]:
    H = hilbert(n)
    x_true = np.ones(n)
    x = np.linalg.solve(H, H @ x_true)
    err = np.linalg.norm(x - x_true) / np.linalg.norm(x_true)
    print(f"{n:2d}   {np.linalg.cond(H):10.2e}    {err:10.2e}")
