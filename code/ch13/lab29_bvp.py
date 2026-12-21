# Lab 29: finite differences for y'' - 64 y + 10 = 0, y(0) = y(1) = 0, h = 0.25
import numpy as np
h = 0.25
A = np.diag([-(2 + 64*h*h)] * 3) + np.diag([1, 1], 1) + np.diag([1, 1], -1)
print("y(0.25), y(0.5), y(0.75) =", np.round(np.linalg.solve(A, [-10*h*h] * 3), 4))
