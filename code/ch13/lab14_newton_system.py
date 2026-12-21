# Lab 14: Newton's method for x^2 + y^2 = 5, x^2 - y^2 = 3
import numpy as np
F = lambda v: np.array([v[0]**2 + v[1]**2 - 5, v[0]**2 - v[1]**2 - 3])
J = lambda v: np.array([[2*v[0], 2*v[1]], [2*v[0], -2*v[1]]])
v = np.array([1.5, 0.5])
for k in range(1, 30):
    d = np.linalg.solve(J(v), -F(v)); v = v + d
    if np.linalg.norm(d) < 1e-10: break
print(f"solution = {np.round(v, 8)} after {k} iterations")
